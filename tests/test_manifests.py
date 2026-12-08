"""The plugin manifests must describe the skills directory exactly.

The expected set is read from disk, never hardcoded, so a rename, addition or
removal in skills/ breaks the test until the manifests follow.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / ".claude-plugin" / "plugin.json"
MARKETPLACE = ROOT / ".claude-plugin" / "marketplace.json"


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def skills_on_disk() -> set[str]:
    return {
        p.relative_to(ROOT).as_posix()
        for p in (ROOT / "skills").iterdir()
        if (p / "SKILL.md").is_file()
    }


def listed(manifest: dict) -> set[str]:
    return {entry.removeprefix("./") for entry in manifest["skills"]}


@pytest.fixture(scope="module")
def plugin() -> dict:
    return load(PLUGIN)


@pytest.fixture(scope="module")
def marketplace() -> dict:
    return load(MARKETPLACE)


def test_plugin_manifest_identity(plugin: dict) -> None:
    assert plugin["name"] == "content-skills"
    assert plugin["version"]


def test_marketplace_manifest_identity(marketplace: dict) -> None:
    assert marketplace["name"] == "content-skills"
    assert marketplace["plugins"][0]["version"]


def test_marketplace_points_at_repo_root(marketplace: dict) -> None:
    assert marketplace["plugins"][0]["source"] == "./"
    assert marketplace["plugins"][0]["name"] == marketplace["name"]


@pytest.mark.parametrize("manifest_name", ["plugin", "marketplace"])
def test_skills_match_disk(manifest_name: str, plugin: dict, marketplace: dict) -> None:
    manifest = plugin if manifest_name == "plugin" else marketplace["plugins"][0]
    on_disk = skills_on_disk()
    assert listed(manifest) == on_disk
    assert len(listed(manifest)) == len(manifest["skills"]), "duplicate or non-normalised paths"


@pytest.mark.parametrize("manifest_name", ["plugin", "marketplace"])
def test_listed_paths_exist(manifest_name: str, plugin: dict, marketplace: dict) -> None:
    manifest = plugin if manifest_name == "plugin" else marketplace["plugins"][0]
    missing = [path for path in manifest["skills"] if not (ROOT / path / "SKILL.md").is_file()]
    assert not missing, f"listed but no SKILL.md on disk: {missing}"
