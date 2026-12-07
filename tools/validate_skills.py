#!/usr/bin/env python3
"""Validate Agent Skills documents against the pack's hard rules.

Counting a SKILL.md is not the same as loading it. An unescaped apostrophe
inside a single-quoted ``description`` terminates the scalar early and a
strict YAML loader refuses the document; the loader then skips the whole
skill while siblings keep pointing at it. Every rule below is a check with
a code, so a violation names itself instead of disappearing.

Rules: FM_PARSE, FM_NAME_MISMATCH, FM_NAME_PATTERN, FM_DESC_MISSING,
FM_DESC_LONG, NO_H1, BODY_TOO_SHORT, BODY_TOO_LONG, DANGLING_REF, ANCHOR_MISSING, BANNED_PATTERN,
NO_REFERENCES_SECTION, UNREFERENCED_FILE.

Path tokens resolve relative to the SKILL.md's own directory, then relative
to the repository root (the parent of the ``skills/`` root being validated),
except ``references/...`` and ``../...`` which are skill-local by definition.
A trailing ``#fragment`` is split off before resolution; on a ``.md`` file the
fragment must match a GitHub heading slug, else ANCHOR_MISSING. Line counts
are non-blank lines of the body (everything after the closing ``---``).
Stdlib plus PyYAML; when PyYAML is missing the module still imports and the
CLI exits 3 with an install hint.

Usage: python tools/validate_skills.py [root] [--json]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover - exercised through monkeypatching
    yaml = None

FRONTMATTER = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.S)
NAME_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
MAX_NAME = 64
MAX_DESC = 1024
MIN_BODY_LINES = 40
MAX_BODY_LINES = 200
H1 = re.compile(r"^# \S", re.M)
REFERENCES_HEADING = re.compile(r"^##\s+References\b", re.M | re.I)
BANNED = re.compile(
    r"TODO|TBD|lorem|guaranteed|secret algorithm|viral hack",
    re.I,
)
HEADING = re.compile(r"^#{1,6}[ \t]+(.+?)[ \t]*#*[ \t]*$", re.M)
NON_SLUG = re.compile(r"[^a-z0-9\-_ ]")
BACKTICK = re.compile(r"`([^`\n]+)`")
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


@dataclass(frozen=True)
class Finding:
    path: str
    code: str
    message: str


@dataclass(frozen=True)
class Doc:
    path: Path
    frontmatter: dict
    body: str


# Parse failures are recorded here so callers can report "skills that did not
# load" even though they are not returned as ordinary findings.
LOADS_STRICT: list[Finding] = []


def _display_path(path: Path) -> str:
    """Skill-relative path, e.g. ``hook-engine/SKILL.md``."""
    try:
        return path.relative_to(path.parent.parent).as_posix()
    except ValueError:  # pragma: no cover - SKILL.md directly under root
        return path.as_posix()


def load_document(path: Path) -> Doc:
    """Parse one SKILL.md; raise ValueError when the frontmatter is unusable."""
    if yaml is None:
        raise RuntimeError("PyYAML is required: pip install pyyaml")
    text = Path(path).read_text(encoding="utf-8")
    match = FRONTMATTER.match(text)
    if not match:
        raise ValueError(f"{_display_path(Path(path))}: no YAML frontmatter block")
    try:
        data = yaml.safe_load(match.group(1))
    except yaml.YAMLError as exc:
        detail = str(exc).splitlines()[0]
        raise ValueError(f"{_display_path(Path(path))}: frontmatter does not parse ({detail})") from exc
    if not isinstance(data, dict):
        raise ValueError(f"{_display_path(Path(path))}: frontmatter is not a mapping")
    return Doc(path=Path(path), frontmatter=data, body=text[match.end():])


def _references(body: str) -> list[str]:
    """Relative path candidates named in the body."""
    found: list[str] = []
    for token in BACKTICK.findall(body) + LINK.findall(body):
        token = token.strip()
        if not token or token.startswith(("#", "/", "http://", "https://", "mailto:")):
            continue
        if any(ch in token for ch in ("<", ">", "*", "?", " ")):
            continue
        if "/" not in token and not token.startswith("."):
            continue
        found.append(token)
    return list(dict.fromkeys(found))


def _slug(heading: str) -> str:
    """GitHub heading slug: lowercase, punctuation dropped, spaces to hyphens."""
    return NON_SLUG.sub("", heading.strip().lower()).replace(" ", "-")


def _slugs(path: Path) -> set[str]:
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:  # pragma: no cover - unreadable file
        return set()
    return {_slug(m.group(1)) for m in HEADING.finditer(text)}


def _split_ref(token: str) -> tuple[str, str | None]:
    """Split ``path#fragment``; fragment is ``""`` when the anchor is empty."""
    if "#" not in token:
        return token, None
    path, _, fragment = token.partition("#")
    return path, fragment


