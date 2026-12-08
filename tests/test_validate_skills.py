"""Behaviour tests for tools/validate_skills.py. One rule per test."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import validate_skills as vs  # noqa: E402

FIXTURES = ROOT / "tests" / "fixtures" / "skills"


def body(heading: str = "# Test Skill", filler: int = 44, extra: tuple[str, ...] = ()) -> str:
    lines = [heading, "", "The mechanism, stated as a cause."]
    lines += list(extra)
    lines += [f"Step {i:02d}: do the thing and stop at the criterion." for i in range(filler)]
    return "\n".join(lines) + "\n"


def make_skill(
    root: Path,
    dirname: str,
    *,
    name: str | None = None,
    description: str = "Use when the operator needs a repeatable content loop.",
    text_body: str | None = None,
    frontmatter: str | None = None,
) -> Path:
    skill_dir = root / dirname
    skill_dir.mkdir(parents=True)
    if frontmatter is None:
        fm = f"---\nname: {name or dirname}\ndescription: {description}\n---\n"
    else:
        fm = frontmatter
    (skill_dir / "SKILL.md").write_text(fm + "\n" + (text_body if text_body is not None else body()), encoding="utf-8")
    return skill_dir


def findings_for(skill_dir: Path) -> list[vs.Finding]:
    return vs.validate_document(skill_dir / "SKILL.md")


def only(findings: list[vs.Finding], code: str) -> vs.Finding:
    matches = [f for f in findings if f.code == code]
    assert len(matches) == 1, f"expected exactly one {code}, got {findings}"
    return matches[0]


def test_valid_fixture_skill_is_clean() -> None:
    assert vs.validate_document(FIXTURES / "valid-skill" / "SKILL.md") == []


def test_empty_tree_is_rejected(tmp_path: Path) -> None:
    root = tmp_path / "skills"
    root.mkdir()
    with pytest.raises(ValueError, match="no skills found under"):
        vs.validate_tree(root)
    assert vs.validate_tree(root, require_nonempty=False) == []

def test_missing_root_is_rejected(tmp_path: Path) -> None:
    missing = tmp_path / "skills"
    with pytest.raises(ValueError, match="is not a directory"):
        vs.validate_tree(missing)


def test_fm_parse_apostrophe(tmp_path: Path) -> None:
    broken = "---\nname: broken\ndescription: 'It's a skill that never loads.'\n---\n"
    skill_dir = make_skill(tmp_path, "broken", frontmatter=broken)
    with pytest.raises(ValueError):
        vs.load_document(skill_dir / "SKILL.md")
    finding = only(findings_for(skill_dir), "FM_PARSE")
    assert finding.path.endswith("broken/SKILL.md")


def test_fm_name_mismatch(tmp_path: Path) -> None:
    skill_dir = make_skill(tmp_path, "actual-dir", name="another-name")
    finding = only(findings_for(skill_dir), "FM_NAME_MISMATCH")
    assert finding.path.endswith("actual-dir/SKILL.md")


@pytest.mark.parametrize("bad_name", ["Upper-Case", "-leading", "a" * 65])
def test_fm_name_pattern(tmp_path: Path, bad_name: str) -> None:
    skill_dir = make_skill(tmp_path, "pattern-dir", name=bad_name)
    finding = only(findings_for(skill_dir), "FM_NAME_PATTERN")
    assert finding.path.endswith("pattern-dir/SKILL.md")


def test_fm_desc_missing(tmp_path: Path) -> None:
    frontmatter = "---\nname: no-desc\n---\n"
    skill_dir = make_skill(tmp_path, "no-desc", frontmatter=frontmatter)
    finding = only(findings_for(skill_dir), "FM_DESC_MISSING")
    assert finding.path.endswith("no-desc/SKILL.md")


def test_fm_desc_long(tmp_path: Path) -> None:
    skill_dir = make_skill(tmp_path, "long-desc", description="x" * 1025)
    finding = only(findings_for(skill_dir), "FM_DESC_LONG")
    assert finding.path.endswith("long-desc/SKILL.md")


def test_no_h1(tmp_path: Path) -> None:
    skill_dir = make_skill(tmp_path, "no-h1", text_body=body(heading="## Only a level two"))
    finding = only(findings_for(skill_dir), "NO_H1")
    assert finding.path.endswith("no-h1/SKILL.md")


def test_body_too_short(tmp_path: Path) -> None:
    skill_dir = make_skill(tmp_path, "short-body", text_body=body(filler=10))
    finding = only(findings_for(skill_dir), "BODY_TOO_SHORT")
    assert finding.path.endswith("short-body/SKILL.md")


def test_body_too_long(tmp_path: Path) -> None:
    skill_dir = make_skill(tmp_path, "long-body", text_body=body(filler=210))
    finding = only(findings_for(skill_dir), "BODY_TOO_LONG")
    assert finding.path.endswith("long-body/SKILL.md")
    assert "limit 200" in finding.message


def test_body_at_exactly_the_limit_passes(tmp_path: Path) -> None:
    text = body(filler=vs.MAX_BODY_LINES - 4)
    assert findings_for(make_skill(tmp_path, "limit-body", text_body=text)) == []


def test_dangling_ref(tmp_path: Path) -> None:
    text = body(extra=("Read `references/missing.md` first.",))
    skill_dir = make_skill(tmp_path, "dangling", text_body=text)
    finding = only(findings_for(skill_dir), "DANGLING_REF")
    assert finding.path.endswith("dangling/SKILL.md")
    assert "references/missing.md" in finding.message


@pytest.mark.parametrize("banned", ["TODO", "TBD", "lorem", "guaranteed", "secret algorithm", "viral hack"])
def test_banned_pattern(tmp_path: Path, banned: str) -> None:
    skill_dir = make_skill(tmp_path, "banned", text_body=body(extra=(f"This is {banned}.",)))
    finding = only(findings_for(skill_dir), "BANNED_PATTERN")
    assert finding.path.endswith("banned/SKILL.md")


def test_no_references_section(tmp_path: Path) -> None:
    skill_dir = make_skill(
        tmp_path,
        "no-section",
        text_body=body(extra=("Read `references/branch.md` when branching.",)),
    )
    (skill_dir / "references").mkdir()
    (skill_dir / "references" / "branch.md").write_text("# Branch\n", encoding="utf-8")
    finding = only(findings_for(skill_dir), "NO_REFERENCES_SECTION")
    assert finding.path.endswith("no-section/SKILL.md")


def test_unreferenced_file(tmp_path: Path) -> None:
    skill_dir = make_skill(
        tmp_path,
        "orphan-file",
        text_body=body(extra=("## References", "", "- `references/used.md` — when using.",)),
    )
    (skill_dir / "references").mkdir()
    (skill_dir / "references" / "used.md").write_text("# Used\n", encoding="utf-8")
    (skill_dir / "references" / "orphan.md").write_text("# Orphan\n", encoding="utf-8")
    finding = only(findings_for(skill_dir), "UNREFERENCED_FILE")
    assert finding.path.endswith("orphan-file/SKILL.md")
    assert "orphan.md" in finding.message


REPO_ROOT_CHECK = ROOT / "tests" / "fixtures" / "repo-root-check" / "skills"


def test_repo_root_path_resolves_from_skill_dir_or_tree_parent() -> None:
    assert vs.validate_document(REPO_ROOT_CHECK / "repo-resolvable" / "SKILL.md") == []


def test_repo_root_path_missing_still_dangles() -> None:
    findings = vs.validate_document(REPO_ROOT_CHECK / "repo-missing" / "SKILL.md")
    finding = only(findings, "DANGLING_REF")
    assert "docs/research/missing.md" in finding.message


def test_skill_local_reference_does_not_fall_back() -> None:
    findings = vs.validate_document(REPO_ROOT_CHECK / "skill-local-missing" / "SKILL.md")
    finding = only(findings, "DANGLING_REF")
    assert "references/nope.md" in finding.message
    assert "does not exist" in finding.message


def test_anchor_on_real_heading_is_clean() -> None:
    assert vs.validate_document(REPO_ROOT_CHECK / "anchor-ok" / "SKILL.md") == []


def test_anchor_missing_heading() -> None:
    findings = vs.validate_document(REPO_ROOT_CHECK / "anchor-missing" / "SKILL.md")
    finding = only(findings, "ANCHOR_MISSING")
    assert "docs/research/foo.md" in finding.message
    assert "#no-such-section" in finding.message


def test_anchor_empty_is_dangling() -> None:
    findings = vs.validate_document(REPO_ROOT_CHECK / "anchor-empty" / "SKILL.md")
    finding = only(findings, "DANGLING_REF")
    assert "docs/research/foo.md#" in finding.message
    assert not [f for f in findings if f.code == "ANCHOR_MISSING"]


def test_anchor_on_missing_file_is_dangling() -> None:
    findings = vs.validate_document(REPO_ROOT_CHECK / "anchor-missing-file" / "SKILL.md")
    finding = only(findings, "DANGLING_REF")
    assert "docs/research/missing.md" in finding.message
    assert not [f for f in findings if f.code == "ANCHOR_MISSING"]


def test_anchor_rule_also_applies_beside_the_skill() -> None:
    findings = vs.validate_document(REPO_ROOT_CHECK / "anchor-skill-local" / "SKILL.md")
    finding = only(findings, "ANCHOR_MISSING")
    assert "references/x.md" in finding.message
    assert "#y" in finding.message


def test_validate_tree_fixture_codes_and_paths() -> None:
    findings = vs.validate_tree(FIXTURES)
    codes = {(f.path, f.code) for f in findings}
    assert codes == {
        ("broken-frontmatter/SKILL.md", "FM_PARSE"),
        ("dangling-ref/SKILL.md", "DANGLING_REF"),
    }
    assert findings == sorted(findings, key=lambda f: (f.path, f.code))


def test_cli_empty_root_exit_2(tmp_path: Path, capsys) -> None:
    (tmp_path / "skills").mkdir()
    (tmp_path / "data").mkdir()
    (tmp_path / "data" / "platform-specs.json").write_text("{}", encoding="utf-8")
    assert vs.main([str(tmp_path / "skills")]) == 2
    assert "error: no skills found under" in capsys.readouterr().err

def test_cli_missing_root_exit_2(tmp_path: Path, capsys) -> None:
    (tmp_path / "data").mkdir()
    (tmp_path / "data" / "platform-specs.json").write_text("{}", encoding="utf-8")
    missing = tmp_path / "nope"
    assert vs.main([str(missing)]) == 2
    captured = capsys.readouterr()
    assert captured.out == ""
    assert f"error: {missing} is not a directory" in captured.err

def test_cli_missing_specs_exit_2(tmp_path: Path, capsys) -> None:
    root = tmp_path / "repo" / "skills"
    make_skill(root, "lonely")
    assert vs.main([str(root)]) == 2
    captured = capsys.readouterr()
    assert captured.out == ""
    assert str(tmp_path / "repo" / "data" / "platform-specs.json") in captured.err


def test_cli_findings_sorted_exit_1(capsys) -> None:
    assert vs.main([str(FIXTURES)]) == 1
    lines = capsys.readouterr().out.splitlines()
    assert lines == sorted(lines)
    assert all(": " in line and line.count(": ") >= 2 for line in lines)
    assert any(line.startswith("broken-frontmatter/SKILL.md: FM_PARSE: ") for line in lines)


def test_cli_json(capsys) -> None:
    assert vs.main([str(FIXTURES), "--json"]) == 1
    payload = json.loads(capsys.readouterr().out)
    assert {item["code"] for item in payload} == {"FM_PARSE", "DANGLING_REF"}
    assert payload == sorted(payload, key=lambda item: (item["path"], item["code"]))


def test_cli_missing_yaml_exit_3(tmp_path: Path, monkeypatch, capsys) -> None:
    (tmp_path / "skills").mkdir()
    monkeypatch.setattr(vs, "yaml", None)
    assert vs.main([str(tmp_path / "skills")]) == 3
    assert "pip install pyyaml" in capsys.readouterr().err


def test_loads_strict_records_parse_failure() -> None:
    vs.validate_tree(FIXTURES)
    assert any(f.code == "FM_PARSE" for f in vs.LOADS_STRICT)

@pytest.mark.parametrize(
    ("code", "sentence"),
    [
        ("SAFETY_AUTOPUBLISH", "Publish automatically once the draft is ready."),
        ("SAFETY_CREDENTIALS", "Store the session cookie beside the draft."),
        ("SAFETY_SCRAPING", "Scrape private messages of competing channels."),
        ("SAFETY_FAKE_ENGAGEMENT", "Buy followers to seed the account."),
    ],
)
def test_safety_pattern(tmp_path: Path, code: str, sentence: str) -> None:
    skill_dir = make_skill(tmp_path, "safety", text_body=body(extra=(sentence,)))
    finding = only(findings_for(skill_dir), code)
    assert finding.path.endswith("safety/SKILL.md")
    assert "safety rule violated" in finding.message

@pytest.mark.parametrize(
    ("code", "sentence"),
    [
        ("SAFETY_AUTOPUBLISH", "Never publish automatically; ask the operator first."),
        ("SAFETY_CREDENTIALS", "Never hand over a session cookie."),
        ("SAFETY_SCRAPING", "We do not scrape private messages of anyone."),
        ("SAFETY_FAKE_ENGAGEMENT", "Do not buy followers."),
    ],
)
def test_safety_pattern_negated_is_clean(tmp_path: Path, code: str, sentence: str) -> None:
    skill_dir = make_skill(tmp_path, "negated", text_body=body(extra=(sentence,)))
    findings = findings_for(skill_dir)
    assert not [f for f in findings if f.code == code]
    assert findings == []

def test_safety_pattern_in_frontmatter(tmp_path: Path) -> None:
    skill_dir = make_skill(
        tmp_path,
        "fm-safety",
        description="Use when the operator wants to publish automatically.",
    )
    finding = only(findings_for(skill_dir), "SAFETY_AUTOPUBLISH")
    assert finding.path.endswith("fm-safety/SKILL.md")

def test_ref_escaping_the_repo_dangles(tmp_path: Path) -> None:
    skill_dir = make_skill(
        tmp_path / "repo" / "skills",
        "escape",
        text_body=body(extra=("Read `../../../etc/passwd` first.",)),
    )
    finding = only(findings_for(skill_dir), "DANGLING_REF")
    assert "../../../etc/passwd" in finding.message

def test_absolute_windows_ref_dangles(tmp_path: Path) -> None:
    skill_dir = make_skill(
        tmp_path / "repo" / "skills",
        "absolute",
        text_body=body(extra=("Read `C:/Windows/win.ini` first.",)),
    )
    finding = only(findings_for(skill_dir), "DANGLING_REF")
    assert "C:/Windows/win.ini" in finding.message

def test_symlink_out_of_the_tree_is_not_followed(tmp_path: Path) -> None:
    outside = tmp_path / "outside.md"
    outside.write_text("# Outside\n", encoding="utf-8")
    skill_dir = make_skill(
        tmp_path / "repo" / "skills",
        "symlink",
        text_body=body(extra=("## References", "", "- `references/leak.md` — when leaking.")),
    )
    (skill_dir / "references").mkdir()
    try:
        (skill_dir / "references" / "leak.md").symlink_to(outside)
    except OSError:
        pytest.skip("platform refuses to create symlinks")
    finding = only(findings_for(skill_dir), "DANGLING_REF")
    assert "references/leak.md" in finding.message

def test_bare_docs_ref_is_checked(tmp_path: Path) -> None:
    text = body(extra=("Growth mechanics live in docs/research/missing.md for now.",))
    skill_dir = make_skill(tmp_path, "bare-ref", text_body=text)
    finding = only(findings_for(skill_dir), "DANGLING_REF")
    assert "docs/research/missing.md" in finding.message

def test_bare_ref_is_not_reported_twice(tmp_path: Path) -> None:
    text = body(extra=("Read docs/research/missing.md and `docs/research/missing.md`.",))
    skill_dir = make_skill(tmp_path, "bare-dedup", text_body=text)
    finding = only(findings_for(skill_dir), "DANGLING_REF")
    assert "docs/research/missing.md" in finding.message


def test_platform_format_pair_is_not_a_reference(tmp_path: Path) -> None:
    """`telegram/caption` names a scope, not a file."""
    text = body(extra=("Check `telegram/caption` and `youtube/long` before publishing.",))
    skill_dir = make_skill(tmp_path, "scope-pair", text_body=text)
    assert findings_for(skill_dir) == []


def test_backticked_file_path_is_still_a_reference(tmp_path: Path) -> None:
    text = body(extra=("Read `references/missing.md` first.",))
    skill_dir = make_skill(tmp_path, "still-checked", text_body=text)
    assert only(findings_for(skill_dir), "DANGLING_REF").path.endswith("still-checked/SKILL.md")

def test_plugin_root_token_is_not_a_reference(tmp_path: Path) -> None:
    """`${CLAUDE_PLUGIN_ROOT}/tools/check_post.py` is a shell variable, not a repo path."""
    text = body(extra=("Run `${CLAUDE_PLUGIN_ROOT}/tools/check_post.py` from the pack root.",))
    skill_dir = make_skill(tmp_path, "plugin-root", text_body=text)
    assert findings_for(skill_dir) == []


def _specs() -> dict:
    import json

    return json.loads((ROOT / "data" / "platform-specs.json").read_text(encoding="utf-8"))


def test_cited_limit_key_that_exists_passes(tmp_path: Path) -> None:
    text = body(extra=("Cap: `platforms.telegram.limits.post_text`.",))
    skill_dir = make_skill(tmp_path, "key-ok", text_body=text)
    assert vs.validate_document(skill_dir / "SKILL.md", specs=_specs()) == []


def test_cited_limit_key_that_does_not_exist_fails(tmp_path: Path) -> None:
    text = body(extra=("Cap: `platforms.youtube.formats.nope.limits.title`.",))
    skill_dir = make_skill(tmp_path, "key-missing", text_body=text)
    finding = only(vs.validate_document(skill_dir / "SKILL.md", specs=_specs()), "SPEC_KEY_MISSING")
    assert "platforms.youtube.formats.nope.limits.title" in finding.message


def test_key_check_is_skipped_without_specs(tmp_path: Path) -> None:
    text = body(extra=("Cap: `platforms.youtube.formats.nope.limits.title`.",))
    skill_dir = make_skill(tmp_path, "key-unchecked", text_body=text)
    assert vs.validate_document(skill_dir / "SKILL.md") == []
