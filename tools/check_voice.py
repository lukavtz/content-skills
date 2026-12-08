"""Check a draft against a channel voice profile (``voice.md``).

``voice.md`` is YAML frontmatter plus the body blocks defined by
``skills/brand-voice/references/voice-profile-template.md``. This tool parses
those blocks into the object described by ``data/voice-profile.schema.json``
and validates the profile against that schema before checking any draft: a
profile that cannot be parsed is exit 2, never a pass.

Implemented checks:
    C1 sentence ceiling, C2 median band, C3 short-sentence floor,
    C4 paragraph ceiling, C7 punctuation budget, C9 vocabulary,
    C10 banned patterns.
C5 (opening move) and C6 (closing move) remain a manual rubric and are
reported as ``manual: C5, C6`` when the profile carries those blocks.

Usage::

    python tools/check_voice.py --profile voice.md --text-file draft.txt [--json]

Exit 0 = every implemented check passes, 1 = at least one fails, 2 = the
profile or draft cannot be read or the profile does not match the schema.
Deterministic: same profile and text produce the same bytes, no network, no
clock.
"""

from __future__ import annotations

import argparse
import datetime
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

try:  # imported as a package (tests) or executed as a script (docs)
    from .check_post import _read_draft
except ImportError:  # pragma: no cover - script execution path
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from check_post import _read_draft

try:
    import yaml
except ImportError:  # pragma: no cover - exercised when PyYAML is absent
    yaml = None

try:
    import jsonschema
except ImportError:  # pragma: no cover - exercised when jsonschema is absent
    jsonschema = None

REPO_ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = REPO_ROOT / "data" / "voice-profile.schema.json"

FRONTMATTER = re.compile(r"\A---\r?\n(.*?)\r?\n---[ \t]*\r?\n", re.S)
SECTION_HEADING = re.compile(r"^##[ \t]+(.+?)[ \t]*$", re.MULTILINE)
TABLE_SEPARATOR = re.compile(r"^:?-{3,}:?$")
SENTENCE_END = re.compile(r"[.!?]+[\"'”’»)\]]*(?=\s|$)")
WORD = re.compile(r"[^\W_]+(?:['’\-][^\W_]+)*", re.UNICODE)
LINES_RANGE = re.compile(r"(\d+)\s*(?:to|[-–])\s*(\d+)", re.IGNORECASE)
MIN_HITS = re.compile(r"^min_vocabulary_hits:\s*(\d+)\s*(?:#.*)?$", re.MULTILINE)
EMOJI = re.compile("[\U0001f000-\U0001faff\u2600-\u27bf]")
QUOTES = re.compile(r"[\"“”«»„‟‘’]")
LIST_MARKER = re.compile(r"(?m)^[ \t]*(?:[-*+]|\d+[.)])[ \t]+")
CAPS_WORD = re.compile(r"[^\W\d_]{2,}")

MARK_ORDER = [
    "em dash",
    "en dash",
    "parentheses",
    "ellipsis",
    "exclamation mark",
    "question mark",
    "emoji",
    "ALL-CAPS words",
    "list marker",
    "quotation glyphs",
    "beat break",
]


class VoiceError(Exception):
    """Base class for errors that make a report impossible."""


class ProfileError(VoiceError):
    """``voice.md`` is unreadable or does not match the profile schema."""


class InputError(VoiceError):
    """The draft is unreadable or has no checkable sentence."""


@dataclass(frozen=True)
class CheckResult:
    check: str
    name: str
    status: str
    actual: int | None = None
    limit: int | None = None
    message: str = ""
    quote: str | None = None

    def line(self) -> str:
        if self.status == "manual":
            return f"{self.check} {self.name}: manual"
        line = f"{self.check} {self.name}: {self.status} ({self.message})"
        if self.quote is not None:
            line += " " + json.dumps(self.quote, ensure_ascii=False)
        return line

    def as_dict(self) -> dict:
        return {
            "check": self.check,
            "name": self.name,
            "status": self.status,
            "actual": self.actual,
            "limit": self.limit,
            "message": self.message,
            "quote": self.quote,
        }


