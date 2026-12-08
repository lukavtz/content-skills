"""Repository hygiene: the untrusted corpus stays out of git, and its pin file reproduces it.

`raw/` holds cloned third-party text that must never be committed; `data/upstream-sources.json`
is the tracked record that `tools/fetch_raw.sh` replays at pinned SHAs. These tests fail if
either side drifts, or if the fetch script starts reading an untracked path again.
"""

from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / "data" / "upstream-sources.json"
FETCH = ROOT / "tools" / "fetch_raw.sh"
OLD_LOCK = "raw/SOURCES.lock.json"


def git(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args], cwd=ROOT, capture_output=True, text=True, check=False
    )


def git_available() -> bool:
    if shutil.which("git") is None:
        return False
    return git("rev-parse", "--show-toplevel").returncode == 0


pytestmark = pytest.mark.skipif(
    not git_available(), reason="git is unavailable, skipped repository hygiene checks"
)


def test_raw_has_no_tracked_files() -> None:
    result = git("ls-files", "raw")
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip() == "", f"tracked under raw/: {result.stdout.split()}"


def test_raw_is_ignored() -> None:
    result = git("check-ignore", "-q", "raw/anything")
    assert result.returncode == 0, "raw/anything is not ignored"


def test_upstream_sources_pins_every_repo() -> None:
    assert SOURCES.is_file(), f"{SOURCES} is missing"
    lock = json.loads(SOURCES.read_text(encoding="utf-8"))
    repos = lock["repos"]
    assert repos, "no upstream repos pinned"
    for repo in repos:
        for key in ("url", "commit", "path"):
            assert repo.get(key), f"repo entry missing {key!r}: {repo}"


def test_fetch_script_reads_tracked_sources() -> None:
    assert FETCH.is_file(), f"{FETCH} is missing"
    script = FETCH.read_text(encoding="utf-8")
    assert OLD_LOCK not in script, f"tools/fetch_raw.sh still mentions {OLD_LOCK}"
    assert "data/upstream-sources.json" in script, "fetch script does not read the tracked pin file"
