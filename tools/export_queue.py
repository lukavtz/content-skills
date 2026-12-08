#!/usr/bin/env python3
"""Turn an approved queue entry into one paste checklist per platform.

This is a handoff, not an autopublisher. It reads a queue entry that
``tools/check_queue.py`` already accepts, refuses entries whose recorded checks
did not pass, and writes a Markdown checklist an operator can follow by hand.
It opens no network connection, reads no credentials, and posts nothing.

Usage: ``python tools/export_queue.py --entry entry.yaml --out DIR [--json]``
Exit: 0 exported, 2 invalid entry, failed check, or unwritable output.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

try:  # imported as a package (tests) or executed as a script (docs)
    from .check_queue import (
        Finding,
        emit_findings,
        failed_checks,
        inspect,
    )
except ImportError:  # pragma: no cover - script execution path
    from check_queue import (  # type: ignore[no-redef]
        Finding,
        emit_findings,
        failed_checks,
        inspect,
    )

HASHTAG = re.compile(r"(?<![\w#])#\w+")
# The two video platforms need fields the pack's queue entry does not model yet.
# Naming them as UNSET is the difference between a checklist and a memory test.
UNMODELLED_PLATFORMS = ("youtube", "tiktok")
UNSET_FIELDS = "UNSET: privacy, category, madeForKids"


def _payload_sections(entry: dict[str, Any]) -> list[tuple[str, str]]:
    """The platform's text field for the canonical single ``final_text``."""
    platform = entry["platform"]
    fmt = entry["format"]
    text = entry["final_text"]

    if platform == "youtube":
        return [("Title", text)] if fmt == "short" else [("Description", text)]

    if platform == "tiktok":
        return [("Caption", text)] if fmt == "video" else [("Description", text)]

    if platform == "telegram":
        label = "Caption" if fmt == "caption" else "Post text"
        return [(label, text)]

    if platform == "threads":
        return [("Post text", text)]

    return [("Caption", text)]


def _text_block(label: str, text: str) -> str:
    """Exact text between markers, adding only the newline the file needs."""
    body = text if text.endswith("\n") else text + "\n"
    return (
        f"--- {label.upper()} (exactly as it will publish) ---\n"
        f"{body}"
        f"--- END {label.upper()} ---"
    )


def _media_lines(entry: dict[str, Any]) -> list[str]:
    if not entry["media"]:
        return ["- [ ] none"]
    lines: list[str] = []
    for item in entry["media"]:
        ref = item["ref"]
        alt = item.get("alt") or "NONE"
        lines.append(f'- [ ] `{ref}` — alt: "{alt}"')
    return lines


def _hashtags(texts: list[str]) -> list[str]:
    tags: list[str] = []
    for text in texts:
        tags.extend(HASHTAG.findall(text))
    if not tags:
        return ["- none"]
    return [f"- `{tag}`" for tag in tags]


def render_entry(entry: dict[str, Any]) -> str:
    """The complete Markdown checklist for one entry; deterministic in its input."""
    platform = entry["platform"]
    sections = _payload_sections(entry)

    parts: list[str] = [
        f"# Paste checklist: {platform} / {entry['asset_id']}",
        "\n".join(
            [
                f"- [ ] Platform: `{platform}`",
                f"- [ ] Format: `{entry['format']}`",
                f"- [ ] Scheduled: `{entry['scheduled_for']}`",
                f"- [ ] Revision: `{entry['revision']}`",
                f"- [ ] Asset: `{entry['asset_id']}`",
            ]
        ),
    ]

    for label, text in sections:
        parts.append(f"## {label}\n\n{_text_block(label, text)}")

    parts.append("## Media\n\n" + "\n".join(_media_lines(entry)))
    parts.append(
        "## Hashtags\n\n"
        + "\n".join(_hashtags([text for _, text in sections]))
    )

    if platform in UNMODELLED_PLATFORMS:
        parts.append(
            "## Publish fields the pack does not model\n\n"
            f"{UNSET_FIELDS}\n\n"
            "- [ ] Set each one above in the platform's upload form before scheduling."
        )

    parts.append(
        "## Handoff\n\n"
        "- [ ] Paste the text between the markers, without the markers.\n"
        "- [ ] Attach the media refs above; do not substitute a file.\n"
        "- [ ] Schedule at the time above; an approval does not move with the slot.\n"
        "- [ ] Post by hand. This checklist does not publish anything."
    )

    return "\n\n".join(parts) + "\n"


def export(entry_path: Path, out_dir: Path) -> tuple[list[Finding], list[Path]]:
    """Validate, gate on check results, then write; nothing is written on refusal."""
    entry, findings = inspect(entry_path)
    if findings or entry is None:
        return findings, []

    refusals = failed_checks(entry)
    if refusals:
        return refusals, []

    target = out_dir / f"{entry['platform']}.md"
    content = render_entry(entry)
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        with target.open("w", encoding="utf-8", newline="\n") as handle:
            handle.write(content)
    except OSError as exc:
        return [Finding("EXPORT_ERROR", f"cannot write {target}: {exc}")], []

    return [], [target]


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--entry", required=True, type=Path, help="queue entry YAML")
    parser.add_argument("--out", required=True, type=Path, help="directory for the checklist")
    parser.add_argument("--json", action="store_true", help="machine-readable result")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    findings, files = export(args.entry, args.out)
    if findings:
        # Same codes, messages and rendering as tools/check_queue.py.
        emit_findings(findings, args.json)
        return 2

    if args.json:
        print(
            json.dumps(
                {
                    "ok": True,
                    "files": [str(path) for path in files],
                },
                ensure_ascii=False,
                indent=2,
            )
        )
    else:
        for path in files:
            print(f"exported: {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
