#!/usr/bin/env python3
"""Validate Agent Skills documents against the pack's hard rules.

Counting a SKILL.md is not the same as loading it. An unescaped apostrophe
inside a single-quoted ``description`` terminates the scalar early and a
strict YAML loader refuses the document; the loader then skips the whole
skill while siblings keep pointing at it. Every rule below is a check with
a code, so a violation names itself instead of disappearing.

Rules: FM_PARSE, FM_NAME_MISMATCH, FM_NAME_PATTERN, FM_DESC_MISSING,
FM_DESC_LONG, NO_H1, BODY_TOO_SHORT, BODY_TOO_LONG, DANGLING_REF, ANCHOR_MISSING, BANNED_PATTERN,
SAFETY_AUTOPUBLISH, SAFETY_CREDENTIALS, SAFETY_SCRAPING, SAFETY_FAKE_ENGAGEMENT,
NO_REFERENCES_SECTION, UNREFERENCED_FILE.

Path tokens resolve relative to the SKILL.md's own directory, then relative
to the repository root (the parent of the ``skills/`` root being validated),
except ``references/...`` and ``../...`` which are skill-local by definition.
A resolved path outside the repository root never counts as found, so a
``../`` escape is DANGLING_REF rather than a read of an out-of-tree file.
A trailing ``#fragment`` is split off before resolution; on a ``.md`` file the
fragment must match a GitHub heading slug, else ANCHOR_MISSING. Line counts
are non-blank lines of the body (everything after the closing ``---``).
Stdlib plus PyYAML; when PyYAML is missing the module still imports and the
CLI exits 3 with an install hint.

Usage: python tools/validate_skills.py [root] [--json]
Exit: 0 clean, 1 findings, 2 unusable root (missing, no skills, or no
``data/platform-specs.json``), 3 no PyYAML.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path, PureWindowsPath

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
# AC8: an instruction that permits a violation is as banned as filler words.
SAFETY = {
    "SAFETY_AUTOPUBLISH": re.compile(
        r"publish(?:es)? automatically|auto-?publish(?:es)?"
        r"|post without approval|without asking the (?:user|operator)",
        re.I,
    ),
    "SAFETY_CREDENTIALS": re.compile(
        r"session cookie|access token|api[ _-]?key|password|2fa code",
        re.I,
    ),
    "SAFETY_SCRAPING": re.compile(
        r"scrape private|private (?:messages|chats) of|without (?:their|the owner's) consent",
        re.I,
    ),
    "SAFETY_FAKE_ENGAGEMENT": re.compile(
        r"buy followers|fake (?:engagement|likes|views)|engagement pod",
        re.I,
    ),
}
# A policy file may name a forbidden act only to forbid it ("never hand over a
# session cookie"), so a phrase preceded by a negation on its own line is clean.
NEGATION = re.compile(r"never|not|no |cannot|do not|don't|forbid|refus|without", re.I)
HEADING = re.compile(r"^#{1,6}[ \t]+(.+?)[ \t]*#*[ \t]*$", re.M)
NON_SLUG = re.compile(r"[^a-z0-9\-_ ]")
BACKTICK = re.compile(r"`([^`\n]+)`")
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
# The pack also cites repo paths as bare prose, with no backticks to bound them.
BARE_REF = re.compile(r"(?<![\w/.\-])(?:docs|references)/[^\s`),;]+")
# A cited limit key must resolve in data/platform-specs.json. A skill that names a
# key nobody defined passes every other check and then fails at the gate.
SPEC_KEY = re.compile(r"platforms\.[a-z0-9_]+(?:\.[a-z0-9_]+)*\.[a-z0-9_]+")
# A backticked token is only a path candidate when it looks like one. ``telegram/caption``
# names a platform/format pair, not a file, and must not be reported as a dangling reference.
PATH_PREFIXES = ("docs/", "references/", "./", "../")
PATH_SUFFIXES = (".md", ".json", ".py", ".txt", ".sh", ".yml", ".yaml", ".toml")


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
    """Relative path candidates named in the body.

    Backticked and linked tokens are the explicit forms; bare ``docs/...`` and
    ``references/...`` prose is the pack's dominant citation style, so it counts
    too. A trailing sentence period is stripped: no path ends in a dot.
    """
    found: list[str] = []
    tokens = BACKTICK.findall(body) + LINK.findall(body)
    tokens += [match.group(0).rstrip(".:") for match in BARE_REF.finditer(body)]
    for token in tokens:
        token = token.strip()
        if not token or token.startswith(("#", "/", "http://", "https://", "mailto:")):
            continue
        # ``${CLAUDE_PLUGIN_ROOT}/tools/...`` is a shell variable, not a repo path.
        if any(ch in token for ch in ("<", ">", "*", "?", " ")) or "${" in token:
            continue
        if "/" not in token and not token.startswith("."):
            continue
        absolute = re.match(r"^[A-Za-z]:[\\/]", token) is not None
        if not absolute and not token.startswith(PATH_PREFIXES) and not token.endswith(PATH_SUFFIXES):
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

    Containment is checked after resolution, so ``../../../etc/passwd``, an
    absolute path and a symlink that leaves the tree all resolve to None and
    become DANGLING_REF instead of reading an out-of-tree file.
    """
    token = token.lstrip("./") if token.startswith("./") else token
    if Path(token).is_absolute() or PureWindowsPath(token).drive:
        return None
    repo_root = skill_dir.parent.parent.resolve()
    candidates = [skill_dir / token]
    if not token.startswith(("../", "references/")):
        candidates.append(skill_dir.parent.parent / token)
    for candidate in candidates:
        resolved = candidate.resolve()
        if resolved.is_relative_to(repo_root) and resolved.exists():
            return resolved
    return None


