"""The canonical queue-entry schema and its mechanical gate.

Each rule has one failing test: a required field, the platform enum, the
platform-scoped format, the revision agreement, the non-empty limit list, limit
key resolution, rollback, and media refs. The prose files are pinned to the same
field block, because two descriptions that drift are the failure this change
exists to remove.
"""

from __future__ import annotations

import copy
import json
import re
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

from tools.check_queue import (
    APPROVAL_FIELDS,
    LIMIT_FIELDS,
    MEDIA_FIELDS,
    REQUIRED_FIELDS,
    VOICE_FIELDS,
)
from tools.specs import UnknownLimit, limit, load

ROOT = Path(__file__).resolve().parents[1]
CHECK = ROOT / "tools" / "check_queue.py"
CHECK_VOICE = ROOT / "tools" / "check_voice.py"
FIXTURES = Path(__file__).resolve().parent / "fixtures" / "queue"
SCHEMA = ROOT / "data" / "queue-entry.schema.json"
WEEKLY = ROOT / "skills" / "content-operator" / "references" / "weekly-loop.md"
PUBLISHING = ROOT / "skills" / "publishing-ops" / "SKILL.md"
QUEUE_ENTRY = ROOT / "skills" / "publishing-ops" / "references" / "queue-entry.md"
VOICE_PROFILE = ROOT / "tests" / "fixtures" / "voice" / "profile.md"
VOICE_DRAFT = ROOT / "tests" / "fixtures" / "voice" / "pass-1.txt"

jsonschema = pytest.importorskip("jsonschema")


def run_cli(*args: object) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(CHECK), *map(str, args)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )


def fixture(name: str) -> dict:
    return yaml.safe_load((FIXTURES / name).read_text(encoding="utf-8"))


def write_entry(tmp_path: Path, entry: dict) -> Path:
    target = tmp_path / "entry.yaml"
    target.write_text(
        yaml.safe_dump(entry, allow_unicode=True, sort_keys=False), encoding="utf-8"
    )
    return target


def test_valid_entry_exits_zero() -> None:
    result = run_cli("--entry", FIXTURES / "valid.yaml")
    assert result.returncode == 0, result.stdout + result.stderr
    assert result.stdout.startswith("ok: ")


def test_valid_entry_json_is_clean() -> None:
    result = run_cli("--entry", FIXTURES / "valid.yaml", "--json")
    assert result.returncode == 0
    payload = json.loads(result.stdout)
    assert payload["ok"] is True
    assert payload["findings"] == []
    assert payload["asset_id"] == "telegram-20261208-caption-move"


def test_multi_cap_limits_list_is_valid() -> None:
    entry = fixture("valid-multi-cap.yaml")
    assert [record["key"] for record in entry["checks"]["limits"]] == ["caption", "hashtags"]
    result = run_cli("--entry", FIXTURES / "valid-multi-cap.yaml")
    assert result.returncode == 0, result.stdout + result.stderr


@pytest.mark.parametrize("field", REQUIRED_FIELDS)
def test_required_field_is_enforced(tmp_path: Path, field: str) -> None:
    entry = fixture("valid.yaml")
    del entry[field]
    result = run_cli("--entry", write_entry(tmp_path, entry))
    assert result.returncode == 1
    assert f"entry.{field}" in result.stdout


@pytest.mark.parametrize("field", APPROVAL_FIELDS)
def test_approval_field_is_enforced(tmp_path: Path, field: str) -> None:
    entry = fixture("valid.yaml")
    del entry["approvals"][field]
    result = run_cli("--entry", write_entry(tmp_path, entry))
    assert result.returncode == 1
    assert f"approvals.{field}" in result.stdout


def test_platform_must_be_one_of_the_four() -> None:
    result = run_cli("--entry", FIXTURES / "unknown-platform.yaml")
    assert result.returncode == 1
    assert "UNKNOWN_PLATFORM" in result.stdout
    assert "instagram" in result.stdout


def test_format_must_exist_for_the_platform() -> None:
    result = run_cli("--entry", FIXTURES / "unknown-format.yaml")
    assert result.returncode == 1
    assert "UNKNOWN_FORMAT" in result.stdout
    assert "story" in result.stdout
    assert "telegram" in result.stdout


