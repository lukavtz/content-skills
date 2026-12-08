"""Check a draft and its media against the hard limits in ``data/platform-specs.json``.

Each text limit record states how it is counted: ``counting`` (``codepoints`` by
default, or ``utf16``/``utf8`` for APIs that count that way), and ``count``
limits count occurrences (hashtags). A count key with no implementation, a
missing limit, or a limit with no matching unit never passes silently.
A format run checks the key the format is named for (``DEFAULT_KEY``); ``--key``
picks another, and a format with no entry checks every key in scope. A scope
that records ``hashtags`` is checked alongside the default key; ``--all``
checks every text/count limit and reports every violation.

``--duration SECONDS`` checks the format's ``video_seconds`` record (the
platform's when no format is given). ``--media-manifest PATH`` reads a JSON
sidecar of file records and checks every ``bytes``, ``seconds``, ``media``
dimension and file-count record in scope. A missing duration record, or a
manifest field a record needs, exits 2 instead of passing.

The resolved specs path is printed on every run; ``--specs`` outside the
repository needs ``--allow-custom-specs``. Deterministic: same specs, text and
manifest produce the same bytes, no network, no clock.

Usage::

    python tools/check_post.py --platform telegram [--format F] \
        [--text-file PATH] [--key K | --all] [--duration SECONDS] \
        [--media-manifest PATH] [--specs PATH [--allow-custom-specs]] [--json]

Exit 0 = within limits, 1 = violations, 2 = usage error or unknown platform,
format, limit key, duration or media record.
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

_TEXT_UNITS = ("characters", "count")
_MEDIA_UNITS = ("bytes", "seconds")
# A count record that a media manifest answers instead of a text file.
_FILE_COUNT_KEYS = frozenset({"album_items"})
_MANIFEST_FIELDS = ("width", "height", "bytes", "seconds")
_MEDIA_BOUNDS = (
    ("max_width", "width", "max"),
    ("max_height", "height", "max"),
    ("min_width", "width", "min"),
    ("min_height", "height", "min"),
)

# The key a format is named for. A format run checks only that key unless --key
# overrides it: a long-form description is not a 100-character title, and checking
# the whole merged scope would fail it on the title cap.
DEFAULT_KEY = {
    ("youtube", "long"): "description",
    ("youtube", "short"): "title",
    ("tiktok", "video"): "caption",
    ("tiktok", "carousel"): "title",
    ("telegram", "caption"): "caption",
    ("telegram", "post"): "post_text",
    ("telegram", "poll"): "poll_question",
    ("threads", "post"): "post_text",
}


@dataclass(frozen=True)
class Violation:
    limit_key: str
    actual: int
    maximum: int | None
    message: str
    minimum: int | None = None


def _platform_entry(specs: dict, platform: str) -> dict:
    entry = specs["platforms"].get(platform)
    if entry is None:
        raise UnknownLimit(platform, f"unknown platform: {platform!r}")
    return entry


def _format_body(entry: dict, platform: str, fmt: str) -> dict:
    body = entry.get("formats", {}).get(fmt)
    if body is None:
        raise UnknownLimit(fmt, f"unknown format {fmt!r} for platform {platform!r}")
    return body


def _scope_limits(specs: dict, platform: str, fmt: str | None) -> tuple[dict, str]:
    """Every limit for the scope, with format-level entries winning.

    Returns the merged mapping and the ``platform`` or ``platform/format`` name.
    """
    entry = _platform_entry(specs, platform)
    limits = dict(entry["limits"])
    where = platform
    if fmt is not None:
        limits.update(_format_body(entry, platform, fmt)["limits"])
        where = f"{platform}/{fmt}"
    return limits, where


def _text_limits(specs: dict, platform: str, fmt: str | None) -> dict[str, dict]:
    """Every text limit for the platform, with format-level entries winning."""
    limits, where = _scope_limits(specs, platform, fmt)
    merged = {
        key: body
        for key, body in limits.items()
        if body.get("unit", "characters") in _TEXT_UNITS
    }
    if not merged:
        raise UnknownLimit(
            platform, f"no text limits defined for {where}; refusing to pass"
        )
    return merged


def _check_text_limit(limit_key: str, body: dict, text: str, where: str) -> Violation | None:
    if body.get("unit", "characters") == "count":
        if limit_key != "hashtags":
            raise UnknownLimit(
                limit_key, f"count limit {limit_key!r} for {where} has no implementation"
            )
        actual, noun = len(_HASHTAG.findall(text)), "hashtags"
    else:
        counting = body.get("counting", "codepoints")
        counter = _COUNTERS.get(counting)
        if counter is None:
            raise UnknownLimit(
                limit_key,
                f"limit {limit_key!r} for {where} has unknown counting {counting!r}",
            )
        actual, noun = counter(text), "characters"
    maximum = body["value"]
    if actual > maximum:
        return Violation(
            limit_key=limit_key,
            actual=actual,
            maximum=maximum,
            message=f"{limit_key}: {actual} {noun} exceeds {maximum}",
        )
    return None


def check(
    specs: dict,
    platform: str,
    fmt: str | None,
    text: str,
    key: str | None = None,
    also_hashtags: bool = False,
) -> list[Violation]:
    """Return every text-limit violation for ``text``; empty list means pass.

    With ``key``, only that limit is checked; it must exist in the resolved
    scope, else :class:`UnknownLimit` (a typo never passes). ``also_hashtags``
    adds the scope's ``hashtags`` count to a named-key run, which is how the
    CLI checks a format's default key and its tag cap in one pass.
    """
    limits = _text_limits(specs, platform, fmt)
    where = f"{platform}/{fmt}" if fmt else platform
    if key is not None:
        if key not in limits:
            raise UnknownLimit(key, f"unknown limit {key!r} for {where}")
        selected = {key: limits[key]}
        if also_hashtags and key != "hashtags" and "hashtags" in limits:
            selected["hashtags"] = limits["hashtags"]
    else:
        selected = limits

    violations = []
    for limit_key, body in sorted(selected.items()):
        violation = _check_text_limit(limit_key, body, text, where)
        if violation is not None:
            violations.append(violation)
    return violations


def check_duration(
    specs: dict, platform: str, fmt: str | None, seconds: int
) -> list[Violation]:
    """Check ``video_seconds`` for the format, or the platform when no format.

    A format scope with no ``video_seconds`` record is an error: the platform
    record is not a substitute for the format the caller named.
    """
    entry = _platform_entry(specs, platform)
    if fmt is None:
        where = platform
        limits = entry["limits"]
    else:
        where = f"{platform}/{fmt}"
        limits = _format_body(entry, platform, fmt)["limits"]

    record = limits.get("video_seconds")
    if record is None or record.get("unit", "characters") != "seconds":
        raise UnknownLimit(
            "video_seconds",
            f"no duration record 'video_seconds' for {where}; refusing to pass",
        )
    maximum = record["value"]
    if seconds > maximum:
        return [
            Violation(
                limit_key="video_seconds",
                actual=seconds,
                maximum=maximum,
                message=f"video_seconds: {seconds} seconds exceeds {maximum}",
            )
        ]
    return []


def _read_manifest(path: Path) -> list[dict]:
    """Parse and shape-check a media manifest, returning its file records.

    Field types are checked here so the checks below can compare integers.
    A record without a ``ref`` is labelled by its index.
    """
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except OSError as exc:
        raise SpecError(f"cannot read media manifest {path}: {exc}") from exc
    except json.JSONDecodeError as exc:
        raise SpecError(f"invalid JSON in media manifest {path}: {exc}") from exc

    if not isinstance(data, dict):
        raise SpecError(f"media manifest {path}: root must be an object")
    files = data.get("files")
    if not isinstance(files, list):
        raise SpecError(f"media manifest {path}: 'files' must be an array")

    records = []
    for index, record in enumerate(files):
        if not isinstance(record, dict):
            raise SpecError(f"media manifest {path}: files[{index}] must be an object")
        ref = record.get("ref", f"files[{index}]")
        if not isinstance(ref, str):
            raise SpecError(f"media manifest {path}: files[{index}].ref must be a string")
        checked = {"ref": ref}
        for field in _MANIFEST_FIELDS:
            if field not in record:
                continue
            value = record[field]
            if (
                not isinstance(value, int)
                or isinstance(value, bool)
                or value < 0
                or (field in ("width", "height") and value < 1)
            ):
                raise SpecError(
                    f"media manifest {path}: files[{index}].{field} "
                    "must be a non-negative integer"
                )
            checked[field] = value
        records.append(checked)
    return records


def _check_manifest_field(
    files: list[dict],
    field: str,
    threshold: int,
    limit_key: str,
    where: str,
    noun: str,
    mode: str = "max",
) -> list[Violation]:
    present = [record for record in files if field in record]
    if not present:
        raise UnknownLimit(
            field,
            f"media manifest lacks {field!r} required by {limit_key!r} for {where}",
        )
    violations = []
    for record in present:
        actual = record[field]
        ref = record["ref"]
        if mode == "max" and actual > threshold:
            violations.append(
                Violation(
                    limit_key=limit_key,
                    actual=actual,
                    maximum=threshold,
                    message=f"{limit_key}: {actual} {noun} exceeds {threshold} ({ref})",
                )
            )
        elif mode == "min" and actual < threshold:
            violations.append(
                Violation(
                    limit_key=limit_key,
                    actual=actual,
                    maximum=None,
                    minimum=threshold,
                    message=f"{limit_key}: {actual} {noun} is below the minimum {threshold} ({ref})",
                )
            )
    return violations


def check_media(
    specs: dict, platform: str, fmt: str | None, files: list[dict]
) -> list[Violation]:
    """Check every media record in scope against the manifest's file records.

    Text and hashtag records are skipped: a manifest has no text to measure.
    A record that does apply but whose field is absent from the manifest raises
    :class:`UnknownLimit`, so an unchecked media cap is never a pass.
    """
    limits, where = _scope_limits(specs, platform, fmt)
    selected = {
        key: body
        for key, body in limits.items()
        if key in _FILE_COUNT_KEYS
        or body.get("unit", "characters") in _MEDIA_UNITS
        or "media" in body
    }
    if not selected:
        raise UnknownLimit(
            platform, f"no media limits defined for {where}; refusing to pass"
        )

    violations = []
    for limit_key in sorted(selected):
        body = selected[limit_key]
        media = body.get("media", {})

        if limit_key in _FILE_COUNT_KEYS:
            actual = len(files)
            maximum = body["value"]
            minimum = body.get("min")
            if actual > maximum:
                violations.append(
                    Violation(
                        limit_key=limit_key,
                        actual=actual,
                        maximum=maximum,
                        message=f"{limit_key}: {actual} files exceeds {maximum}",
                    )
                )
            if minimum is not None and actual < minimum:
                violations.append(
                    Violation(
                        limit_key=limit_key,
                        actual=actual,
                        maximum=None,
                        minimum=minimum,
                        message=f"{limit_key}: {actual} files is below the minimum {minimum}",
                    )
                )

        bytes_maximum = None
        if body.get("unit", "characters") == "bytes":
            bytes_maximum = body["value"]
        if "max_bytes" in media:
            bytes_maximum = (
                media["max_bytes"]
                if bytes_maximum is None
                else min(bytes_maximum, media["max_bytes"])
            )
        if bytes_maximum is not None:
            violations.extend(
                _check_manifest_field(
                    files, "bytes", bytes_maximum, limit_key, where, "bytes"
                )
            )

        if body.get("unit", "characters") == "seconds":
            violations.extend(
                _check_manifest_field(
                    files, "seconds", body["value"], limit_key, where, "seconds"
                )
            )

        for bound, field, mode in _MEDIA_BOUNDS:
            if bound not in media:
                continue
            violations.extend(
                _check_manifest_field(
                    files, field, media[bound], limit_key, where, field, mode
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
    parser.add_argument("--text-file", default=None, type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--key",
        default=None,
        help="check only this limit key (default: the key the format is named for)",
    )
    mode.add_argument(
        "--all",
        action="store_true",
        help="check every text/count limit in scope and report every violation",
    )
    parser.add_argument(
        "--duration",
        default=None,
        type=int,
        help="check the scope's video_seconds record against this many seconds",
    )
    parser.add_argument(
        "--media-manifest",
        default=None,
        type=Path,
        help="check media records against a JSON manifest of file records",
    )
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

    if args.text_file is None and args.duration is None and args.media_manifest is None:
        print(
            "error: pass --text-file, --duration or --media-manifest",
            file=sys.stderr,
        )
        return 2
    if args.all and args.text_file is None:
        print("error: --all requires --text-file", file=sys.stderr)
        return 2
    if args.key is not None and args.text_file is None:
        print("error: --key requires --text-file", file=sys.stderr)
        return 2
    if args.duration is not None and args.duration < 0:
        print("error: --duration must be zero or greater", file=sys.stderr)
        return 2

    resolved = (args.specs or DEFAULT_SPECS_PATH).resolve()
    if not args.allow_custom_specs and not resolved.is_relative_to(REPO_ROOT):
        print(
            f"error: specs file {resolved} is outside the repository {REPO_ROOT}; "
            "pass --allow-custom-specs to accept it",
            file=sys.stderr,
        )
        return 2
    print(f"specs: {resolved}", file=sys.stderr)

    key = args.key
    if args.text_file is not None and key is None and not args.all:
        key = DEFAULT_KEY.get((args.platform, args.format))

    try:
        specs = load(args.specs)
        text = _read_draft(args.text_file) if args.text_file is not None else None
        files = (
            _read_manifest(args.media_manifest)
            if args.media_manifest is not None
            else None
        )

        violations: list[Violation] = []
        if text is not None:
            if args.all:
                violations.extend(check(specs, args.platform, args.format, text))
            elif key is not None:
                violations.extend(
                    check(
                        specs,
                        args.platform,
                        args.format,
                        text,
                        key,
                        also_hashtags=args.key is None,
                    )
                )
            else:
                violations.extend(check(specs, args.platform, args.format, text))
        if args.duration is not None:
            violations.extend(
                check_duration(specs, args.platform, args.format, args.duration)
            )
        if files is not None:
            violations.extend(check_media(specs, args.platform, args.format, files))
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
                    **(
                        {"minimum": violation.minimum}
                        if violation.minimum is not None
                        else {}
                    ),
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
        if text is not None:
            checked = target if key in (None, args.format) else f"{target} {key}"
        elif args.duration is not None:
            checked = f"{target} video_seconds"
        elif args.media_manifest is not None:
            checked = f"{target} media"
        else:  # pragma: no cover - guarded by the usage checks above
            checked = target
        print(f"ok: {checked} within limits")

    return 1 if violations else 0


if __name__ == "__main__":
    sys.exit(main())
