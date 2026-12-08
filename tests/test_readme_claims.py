"""Pin the hand-typed test count in README.md to what pytest actually collects.

``README.md`` quotes the suite size in English and Russian. The number is prose,
so nothing fails when a test is added and the sentence is not updated. This test
re-runs collection (which does not execute tests) and compares every stated count.
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
SPECS = ROOT / "data" / "platform-specs.json"
COLLECT = ["uv", "run", "python", "-m", "pytest", "--collect-only", "-q"]

# "147 tests", "147 тестов", "147 теста" - the noun must follow the integer.
STATED_COUNT = re.compile(r"\b(\d+)\s+(?:tests?\b|тест\w*)", re.IGNORECASE)
# pytest's own summary, when `-q` is not doubled by `addopts`.
TOTAL = re.compile(r"(\d+)\s+tests?\s+collected", re.IGNORECASE)
# With `addopts = "-q"` and an explicit `-q`, pytest runs at `-qq` and omits the
# total, printing one "tests/test_foo.py: 12" line per file instead.
PER_FILE = re.compile(r"^\S+\.py:\s*(\d+)$")
# "25 recorded platform limits", "All 25 hard limits", "25 записанных лимитов".
LIMIT_COUNT = re.compile(
    r"\b(\d+)\s+(?:recorded\s+)?(?:platform|hard)\s+limits"
    r"|\b(\d+)\s+(?:записанных|жёстких)\s+лимит\w*",
    re.IGNORECASE,
)


def collected_total() -> tuple[int, str]:
    """Return (total, raw output tail) for a collection-only pytest run."""
    result = subprocess.run(
        COLLECT,
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=60,
        check=False,
    )
    output = (result.stdout or "") + (result.stderr or "")
    lines = [line.strip() for line in output.splitlines() if line.strip()]
    tail = "\n".join(lines[-15:])
    assert result.returncode == 0, f"pytest --collect-only failed:\n{tail}"

    if not lines:
        raise AssertionError("pytest --collect-only produced no output")

    summary = TOTAL.search(lines[-1])
    if summary:
        return int(summary.group(1)), tail

    per_file = [int(match.group(1)) for line in lines if (match := PER_FILE.match(line))]
    if per_file:
        return sum(per_file), tail

    raise AssertionError(f"cannot parse collected total;\nraw output tail:\n{tail}")


@pytest.mark.skipif(shutil.which("uv") is None, reason="uv is unavailable")
def test_readme_test_count_matches_collected_total() -> None:
    total, tail = collected_total()
    stated = [int(n) for n in STATED_COUNT.findall(README.read_text(encoding="utf-8"))]
    assert stated, "README.md states no test count (expected e.g. '147 tests')"

    mismatched = sorted({n for n in stated if n != total})
    assert not mismatched, (
        f"README.md states {mismatched} tests; pytest collected {total}.\n"
        f"raw output tail:\n{tail}"
    )


def leaf_limit_count() -> int:
    """Count every limit record: platform-level plus each format under it."""
    specs = json.loads(SPECS.read_text(encoding="utf-8"))
    total = 0
    for platform in specs["platforms"].values():
        total += len(platform.get("limits", {}))
        for fmt in platform.get("formats", {}).values():
            total += len(fmt.get("limits", {}))
    return total


def test_every_tool_on_disk_is_mentioned_in_readme() -> None:
    """A new tool must be named in README, or the repository tree lies."""
    tools = sorted(path.name for path in (ROOT / "tools").glob("*.py"))
    assert tools, "no tools/*.py on disk"

    text = README.read_text(encoding="utf-8")
    missing = [name for name in tools if f"tools/{name}" not in text]
    assert not missing, f"README.md does not mention: {missing}"


def test_readme_limit_count_matches_the_spec_file() -> None:
    """README's stated hard-limit count must equal the records on disk."""
    text = README.read_text(encoding="utf-8")
    stated = {int(first or second) for first, second in LIMIT_COUNT.findall(text)}
    if not stated:
        pytest.skip("README.md states no hard-limit count")

    actual = leaf_limit_count()
    assert stated == {actual}, (
        f"README.md states {sorted(stated)} limit records; "
        f"{SPECS.relative_to(ROOT)} holds {actual}"
    )