def test_format_is_scoped_to_the_platform() -> None:
    # ``video`` exists for tiktok but not under telegram; the platform alone is not enough.
    result = run_cli("--entry", FIXTURES / "wrong-platform-format.yaml")
    assert result.returncode == 1
    assert "UNKNOWN_FORMAT" in result.stdout
    assert "video" in result.stdout
    assert "telegram" in result.stdout


def test_approvals_revision_must_equal_revision() -> None:
    result = run_cli("--entry", FIXTURES / "revision-mismatch.yaml")
    assert result.returncode == 1
    assert "REVISION_MISMATCH" in result.stdout
    assert "00000000" in result.stdout
    assert "9f2c1ab4" in result.stdout


def test_revision_must_be_at_least_eight_hex_characters() -> None:
    result = run_cli("--entry", FIXTURES / "revision-short.yaml")
    assert result.returncode == 1
    assert "BAD_REVISION" in result.stdout
    assert "abc1234" in result.stdout


def test_checks_limits_must_not_be_empty() -> None:
    result = run_cli("--entry", FIXTURES / "empty-limits.yaml")
    assert result.returncode == 1
    assert "EMPTY_LIMITS" in result.stdout
    assert "at least one record" in result.stdout


def test_limit_key_must_resolve_through_tools_specs_limit() -> None:
    result = run_cli("--entry", FIXTURES / "unknown-limit-key.yaml")
    assert result.returncode == 1
    assert "UNKNOWN_LIMIT_KEY" in result.stdout
    assert "captionn" in result.stdout

    with pytest.raises(UnknownLimit):
        limit(load(), "telegram", "captionn", "caption")


def test_rollback_must_be_non_blank() -> None:
    result = run_cli("--entry", FIXTURES / "blank-rollback.yaml")
    assert result.returncode == 1
    assert "entry.rollback" in result.stdout
    assert "must not be blank" in result.stdout


def test_media_ref_must_be_non_blank() -> None:
    result = run_cli("--entry", FIXTURES / "blank-media-ref.yaml")
    assert result.returncode == 1
    assert "media[0].ref" in result.stdout
    assert "must not be blank" in result.stdout


def test_bad_yaml_exits_two() -> None:
    result = run_cli("--entry", FIXTURES / "bad-yaml.yaml")
    assert result.returncode == 2
    assert "ENTRY_ERROR" in result.stdout
    assert "YAML" in result.stdout
    assert "Traceback" not in result.stderr


def test_non_mapping_entry_exits_two() -> None:
    result = run_cli("--entry", FIXTURES / "not-a-mapping.yaml")
    assert result.returncode == 2
    assert "ENTRY_ERROR" in result.stdout
    assert "not a YAML mapping" in result.stdout


def test_unreadable_entry_exits_two(tmp_path: Path) -> None:
    result = run_cli("--entry", tmp_path / "absent.yaml")
    assert result.returncode == 2
    assert "cannot read entry" in result.stdout
    assert "Traceback" not in result.stderr


def test_json_reports_invalid_with_one_stable_shape() -> None:
    result = run_cli("--entry", FIXTURES / "revision-mismatch.yaml", "--json")
    assert result.returncode == 1
    payload = json.loads(result.stdout)
    assert payload["ok"] is False
    assert [finding["code"] for finding in payload["findings"]] == ["REVISION_MISMATCH"]


def test_old_two_level_wrapper_is_rejected(tmp_path: Path) -> None:
    path = write_entry(tmp_path, {"queue_entry": fixture("valid.yaml")})
    result = run_cli("--entry", path)
    assert result.returncode == 1
    assert "UNKNOWN_FIELD" in result.stdout
    assert "entry.queue_entry" in result.stdout


def test_old_approval_shape_is_rejected(tmp_path: Path) -> None:
    entry = fixture("valid.yaml")
    entry["approvals"]["approver"] = entry["approvals"].pop("account_id")
    result = run_cli("--entry", write_entry(tmp_path, entry))
    assert result.returncode == 1
    assert "entry.approvals.approver" not in result.stdout
    assert "approvals.approver" in result.stdout
    assert "approvals.account_id" in result.stdout


def test_old_limits_mapping_is_rejected(tmp_path: Path) -> None:
    entry = fixture("valid.yaml")
    entry["checks"]["limits"] = {
        "platform": "telegram",
        "format": "caption",
        "exit": 0,
        "ran_at": "2026-12-07 18:30 MSK",
    }
    result = run_cli("--entry", write_entry(tmp_path, entry))
    assert result.returncode == 1
    assert "checks.limits must be a list" in result.stdout


