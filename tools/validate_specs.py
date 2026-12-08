#!/usr/bin/env python3
"""Validate ``data/platform-specs.json`` against ``data/platform-specs.schema.json``.

The schema is JSON Schema, and CI runs in an environment with no third-party
validator, so the rules are transcribed here by the field they constrain:
required keys, closed objects, positive integer values, the unit and counting
enums, the source pattern, the date format, the ``min`` lower bound, the nested
``media`` block, and the ranking-signal enums. A limit that loses its ``source``
is exactly the failure this exists to catch: prose that rots is invisible, a
record without provenance is a number nobody can re-check.

Usage::

    python tools/validate_specs.py [PATH]

Exit 0 = valid, 1 = findings, 2 = unreadable or unparsable file.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

DEFAULT_PATH = Path(__file__).resolve().parents[1] / "data" / "platform-specs.json"

UNITS = {"characters", "bytes", "seconds", "count"}
COUNTINGS = {"codepoints", "utf16", "utf8"}
WEIGHTS = {"primary", "strong", "moderate", "weak", "negative"}
EVIDENCE = {"documented", "practitioner"}
SOURCE = re.compile(r"^(https?://\S+|docs/research/[a-z0-9-]+\.md#[a-z0-9-]+)$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

PLATFORM_KEYS = {"display_name", "limits", "formats", "ranking_signals"}
LIMIT_KEYS = {"value", "min", "unit", "counting", "source", "verified", "note", "media"}
MEDIA_KEYS = {"max_bytes", "min_width", "max_width", "min_height", "max_height"}
FORMAT_KEYS = {"limits", "notes"}
SIGNAL_KEYS = {"signal", "weight", "source", "evidence"}


def _extra(obj: dict, allowed: set[str]) -> list[str]:
    return sorted(set(obj) - allowed)


def _check_media(media: object, where: str, add) -> None:
    if not isinstance(media, dict) or not media:
        add(where, "must be a non-empty object")
        return
    for key in _extra(media, MEDIA_KEYS):
        add(f"{where}.{key}", "unexpected key")
    for key in sorted(media):
        if key not in MEDIA_KEYS:
            continue
        value = media[key]
        if not isinstance(value, int) or isinstance(value, bool) or value < 1:
            add(f"{where}.{key}", "must be a positive integer")
    for low, high in (("min_width", "max_width"), ("min_height", "max_height")):
        if low in media and high in media:
            low_value, high_value = media[low], media[high]
            if (
                isinstance(low_value, int)
                and isinstance(high_value, int)
                and not isinstance(low_value, bool)
                and not isinstance(high_value, bool)
                and low_value > high_value
            ):
                add(where, f"{low} must not exceed {high}")


def _check_limit(entry: object, where: str, add) -> None:
    if not isinstance(entry, dict):
        add(where, "limit must be an object")
        return
    for key in _extra(entry, LIMIT_KEYS):
        add(f"{where}.{key}", "unexpected key")
    for key in ("value", "source", "verified"):
        if key not in entry:
            add(where, f"missing required key {key!r}")
    value = entry.get("value")
    if "value" in entry and (
        not isinstance(value, int) or isinstance(value, bool) or value < 1
    ):
        add(f"{where}.value", "must be a positive integer")
    unit = entry.get("unit", "characters")
    if not isinstance(unit, str) or unit not in UNITS:
        add(f"{where}.unit", f"must be one of {sorted(UNITS)}, got {unit!r}")
    counting = entry.get("counting", "codepoints")
    if not isinstance(counting, str) or counting not in COUNTINGS:
        add(f"{where}.counting", f"must be one of {sorted(COUNTINGS)}, got {counting!r}")
    source = entry.get("source")
    if "source" in entry:
        if not isinstance(source, list) or not source:
            add(f"{where}.source", "must be a non-empty array")
        else:
            for i, url in enumerate(source):
                if not isinstance(url, str) or not SOURCE.match(url):
                    add(f"{where}.source[{i}]", f"bad source {url!r}")
    verified = entry.get("verified")
    if "verified" in entry and (not isinstance(verified, str) or not DATE.match(verified)):
        add(f"{where}.verified", f"must be a YYYY-MM-DD date, got {verified!r}")
    note = entry.get("note")
    if note is not None and not isinstance(note, str):
        add(f"{where}.note", "must be a string")
    minimum = entry.get("min")
    if "min" in entry and (
        not isinstance(minimum, int) or isinstance(minimum, bool) or minimum < 0
    ):
        add(f"{where}.min", "must be a non-negative integer")
    elif (
        isinstance(minimum, int)
        and not isinstance(minimum, bool)
        and isinstance(value, int)
        and not isinstance(value, bool)
        and minimum > value
    ):
        add(f"{where}.min", "must not exceed value")
    media = entry.get("media")
    if media is not None:
        _check_media(media, f"{where}.media", add)


def _check_limits(limits: object, where: str, add) -> None:
    if not isinstance(limits, dict) or not limits:
        add(where, "must be a non-empty object")
        return
    for key in sorted(limits):
        _check_limit(limits[key], f"{where}.{key}", add)


def _check_signal(signal: object, where: str, add) -> None:
    if not isinstance(signal, dict):
        add(where, "must be an object")
        return
    for key in _extra(signal, SIGNAL_KEYS):
        add(f"{where}.{key}", "unexpected key")
    for key in ("signal", "weight", "source"):
        if key not in signal:
            add(where, f"missing required key {key!r}")
    name = signal.get("signal")
    if "signal" in signal and (not isinstance(name, str) or not name.strip()):
        add(f"{where}.signal", "must be a non-empty string")
    weight = signal.get("weight")
    if "weight" in signal and weight not in WEIGHTS:
        add(f"{where}.weight", f"must be one of {sorted(WEIGHTS)}, got {weight!r}")
    evidence = signal.get("evidence")
    if evidence is not None and evidence not in EVIDENCE:
        add(f"{where}.evidence", f"must be one of {sorted(EVIDENCE)}, got {evidence!r}")
    if "source" in signal:
        source = signal["source"]
        if not isinstance(source, list) or not source:
            add(f"{where}.source", "must be a non-empty array")
        else:
            for i, url in enumerate(source):
                if not isinstance(url, str) or not SOURCE.match(url):
                    add(f"{where}.source[{i}]", f"bad source {url!r}")


def validate(specs: object) -> list[str]:
    """All findings for one parsed spec document; empty list means valid."""
    findings: list[str] = []

    def add(path: str, message: str) -> None:
        findings.append(f"{path}: {message}")

    if not isinstance(specs, dict):
        return ["root: must be an object"]
    for key in _extra(specs, {"schema_version", "updated", "platforms"}):
        add(key, "unexpected root key")
    for key in ("schema_version", "updated", "platforms"):
        if key not in specs:
            add("root", f"missing required key {key!r}")

    if "schema_version" in specs and specs["schema_version"] != 1:
        add("schema_version", "must be 1")
    updated = specs.get("updated")
    if "updated" in specs and (not isinstance(updated, str) or not DATE.match(updated)):
        add("updated", f"must be a YYYY-MM-DD date, got {updated!r}")

    platforms = specs.get("platforms")
    if "platforms" in specs:
        if not isinstance(platforms, dict) or not platforms:
            add("platforms", "must be a non-empty object")
            platforms = {}
    else:
        platforms = {}

    for name in sorted(platforms):
        body = platforms[name]
        where = f"platforms.{name}"
        if not isinstance(body, dict):
            add(where, "must be an object")
            continue
        for key in _extra(body, PLATFORM_KEYS):
            add(f"{where}.{key}", "unexpected key")
        for key in ("display_name", "limits", "formats"):
            if key not in body:
                add(where, f"missing required key {key!r}")
        display = body.get("display_name")
        if "display_name" in body and (not isinstance(display, str) or not display.strip()):
            add(f"{where}.display_name", "must be a non-empty string")
        if "limits" in body:
            _check_limits(body["limits"], f"{where}.limits", add)
        formats = body.get("formats")
        if "formats" in body:
            if not isinstance(formats, dict) or not formats:
                add(f"{where}.formats", "must be a non-empty object")
                formats = {}
            for fmt in sorted(formats):
                fmt_body = formats[fmt]
                fmt_where = f"{where}.formats.{fmt}"
                if not isinstance(fmt_body, dict):
                    add(fmt_where, "must be an object")
                    continue
                for key in _extra(fmt_body, FORMAT_KEYS):
                    add(f"{fmt_where}.{key}", "unexpected key")
                if "limits" not in fmt_body:
                    add(fmt_where, "missing required key 'limits'")
                else:
                    _check_limits(fmt_body["limits"], f"{fmt_where}.limits", add)
                notes = fmt_body.get("notes")
                if notes is not None and not isinstance(notes, str):
                    add(f"{fmt_where}.notes", "must be a string")
        signals = body.get("ranking_signals")
        if signals is not None:
            if not isinstance(signals, list):
                add(f"{where}.ranking_signals", "must be an array")
            else:
                for i, signal in enumerate(signals):
                    _check_signal(signal, f"{where}.ranking_signals[{i}]", add)

    return findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate data/platform-specs.json.")
    parser.add_argument("path", nargs="?", default=DEFAULT_PATH, type=Path)
    args = parser.parse_args(argv)

    try:
        specs = json.loads(args.path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError) as exc:
        print(f"error: cannot read {args.path}: {exc}", file=sys.stderr)
        return 2
    except json.JSONDecodeError as exc:
        print(f"error: invalid JSON in {args.path}: {exc}", file=sys.stderr)
        return 2

    findings = validate(specs)
    for finding in findings:
        print(finding)
    if not findings:
        print(f"ok: {args.path} is valid")
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
