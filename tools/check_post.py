"""Check a draft against the hard text limits in ``data/platform-specs.json``.

Each limit record states how it is counted: ``counting`` (``codepoints`` by
default, or ``utf16``/``utf8`` for APIs that count that way), and ``count``
limits count occurrences (hashtags). A count key with no implementation, a
missing limit, or a limit with no matching unit never passes silently.
The resolved specs path is printed on every run; ``--specs`` outside the
repository needs ``--allow-custom-specs``.
Deterministic: same specs and text produce the same bytes, no network, no clock.

Usage::

    python tools/check_post.py --platform telegram [--format F] --text-file PATH \
        [--specs PATH [--allow-custom-specs]] [--json]

Exit 0 = within limits, 1 = violations, 2 = usage error or unknown platform,
format, or limit key.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

try:  # imported as a package (tests) or executed as a script (docs)
    from .specs import DEFAULT_SPECS_PATH, SpecError, UnknownLimit, load
except ImportError:  # pragma: no cover - script execution path
    from specs import DEFAULT_SPECS_PATH, SpecError, UnknownLimit, load

REPO_ROOT = Path(__file__).resolve().parents[1]

_COUNTERS = {
    "codepoints": len,
    "utf16": lambda text: len(text.encode("utf-16-le")) // 2,
    "utf8": lambda text: len(text.encode("utf-8")),
}

_HASHTAG = re.compile(r"(?<![\w#])#\w+")


@dataclass(frozen=True)
class Violation:
    limit_key: str
    actual: int
    maximum: int
    message: str


def _text_limits(specs: dict, platform: str, fmt: str | None) -> dict[str, dict]:
    """Every text limit for the platform, with format-level entries winning."""
    entry = specs["platforms"].get(platform)
    if entry is None:
        raise UnknownLimit(platform, f"unknown platform: {platform!r}")

    text_units = ("characters", "count")
    merged: dict[str, dict] = {
        key: body
        for key, body in entry["limits"].items()
        if body.get("unit", "characters") in text_units
    }
    if fmt is not None:
        body = entry.get("formats", {}).get(fmt)
        if body is None:
            raise UnknownLimit(fmt, f"unknown format {fmt!r} for platform {platform!r}")
        for key, limit_body in body["limits"].items():
            if limit_body.get("unit", "characters") in text_units:
                merged[key] = limit_body

    if not merged:
        where = f"{platform}/{fmt}" if fmt else platform
        raise UnknownLimit(
            platform, f"no text limits defined for {where}; refusing to pass"
        )
    return merged


def check(specs: dict, platform: str, fmt: str | None, text: str) -> list[Violation]:
    """Return every text-limit violation for ``text``; empty list means pass."""
    where = f"{platform}/{fmt}" if fmt else platform
    violations = []
    for key, body in sorted(_text_limits(specs, platform, fmt).items()):
        if body.get("unit", "characters") == "count":
            if key != "hashtags":
                raise UnknownLimit(
                    key, f"count limit {key!r} for {where} has no implementation"
                )
            actual, noun = len(_HASHTAG.findall(text)), "hashtags"
        else:
            counting = body.get("counting", "codepoints")
            counter = _COUNTERS.get(counting)
            if counter is None:
                raise UnknownLimit(
                    key, f"limit {key!r} for {where} has unknown counting {counting!r}"
                )
            actual, noun = counter(text), "characters"
        maximum = body["value"]
        if actual > maximum:
            violations.append(
                Violation(
                    limit_key=key,
                    actual=actual,
                    maximum=maximum,
                    message=f"{key}: {actual} {noun} exceeds {maximum}",
                )
            )
    return violations


def _read_draft(path: Path) -> str:
    """Read a draft, dropping one trailing newline.

    A text file saved by an editor ends with a newline the platform never receives.
    Counting it makes every normal draft fail by one character.
    """
    text = path.read_text(encoding="utf-8")
    return text[:-1] if text.endswith("\n") else text

def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--platform", required=True)
    parser.add_argument("--format", default=None)
    parser.add_argument("--text-file", required=True, type=Path)
    parser.add_argument("--specs", default=None, type=Path)
    parser.add_argument(
        "--allow-custom-specs",
        action="store_true",
        help="accept a --specs file outside the repository",
    )
    parser.add_argument("--json", action="store_true", help="machine-readable result")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    resolved = (args.specs or DEFAULT_SPECS_PATH).resolve()
    if not args.allow_custom_specs and not resolved.is_relative_to(REPO_ROOT):
        print(
            f"error: specs file {resolved} is outside the repository {REPO_ROOT}; "
            "pass --allow-custom-specs to accept it",
            file=sys.stderr,
        )
        return 2
    print(f"specs: {resolved}", file=sys.stderr)
    try:
        text = _read_draft(args.text_file)
        specs = load(args.specs)
        violations = check(specs, args.platform, args.format, text)
    except (OSError, UnicodeDecodeError) as exc:
        print(f"error: cannot read text file {args.text_file}: {exc}", file=sys.stderr)
        return 2
    except SpecError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        payload = {
            "platform": args.platform,
            "format": args.format,
            "violations": [
                {
                    "limit_key": violation.limit_key,
                    "actual": violation.actual,
                    "maximum": violation.maximum,
                    "message": violation.message,
                }
                for violation in violations
            ],
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    elif violations:
        for violation in violations:
            print(violation.message)
    else:
        target = args.platform if args.format is None else f"{args.platform}/{args.format}"
        print(f"ok: {target} within limits")

    return 1 if violations else 0


if __name__ == "__main__":
    sys.exit(main())
