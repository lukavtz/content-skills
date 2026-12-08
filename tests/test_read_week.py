"""Behaviour tests for ``tools/read_week.py``.

The flags are gates, not diagnoses, so each one is pinned to a literal output
row. The schema and the sort order are pinned separately: a flag that changes
silently is the failure this tool exists to prevent.
"""

from __future__ import annotations

import copy
import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "tools" / "read_week.py"
FIXTURES = ROOT / "tests" / "fixtures" / "metrics"
WEEK = FIXTURES / "week.json"
BASELINE = FIXTURES / "baseline.json"
SCHEMA = ROOT / "data" / "metrics.schema.json"

jsonschema = pytest.importorskip("jsonschema")

HEADER = "asset_id                      platform  format  published_at               age_h  views  flag"
TOO_YOUNG_LINE = (
    "tiktok-20261207-too-young     tiktok    video   "
    "2026-12-07T12:00:00+00:00     30   1200  TOO_YOUNG"
)
LOW_SAMPLE_LINE = (
    "telegram-20261130-low-sample  telegram  post    "
    "2026-11-30T09:00:00+00:00    168     80  LOW_SAMPLE"
)
NO_BASELINE_LINE = (
    "youtube-20261202-no-baseline  youtube   short   "
    "2026-12-02T10:00:00+00:00    168   5000  NO_BASELINE"
)
READY_LINE = (
    "threads-20261203-normal       threads   post    "
    "2026-12-03T11:00:00+00:00    120   1500  READY"
)
FULL_TABLE = "\n".join(
    [HEADER, LOW_SAMPLE_LINE, NO_BASELINE_LINE, READY_LINE, TOO_YOUNG_LINE]
)


def run_cli(*args: object) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(CLI), *map(str, args)],
        capture_output=True,
        text=True,
        check=False,
    )


def row_for(stdout: str, asset_id: str) -> str:
    for line in stdout.splitlines():
        if line.startswith(asset_id):
            return line
    raise AssertionError(f"{asset_id} not found in table:\n{stdout}")


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def write(tmp_path: Path, name: str, document: dict) -> Path:
    target = tmp_path / name
    target.write_text(json.dumps(document), encoding="utf-8")
    return target


# --- one gate per test, literal expected row ---


def test_too_young_flag_literal_row() -> None:
    result = run_cli("--metrics", WEEK, "--baseline", BASELINE)
    assert result.returncode == 0
    assert row_for(result.stdout, "tiktok-20261207-too-young") == TOO_YOUNG_LINE


def test_low_sample_flag_literal_row() -> None:
    result = run_cli("--metrics", WEEK, "--baseline", BASELINE)
    assert result.returncode == 0
    assert row_for(result.stdout, "telegram-20261130-low-sample") == LOW_SAMPLE_LINE


def test_no_baseline_flag_literal_row() -> None:
    result = run_cli("--metrics", WEEK, "--baseline", BASELINE)
    assert result.returncode == 0
    assert row_for(result.stdout, "youtube-20261202-no-baseline") == NO_BASELINE_LINE


def test_ready_flag_literal_row() -> None:
    result = run_cli("--metrics", WEEK, "--baseline", BASELINE)
    assert result.returncode == 0
    assert row_for(result.stdout, "threads-20261203-normal") == READY_LINE


def test_flags_do_not_change_the_exit_code() -> None:
    # Every gate is present in the fixture, and the read still exits 0.
    result = run_cli("--metrics", WEEK, "--baseline", BASELINE)
    assert result.returncode == 0
    assert result.stderr == ""


# --- sort and determinism ---


def test_table_is_sorted_by_published_at_literal() -> None:
    result = run_cli("--metrics", WEEK, "--baseline", BASELINE)
    assert result.returncode == 0
    assert result.stdout == FULL_TABLE + "\n"


def test_same_input_produces_identical_bytes() -> None:
    args = ("--metrics", WEEK, "--baseline", BASELINE)
    first = run_cli(*args)
    second = run_cli(*args)
    assert first.returncode == second.returncode == 0
    assert first.stdout == second.stdout
    assert first.stderr == second.stderr


def test_input_order_does_not_change_the_table(tmp_path: Path) -> None:
    document = load(WEEK)
    shuffled = copy.deepcopy(document)
    shuffled["assets"].reverse()
    reversed_path = write(tmp_path, "week-reversed.json", shuffled)

    original = run_cli("--metrics", WEEK, "--baseline", BASELINE)
    reversed_run = run_cli("--metrics", reversed_path, "--baseline", BASELINE)
    assert original.returncode == reversed_run.returncode == 0
    assert original.stdout == reversed_run.stdout


# --- schema ---


def test_fixtures_match_the_schema() -> None:
    schema = load(SCHEMA)
    jsonschema.validate(load(WEEK), schema)
    jsonschema.validate(load(BASELINE), schema)


def test_schema_rejects_an_asset_missing_views() -> None:
    schema = load(SCHEMA)
    broken = load(WEEK)
    del broken["assets"][0]["views"]
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.validate(broken, schema)