def test_schema_required_fields_match_the_tool() -> None:
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    properties = schema["properties"]
    assert set(schema["required"]) == set(REQUIRED_FIELDS)
    assert set(properties["approvals"]["required"]) == set(APPROVAL_FIELDS)
    assert set(properties["media"]["items"]["required"]) == set(MEDIA_FIELDS)
    limit_schema = properties["checks"]["properties"]["limits"]["items"]
    assert set(limit_schema["required"]) == set(LIMIT_FIELDS)
    voice_schema = properties["checks"]["properties"]["voice"]
    assert set(voice_schema["required"]) == set(VOICE_FIELDS)
    assert tuple(properties["platform"]["enum"]) == (
        "telegram",
        "tiktok",
        "youtube",
        "threads",
    )
    assert properties["revision"]["pattern"] == r"^[0-9a-fA-F]{8,}$"
    assert voice_schema["properties"]["status"]["enum"] == ["pass", "fail", "manual"]
    assert properties["checks"]["properties"]["limits"]["minItems"] == 1


@pytest.mark.parametrize("name", ["valid.yaml", "valid-multi-cap.yaml"])
def test_valid_fixtures_satisfy_the_json_schema(name: str) -> None:
    jsonschema.validate(fixture(name), json.loads(SCHEMA.read_text(encoding="utf-8")))


@pytest.mark.parametrize(
    "name",
    [
        "missing-required.yaml",
        "unknown-platform.yaml",
        "revision-short.yaml",
        "empty-limits.yaml",
        "blank-rollback.yaml",
        "blank-media-ref.yaml",
    ],
)
def test_structural_fixtures_fail_the_json_schema(name: str) -> None:
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.validate(fixture(name), schema)


def _canonical_block(path: Path) -> str:
    blocks = re.findall(r"```yaml\r?\n(.*?)```", path.read_text(encoding="utf-8"), re.S)
    matches = [block for block in blocks if block.startswith("asset_id: <platform-YYYYMMDD-slug>")]
    assert len(matches) == 1, f"{path} has {len(matches)} canonical queue-entry blocks"
    return matches[0]


def _filled_example(path: Path) -> dict:
    blocks = re.findall(r"```yaml\r?\n(.*?)```", path.read_text(encoding="utf-8"), re.S)
    matches = [
        block
        for block in blocks
        if block.startswith("asset_id: telegram-20261208-caption-move")
    ]
    assert len(matches) == 1, f"{path} has {len(matches)} filled queue-entry examples"
    return yaml.safe_load(matches[0])


def test_prose_files_show_the_same_schema() -> None:
    assert _canonical_block(WEEKLY) == _canonical_block(PUBLISHING)


def test_queue_entry_example_records_the_tool_s_manual_status() -> None:
    # The schema accepts ``status: pass`` even when the profile still prints manual
    # checks, so the rule is pinned to the example and the tool's actual output.
    entry = _filled_example(QUEUE_ENTRY)
    assert entry["checks"]["voice"]["status"] == "manual"

    result = subprocess.run(
        [
            sys.executable,
            str(CHECK_VOICE),
            "--profile",
            str(VOICE_PROFILE),
            "--text-file",
            str(VOICE_DRAFT),
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert "manual: C5, C6" in result.stdout.splitlines()


def test_prose_files_state_the_same_revision_rule() -> None:
    hash_rule = (
        "`revision` is the operator's hash of `final_text` plus media refs, "
        "at least 8 hex characters; the tool never computes it."
    )
    agreement = "`approvals.revision` must equal `revision`"
    for path in (WEEKLY, PUBLISHING):
        text = " ".join(path.read_text(encoding="utf-8").split())
        assert hash_rule in text, f"{path} does not state the revision hash rule"
        assert agreement in text, f"{path} does not state the revision agreement rule"


def test_publishing_ops_skill_body_fits_the_line_limit() -> None:
    text = PUBLISHING.read_text(encoding="utf-8")
    match = re.match(r"\A---\r?\n.*?\r?\n---\r?\n", text, re.S)
    assert match is not None
    assert len(text[match.end() :].splitlines()) <= 200
