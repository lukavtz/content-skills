import json
import subprocess
import sys
from pathlib import Path

import pytest

from tools.check_voice import ProfileError, check_text, load_profile

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = Path(__file__).resolve().parent / "fixtures" / "voice"
PROFILE = FIXTURES / "profile.md"
SCHEMA = ROOT / "data" / "voice-profile.schema.json"
CLI = ROOT / "tools" / "check_voice.py"


@pytest.fixture(scope="module")
def profile():
    return load_profile(PROFILE)


def results_by_check(results):
    return {result.check: result for result in results}


def run_cli(*args):
    return subprocess.run(
        [sys.executable, str(CLI), *args],
        capture_output=True,
        check=False,
    )


def draft(name: str) -> str:
    return (FIXTURES / name).read_text(encoding="utf-8")


# --- profile loading and the schema ------------------------------------------------


def test_valid_profile_loads(profile):
    assert profile.data["voice_of"] == "Fixture Channel"
    assert profile.data["confidence"] == "solid"
    assert profile.data["sentence_rhythm"]["longest"] == 18


def test_schema_requires_every_template_block():
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    assert set(schema["required"]) == {
        "voice_of",
        "sampled_on",
        "sample_count",
        "formats",
        "platforms",
        "confidence",
        "supersedes",
        "sample_set",
        "sentence_rhythm",
        "paragraph_shape",
        "opening_moves",
        "closing_moves",
        "punctuation",
        "vocabulary",
        "banned_patterns",
        "register",
        "exceptions",
        "drift_log",
    }


def test_missing_body_block_is_a_profile_error(tmp_path):
    text = PROFILE.read_text(encoding="utf-8")
    broken = text.replace("## Sentence rhythm", "## Sentence notes")
    target = tmp_path / "voice.md"
    target.write_text(broken, encoding="utf-8")
    with pytest.raises(ProfileError, match="Sentence rhythm"):
        load_profile(target)


# --- one pass fixture per sampled shape --------------------------------------------


@pytest.mark.parametrize("name", ["pass-1.txt", "pass-2.txt", "pass-3.txt"])
def test_pass_fixtures_have_no_failures(profile, name):
    results = check_text(profile, draft(name))
    assert [result.status for result in results] == ["pass"] * len(results)


def test_pass_1_reports_literal_counts(profile):
    results = results_by_check(check_text(profile, draft("pass-1.txt")))
    assert (results["C1"].status, results["C1"].actual, results["C1"].limit) == ("pass", 11, 18)
    assert results["C2"].message == "median 8, band 7-13"
    assert (results["C3"].status, results["C3"].actual, results["C3"].limit) == ("pass", 4, 4)
    assert (results["C4"].status, results["C4"].actual, results["C4"].limit) == ("pass", 1, 3)
    assert results["C9"].message == "keep 3, min 2"
    assert results["C10"].message == "0 matches"


# --- one literal failure per implemented check ------------------------------------


def test_c1_sentence_ceiling_failure(profile):
    result = results_by_check(check_text(profile, draft("fail-c1.txt")))["C1"]
    assert (result.status, result.actual, result.limit) == ("fail", 25, 18)
    assert result.quote == (
        "The checkout rebuild cost us a month of revenue and the trust of every customer "
        "who had to explain the failure to their own team."
    )


def test_c2_median_band_failure(profile):
    result = results_by_check(check_text(profile, draft("fail-c2.txt")))["C2"]
    assert (result.status, result.actual) == ("fail", 5)
    assert result.message == "median 5, band 7-13"


def test_c3_short_sentence_floor_failure(profile):
    text = (
        "The rebuild cost us six full weeks. The revenue recovered by the following June. "
        "We shipped the fix on a Friday and watched the numbers."
    )
    result = results_by_check(check_text(profile, text))["C3"]
    assert (result.status, result.actual, result.limit) == ("fail", 7, 4)


def test_c4_paragraph_ceiling_failure(profile):
    text = (
        "The checkout rebuild cost us six full weeks.\n"
        "Nobody noticed the failure until the following Monday.\n"
        "The revenue recovered by the following June.\n"
        "We shipped the fix on Friday. It held."
    )
    result = results_by_check(check_text(profile, text))["C4"]
    assert (result.status, result.actual, result.limit) == ("fail", 4, 3)


def test_c7_punctuation_budget_failure(profile):
    text = (
        "The rebuild cost us six full weeks — six weeks we needed. "
        "Nobody noticed the failure — until the following Monday. "
        "The revenue recovered by the following June. "
        "We shipped the fix on a Friday. It held."
    )
    result = results_by_check(check_text(profile, text))["C7"]
    assert (result.status, result.actual, result.limit) == ("fail", 2, 1)
    assert result.message == "em dash 2, limit 1"


def test_c9_vocabulary_failure(profile):
    text = (
        "The checkout rebuild cost us a month of revenue. We actually shipped it on a Friday "
        "and nobody noticed until Monday. Then the refunds arrived. "
        "We rebuilt the checkout in nine days."
    )
    result = results_by_check(check_text(profile, text))["C9"]
    assert result.status == "fail"
    assert result.message == 'avoid "actually"'


