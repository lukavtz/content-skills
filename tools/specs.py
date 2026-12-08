"""Loader and validator for ``data/platform-specs.json``.

The spec file is the single source of hard platform limits. This module is
deliberately strict about shape: a limit that cannot be resolved must raise,
never silently pass a draft.
"""

from __future__ import annotations

import json
from pathlib import Path

DEFAULT_SPECS_PATH = Path(__file__).resolve().parents[1] / "data" / "platform-specs.json"

_UNITS = {"characters", "bytes", "seconds", "count"}
_COUNTINGS = {"codepoints", "utf16", "utf8"}
_MEDIA_KEYS = {"max_bytes", "min_width", "max_width", "min_height", "max_height"}


class SpecError(Exception):
    """The spec file is unreadable or does not have the documented shape."""


class UnknownLimit(SpecError):
    """A platform, format, or limit key that the spec file does not define."""

    def __init__(self, key: str, detail: str | None = None) -> None:
        self.key = key
        super().__init__(detail or f"unknown limit reference: {key!r}")


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise SpecError(message)


def _check_limit(key: str, entry: object, where: str) -> None:
    _require(isinstance(entry, dict), f"{where}.{key}: limit must be an object")
    value = entry.get("value")
    _require(
        isinstance(value, int) and not isinstance(value, bool) and value > 0,
        f"{where}.{key}: value must be a positive integer",
    )
    unit = entry.get("unit", "characters")
    _require(isinstance(unit, str) and unit in _UNITS, f"{where}.{key}: bad unit {unit!r}")
    counting = entry.get("counting", "codepoints")
    _require(
        isinstance(counting, str) and counting in _COUNTINGS,
        f"{where}.{key}: bad counting {counting!r}",
    )
    minimum = entry.get("min")
    if minimum is not None:
        _require(
            isinstance(minimum, int) and not isinstance(minimum, bool) and minimum >= 0,
            f"{where}.{key}: min must be a non-negative integer",
        )
        _require(minimum <= value, f"{where}.{key}: min must not exceed value")
    media = entry.get("media")
    if media is not None:
        _require(isinstance(media, dict) and media, f"{where}.{key}: media must be an object")
        for media_key, media_value in media.items():
            _require(
                media_key in _MEDIA_KEYS,
                f"{where}.{key}.media: unexpected key {media_key!r}",
            )
            _require(
                isinstance(media_value, int)
                and not isinstance(media_value, bool)
                and media_value > 0,
                f"{where}.{key}.media.{media_key}: must be a positive integer",
            )
        for low, high in (("min_width", "max_width"), ("min_height", "max_height")):
            if low in media and high in media:
                _require(
                    media[low] <= media[high],
                    f"{where}.{key}.media: {low} must not exceed {high}",
                )


def _check_limits(limits: object, where: str) -> None:
    _require(isinstance(limits, dict) and limits, f"{where}: limits must be a non-empty object")
    for key, entry in limits.items():
        _check_limit(key, entry, where)


def load(path: Path | None = None) -> dict:
    """Parse the spec file, raising :class:`SpecError` on any shape break."""
    target = Path(path) if path is not None else DEFAULT_SPECS_PATH
    try:
        raw = target.read_text(encoding="utf-8")
        specs = json.loads(raw)
    except OSError as exc:
        raise SpecError(f"cannot read specs file {target}: {exc}") from exc
    except json.JSONDecodeError as exc:
        raise SpecError(f"invalid JSON in {target}: {exc}") from exc

    _require(isinstance(specs, dict), "spec file root must be an object")
    _require(specs.get("schema_version") == 1, "schema_version must be 1")
    platforms_raw = specs.get("platforms")
    _require(
        isinstance(platforms_raw, dict) and platforms_raw,
        "platforms must be a non-empty object",
    )
    for name, platform in platforms_raw.items():
        _require(isinstance(platform, dict), f"platforms.{name} must be an object")
        _check_limits(platform.get("limits"), f"platforms.{name}.limits")
        formats = platform.get("formats", {})
        _require(isinstance(formats, dict), f"platforms.{name}.formats must be an object")
        for fmt, body in formats.items():
            _require(
                isinstance(body, dict), f"platforms.{name}.formats.{fmt} must be an object"
            )
            _check_limits(body.get("limits"), f"platforms.{name}.formats.{fmt}.limits")
    return specs


def platforms(specs: dict) -> list[str]:
    """Platform keys in sorted order (deterministic regardless of file order)."""
    return sorted(specs["platforms"])


def limit(specs: dict, platform: str, key: str, fmt: str | None = None) -> dict:
    """Resolve one limit entry; a format-level entry wins over the platform one.

    Raises :class:`UnknownLimit` for an unknown platform, format, or key.
    """
    entry = specs["platforms"].get(platform)
    if entry is None:
        raise UnknownLimit(platform, f"unknown platform: {platform!r}")

    if fmt is not None:
        body = entry.get("formats", {}).get(fmt)
        if body is None:
            raise UnknownLimit(fmt, f"unknown format {fmt!r} for platform {platform!r}")
        if key in body["limits"]:
            return body["limits"][key]

    if key in entry["limits"]:
        return entry["limits"][key]

    where = f"{platform}/{fmt}" if fmt else platform
    raise UnknownLimit(key, f"unknown limit {key!r} for {where}")
