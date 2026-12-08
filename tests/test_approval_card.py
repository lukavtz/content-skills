"""The filled approval card states the count the gate would actually report."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import check_post  # noqa: E402

CARD = ROOT / "skills" / "publishing-ops" / "references" / "approval-card.md"
FINAL_TEXT = "--- FINAL TEXT (exactly as it will publish) ---"
END_TEXT = "--- END TEXT ---"
STATED = re.compile(r"caption = (\d+)/1024 characters")


def _blocks(text: str) -> list[str]:
    """Each FINAL TEXT block, without the blank line that separates it from END TEXT."""
    blocks: list[str] = []
    pos = 0
    while (start := text.find(FINAL_TEXT, pos)) >= 0:
        start += len(FINAL_TEXT) + 1
        end = text.find(END_TEXT, start)
        assert end >= 0, "a FINAL TEXT block has no END TEXT marker"
        blocks.append(text[start:end].rstrip("\n") + "\n")
        pos = end + len(END_TEXT)
    return blocks


def test_filled_card_count_matches_the_gate(tmp_path: Path) -> None:
    text = CARD.read_text(encoding="utf-8")
    blocks = _blocks(text)
    template, filled = blocks[0], blocks[-1]
    assert "<" in template and "<" not in filled

    draft = tmp_path / "draft.txt"
    draft.write_text(filled + "\n", encoding="utf-8")  # the newline an editor adds
    counted = len(check_post._read_draft(draft))

    stated = STATED.search(text)
    assert stated is not None, "the card states no caption count"
    assert counted == int(stated.group(1)), f"card says {stated.group(1)}, the gate counts {counted}"
