"""Check a draft against the hard character limits in ``data/platform-specs.json``.

Character counts are Unicode code points (Python ``len(str)``): one emoji or
combining sequence counts as its code points, never as UTF-16 units or bytes.
Deterministic: same specs and text produce the same bytes, no network, no clock.

Usage::

    python tools/check_post.py --platform telegram [--format F] --text-file PATH \
        [--specs PATH] [--json]

Exit 0 = within limits, 1 = violations, 2 = usage error or unknown platform,
format, or limit key (a missing limit never passes silently).
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass
from pathlib import Path

try:  # imported as a package (tests) or executed as a script (docs)
    from .specs import SpecError, UnknownLimit, load
except ImportError:  # pragma: no cover - script execution path
    from specs import SpecError, UnknownLimit, load


@dataclass(frozen=True)
class Violation:
    limit_key: str
    actual: int
    maximum: int
    message: str


def _character_limits(specs: dict, platform: str, fmt: str | None) -> dict[str, dict]:
    """Every character limit for the platform, with format-level entries winning."""
    entry = specs["platforms"].get(platform)
    if entry is None:
        raise UnknownLimit(platform, f"unknown platform: {platform!r}")

    merged: dict[str, dict] = {
        key: body
        for key, body in entry["limits"].items()
        if body.get("unit") == "characters"
    }
    if fmt is not None:
        body = entry.get("formats", {}).get(fmt)
        if body is None:
            raise UnknownLimit(fmt, f"unknown format {fmt!r} for platform {platform!r}")
        for key, limit_body in body["limits"].items():
            if limit_body.get("unit") == "characters":
                merged[key] = limit_body

    if not merged:
        where = f"{platform}/{fmt}" if fmt else platform
        raise UnknownLimit(
            platform, f"no character limits defined for {where}; refusing to pass"
        )
    return merged


def check(specs: dict, platform: str, fmt: str | None, text: str) -> list[Violation]:
    """Return every character-limit violation for ``text``; empty list means pass."""
    actual = len(text)
    violations = []
    for key, body in sorted(_character_limits(specs, platform, fmt).items()):
        maximum = body["value"]
        if actual > maximum:
            violations.append(
                Violation(
                    limit_key=key,
                    actual=actual,
                    maximum=maximum,
                    message=f"{key}: {actual} characters exceeds {maximum}",
                )
            )
    return violations


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--platform", required=True)
    parser.add_argument("--format", default=None)
    parser.add_argument("--text-file", required=True, type=Path)
    parser.add_argument("--specs", default=None, type=Path)
    parser.add_argument("--json", action="store_true", help="machine-readable result")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    try:
        text = args.text_file.read_text(encoding="utf-8")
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
