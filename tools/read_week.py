#!/usr/bin/env python3
"""Read one week of metrics against the queue entry's ``asset_id``.

The queue entry records what was approved; the platform panel records what
happened. Nothing joined the two, so stage 7 restated the numbers by hand and
lost the link to the revision that earned them. This tool is that join: it
reads one account's closed-week export, validates it against
``data/metrics.schema.json``, resolves ``platform`` and ``format`` against
``data/platform-specs.json``, and prints one row per asset sorted by
``published_at``.

Each row carries exactly one gate flag, in this precedence:

- ``TOO_YOUNG``  — ``age_hours`` < 48
- ``LOW_SAMPLE`` — ``views`` < 100
- ``NO_BASELINE`` — no baseline asset with the same platform and format
- ``READY``      — none of the above

The tool never diagnoses. It prepares the intake; the cause belongs to the
operator and ``references/diagnosis-tree.md``.

Usage::

    python tools/read_week.py --metrics week.json [--baseline baseline.json] [--json]

The baseline is the same document shape: one account's prior posts. A matching
``platform``/``format`` pair is a baseline; matching is explicit, so an
unrelated format never makes a row ``READY``.

Exit 0 whenever the input documents parse and validate, flags included.
Exit 2 on unreadable, invalid, or unknown-platform/format input. Deterministic:
same documents produce the same bytes, with rows sorted by ``(published_at,
asset_id)``.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

try:  # imported as a package (tests) or executed as a script (docs)
    from .specs import SpecError, load as load_specs
except ImportError:  # pragma: no cover - script execution path
    from specs import SpecError, load as load_specs

REPO_ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = REPO_ROOT / "data" / "metrics.schema.json"

TOO_YOUNG_HOURS = 48
LOW_SAMPLE_VIEWS = 100
REQUIRED_FIELDS = ("asset_id", "platform", "format", "published_at", "age_hours", "views")
FLAGS = ("TOO_YOUNG", "LOW_SAMPLE", "NO_BASELINE", "READY")


class InputError(Exception):
    """The metrics or baseline document cannot be read or does not validate."""


@dataclass(frozen=True)
class Asset:
    """One validated asset row, with the fields the read needs."""

    data: dict
    asset_id: str
    platform: str
    format: str
    published_at: str
    published: datetime
    age_hours: int | float
    views: int

    @property
    def extras(self) -> dict:
        return {key: value for key, value in self.data.items() if key not in REQUIRED_FIELDS}


@dataclass(frozen=True)
class Row:
    asset: Asset
    flag: str


# --- schema validation (stdlib only; the shipped schema is the contract) ---


def _matches_type(value: object, expected: str) -> bool:
    if expected == "object":
        return isinstance(value, dict)
    if expected == "array":
        return isinstance(value, list)
    if expected == "string":
        return isinstance(value, str)
    if expected == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if expected == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if expected == "boolean":
        return isinstance(value, bool)
    if expected == "null":
        return value is None
    return True


def _resolve_ref(root: dict, ref: str) -> dict:
    if not ref.startswith("#/"):
        raise InputError(f"metrics schema uses an unsupported reference: {ref!r}")
    node: object = root
    for part in ref[2:].split("/"):
        part = part.replace("~1", "/").replace("~0", "~")
        if not isinstance(node, dict) or part not in node:
            raise InputError(f"metrics schema reference does not resolve: {ref!r}")
        node = node[part]
    if not isinstance(node, dict):
        raise InputError(f"metrics schema reference is not an object: {ref!r}")
    return node


def _parse_datetime(text: str) -> datetime:
    """Parse an ISO 8601 timestamp; a naive value is read as UTC."""
    candidate = text[:-1] + "+00:00" if text.endswith(("Z", "z")) else text
    try:
        parsed = datetime.fromisoformat(candidate)
    except ValueError as exc:
        raise InputError(f"published_at is not an ISO 8601 timestamp: {text!r}") from exc
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed.astimezone(timezone.utc)


def _validate(instance: object, schema: object, root: dict, path: str) -> list[str]:
    """Validate the JSON Schema subset used by ``data/metrics.schema.json``."""
    if not isinstance(schema, dict):
        return [f"{path}: schema node is not an object"]

    if "$ref" in schema:
        return _validate(instance, _resolve_ref(root, schema["$ref"]), root, path)

    errors: list[str] = []

    if "const" in schema and instance != schema["const"]:
        errors.append(f"{path}: must be {schema['const']!r}")
    if "enum" in schema and instance not in schema["enum"]:
        allowed = ", ".join(repr(value) for value in schema["enum"])
        errors.append(f"{path}: {instance!r} must be one of {allowed}")

    expected = schema.get("type")
    if expected is not None:
        choices = expected if isinstance(expected, list) else [expected]
        if not any(_matches_type(instance, choice) for choice in choices):
            wanted = " or ".join(choices)
            errors.append(f"{path}: expected {wanted}, got {type(instance).__name__}")
            return errors

    if isinstance(instance, dict):
        properties = schema.get("properties", {})
        for key in schema.get("required", []):
            if key not in instance:
                errors.append(f"{path}: missing required field {key!r}")
        additional = schema.get("additionalProperties", True)
        for key, value in instance.items():
            child_path = f"{path}.{key}"
            if key in properties:
                errors.extend(_validate(value, properties[key], root, child_path))
            elif additional is False:
                errors.append(f"{path}: unexpected field {key!r}")
            elif isinstance(additional, dict):
                errors.extend(_validate(value, additional, root, child_path))

    if isinstance(instance, list):
        minimum = schema.get("minItems")
        if minimum is not None and len(instance) < minimum:
            errors.append(f"{path}: needs at least {minimum} item(s)")
        item_schema = schema.get("items")
        if item_schema is not None:
            for index, item in enumerate(instance):
                errors.extend(_validate(item, item_schema, root, f"{path}[{index}]"))

    if isinstance(instance, str):
        minimum = schema.get("minLength")
        if minimum is not None and len(instance) < minimum:
            errors.append(f"{path}: must be at least {minimum} character(s)")
        pattern = schema.get("pattern")
        if pattern is not None and re.search(pattern, instance) is None:
            errors.append(f"{path}: does not match {pattern!r}")
        if schema.get("format") == "date-time":
            try:
                _parse_datetime(instance)
            except InputError:
                errors.append(f"{path}: is not an ISO 8601 date-time")

    if isinstance(instance, (int, float)) and not isinstance(instance, bool):
        minimum = schema.get("minimum")
        if minimum is not None and instance < minimum:
            errors.append(f"{path}: must be >= {minimum}")

    return errors


def load_schema() -> dict:
    try:
        return json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    except OSError as exc:
        raise InputError(f"cannot read metrics schema {SCHEMA_PATH}: {exc}") from exc
    except json.JSONDecodeError as exc:
        raise InputError(f"invalid JSON in metrics schema {SCHEMA_PATH}: {exc}") from exc


def validate_document(document: object, schema: dict) -> list[str]:
    """Return every schema finding for one parsed metrics document."""
    return _validate(document, schema, schema, "$")


def _load_document(path: Path, schema: dict, label: str) -> dict:
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        raise InputError(f"cannot read {label} file {path}: {exc}") from exc
    try:
        document = json.loads(text)
    except json.JSONDecodeError as exc:
        raise InputError(f"invalid JSON in {label} file {path}: {exc}") from exc
    findings = validate_document(document, schema)
    if findings:
        shown = "; ".join(findings[:5])
        more = "" if len(findings) <= 5 else f" (+{len(findings) - 5} more)"
        raise InputError(f"invalid {label} file {path}: {shown}{more}")
    return document


def _assets(document: dict) -> list[Asset]:
    return [_asset(raw) for raw in document["assets"]]


def _asset(raw: dict) -> Asset:
    return Asset(
        data=raw,
        asset_id=raw["asset_id"],
        platform=raw["platform"],
        format=raw["format"],
        published_at=raw["published_at"],
        published=_parse_datetime(raw["published_at"]),
        age_hours=raw["age_hours"],
        views=raw["views"],
    )


def _check_formats(assets: list[Asset], specs: dict, label: str) -> None:
    """A platform or format the specs do not define is bad input, not a guess."""
    for asset in assets:
        platform = specs.get("platforms", {}).get(asset.platform)
        if platform is None:
            raise InputError(
                f"{label}: asset {asset.asset_id!r} has unknown platform {asset.platform!r}"
            )
        if asset.format not in platform.get("formats", {}):
            raise InputError(
                f"{label}: asset {asset.asset_id!r} has unknown format {asset.format!r} "
                f"for platform {asset.platform!r}"
            )


def flag_for(asset: Asset, baseline_keys: set[tuple[str, str]]) -> str:
    """One gate flag, applied in the intake's order."""
    if asset.age_hours < TOO_YOUNG_HOURS:
        return "TOO_YOUNG"
    if asset.views < LOW_SAMPLE_VIEWS:
        return "LOW_SAMPLE"
    if (asset.platform, asset.format) not in baseline_keys:
        return "NO_BASELINE"
    return "READY"


