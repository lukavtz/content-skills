#!/usr/bin/env python3
"""Validate one canonical queue entry before it is handed to a platform.

A queue entry is the artifact that carries an approved asset: the exact text,
the media, the slot, the approval record and the check exits. The canonical
field set is defined once in ``data/queue-entry.schema.json`` and repeated in
``skills/publishing-ops/references/queue-entry.md``; this module enforces the
rules a JSON Schema cannot express -- that ``format`` names a format under the
entry's platform in ``data/platform-specs.json``, that every
``checks.limits[].key`` resolves through :func:`tools.specs.limit`, and that
``approvals.revision`` equals ``revision``.

The revision hash is the operator's: this module never computes it. It checks
only the shape (at least 8 hex characters) and that the two revision fields
agree, so the revision is not a machine claim about the bytes.

The checks are structural. A check that *ran and failed* is still a well-shaped
entry; :func:`failed_checks` reports those separately because
``tools/export_queue.py`` refuses to hand off a failed run, while a reader may
still want to inspect the entry.

Deterministic: the same entry and spec file produce the same findings; the tool
uses no network and reads no clock. ``scheduled_for``, ``at`` and ``ran_at``
are strings the operator writes.

Usage: ``python tools/check_queue.py --entry entry.yaml [--json]``
Exit: 0 valid, 1 invalid, 2 unreadable or bad YAML.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable

try:  # PyYAML is a dev/runtime dependency for queue files, unlike the stdlib tools.
    import yaml
except ImportError:  # pragma: no cover - exercised only in a stripped environment
    yaml = None

try:  # imported as a package (tests) or executed as a script (docs)
    from .specs import SpecError, UnknownLimit, load
    from .specs import limit as resolve_limit
except ImportError:  # pragma: no cover - script execution path
    from specs import SpecError, UnknownLimit, load  # type: ignore[no-redef]
    from specs import limit as resolve_limit  # type: ignore[no-redef]

PLATFORMS = ("telegram", "tiktok", "youtube", "threads")
VOICE_STATUSES = ("pass", "fail", "manual")
EXIT_CODES = (0, 1, 2)
REVISION = re.compile(r"^[0-9a-fA-F]{8,}$")

REQUIRED_FIELDS = (
    "asset_id",
    "platform",
    "format",
    "revision",
    "final_text",
    "media",
    "scheduled_for",
    "approvals",
    "checks",
    "rollback",
)
APPROVAL_FIELDS = ("account_id", "permalink", "channel", "words", "at", "revision")
LIMIT_FIELDS = ("key", "exit", "ran_at")
VOICE_FIELDS = ("status", "ran_at")
MEDIA_FIELDS = ("ref", "alt")


class EntryError(Exception):
    """The file cannot be read or does not hold a queue-entry mapping."""


@dataclass(frozen=True)
class Finding:
    """One reason the entry is not schedulable; ``code`` is stable for scripts."""

    code: str
    message: str


def _finding(code: str, message: str) -> Finding:
    return Finding(code=code, message=message)


def _unknown_fields(
    holder: dict[str, Any], allowed: Iterable[str], where: str, findings: list[Finding]
) -> None:
    for key in sorted(set(holder) - set(allowed)):
        findings.append(
            _finding("UNKNOWN_FIELD", f"{where}.{key} is not a canonical queue-entry field")
        )


def _string(
    holder: dict[str, Any],
    key: str,
    where: str,
    findings: list[Finding],
    *,
    allow_blank: bool = False,
) -> str | None:
    """Record a missing, non-string, or blank field; return it when usable."""
    if key not in holder or holder[key] is None:
        findings.append(_finding("MISSING_FIELD", f"{where}.{key} is required"))
        return None
    value = holder[key]
    if not isinstance(value, str):
        findings.append(_finding("WRONG_TYPE", f"{where}.{key} must be a string"))
        return None
    if not allow_blank and not value.strip():
        findings.append(_finding("MISSING_FIELD", f"{where}.{key} must not be blank"))
        return None
    return value


def _mapping(
    holder: dict[str, Any], key: str, where: str, findings: list[Finding]
) -> dict[str, Any] | None:
    if key not in holder or holder[key] is None:
        findings.append(_finding("MISSING_FIELD", f"{where}.{key} is required"))
        return None
    value = holder[key]
    if not isinstance(value, dict):
        findings.append(_finding("WRONG_TYPE", f"{where}.{key} must be an object"))
        return None
    return value


def load_entry(path: Path) -> dict[str, Any]:
    """Parse one canonical queue entry; raise :class:`EntryError` when unusable.

    The canonical entry is the mapping itself. A ``queue_entry:`` wrapper is not
    unwrapped: it is an unknown field, so a stale two-level entry fails loudly.
    """
    if yaml is None:  # pragma: no cover - dependency is present in the pack env
        raise EntryError("PyYAML is required to read a queue entry: pip install pyyaml")
    try:
        text = Path(path).read_text(encoding="utf-8")
    except OSError as exc:
        raise EntryError(f"cannot read entry {path}: {exc}") from exc
    except UnicodeDecodeError as exc:
        raise EntryError(f"entry {path} is not UTF-8: {exc}") from exc
    try:
        data = yaml.safe_load(text)
    except yaml.YAMLError as exc:  # type: ignore[union-attr]
        detail = str(exc).splitlines()[0] if str(exc).splitlines() else str(exc)
        raise EntryError(f"entry does not parse as YAML: {detail}") from exc
    if not isinstance(data, dict):
        raise EntryError("entry is not a YAML mapping")
    return data


def _media(entry: dict[str, Any], findings: list[Finding]) -> None:
    if "media" not in entry or entry["media"] is None:
        findings.append(_finding("MISSING_FIELD", "entry.media is required (use [] for none)"))
        return
    media = entry["media"]
    if not isinstance(media, list):
        findings.append(_finding("WRONG_TYPE", "entry.media must be a list"))
        return
    for index, item in enumerate(media):
        where = f"media[{index}]"
        if not isinstance(item, dict):
            findings.append(_finding("WRONG_TYPE", f"{where} must be an object"))
            continue
        _unknown_fields(item, MEDIA_FIELDS, where, findings)
        _string(item, "ref", where, findings)
        _string(item, "alt", where, findings, allow_blank=True)


def _approvals(entry: dict[str, Any], revision: str | None, findings: list[Finding]) -> None:
    approvals = _mapping(entry, "approvals", "entry", findings)
    if approvals is None:
        return
    _unknown_fields(approvals, APPROVAL_FIELDS, "approvals", findings)
    for field in APPROVAL_FIELDS:
        _string(approvals, field, "approvals", findings)
    approved_revision = approvals.get("revision")
    if (
        revision is not None
        and isinstance(approved_revision, str)
        and approved_revision.strip()
        and approved_revision != revision
    ):
        findings.append(
            _finding(
                "REVISION_MISMATCH",
                f"approvals.revision {approved_revision!r} does not equal revision {revision!r}",
            )
        )


def _limits(
    checks: dict[str, Any],
    platform: str | None,
    fmt: str | None,
    scope_ok: bool,
    specs: dict[str, Any],
    findings: list[Finding],
) -> None:
    if "limits" not in checks or checks["limits"] is None:
        findings.append(_finding("MISSING_FIELD", "checks.limits is required"))
        return
    limits = checks["limits"]
    if not isinstance(limits, list):
        findings.append(
            _finding("WRONG_TYPE", "checks.limits must be a list, one record per cap checked")
        )
        return
    if not limits:
        findings.append(
            _finding(
                "EMPTY_LIMITS",
                "checks.limits must contain at least one record; a list is how a "
                "multi-cap asset records every run",
            )
        )
        return

    for index, record in enumerate(limits):
        where = f"checks.limits[{index}]"
        if not isinstance(record, dict):
            findings.append(_finding("WRONG_TYPE", f"{where} must be an object"))
            continue
        _unknown_fields(record, LIMIT_FIELDS, where, findings)
        key = _string(record, "key", where, findings)
        exit_code = record.get("exit")
        if "exit" not in record or exit_code is None:
            findings.append(_finding("MISSING_FIELD", f"{where}.exit is required"))
        elif isinstance(exit_code, bool) or not isinstance(exit_code, int):
            findings.append(_finding("WRONG_TYPE", f"{where}.exit must be an integer"))
        elif exit_code not in EXIT_CODES:
            findings.append(
                _finding("BAD_EXIT_CODE", f"{where}.exit {exit_code!r} must be 0, 1, or 2")
            )
        _string(record, "ran_at", where, findings)

        if scope_ok and key is not None and platform is not None and fmt is not None:
            try:
                resolve_limit(specs, platform, key, fmt)
            except UnknownLimit as exc:
                findings.append(_finding("UNKNOWN_LIMIT_KEY", str(exc)))


def _voice(checks: dict[str, Any], findings: list[Finding]) -> None:
    voice = _mapping(checks, "voice", "checks", findings)
    if voice is None:
        return
    _unknown_fields(voice, VOICE_FIELDS, "checks.voice", findings)
    status = _string(voice, "status", "checks.voice", findings)
    if status is not None and status not in VOICE_STATUSES:
        findings.append(
            _finding(
                "BAD_STATUS",
                f"checks.voice.status {status!r} must be one of {', '.join(VOICE_STATUSES)}",
            )
        )
    _string(voice, "ran_at", "checks.voice", findings)


def validate_entry(entry: dict[str, Any], specs: dict[str, Any]) -> list[Finding]:
    """Every structural finding for one parsed entry; empty means usable."""
    findings: list[Finding] = []
    _unknown_fields(entry, REQUIRED_FIELDS, "entry", findings)

    _string(entry, "asset_id", "entry", findings)
    platform = _string(entry, "platform", "entry", findings)
    if platform is not None and platform not in PLATFORMS:
        findings.append(
            _finding(
                "UNKNOWN_PLATFORM",
                f"entry.platform {platform!r} must be one of {', '.join(PLATFORMS)}",
            )
        )
        platform = None

    fmt = _string(entry, "format", "entry", findings)
    scope_ok = platform is not None and fmt is not None
    if scope_ok and platform is not None and fmt is not None:
        formats = specs["platforms"][platform].get("formats", {})
        if fmt not in formats:
            findings.append(
                _finding(
                    "UNKNOWN_FORMAT",
                    f"format {fmt!r} is not defined for platform {platform!r} in "
                    "data/platform-specs.json",
                )
            )
            scope_ok = False

    revision = _string(entry, "revision", "entry", findings)
    if revision is not None and revision.strip() and not REVISION.fullmatch(revision):
        findings.append(
            _finding(
                "BAD_REVISION",
                f"entry.revision {revision!r} must be at least 8 hex characters; "
                "the hash is the operator's",
            )
        )

    _string(entry, "final_text", "entry", findings, allow_blank=True)
    _string(entry, "scheduled_for", "entry", findings)
    _media(entry, findings)
    _approvals(entry, revision, findings)

    checks = _mapping(entry, "checks", "entry", findings)
    if checks is not None:
        _unknown_fields(checks, ("limits", "voice"), "checks", findings)
        _limits(checks, platform, fmt, scope_ok, specs, findings)
        _voice(checks, findings)

    _string(entry, "rollback", "entry", findings)
    return findings


def failed_checks(entry: dict[str, Any]) -> list[Finding]:
    """Findings for checks that ran and did not pass -- the handoff gate.

    This is separate from :func:`validate_entry`: a failed limit run or voice
    report does not make the entry malformed, but it must stop the export.
    """
    findings: list[Finding] = []
    checks = entry.get("checks")
    if not isinstance(checks, dict):
        return findings

    limits = checks.get("limits")
    if isinstance(limits, list):
        for index, record in enumerate(limits):
            if not isinstance(record, dict):
                continue
            exit_code = record.get("exit")
            if isinstance(exit_code, int) and not isinstance(exit_code, bool) and exit_code != 0:
                scope = record.get("key") or f"record {index + 1}"
                findings.append(
                    _finding(
                        "CHECK_FAILED",
                        f"limits check {scope} exited {exit_code}; re-run and fix before export",
                    )
                )

    voice = checks.get("voice")
    if isinstance(voice, dict) and voice.get("status") == "fail":
        findings.append(
            _finding(
                "VOICE_FAILED",
                "voice check status is fail; re-run and fix before export",
            )
        )
    return findings


def inspect(
    path: Path, specs: dict[str, Any] | None = None
) -> tuple[dict[str, Any] | None, list[Finding]]:
    """Load and validate one entry, returning ``(entry, findings)``.

    A load failure is reported as ``ENTRY_ERROR`` so callers have one shape.
    """
    try:
        entry = load_entry(path)
    except EntryError as exc:
        return None, [_finding("ENTRY_ERROR", str(exc))]
    if specs is None:
        try:
            specs = load()
        except SpecError as exc:
            return None, [_finding("ENTRY_ERROR", f"cannot read platform specs: {exc}")]
    return entry, validate_entry(entry, specs)


def check_file(path: Path) -> list[Finding]:
    return inspect(path)[1]


def emit_findings(findings: Iterable[Finding], as_json: bool) -> None:
    """Print findings in the one format both queue tools use."""
    findings = list(findings)
    if as_json:
        payload = {
            "ok": not findings,
            "findings": [{"code": f.code, "message": f.message} for f in findings],
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return
    for finding in findings:
        print(f"{finding.code}: {finding.message}")


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--entry", required=True, type=Path, help="queue entry YAML")
    parser.add_argument("--json", action="store_true", help="machine-readable findings")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    entry, findings = inspect(args.entry)
    if entry is None:
        emit_findings(findings, args.json)
        return 2
    if findings:
        emit_findings(findings, args.json)
        return 1
    if args.json:
        print(
            json.dumps(
                {
                    "ok": True,
                    "asset_id": entry.get("asset_id"),
                    "platform": entry.get("platform"),
                    "findings": [],
                },
                ensure_ascii=False,
                indent=2,
            )
        )
    else:
        print(f"ok: {args.entry} ({entry.get('asset_id')} on {entry.get('platform')})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