def test_schema_rejects_unknown_platform() -> None:
    schema = load(SCHEMA)
    broken = load(WEEK)
    broken["assets"][0]["platform"] = "instagram"
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.validate(broken, schema)


def test_cli_rejects_a_schema_break_with_exit_2(tmp_path: Path) -> None:
    broken = load(WEEK)
    del broken["assets"][0]["views"]
    path = write(tmp_path, "missing-views.json", broken)
    result = run_cli("--metrics", path, "--baseline", BASELINE)
    assert result.returncode == 2
    assert "views" in result.stderr
    assert "Traceback" not in result.stderr


# --- unknown platform and format are exit 2 ---


def test_cli_rejects_unknown_platform_with_exit_2(tmp_path: Path) -> None:
    broken = load(WEEK)
    broken["assets"][0]["platform"] = "instagram"
    path = write(tmp_path, "unknown-platform.json", broken)
    result = run_cli("--metrics", path, "--baseline", BASELINE)
    assert result.returncode == 2
    assert "instagram" in result.stderr
    assert "Traceback" not in result.stderr


def test_cli_rejects_unknown_format_for_a_known_platform(tmp_path: Path) -> None:
    broken = load(WEEK)
    broken["assets"][0]["platform"] = "telegram"
    broken["assets"][0]["format"] = "video"  # telegram defines post and caption only
    path = write(tmp_path, "unknown-format.json", broken)
    result = run_cli("--metrics", path, "--baseline", BASELINE)
    assert result.returncode == 2
    assert "unknown format" in result.stderr
    assert "telegram" in result.stderr
    assert "Traceback" not in result.stderr


def test_cli_rejects_unknown_format_in_baseline(tmp_path: Path) -> None:
    broken = load(BASELINE)
    broken["assets"][0]["format"] = "nope"
    path = write(tmp_path, "bad-baseline.json", broken)
    result = run_cli("--metrics", WEEK, "--baseline", path)
    assert result.returncode == 2
    assert "baseline" in result.stderr
    assert "unknown format" in result.stderr
    assert "Traceback" not in result.stderr


# --- gates and the optional baseline ---


def test_without_baseline_mature_rows_are_no_baseline() -> None:
    result = run_cli("--metrics", WEEK)
    assert result.returncode == 0
    assert row_for(result.stdout, "threads-20261203-normal").endswith("NO_BASELINE")
    # The earlier gates keep their precedence.
    assert row_for(result.stdout, "tiktok-20261207-too-young").endswith("TOO_YOUNG")
    assert row_for(result.stdout, "telegram-20261130-low-sample").endswith("LOW_SAMPLE")


def test_gate_boundaries_are_inclusive_ready(tmp_path: Path) -> None:
    document = {
        "assets": [
            {
                "asset_id": "threads-20261201-boundary",
                "platform": "threads",
                "format": "post",
                "published_at": "2026-12-01T09:00:00+00:00",
                "age_hours": 48,
                "views": 100,
            }
        ]
    }
    path = write(tmp_path, "boundary.json", document)
    result = run_cli("--metrics", path, "--baseline", BASELINE)
    assert result.returncode == 0
    assert row_for(result.stdout, "threads-20261201-boundary").endswith("READY")


# --- JSON output and bad input ---


def test_json_output_is_sorted_and_parsable() -> None:
    result = run_cli("--metrics", WEEK, "--baseline", BASELINE, "--json")
    assert result.returncode == 0
    payload = json.loads(result.stdout)
    assert [asset["asset_id"] for asset in payload["assets"]] == [
        "telegram-20261130-low-sample",
        "youtube-20261202-no-baseline",
        "threads-20261203-normal",
        "tiktok-20261207-too-young",
    ]
    assert [asset["flag"] for asset in payload["assets"]] == [
        "LOW_SAMPLE",
        "NO_BASELINE",
        "READY",
        "TOO_YOUNG",
    ]
    # Extra metric fields survive the join and keep their input values.
    assert payload["assets"][0]["forwards"] == 3


def test_json_output_is_byte_identical_on_a_second_run() -> None:
    args = ("--metrics", WEEK, "--baseline", BASELINE, "--json")
    first = run_cli(*args)
    second = run_cli(*args)
    assert first.returncode == second.returncode == 0
    assert first.stdout == second.stdout


def test_invalid_json_exits_2(tmp_path: Path) -> None:
    broken = tmp_path / "broken.json"
    broken.write_text("{not json", encoding="utf-8")
    result = run_cli("--metrics", broken)
    assert result.returncode == 2
    assert "invalid JSON" in result.stderr
    assert "Traceback" not in result.stderr


def test_missing_metrics_file_exits_2(tmp_path: Path) -> None:
    result = run_cli("--metrics", tmp_path / "absent.json")
    assert result.returncode == 2
    assert "cannot read metrics" in result.stderr
    assert "Traceback" not in result.stderr


def test_missing_baseline_file_exits_2(tmp_path: Path) -> None:
    result = run_cli("--metrics", WEEK, "--baseline", tmp_path / "absent.json")
    assert result.returncode == 2
    assert "cannot read baseline" in result.stderr
    assert "Traceback" not in result.stderr