def build_rows(assets: list[Asset], baselines: list[Asset]) -> list[Row]:
    baseline_keys = {(asset.platform, asset.format) for asset in baselines}
    rows = [Row(asset=asset, flag=flag_for(asset, baseline_keys)) for asset in assets]
    return sorted(rows, key=lambda row: (row.asset.published, row.asset.asset_id))


# --- output ---

_NUMERIC_COLUMNS = {"age_h", "views"}


def _number(value: int | float) -> str:
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)


def _cells(row: Row) -> dict[str, str]:
    asset = row.asset
    return {
        "asset_id": asset.asset_id,
        "platform": asset.platform,
        "format": asset.format,
        "published_at": asset.published_at,
        "age_h": _number(asset.age_hours),
        "views": str(asset.views),
        "flag": row.flag,
    }


def format_table(rows: list[Row]) -> str:
    """Fixed-column text table; every width is computed from this input only."""
    columns = ["asset_id", "platform", "format", "published_at", "age_h", "views", "flag"]
    cells = [_cells(row) for row in rows]
    widths = {
        column: max([len(column)] + [len(cell[column]) for cell in cells])
        for column in columns
    }

    def line(values: dict[str, str]) -> str:
        parts = []
        for column in columns:
            text = values[column]
            parts.append(text.rjust(widths[column]) if column in _NUMERIC_COLUMNS else text.ljust(widths[column]))
        return "  ".join(parts).rstrip()

    header = {column: column for column in columns}
    return "\n".join([line(header)] + [line(cell) for cell in cells])