@dataclass(frozen=True)
class Profile:
    data: dict


# --- parsing -----------------------------------------------------------------------


def _normalise_dates(value):
    if isinstance(value, datetime.datetime):
        return value.date().isoformat()
    if isinstance(value, datetime.date):
        return value.isoformat()
    if isinstance(value, list):
        return [_normalise_dates(item) for item in value]
    if isinstance(value, dict):
        return {key: _normalise_dates(item) for key, item in value.items()}
    return value


def _section(body: str, heading: str) -> str:
    pattern = re.compile(rf"^##[ \t]+{re.escape(heading)}[ \t]*$", re.IGNORECASE | re.MULTILINE)
    match = pattern.search(body)
    if match is None:
        raise ProfileError(f"profile is missing the '## {heading}' block")
    start = match.end()
    following = SECTION_HEADING.search(body, start)
    end = following.start() if following else len(body)
    return body[start:end].strip("\n")


def _cells(line: str) -> list[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    return [cell.replace(r"\|", "|").strip() for cell in re.split(r"(?<!\\)\|", stripped)]


def _norm_header(value: str) -> str:
    return re.sub(r"\s+", " ", value.strip().lower())


def _table(section: str, heading: str, headers: list[str], keys: list[str]) -> list[dict]:
    rows = []
    seen_header = False
    for line in section.splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = _cells(line)
        if cells and all(TABLE_SEPARATOR.match(cell.replace(" ", "")) for cell in cells):
            continue
        if not seen_header:
            if [_norm_header(cell) for cell in cells] != [_norm_header(h) for h in headers]:
                raise ProfileError(
                    f"'## {heading}' table must have columns "
                    + ", ".join(headers)
                    + f"; found {', '.join(cells)}"
                )
            seen_header = True
            continue
        if len(cells) != len(headers):
            raise ProfileError(
                f"'## {heading}' row has {len(cells)} cells, expected {len(headers)}: {line.strip()}"
            )
        if all(cell == "" for cell in cells):
            continue
        rows.append(dict(zip(keys, cells)))
    if not seen_header:
        raise ProfileError(f"'## {heading}' block has no table")
    return rows


def _bullets(section: str) -> dict[str, str]:
    values = {}
    for line in section.splitlines():
        match = re.match(r"^[-*]\s+(.+?):\s*(.*)$", line.strip())
        if match:
            values[match.group(1).strip().lower()] = match.group(2).strip()
    return values


def _int(value: str, label: str) -> int:
    match = re.match(r"\s*(\d+)", value)
    if match is None:
        raise ProfileError(f"{label} must start with an integer; found {value!r}")
    return int(match.group(1))


def _range(value: str, label: str) -> tuple[int, int]:
    match = LINES_RANGE.search(value)
    if match is None:
        raise ProfileError(f"{label} must be a range such as '1 to 3'; found {value!r}")
    return int(match.group(1)), int(match.group(2))


def _nullable(value: str) -> str | None:
    return None if value.strip().lower() in {"", "none", "—", "-"} else value.strip()


REGEX_HINT = re.compile(r"\\[bBdDsSwW]|\(\?:|\(\?[=!<]|\[[^\]]*\]|\.\*|\.\+|\|")


def _pattern_kind(raw: str) -> tuple[str, str]:
    if len(raw) > 2 and raw.startswith("/") and raw.endswith("/"):
        return "regex", raw[1:-1]
    lowered = raw.lower()
    if lowered.startswith("regex:"):
        return "regex", raw[len("regex:") :].strip()
    if REGEX_HINT.search(raw):
        return "regex", raw
    return "literal", raw


def _validate_schema(data: dict) -> None:
    if jsonschema is None:
        raise ProfileError(
            "jsonschema is required to validate voice.md; install the test dependencies "
            "(uv sync) and retry"
        )
    try:
        schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ProfileError(f"cannot read {SCHEMA_PATH}: {exc}") from None
    try:
        jsonschema.validate(data, schema, format_checker=jsonschema.FormatChecker())
    except jsonschema.ValidationError as exc:
        location = "/".join(str(part) for part in exc.absolute_path) or "<root>"
        raise ProfileError(
            f"profile does not match voice-profile.schema.json at {location}: {exc.message}"
        ) from None


def _validate_semantics(data: dict) -> None:
    rhythm = data["sentence_rhythm"]
    if rhythm["shortest"] > rhythm["longest"]:
        raise ProfileError("sentence_rhythm.shortest is greater than sentence_rhythm.longest")
    low, high = rhythm["median_band"]
    if low > high:
        raise ProfileError("sentence_rhythm.median_band starts above its end")

    shape = data["paragraph_shape"]["lines_per_paragraph"]
    if shape["min"] > shape["max"]:
        raise ProfileError("paragraph_shape.lines_per_paragraph starts above its end")

    ids = [row["id"] for row in data["sample_set"]]
    if len(set(ids)) != len(ids):
        raise ProfileError("sample_set has duplicate sample IDs")

    marks = [row["mark"] for row in data["punctuation"]]
    if len(set(marks)) != len(marks):
        raise ProfileError("punctuation has more than one row for the same mark")

    for row in data["banned_patterns"]:
        if row["kind"] == "regex":
            try:
                re.compile(row["pattern"], re.IGNORECASE)
            except re.error as exc:
                raise ProfileError(f"banned pattern {row['pattern']!r} is not a regex: {exc}") from None


def parse_profile(text: str) -> Profile:
    if yaml is None:
        raise ProfileError("PyYAML is required to read voice.md; run with the test dependencies")
    match = FRONTMATTER.match(text)
    if match is None:
        raise ProfileError("profile must start with YAML frontmatter delimited by '---'")
    try:
        frontmatter = yaml.safe_load(match.group(1))
    except yaml.YAMLError as exc:
        raise ProfileError(f"profile frontmatter is not valid YAML: {exc}") from None
    if not isinstance(frontmatter, dict):
        raise ProfileError("profile frontmatter must be a mapping")

    body = text[match.end() :]
    data = _normalise_dates(frontmatter)

    data["sample_set"] = _table(
        _section(body, "Sample set"),
        "Sample set",
        ["ID", "format", "published", "where it lives"],
        ["id", "format", "published", "where_it_lives"],
    )

    rhythm_rows = _table(
        _section(body, "Sentence rhythm"),
        "Sentence rhythm",
        ["value", "words"],
        ["value", "words"],
    )
    rhythm = {row["value"].strip().lower(): row["words"] for row in rhythm_rows}
    try:
        data["sentence_rhythm"] = {
            "shortest": _int(rhythm["shortest"], "sentence_rhythm.shortest"),
            "median": _int(rhythm["median"], "sentence_rhythm.median"),
            "median_band": list(_range(rhythm["median_band"], "sentence_rhythm.median_band")),
            "longest": _int(rhythm["longest"], "sentence_rhythm.longest"),
        }
    except KeyError as exc:
        raise ProfileError(f"'## Sentence rhythm' is missing the {exc.args[0]!r} row") from None

    shape = _bullets(_section(body, "Paragraph shape"))
    try:
        lines = _range(shape["lines per paragraph"], "paragraph_shape.lines_per_paragraph")
        paragraphs_end = shape["paragraphs end"].strip().lower()
    except KeyError as exc:
        raise ProfileError(f"'## Paragraph shape' is missing {exc.args[0]!r}") from None
    if paragraphs_end not in {"open", "closed"}:
        raise ProfileError("paragraph_shape.paragraphs_end must be 'open' or 'closed'")
    if "open-loop paragraphs appear in" not in shape:
        raise ProfileError("'## Paragraph shape' is missing 'open-loop paragraphs appear in'")
    data["paragraph_shape"] = {
        "lines_per_paragraph": {"min": lines[0], "max": lines[1]},
        "paragraphs_end": paragraphs_end,
        "open_loop_paragraphs": shape["open-loop paragraphs appear in"],
    }

    move_headers = ["move", "test that decides it", "samples"]
    move_keys = ["move", "test", "samples"]
    data["opening_moves"] = _table(
        _section(body, "Opening moves"), "Opening moves", move_headers, move_keys
    )
    data["closing_moves"] = _table(
        _section(body, "Closing moves"), "Closing moves", move_headers, move_keys
    )

    punctuation_rows = _table(
        _section(body, "Punctuation and typography"),
        "Punctuation and typography",
        ["mark", "highest per sample", "rule"],
        ["mark", "highest_per_sample", "rule"],
    )
    data["punctuation"] = []
    for row in punctuation_rows:
        mark = next((known for known in MARK_ORDER if known.lower() == row["mark"].lower()), None)
        if mark is None:
            raise ProfileError(f"unknown punctuation mark {row['mark']!r}")
        raw = row["highest_per_sample"].strip()
        highest = int(raw) if raw.isdigit() else raw
        data["punctuation"].append({"mark": mark, "highest_per_sample": highest, "rule": row["rule"]})

    vocabulary_section = _section(body, "Vocabulary")
    vocabulary_rows = _table(
        vocabulary_section,
        "Vocabulary",
        ["kind", "term", "samples", "substitute"],
        ["kind", "term", "samples", "substitute"],
    )
    hits = MIN_HITS.search(vocabulary_section)
    if hits is None:
        raise ProfileError("'## Vocabulary' is missing 'min_vocabulary_hits: <int>'")
    rows = []
    for row in vocabulary_rows:
        kind = row["kind"].strip().lower()
        if kind not in {"keep", "avoid"}:
            raise ProfileError(f"vocabulary row kind must be keep or avoid; found {row['kind']!r}")
        rows.append(
            {
                "kind": kind,
                "term": row["term"],
                "samples": row["samples"],
                "substitute": _nullable(row["substitute"]),
            }
        )
    data["vocabulary"] = {"rows": rows, "min_vocabulary_hits": int(hits.group(1))}

    banned_rows = _table(
        _section(body, "Banned patterns"),
        "Banned patterns",
        ["pattern", "in samples", "replacement"],
        ["pattern", "in_samples", "replacement"],
    )
    data["banned_patterns"] = []
    for row in banned_rows:
        kind, pattern = _pattern_kind(row["pattern"])
        data["banned_patterns"].append(
            {
                "pattern": pattern,
                "kind": kind,
                "in_samples": row["in_samples"],
                "replacement": row["replacement"],
            }
        )

    register = _bullets(_section(body, "Register"))
    data["register"] = {
        "person": register.get("person", ""),
        "tense": register.get("tense", ""),
        "mode": register.get("mode", ""),
        "address_form": register.get("address form", ""),
        "sentence_openings": register.get(
            "sentence openings that start with a conjunction", ""
        ),
    }

    data["exceptions"] = _table(
        _section(body, "Exceptions"),
        "Exceptions",
        ["sample", "rule it breaks", "why it stays"],
        ["sample", "rule", "why_it_stays"],
    )
    data["drift_log"] = _table(
        _section(body, "Drift log"),
        "Drift log",
        ["date", "dimension", "trigger"],
        ["date", "dimension", "trigger"],
    )

    _validate_schema(data)
    _validate_semantics(data)
    return Profile(data=data)


def load_profile(path: Path) -> Profile:
    try:
        text = Path(path).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise ProfileError(f"cannot read profile {path}: {exc}") from None
    return parse_profile(text)


# --- checks ------------------------------------------------------------------------


def split_sentences(text: str) -> list[str]:
    text = text.strip()
    if not text:
        return []
    sentences = []
    start = 0
    for match in SENTENCE_END.finditer(text):
        sentence = text[start : match.end()].strip()
        if sentence:
            sentences.append(sentence)
        start = match.end()
    tail = text[start:].strip()
    if tail:
        sentences.append(tail)
    return sentences


def word_count(sentence: str) -> int:
    return len(WORD.findall(sentence))


def _paragraphs(text: str) -> list[str]:
    return [block for block in re.split(r"\n[ \t]*\n", text.strip()) if block.strip()]


def _count_mark(mark: str, text: str) -> int:
    if mark == "em dash":
        return text.count("—")
    if mark == "en dash":
        return text.count("–")
    if mark == "parentheses":
        return text.count("(")
    if mark == "ellipsis":
        return len(re.findall(r"…|\.\.\.", text))
    if mark == "exclamation mark":
        return text.count("!")
    if mark == "question mark":
        return text.count("?")
    if mark == "emoji":
        return len(EMOJI.findall(text))
    if mark == "ALL-CAPS words":
        return sum(1 for token in WORD.findall(text) if CAPS_WORD.fullmatch(token) and token.isupper())
    if mark == "list marker":
        return len(LIST_MARKER.findall(text))
    if mark == "quotation glyphs":
        return len(QUOTES.findall(text))
    if mark == "beat break":
        return len(re.findall(r"(?m)^(?:<br\s*/?>|---+)[ \t]*$", text, re.IGNORECASE))
    raise ProfileError(f"no implementation for punctuation mark {mark!r}")


def _contains(term: str, text: str) -> bool:
    return re.search(rf"(?<!\w){re.escape(term)}(?!\w)", text, re.IGNORECASE) is not None


def check_text(profile: Profile, text: str) -> list[CheckResult]:
    sentences = split_sentences(text)
    if not sentences:
        raise InputError("draft has no checkable sentence")
    lengths = [word_count(sentence) for sentence in sentences]
    data = profile.data

    results = []

    # C1 - sentence ceiling
    longest = data["sentence_rhythm"]["longest"]
    maximum = max(lengths)
    index = lengths.index(maximum)
    results.append(
        CheckResult(
            check="C1",
            name="sentence-ceiling",
            status="fail" if maximum > longest else "pass",
            actual=maximum,
            limit=longest,
            message=f"max {maximum}, limit {longest}",
            quote=sentences[index] if maximum > longest else None,
        )
    )

    # C2 - median band
    ordered = sorted(lengths)
    count = len(ordered)
    median = (
        ordered[count // 2]
        if count % 2
        else (ordered[count // 2 - 1] + ordered[count // 2]) // 2
    )
    low, high = data["sentence_rhythm"]["median_band"]
    results.append(
        CheckResult(
            check="C2",
            name="median-band",
            status="fail" if median < low or median > high else "pass",
            actual=median,
            message=f"median {median}, band {low}-{high}",
        )
    )

    # C3 - short-sentence floor
    shortest_draft = min(lengths)
    floor = data["sentence_rhythm"]["shortest"]
    results.append(
        CheckResult(
            check="C3",
            name="short-sentence-floor",
            status="fail" if shortest_draft > floor else "pass",
            actual=shortest_draft,
            limit=floor,
            message=f"min {shortest_draft}, floor {floor}",
        )
    )

    # C4 - paragraph ceiling
    lines = [len(block.strip().splitlines()) for block in _paragraphs(text)]
    tallest = max(lines) if lines else 0
    paragraph_limit = data["paragraph_shape"]["lines_per_paragraph"]["max"]
    results.append(
        CheckResult(
            check="C4",
            name="paragraph-ceiling",
            status="fail" if tallest > paragraph_limit else "pass",
            actual=tallest,
            limit=paragraph_limit,
            message=f"max {tallest}, limit {paragraph_limit}",
        )
    )

    # C7 - punctuation budget; a tracked mark with no row has budget zero,
    # while a row without a numeric highest value carries no count budget.
    numeric: dict[str, int] = {}
    glyph_rows: set[str] = set()
    for row in data["punctuation"]:
        if isinstance(row["highest_per_sample"], int):
            numeric[row["mark"]] = row["highest_per_sample"]
        else:
            glyph_rows.add(row["mark"])
    violations = []
    for mark in MARK_ORDER:
        if mark in glyph_rows:
            continue
        budget = numeric.get(mark, 0)
        actual = _count_mark(mark, text)
        if actual > budget:
            violations.append((mark, actual, budget))
    if violations:
        detail = "; ".join(f"{mark} {actual}, limit {budget}" for mark, actual, budget in violations)
        _, first_actual, first_budget = violations[0]
        results.append(
            CheckResult(
                check="C7",
                name="punctuation-budget",
                status="fail",
                actual=first_actual,
                limit=first_budget,
                message=detail,
            )
        )
    else:
        detail = (
            ", ".join(
                f"{mark} {_count_mark(mark, text)}/{budget}" for mark, budget in numeric.items()
            )
            or "no numeric budget rows"
        )
        results.append(
            CheckResult(
                check="C7", name="punctuation-budget", status="pass", message=detail
            )
        )

    # C9 - vocabulary
    keep_rows = [row for row in data["vocabulary"]["rows"] if row["kind"] == "keep"]
    avoid_rows = [row for row in data["vocabulary"]["rows"] if row["kind"] == "avoid"]
    problems = []
    present = set()
    for row in keep_rows:
        term = row["term"]
        if _contains(term, text):
            present.add(term)
        substitute = row["substitute"]
        if substitute is not None and _contains(substitute, text) and not _contains(term, text):
            problems.append(f'substitute "{substitute}" without keep "{term}"')
    for row in avoid_rows:
        term = row["term"]
        if _contains(term, text):
            problems.append(f'avoid "{term}"')
    keep_count = len(present)
    minimum = data["vocabulary"]["min_vocabulary_hits"]
    if keep_count < minimum:
        problems.append(f"keep {keep_count}, min {minimum}")
    results.append(
        CheckResult(
            check="C9",
            name="vocabulary",
            status="fail" if problems else "pass",
            actual=keep_count,
            limit=minimum,
            message="; ".join(problems) if problems else f"keep {keep_count}, min {minimum}",
        )
    )

    # C10 - banned patterns
    matches = []
    for row in data["banned_patterns"]:
        flags = re.IGNORECASE
        pattern = re.escape(row["pattern"]) if row["kind"] == "literal" else row["pattern"]
        matches.extend(match.group(0) for match in re.finditer(pattern, text, flags))
    results.append(
        CheckResult(
            check="C10",
            name="banned-patterns",
            status="fail" if matches else "pass",
            actual=len(matches),
            message=f"{len(matches)} match" if len(matches) == 1 else f"{len(matches)} matches",
            quote=matches[0] if matches else None,
        )
    )

    return results


def manual_results(profile: Profile) -> list[CheckResult]:
    results = []
    if profile.data["opening_moves"]:
        results.append(
            CheckResult(
                check="C5",
                name="opening-move",
                status="manual",
                message="exactly one opening move test must return true",
            )
        )
    if profile.data["closing_moves"]:
        results.append(
            CheckResult(
                check="C6",
                name="closing-move",
                status="manual",
                message="exactly one closing move test must return true",
            )
        )
    return results


# --- CLI ---------------------------------------------------------------------------


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--profile", required=True, type=Path, help="voice.md to enforce")
    parser.add_argument("--text-file", required=True, type=Path, help="draft to check")
    parser.add_argument("--json", action="store_true", help="machine-readable result")
    return parser


def _read_text(path: Path) -> str:
    try:
        return _read_draft(Path(path))
    except (OSError, UnicodeDecodeError) as exc:
        raise InputError(f"cannot read text file {path}: {exc}") from None


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    try:
        profile = load_profile(args.profile)
        text = _read_text(args.text_file)
        results = check_text(profile, text)
        manual = manual_results(profile)
    except VoiceError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    failed = [result.check for result in results if result.status == "fail"]
    if args.json:
        payload = {
            "ok": not failed,
            "failed": failed,
            "checks": [result.as_dict() for result in [*results, *manual]],
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        for result in results:
            print(result.line())
        if manual:
            print("manual: " + ", ".join(result.check for result in manual))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
