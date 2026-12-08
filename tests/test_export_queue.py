"""Behaviour tests for tools/export_queue.py and its queue-entry gate."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
EXPORT = ROOT / "tools" / "export_queue.py"
CHECK = ROOT / "tools" / "check_queue.py"

TEXT = "Один приём, который мы перестали использовать.\n\nКак у вас: сначала текст или сначала кадр?\n"

DEFAULT_LIMIT_KEY = {
    ("telegram", "caption"): "caption",
    ("telegram", "post"): "post_text",
    ("tiktok", "video"): "caption",
    ("tiktok", "carousel"): "title",
    ("youtube", "short"): "title",
    ("youtube", "long"): "description",
    ("threads", "post"): "post_text",
}


def run(script: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(script), *args],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )


def make_entry(
    tmp_path: Path,
    *,
    platform: str = "telegram",
    fmt: str = "caption",
    final_text: str = TEXT,
    limits_exit: int = 0,
    voice_status: str = "pass",
    revision: str = "9f2c1ab4",
    approved_revision: str | None = None,
    media: list[dict[str, str]] | None = None,
    limit_key: str | None = None,
) -> Path:
    entry = {
        "asset_id": f"{platform}-20261208-caption-move",
        "platform": platform,
        "format": fmt,
        "revision": revision,
        "final_text": final_text,
        "media": [{"ref": "media/2026-12-08-move.png", "alt": "Два кадра рядом"}]
        if media is None
        else media,
        "scheduled_for": "2026-12-08 09:00 MSK",
        "approvals": {
            "account_id": "alice-123",
            "permalink": "https://chat.example/messages/42",
            "channel": "One-to-one chat",
            "words": "yes, publish this revision",
            "at": "2026-12-07 18:42 MSK",
            "revision": revision if approved_revision is None else approved_revision,
        },
        "checks": {
            "limits": [
                {
                    "key": limit_key or DEFAULT_LIMIT_KEY[(platform, fmt)],
                    "exit": limits_exit,
                    "ran_at": "2026-12-07 18:30 MSK",
                }
            ],
            "voice": {"status": voice_status, "ran_at": "2026-12-07 18:31 MSK"},
        },
        "rollback": "Delete the post and tell the channel in the pinned message.",
    }
    path = tmp_path / "entry.yaml"
    path.write_text(
        yaml.safe_dump(entry, allow_unicode=True, sort_keys=False),
        encoding="utf-8",
    )
    return path


def only_file(out: Path) -> Path:
    files = sorted(out.glob("*.md"))
    assert len(files) == 1, f"expected one checklist, got {files}"
    return files[0]


def test_valid_entry_exports_one_file_with_the_exact_text(tmp_path: Path) -> None:
    entry = make_entry(tmp_path)
    out = tmp_path / "out"

    result = run(EXPORT, "--entry", str(entry), "--out", str(out))

    assert result.returncode == 0, result.stderr + result.stdout
    content = only_file(out).read_text(encoding="utf-8")
    assert TEXT in content, "the caption must appear byte for byte"
    assert "2026-12-08 09:00 MSK" in content
    assert "media/2026-12-08-move.png" in content
    assert "Два кадра рядом" in content
    assert "## Caption" in content
    assert "UNSET:" not in content


def test_invalid_entry_exits_2_with_the_same_findings_as_check_queue(tmp_path: Path) -> None:
    entry = make_entry(tmp_path, approved_revision="00000000")
    out = tmp_path / "out"

    checked = run(CHECK, "--entry", str(entry))
    exported = run(EXPORT, "--entry", str(entry), "--out", str(out))

    assert checked.returncode == 1, "check_queue names an invalid entry with exit 1"
    assert exported.returncode == 2
    assert exported.stdout == checked.stdout
    assert "REVISION_MISMATCH" in exported.stdout
    assert not out.exists() or not list(out.glob("*.md"))


def test_failed_limit_check_refuses_even_though_the_entry_is_well_formed(tmp_path: Path) -> None:
    entry = make_entry(tmp_path, limits_exit=1)
    out = tmp_path / "out"

    assert run(CHECK, "--entry", str(entry)).returncode == 0
    result = run(EXPORT, "--entry", str(entry), "--out", str(out))

    assert result.returncode == 2
    assert "CHECK_FAILED" in result.stdout
    assert "exited 1" in result.stdout
    assert not out.exists() or not list(out.glob("*.md"))


def test_failed_voice_check_refuses(tmp_path: Path) -> None:
    entry = make_entry(tmp_path, voice_status="fail")
    out = tmp_path / "out"

    result = run(EXPORT, "--entry", str(entry), "--out", str(out))

    assert result.returncode == 2
    assert "VOICE_FAILED" in result.stdout
    assert not out.exists() or not list(out.glob("*.md"))


def test_two_runs_are_byte_identical(tmp_path: Path) -> None:
    entry = make_entry(tmp_path)
    first, second = tmp_path / "first", tmp_path / "second"

    assert run(EXPORT, "--entry", str(entry), "--out", str(first)).returncode == 0
    assert run(EXPORT, "--entry", str(entry), "--out", str(second)).returncode == 0

    assert only_file(first).read_bytes() == only_file(second).read_bytes()


def test_youtube_lists_the_unmodelled_publish_fields(tmp_path: Path) -> None:
    entry = make_entry(
        tmp_path,
        platform="youtube",
        fmt="long",
        final_text="A description of the video.\n",
    )
    out = tmp_path / "out"

    assert run(EXPORT, "--entry", str(entry), "--out", str(out)).returncode == 0
    content = only_file(out).read_text(encoding="utf-8")

    assert "UNSET: privacy, category, madeForKids" in content


def test_tiktok_lists_the_unmodelled_publish_fields(tmp_path: Path) -> None:
    entry = make_entry(
        tmp_path,
        platform="tiktok",
        fmt="video",
        final_text="#move A twenty-second cut.\n",
    )
    out = tmp_path / "out"

    assert run(EXPORT, "--entry", str(entry), "--out", str(out)).returncode == 0
    content = only_file(out).read_text(encoding="utf-8")

    assert "UNSET: privacy, category, madeForKids" in content


def test_telegram_entry_does_not_invent_video_fields(tmp_path: Path) -> None:
    entry = make_entry(tmp_path)
    out = tmp_path / "out"

    assert run(EXPORT, "--entry", str(entry), "--out", str(out)).returncode == 0
    content = only_file(out).read_text(encoding="utf-8")

    assert "privacy" not in content
    assert "madeForKids" not in content


def test_json_output_names_the_written_file(tmp_path: Path) -> None:
    entry = make_entry(tmp_path)
    out = tmp_path / "out"

    result = run(EXPORT, "--entry", str(entry), "--out", str(out), "--json")

    assert result.returncode == 0
    payload = json.loads(result.stdout)
    assert payload["ok"] is True
    assert payload["files"] == [str(out / "telegram.md")]


def test_json_findings_on_refusal(tmp_path: Path) -> None:
    entry = make_entry(tmp_path, voice_status="fail")
    out = tmp_path / "out"

    result = run(EXPORT, "--entry", str(entry), "--out", str(out), "--json")

    assert result.returncode == 2
    payload = json.loads(result.stdout)
    assert payload["ok"] is False
    assert [finding["code"] for finding in payload["findings"]] == ["VOICE_FAILED"]


def test_canonical_valid_fixture_exports_its_exact_text(tmp_path: Path) -> None:
    fixture = ROOT / "tests" / "fixtures" / "queue" / "valid.yaml"
    if not fixture.is_file():
        pytest.skip("the queue schema task owns this fixture")
    expected = yaml.safe_load(fixture.read_text(encoding="utf-8"))["final_text"]
    out = tmp_path / "out"

    result = run(EXPORT, "--entry", str(fixture), "--out", str(out))

    assert result.returncode == 0, result.stderr + result.stdout
    assert expected in only_file(out).read_text(encoding="utf-8")


def test_canonical_multi_cap_fixture_exports_with_manual_voice(tmp_path: Path) -> None:
    fixture = ROOT / "tests" / "fixtures" / "queue" / "valid-multi-cap.yaml"
    if not fixture.is_file():
        pytest.skip("the queue schema task owns this fixture")
    out = tmp_path / "out"

    result = run(EXPORT, "--entry", str(fixture), "--out", str(out))

    assert result.returncode == 0, result.stderr + result.stdout
    content = only_file(out).read_text(encoding="utf-8")
    assert "UNSET: privacy, category, madeForKids" in content
    assert "`#move`" in content and "`#caption`" in content


def test_malformed_entry_is_an_entry_error(tmp_path: Path) -> None:
    entry = tmp_path / "entry.yaml"
    entry.write_text("- just\n- a list\n", encoding="utf-8")
    out = tmp_path / "out"

    result = run(EXPORT, "--entry", str(entry), "--out", str(out))

    assert result.returncode == 2
    assert "ENTRY_ERROR" in result.stdout


def test_empty_media_and_hashtags_from_text_render(tmp_path: Path) -> None:
    entry = make_entry(
        tmp_path,
        media=[],
        final_text="#one #two A caption without a separate tag field.\n",
    )
    out = tmp_path / "out"

    assert run(EXPORT, "--entry", str(entry), "--out", str(out)).returncode == 0
    content = only_file(out).read_text(encoding="utf-8")

    assert "- [ ] none" in content
    assert "`#one`" in content and "`#two`" in content