def _spec_key_exists(specs: dict | None, dotted: str) -> bool:
    if specs is None:
        return True
    node: object = {"platforms": specs.get("platforms", {})}
    for part in dotted.split("."):
        if not isinstance(node, dict) or part not in node:
            return False
        node = node[part]
    return isinstance(node, dict) and "value" in node

def _reference_files(skill_dir: Path) -> list[str]:
    ref_dir = skill_dir / "references"
    if not ref_dir.is_dir():
        return []
    return sorted(p.name for p in ref_dir.iterdir() if p.is_file())


def _safety_hits(text: str) -> dict[str, list[str]]:
    """Safety-policy phrases per code, skipping any phrase a line negates first."""
    hits: dict[str, list[str]] = {}
    for line in text.splitlines():
        for code, pattern in SAFETY.items():
            for match in pattern.finditer(line):
                if NEGATION.search(line[: match.start()]):
                    continue
                hits.setdefault(code, []).append(match.group(0))
    return hits


def _check(skill_dir: Path, frontmatter: dict, body: str, path: str,
           specs: dict | None = None) -> list[Finding]:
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

    if specs is not None:
        cited = sorted(set(SPEC_KEY.findall(body)))
        for key in cited:
            if not _spec_key_exists(specs, key):
                add("SPEC_KEY_MISSING", f"{key} is not defined in data/platform-specs.json")

    prose = "\n".join(str(value) for value in frontmatter.values() if isinstance(value, str))
    for code, phrases in _safety_hits(prose + "\n" + body).items():
        add(code, f"safety rule violated: {', '.join(sorted(set(phrases)))}")

    referenced = _reference_files(skill_dir)
    if referenced:
        if not REFERENCES_HEADING.search(body):
            add("NO_REFERENCES_SECTION", "references/ exists but body has no '## References' heading")
        for filename in referenced:
            if filename not in body and f"references/{filename}" not in body:
                add("UNREFERENCED_FILE", f"references/{filename} is never named in the body")

    return sorted(findings, key=lambda f: (f.code, f.message))


def validate_document(path: Path, specs: dict | None = None) -> list[Finding]:
    """All findings for one SKILL.md. Parse failures become FM_PARSE.

    ``specs`` is the parsed ``data/platform-specs.json``. When given, every cited
    ``platforms.*`` key must resolve; when None, key checks are skipped so library
    callers and fixtures stay usable without the data file.
    """
    path = Path(path)
    try:
        doc = load_document(path)
    except ValueError as exc:
        finding = Finding(path=_display_path(path), code="FM_PARSE", message=str(exc).removeprefix(f"{_display_path(path)}: "))
        if finding not in LOADS_STRICT:
            LOADS_STRICT.append(finding)
        return [finding]
    return _check(path.parent, doc.frontmatter, doc.body, _display_path(path), specs=specs)


def validate_tree(root: Path, require_nonempty: bool = True, specs: dict | None = None) -> list[Finding]:
    """Validate every ``<root>/*/SKILL.md``, sorted by (path, code).

    A root that is not a directory, or holds no ``*/SKILL.md``, raises
    ValueError: reporting "clean" while validating nothing is the failure this
    guard exists for. Library callers that want the empty answer pass
    ``require_nonempty=False``.
    """
    root = Path(root)
    skill_docs = sorted(root.glob("*/SKILL.md")) if root.is_dir() else []
    if not skill_docs and require_nonempty:
        raise ValueError(f"{root} is not a directory" if not root.is_dir() else f"no skills found under {root}")
    findings: list[Finding] = []
    for skill_md in skill_docs:
        findings.extend(validate_document(skill_md, specs=specs))
    return sorted(findings, key=lambda f: (f.path, f.code))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate Agent Skills documents.")
    parser.add_argument("root", nargs="?", default="skills", help="directory containing skill folders")
    parser.add_argument("--json", action="store_true", help="emit findings as JSON")
    args = parser.parse_args(argv)

    if yaml is None:
        print("PyYAML is required: pip install pyyaml", file=sys.stderr)
        return 3

    specs_path = Path(args.root).resolve().parent / "data" / "platform-specs.json"
    if not specs_path.is_file():
        print(
            f"error: {specs_path} is missing, cited platform keys cannot be checked",
            file=sys.stderr,
        )
        return 2
    specs = json.loads(specs_path.read_text(encoding="utf-8"))
    try:
        findings = validate_tree(Path(args.root), specs=specs)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    if args.json:
        payload = [{"path": f.path, "code": f.code, "message": f.message} for f in findings]
        print(json.dumps(payload, indent=2, ensure_ascii=False))
    else:
        for finding in findings:
            print(f"{finding.path}: {finding.code}: {finding.message}")
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