def _json_asset(row: Row) -> dict:
    asset = row.asset
    ordered = {
        "asset_id": asset.asset_id,
        "platform": asset.platform,
        "format": asset.format,
        "published_at": asset.published_at,
        "age_hours": asset.age_hours,
        "views": asset.views,
        "flag": row.flag,
    }
    for key in sorted(asset.extras):
        ordered[key] = asset.extras[key]
    return ordered


def format_json(rows: list[Row]) -> str:
    payload = {"assets": [_json_asset(row) for row in rows]}
    return json.dumps(payload, indent=2, ensure_ascii=False)


# --- CLI ---


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Read one week of metrics by asset_id and print the intake gates."
    )
    parser.add_argument("--metrics", required=True, type=Path, help="closed-week metrics JSON")
    parser.add_argument("--baseline", default=None, type=Path, help="same shape, prior posts")
    parser.add_argument("--json", action="store_true", help="machine-readable result")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    try:
        schema = load_schema()
        specs = load_specs()
        week = _load_document(args.metrics, schema, "metrics")
        assets = _assets(week)
        _check_formats(assets, specs, "metrics")

        baselines: list[Asset] = []
        if args.baseline is not None:
            baseline_document = _load_document(args.baseline, schema, "baseline")
            baselines = _assets(baseline_document)
            _check_formats(baselines, specs, "baseline")
    except (InputError, SpecError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    rows = build_rows(assets, baselines)
    print(format_json(rows) if args.json else format_table(rows))
    return 0


if __name__ == "__main__":
    sys.exit(main())
