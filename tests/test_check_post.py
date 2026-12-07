import json
import subprocess
import sys
from pathlib import Path

import pytest

from tools.check_post import Violation, check
from tools.specs import load

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = Path(__file__).resolve().parent / "fixtures" / "specs.json"
CLI = ROOT / "tools" / "check_post.py"


def specs():
    return load(FIXTURE)


def run_cli(*args):
    return subprocess.run(
        [sys.executable, str(CLI), *args],
        capture_output=True,
        text=False,
        check=False,
    )


def test_exactly_at_character_limit_passes():
    assert check(specs(), "alpha", None, "x" * 100) == []


def test_one_character_over_fails_with_literal_violation():
    violations = check(specs(), "alpha", None, "x" * 101)
    assert violations == [
        Violation(
            limit_key="post_text",
            actual=101,
            maximum=100,
            message="post_text: 101 characters exceeds 100",
        )
    ]


def test_format_limit_overrides_platform_limit():
    text = "x" * 60
    assert check(specs(), "alpha", None, text) == []
    violations = check(specs(), "alpha", "caption", text)
    assert [v.limit_key for v in violations] == ["post_text"]
    assert violations[0].actual == 60
    assert violations[0].maximum == 40


def test_format_limit_can_be_larger():
    violations = check(specs(), "beta", "long", "x" * 400)
    assert violations == []


def test_unknown_platform_exits_2():
    result = run_cli("--platform", "nope", "--specs", str(FIXTURE), "--text-file", str(FIXTURE))
    assert result.returncode == 2
    assert b"nope" in result.stderr


def test_unknown_format_exits_2():
    result = run_cli(
        "--platform", "alpha", "--format", "nope", "--specs", str(FIXTURE),
        "--text-file", str(FIXTURE),
    )
    assert result.returncode == 2
    assert b"nope" in result.stderr


def test_missing_character_limit_never_silently_passes(tmp_path):
    # alpha keeps only its seconds limit: nothing to resolve must still fail closed
    data = json.loads(FIXTURE.read_text(encoding="utf-8"))
    del data["platforms"]["alpha"]["limits"]["post_text"]
    broken = tmp_path / "broken.json"
    broken.write_text(json.dumps(data), encoding="utf-8")
    result = run_cli(
        "--platform", "alpha", "--specs", str(broken), "--text-file", str(FIXTURE)
    )
    assert result.returncode == 2
    assert b"alpha" in result.stderr
    assert b"Traceback" not in result.stderr


def test_missing_specs_file_exits_2_without_traceback(tmp_path):
    result = run_cli(
        "--platform", "alpha", "--specs", str(tmp_path / "absent.json"),
        "--text-file", str(FIXTURE),
    )
    assert result.returncode == 2
    assert b"Traceback" not in result.stderr


def test_json_output_is_stable_and_parsable(tmp_path):
    text_file = tmp_path / "draft.txt"
    text_file.write_text("x" * 101, encoding="utf-8")
    result = run_cli(
        "--platform", "alpha", "--specs", str(FIXTURE),
        "--text-file", str(text_file), "--json",
    )
    assert result.returncode == 1
    payload = json.loads(result.stdout)
    assert payload["violations"] == [
        {"limit_key": "post_text", "actual": 101, "maximum": 100,
         "message": "post_text: 101 characters exceeds 100"}
    ]


def test_json_output_clean_run_exits_0(tmp_path):
    text_file = tmp_path / "draft.txt"
    text_file.write_text("x" * 100, encoding="utf-8")
    result = run_cli(
        "--platform", "alpha", "--specs", str(FIXTURE),
        "--text-file", str(text_file), "--json",
    )
    assert result.returncode == 0
    assert json.loads(result.stdout) == {"platform": "alpha", "format": None, "violations": []}


def test_idempotent_stdout_bytes(tmp_path):
    text_file = tmp_path / "draft.txt"
    text_file.write_text("x" * 60, encoding="utf-8")
    args = ("--platform", "alpha", "--format", "caption", "--specs", str(FIXTURE),
            "--text-file", str(text_file), "--json")
    first = run_cli(*args)
    second = run_cli(*args)
    assert first.returncode == second.returncode == 1
    assert first.stdout == second.stdout


def test_unicode_counts_code_points():
    # 5 astral-plane emoji are 5 code points, not 10 UTF-16 units
    assert check(specs(), "alpha", None, "😀" * 100) == []
    violations = check(specs(), "alpha", None, "😀" * 101)
    assert violations and violations[0].actual == 101


def test_seconds_limits_are_not_text_checked():
    # only character-unit limits apply to a text check
    assert check(specs(), "alpha", None, "x") == []


# --- shipped data file: one acceptance and one rejection per platform (literal values) ---


def shipped():
    return load(ROOT / "data" / "platform-specs.json")


@pytest.mark.parametrize(
    ("platform", "fmt", "key", "maximum"),
    [
        ("telegram", None, "post_text", 4096),
        ("telegram", "caption", "caption", 1024),
        ("threads", None, "post_text", 500),
        ("tiktok", "video", "caption", 2200),
        ("tiktok", "carousel", "title", 90),
        ("youtube", "short", "title", 100),
        ("youtube", "long", "description", 5000),
    ],
)
def test_shipped_limits_accept_at_limit_and_reject_one_over(platform, fmt, key, maximum):
    specs_data = shipped()
    at_limit = check(specs_data, platform, fmt, "x" * maximum)
    assert at_limit == [], (platform, fmt, key, at_limit)

    violations = check(specs_data, platform, fmt, "x" * (maximum + 1))
    mine = [v for v in violations if v.limit_key == key]
    assert len(mine) == 1, (platform, fmt, key, violations)
    assert mine[0].actual == maximum + 1
    assert mine[0].maximum == maximum