def _locate(skill_dir: Path, token: str) -> Path | None:
    """A token resolves beside the skill, or at the repository root.

    ``references/...`` is skill-local by definition (the Agent Skills
    disclosure rule), so it never falls back; neither does a bare
    ``./``-normalised sibling path that the skill itself should own.
    ``docs/research/...`` and ``../../data/...`` are written from the repo.
    """
    token = token.lstrip("./") if token.startswith("./") else token
    if token.startswith("../"):
        candidate = skill_dir / token
        return candidate if candidate.exists() else None
    candidate = skill_dir / token
    if candidate.exists():
        return candidate
    if token.startswith("references/"):
        return None
    candidate = skill_dir.parent.parent / token
    return candidate if candidate.exists() else None


def _reference_files(skill_dir: Path) -> list[str]:
    ref_dir = skill_dir / "references"
    if not ref_dir.is_dir():
        return []
    return sorted(p.name for p in ref_dir.iterdir() if p.is_file())


def _check(skill_dir: Path, frontmatter: dict, body: str, path: str) -> list[Finding]:
    findings: list[Finding] = []

    def add(code: str, message: str) -> None:
        findings.append(Finding(path=path, code=code, message=message))

    name = frontmatter.get("name")
    if not isinstance(name, str) or not name.strip():
        add("FM_NAME_PATTERN", "frontmatter 'name' is missing or not a string")
    else:
        if name != skill_dir.name:
            add("FM_NAME_MISMATCH", f"name {name!r} does not match directory {skill_dir.name!r}")
        if len(name) > MAX_NAME or not NAME_PATTERN.match(name):
            add("FM_NAME_PATTERN", f"name {name!r} must match ^[a-z0-9]+(-[a-z0-9]+)*$ and be <= {MAX_NAME} chars")

    description = frontmatter.get("description")
    if not isinstance(description, str) or not description.strip():
        add("FM_DESC_MISSING", "frontmatter 'description' is missing or empty")
    elif len(description) > MAX_DESC:
        add("FM_DESC_LONG", f"description is {len(description)} chars, limit {MAX_DESC}")

    if len(H1.findall(body)) != 1:
        add("NO_H1", f"body must contain exactly one '# ' heading, found {len(H1.findall(body))}")

    non_blank = sum(1 for line in body.splitlines() if line.strip())
    if non_blank < MIN_BODY_LINES:
        add("BODY_TOO_SHORT", f"body has {non_blank} non-blank lines, minimum {MIN_BODY_LINES}")

    body_lines = len(body.splitlines())
    if body_lines > MAX_BODY_LINES:
        add("BODY_TOO_LONG", f"body has {body_lines} lines, limit {MAX_BODY_LINES}")

    for ref in _references(body):
        file_part, fragment = _split_ref(ref)
        if fragment == "":
            add("DANGLING_REF", f"{ref} has an empty anchor")
            continue
        target = _locate(skill_dir, file_part)
        if target is None:
            add("DANGLING_REF", f"{ref} does not exist")
            continue
        if fragment is not None and file_part.endswith(".md") and fragment.lower() not in _slugs(target):
            add("ANCHOR_MISSING", f"{file_part} has no heading for #{fragment}")

    banned = sorted({m.group(0).lower() for m in BANNED.finditer(body)})
    if banned:
        add("BANNED_PATTERN", f"banned pattern(s): {', '.join(banned)}")

    referenced = _reference_files(skill_dir)
    if referenced:
        if not REFERENCES_HEADING.search(body):
            add("NO_REFERENCES_SECTION", "references/ exists but body has no '## References' heading")
        for filename in referenced:
            if filename not in body and f"references/{filename}" not in body:
                add("UNREFERENCED_FILE", f"references/{filename} is never named in the body")

    return sorted(findings, key=lambda f: (f.code, f.message))


def validate_document(path: Path) -> list[Finding]:
    """All findings for one SKILL.md. Parse failures become FM_PARSE."""
    path = Path(path)
    try:
        doc = load_document(path)
    except ValueError as exc:
        finding = Finding(path=_display_path(path), code="FM_PARSE", message=str(exc).removeprefix(f"{_display_path(path)}: "))
        if finding not in LOADS_STRICT:
            LOADS_STRICT.append(finding)
        return [finding]
    return _check(path.parent, doc.frontmatter, doc.body, _display_path(path))


def validate_tree(root: Path) -> list[Finding]:
    """Validate every ``<root>/*/SKILL.md``, sorted by (path, code)."""
    root = Path(root)
    findings: list[Finding] = []
    for skill_md in sorted(root.glob("*/SKILL.md")):
        findings.extend(validate_document(skill_md))
    return sorted(findings, key=lambda f: (f.path, f.code))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate Agent Skills documents.")
    parser.add_argument("root", nargs="?", default="skills", help="directory containing skill folders")
    parser.add_argument("--json", action="store_true", help="emit findings as JSON")
    args = parser.parse_args(argv)

    if yaml is None:
        print("PyYAML is required: pip install pyyaml", file=sys.stderr)
        return 3

    findings = validate_tree(Path(args.root))
    if args.json:
        payload = [{"path": f.path, "code": f.code, "message": f.message} for f in findings]
        print(json.dumps(payload, indent=2, ensure_ascii=False))
    else:
        for finding in findings:
            print(f"{finding.path}: {finding.code}: {finding.message}")
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