def test_c9_keep_count_below_the_floor_fails(profile):
    text = "The team shipped the fix on Friday. Nobody noticed until Monday. It held."
    result = results_by_check(check_text(profile, text))["C9"]
    assert (result.status, result.actual, result.limit) == ("fail", 0, 2)
    assert result.message == "keep 0, min 2"


def test_c10_banned_pattern_failure(profile):
    result = results_by_check(check_text(profile, draft("fail-c10.txt")))["C10"]
    assert (result.status, result.actual) == ("fail", 1)
    assert result.quote == "In this video"


def test_c10_regex_banned_pattern_failure(profile):
    text = (
        "Smash that like button before the rebuild starts and tell your friends. "
        "The cost was six full weeks of engineering time. "
        "Nobody noticed the failure until the following Monday. "
        "The revenue recovered by the following June. "
        "We shipped the fix on a Friday and watched the numbers. It held."
    )
    result = results_by_check(check_text(profile, text))["C10"]
    assert result.status == "fail"
    assert result.quote == "Smash that like"


# --- CLI contract ------------------------------------------------------------------


def test_pass_fixture_cli_exits_0():
    result = run_cli("--profile", str(PROFILE), "--text-file", str(FIXTURES / "pass-1.txt"))
    assert result.returncode == 0, result.stdout + result.stderr
    lines = result.stdout.decode("utf-8").splitlines()
    assert lines[0] == "C1 sentence-ceiling: pass (max 11, limit 18)"
    assert lines[-1] == "manual: C5, C6"


def test_failing_fixture_cli_exits_1_and_names_the_check():
    result = run_cli("--profile", str(PROFILE), "--text-file", str(FIXTURES / "fail-c1.txt"))
    assert result.returncode == 1
    stdout = result.stdout.decode("utf-8")
    assert "C1 sentence-ceiling: fail (max 25, limit 18)" in stdout


def test_unparseable_profile_exits_2(tmp_path):
    broken = tmp_path / "voice.md"
    broken.write_text("---\nvoice_of: [unclosed\n---\n# broken\n", encoding="utf-8")
    result = run_cli("--profile", str(broken), "--text-file", str(FIXTURES / "pass-1.txt"))
    assert result.returncode == 2
    assert b"Traceback" not in result.stderr
    assert b"profile" in result.stderr.lower()


def test_profile_missing_a_required_block_exits_2(tmp_path):
    broken = tmp_path / "voice.md"
    broken.write_text(
        PROFILE.read_text(encoding="utf-8").replace("## Vocabulary", "## Words"),
        encoding="utf-8",
    )
    result = run_cli("--profile", str(broken), "--text-file", str(FIXTURES / "pass-1.txt"))
    assert result.returncode == 2
    assert b"Traceback" not in result.stderr


def test_extra_frontmatter_field_exits_2(tmp_path):
    broken = tmp_path / "voice.md"
    broken.write_text(
        PROFILE.read_text(encoding="utf-8").replace("supersedes: none", "supersedes: none\nbogus: true"),
        encoding="utf-8",
    )
    result = run_cli("--profile", str(broken), "--text-file", str(FIXTURES / "pass-1.txt"))
    assert result.returncode == 2
    assert b"Traceback" not in result.stderr


def test_missing_profile_file_exits_2(tmp_path):
    result = run_cli(
        "--profile", str(tmp_path / "absent.md"),
        "--text-file", str(FIXTURES / "pass-1.txt"),
    )
    assert result.returncode == 2
    assert b"Traceback" not in result.stderr


def test_missing_text_file_exits_2(tmp_path):
    result = run_cli("--profile", str(PROFILE), "--text-file", str(tmp_path / "absent.txt"))
    assert result.returncode == 2
    assert b"Traceback" not in result.stderr


def test_json_output_parses_and_reports_manual_checks():
    result = run_cli(
        "--profile", str(PROFILE), "--text-file", str(FIXTURES / "pass-1.txt"), "--json"
    )
    assert result.returncode == 0
    payload = json.loads(result.stdout)
    assert payload["ok"] is True
    assert payload["failed"] == []
    assert [check["check"] for check in payload["checks"]] == [
        "C1", "C2", "C3", "C4", "C7", "C9", "C10", "C5", "C6"
    ]
    assert payload["checks"][-2]["status"] == payload["checks"][-1]["status"] == "manual"


def test_json_failure_parses():
    result = run_cli(
        "--profile", str(PROFILE), "--text-file", str(FIXTURES / "fail-c1.txt"), "--json"
    )
    assert result.returncode == 1
    payload = json.loads(result.stdout)
    assert payload["ok"] is False
    assert payload["failed"] == ["C1"]
    c1 = payload["checks"][0]
    assert (c1["status"], c1["actual"], c1["limit"]) == ("fail", 25, 18)


def test_two_runs_are_byte_identical():
    args = (
        "--profile", str(PROFILE), "--text-file", str(FIXTURES / "fail-c10.txt"), "--json"
    )
    first = run_cli(*args)
    second = run_cli(*args)
    assert first.returncode == second.returncode == 1
    assert first.stdout == second.stdout
