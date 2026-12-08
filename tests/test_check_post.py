import json
import subprocess
import sys
from pathlib import Path

import pytest

from tools.check_post import DEFAULT_KEY, Violation, check
from tools.specs import SpecError, load

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = Path(__file__).resolve().parent / "fixtures" / "specs.json"
CLI = ROOT / "tools" / "check_post.py"


def specs():
    return load(FIXTURE)


def run_cli(*args):
    return subprocess.run(
        [sys.executable, str(CLI), *args],
        capture_output=True,
        text=False,
        check=False,
    )


def test_exactly_at_character_limit_passes():
    assert check(specs(), "alpha", None, "x" * 100) == []


def test_one_character_over_fails_with_literal_violation():
    violations = check(specs(), "alpha", None, "x" * 101)
    assert violations == [
        Violation(
            limit_key="post_text",
            actual=101,
            maximum=100,
            message="post_text: 101 characters exceeds 100",
        )
    ]


def test_format_limit_overrides_platform_limit():
    text = "x" * 60
    assert check(specs(), "alpha", None, text) == []
    violations = check(specs(), "alpha", "caption", text)
    assert [v.limit_key for v in violations] == ["post_text"]
    assert violations[0].actual == 60
    assert violations[0].maximum == 40


def test_format_limit_can_be_larger():
    violations = check(specs(), "beta", "long", "x" * 400)
    assert violations == []


def test_unknown_platform_exits_2():
    result = run_cli("--platform", "nope", "--specs", str(FIXTURE), "--text-file", str(FIXTURE))
    assert result.returncode == 2
    assert b"nope" in result.stderr


def test_unknown_format_exits_2():
    result = run_cli(
        "--platform", "alpha", "--format", "nope", "--specs", str(FIXTURE),
        "--text-file", str(FIXTURE),
    )
    assert result.returncode == 2
    assert b"nope" in result.stderr


def test_missing_character_limit_never_silently_passes(tmp_path):
    # alpha keeps only its seconds limit: nothing to resolve must still fail closed
    data = json.loads(FIXTURE.read_text(encoding="utf-8"))
    del data["platforms"]["alpha"]["limits"]["post_text"]
    broken = tmp_path / "broken.json"
    broken.write_text(json.dumps(data), encoding="utf-8")
    result = run_cli(
        "--platform", "alpha", "--specs", str(broken), "--allow-custom-specs",
        "--text-file", str(FIXTURE),
    )
    assert result.returncode == 2
    assert b"alpha" in result.stderr
    assert b"Traceback" not in result.stderr


def test_missing_specs_file_exits_2_without_traceback(tmp_path):
    result = run_cli(
        "--platform", "alpha", "--specs", str(tmp_path / "absent.json"),
        "--allow-custom-specs", "--text-file", str(FIXTURE),
    )
    assert result.returncode == 2
    assert b"Traceback" not in result.stderr


def test_json_output_is_stable_and_parsable(tmp_path):
    text_file = tmp_path / "draft.txt"
    text_file.write_text("x" * 101, encoding="utf-8")
    result = run_cli(
        "--platform", "alpha", "--specs", str(FIXTURE),
        "--text-file", str(text_file), "--json",
    )
    assert result.returncode == 1
    payload = json.loads(result.stdout)
    assert payload["violations"] == [
        {"limit_key": "post_text", "actual": 101, "maximum": 100,
         "message": "post_text: 101 characters exceeds 100"}
    ]


def test_json_output_clean_run_exits_0(tmp_path):
    text_file = tmp_path / "draft.txt"
    text_file.write_text("x" * 100, encoding="utf-8")
    result = run_cli(
        "--platform", "alpha", "--specs", str(FIXTURE),
        "--text-file", str(text_file), "--json",
    )
    assert result.returncode == 0
    assert json.loads(result.stdout) == {"platform": "alpha", "format": None, "violations": []}


def test_idempotent_stdout_bytes(tmp_path):
    text_file = tmp_path / "draft.txt"
    text_file.write_text("x" * 60, encoding="utf-8")
    args = ("--platform", "alpha", "--format", "caption", "--specs", str(FIXTURE),
            "--text-file", str(text_file), "--json")
    first = run_cli(*args)
    second = run_cli(*args)
    assert first.returncode == second.returncode == 1
    assert first.stdout == second.stdout


def test_unicode_counts_code_points():
    # 5 astral-plane emoji are 5 code points, not 10 UTF-16 units
    assert check(specs(), "alpha", None, "😀" * 100) == []
    violations = check(specs(), "alpha", None, "😀" * 101)
    assert violations and violations[0].actual == 101


def test_seconds_limits_are_not_text_checked():
    # only character-unit limits apply to a text check
    assert check(specs(), "alpha", None, "x") == []


# --- shipped data file: one acceptance and one rejection per platform (literal values) ---


def shipped():
    return load(ROOT / "data" / "platform-specs.json")


@pytest.mark.parametrize(
    ("platform", "fmt", "key", "maximum"),
    [
        ("telegram", None, "post_text", 4096),
        ("telegram", "caption", "caption", 1024),
        ("telegram", "poll", "poll_question", 300),
        ("telegram", "poll", "poll_option", 100),
        ("threads", None, "post_text", 500),
        ("tiktok", "video", "caption", 2200),
        ("tiktok", "carousel", "title", 90),
        ("youtube", "short", "title", 100),
        ("youtube", "long", "title", 100),
        ("youtube", "long", "description", 5000),
    ],
)
def test_shipped_limits_accept_at_limit_and_reject_one_over(platform, fmt, key, maximum):
    # key=key checks exactly the record named in the table, so a scope holding
    # both a 100-char title and a 5,000-char description is not ambiguous here
    specs_data = shipped()
    at_limit = check(specs_data, platform, fmt, "x" * maximum, key=key)
    assert at_limit == [], (platform, fmt, key, at_limit)

    violations = check(specs_data, platform, fmt, "x" * (maximum + 1), key=key)
    assert len(violations) == 1, (platform, fmt, key, violations)
    assert violations[0].limit_key == key
    assert violations[0].actual == maximum + 1
    assert violations[0].maximum == maximum


# --- a long-form YouTube title is a checked limit ---


def test_shipped_long_form_title_caps_at_100():
    specs_data = shipped()
    assert check(specs_data, "youtube", "long", "x" * 100, key="title") == []
    violations = check(specs_data, "youtube", "long", "x" * 101, key="title")
    assert [(v.limit_key, v.actual, v.maximum) for v in violations] == [
        ("title", 101, 100)
    ]


def test_shipped_telegram_album_records_the_documented_range():
    record = shipped()["platforms"]["telegram"]["formats"]["album"]["limits"]["album_items"]
    assert (record["min"], record["value"], record["unit"]) == (2, 10, "count")


def test_shipped_telegram_poll_records_question_and_option_caps():
    limits = shipped()["platforms"]["telegram"]["formats"]["poll"]["limits"]
    assert limits["poll_question"]["value"] == 300
    assert limits["poll_option"]["value"] == 100
    assert limits["poll_options"]["value"] == 12


def test_shipped_youtube_thumbnail_is_a_media_record_not_text():
    record = shipped()["platforms"]["youtube"]["limits"]["thumbnail"]
    assert record["unit"] == "bytes"
    assert record["value"] == 52428800
    assert record["media"] == {"max_width": 3840, "max_height": 3840, "min_width": 640}


def test_long_form_title_cli_needs_key_title(tmp_path):
    title = tmp_path / "title.txt"
    title.write_text("x" * 101, encoding="utf-8")
    over = run_cli(
        "--platform", "youtube", "--format", "long", "--key", "title",
        "--text-file", str(title),
    )
    assert over.returncode == 1
    assert b"title: 101 characters exceeds 100" in over.stdout

    title.write_text("x" * 100, encoding="utf-8")
    at_limit = run_cli(
        "--platform", "youtube", "--format", "long", "--key", "title",
        "--text-file", str(title),
    )
    assert at_limit.returncode == 0


def test_long_form_description_is_the_default_key(tmp_path):
    # the documented call: a long-form description is not measured against the title cap
    description = tmp_path / "description.txt"
    description.write_text("x" * 3000, encoding="utf-8")
    result = run_cli(
        "--platform", "youtube", "--format", "long", "--text-file", str(description)
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert b"ok: youtube/long description within limits" in result.stdout

    over = tmp_path / "over.txt"
    over.write_text("x" * 5001, encoding="utf-8")
    result = run_cli("--platform", "youtube", "--format", "long", "--text-file", str(over))
    assert result.returncode == 1
    assert result.stdout.strip() == b"description: 5001 characters exceeds 5000"


def test_telegram_caption_success_line_is_not_doubled():
    """The README and gate.svg quote this line; a duplicate key would print
    ``ok: telegram/caption caption within limits`` and silently stale both."""
    draft = ROOT / "tests" / "fixtures" / "drafts" / "caption-ok.txt"
    result = run_cli(
        "--platform", "telegram", "--format", "caption", "--text-file", str(draft)
    )
    assert result.returncode == 0, result.stdout + result.stderr
    stdout = result.stdout.decode("utf-8")
    assert "ok: telegram/caption within limits" in stdout.splitlines()
    assert "caption caption" not in stdout


def test_default_key_follows_the_format(tmp_path):
    title = tmp_path / "title.txt"
    title.write_text("x" * 101, encoding="utf-8")
    result = run_cli(
        "--platform", "youtube", "--format", "short", "--text-file", str(title)
    )
    assert result.returncode == 1
    assert result.stdout.strip() == b"title: 101 characters exceeds 100"


def test_tiktok_carousel_description_needs_key_description(tmp_path):
    # a carousel is two fields; the default run measures the 90-character title
    description = tmp_path / "description.txt"
    description.write_text("x" * 500, encoding="utf-8")

    default = run_cli(
        "--platform", "tiktok", "--format", "carousel", "--text-file", str(description)
    )
    assert default.returncode == 1
    assert default.stdout.strip() == b"title: 500 characters exceeds 90"

    explicit = run_cli(
        "--platform", "tiktok", "--format", "carousel", "--key", "description",
        "--text-file", str(description),
    )
    assert explicit.returncode == 0, explicit.stdout + explicit.stderr
    assert b"ok: tiktok/carousel description within limits" in explicit.stdout

def test_tiktok_carousel_title_caps_at_90(tmp_path):
    title = tmp_path / "title.txt"
    title.write_text("x" * 91, encoding="utf-8")
    over = run_cli(
        "--platform", "tiktok", "--format", "carousel", "--key", "title",
        "--text-file", str(title),
    )
    assert over.returncode == 1
    assert over.stdout.strip() == b"title: 91 characters exceeds 90"

def test_unknown_key_exits_2_naming_it(tmp_path):
    text_file = tmp_path / "draft.txt"
    text_file.write_text("x", encoding="utf-8")
    result = run_cli(
        "--platform", "youtube", "--format", "long", "--key", "nope",
        "--text-file", str(text_file),
    )
    assert result.returncode == 2
    assert b"nope" in result.stderr
    assert b"Traceback" not in result.stderr


def test_check_without_key_applies_every_limit_in_scope():
    # the merge survives: a caller asking "too long for any cap here" sees both
    specs_data = shipped()
    assert [v.limit_key for v in check(specs_data, "youtube", "long", "x" * 101)] == [
        "title"
    ]
    assert [
        v.limit_key for v in check(specs_data, "youtube", "long", "x" * 5001)
    ] == ["description", "title"]


def test_every_default_key_exists_in_the_shipped_data():
    specs_data = shipped()
    for (platform, fmt), key in DEFAULT_KEY.items():
        assert check(specs_data, platform, fmt, "", key=key) == [], (platform, fmt, key)


def test_short_format_has_no_description_limit():
    # the mismatch the review asked about: a Short checks its title, never a description
    assert "description" not in shipped()["platforms"]["youtube"]["formats"]["short"]["limits"]


# --- counting unit: the limit record decides, not a global rule ---


def _counting_specs(counting):
    return {
        "platforms": {
            "emoji": {
                "limits": {
                    "post_text": {
                        "value": 10,
                        "unit": "characters",
                        "counting": counting,
                        "source": ["https://example.com/emoji"],
                        "verified": "2026-12-07",
                    }
                }
            }
        }
    }


def test_utf16_counting_rejects_text_that_fits_in_code_points():
    text = "😀" * 6  # 6 code points, 12 UTF-16 code units
    assert check(_counting_specs("codepoints"), "emoji", None, text) == []
    violations = check(_counting_specs("utf16"), "emoji", None, text)
    assert [(v.limit_key, v.actual, v.maximum) for v in violations] == [
        ("post_text", 12, 10)
    ]


def test_utf8_counting_rejects_text_that_fits_in_code_points():
    text = "😀" * 4  # 4 code points, 16 UTF-8 bytes
    assert check(_counting_specs("codepoints"), "emoji", None, text) == []
    violations = check(_counting_specs("utf8"), "emoji", None, text)
    assert [(v.limit_key, v.actual, v.maximum) for v in violations] == [
        ("post_text", 16, 10)
    ]


def test_shipped_tiktok_counts_utf16():
    specs_data = shipped()
    assert check(specs_data, "tiktok", "video", "😀" * 1100) == []
    violations = check(specs_data, "tiktok", "video", "😀" * 1101)
    assert [(v.limit_key, v.actual) for v in violations] == [("caption", 2202)]


def test_shipped_threads_counts_code_points_so_cyrillic_is_not_halved():
    """The app accepts 500 characters. Counting UTF-8 bytes would reject a legal Russian post."""
    specs_data = shipped()
    russian = "я" * 500
    assert len(russian.encode("utf-8")) == 1000
    assert check(specs_data, "threads", "post", russian) == []

    violations = check(specs_data, "threads", "post", "я" * 501)
    assert [(v.limit_key, v.actual, v.maximum) for v in violations] == [
        ("post_text", 501, 500)
    ]


def test_unknown_counting_value_fails_shape_validation(tmp_path):
    data = json.loads(FIXTURE.read_text(encoding="utf-8"))
    data["platforms"]["alpha"]["limits"]["post_text"]["counting"] = "utf7"
    bad = tmp_path / "bad.json"
    bad.write_text(json.dumps(data), encoding="utf-8")
    with pytest.raises(SpecError):
        load(bad)


# --- count limits: hashtags are counted, other count keys fail closed ---


def test_shipped_tiktok_hashtags_exit_1_over_five(tmp_path):
    caption = tmp_path / "caption.txt"
    caption.write_text(" ".join(f"#tag{i}" for i in range(5)), encoding="utf-8")
    at_limit = run_cli(
        "--platform", "tiktok", "--format", "video", "--key", "hashtags",
        "--text-file", str(caption),
    )
    assert at_limit.returncode == 0

    caption.write_text(" ".join(f"#tag{i}" for i in range(6)), encoding="utf-8")
    over = run_cli(
        "--platform", "tiktok", "--format", "video", "--key", "hashtags",
        "--text-file", str(caption),
    )
    assert over.returncode == 1
    assert over.stdout.strip() == b"hashtags: 6 hashtags exceeds 5"


def test_hashtag_count_skips_glued_marks():
    specs_data = {
        "platforms": {
            "t": {
                "limits": {
                    "hashtags": {
                        "value": 1,
                        "unit": "count",
                        "source": ["https://example.com/t"],
                        "verified": "2026-12-07",
                    }
                }
            }
        }
    }
    assert check(specs_data, "t", None, "a#glued ##twice #ok") == []
    violations = check(specs_data, "t", None, "#one #two")
    assert [(v.limit_key, v.actual, v.maximum) for v in violations] == [
        ("hashtags", 2, 1)
    ]


def test_unimplemented_count_limit_exits_2_naming_the_key(tmp_path):
    data = json.loads(FIXTURE.read_text(encoding="utf-8"))
    data["platforms"]["alpha"]["limits"]["files_per_post"] = {
        "value": 10,
        "unit": "count",
        "source": ["https://example.com/alpha"],
        "verified": "2026-12-07",
    }
    custom = tmp_path / "count.json"
    custom.write_text(json.dumps(data), encoding="utf-8")
    result = run_cli(
        "--platform", "alpha", "--specs", str(custom), "--allow-custom-specs",
        "--text-file", str(FIXTURE),
    )
    assert result.returncode == 2
    assert b"files_per_post" in result.stderr
    assert b"Traceback" not in result.stderr


# --- the specs file in force is printed, and off-repo specs need a flag ---


def test_specs_path_is_printed_on_pass_and_failure(tmp_path):
    text_file = tmp_path / "draft.txt"
    text_file.write_text("x" * 100, encoding="utf-8")
    passed = run_cli(
        "--platform", "alpha", "--specs", str(FIXTURE), "--text-file", str(text_file)
    )
    assert passed.returncode == 0
    assert str(FIXTURE.resolve()).encode() in passed.stderr

    text_file.write_text("x" * 101, encoding="utf-8")
    failed = run_cli(
        "--platform", "alpha", "--specs", str(FIXTURE), "--text-file", str(text_file)
    )
    assert failed.returncode == 1
    assert str(FIXTURE.resolve()).encode() in failed.stderr


def test_specs_outside_repository_requires_allow_flag(tmp_path):
    custom = tmp_path / "custom.json"
    custom.write_text(FIXTURE.read_text(encoding="utf-8"), encoding="utf-8")
    text_file = tmp_path / "draft.txt"
    text_file.write_text("x" * 100, encoding="utf-8")

    refused = run_cli(
        "--platform", "alpha", "--specs", str(custom), "--text-file", str(text_file)
    )
    assert refused.returncode == 2
    assert b"allow-custom-specs" in refused.stderr

    allowed = run_cli(
        "--platform", "alpha", "--specs", str(custom), "--allow-custom-specs",
        "--text-file", str(text_file),
    )
    assert allowed.returncode == 0
    assert str(custom.resolve()).encode() in allowed.stderr


def test_trailing_newline_is_not_counted(tmp_path):
    """A file saved by an editor ends with a newline the platform never receives."""
    draft = tmp_path / "draft.txt"
    draft.write_text("x" * 4096 + "\n", encoding="utf-8")
    result = run_cli("--platform", "telegram", "--text-file", str(draft))
    assert result.returncode == 0, result.stderr

    draft.write_text("x" * 4097 + "\n", encoding="utf-8")
    result = run_cli("--platform", "telegram", "--text-file", str(draft))
    assert result.returncode == 1
    assert b"4097" in result.stdout


def test_crlf_trailing_newline_is_not_counted(tmp_path):
    draft = tmp_path / "draft.txt"
    draft.write_bytes(("x" * 500 + "\r\n").encode("utf-8"))
    result = run_cli("--platform", "threads", "--text-file", str(draft))
    assert result.returncode == 0, result.stderr


# --- duration: the recorded video_seconds is now evaluated ---


def test_duration_at_limit_passes_and_one_over_fails():
    at_limit = run_cli("--platform", "youtube", "--format", "short", "--duration", "180")
    assert at_limit.returncode == 0, at_limit.stdout + at_limit.stderr
    assert b"video_seconds" in at_limit.stdout

    over = run_cli("--platform", "youtube", "--format", "short", "--duration", "181")
    assert over.returncode == 1
    assert over.stdout.strip() == b"video_seconds: 181 seconds exceeds 180"


def test_duration_uses_platform_record_without_a_format():
    at_limit = run_cli("--platform", "tiktok", "--duration", "3600")
    assert at_limit.returncode == 0, at_limit.stdout + at_limit.stderr

    over = run_cli("--platform", "tiktok", "--duration", "3601")
    assert over.returncode == 1
    assert over.stdout.strip() == b"video_seconds: 3601 seconds exceeds 3600"


def test_duration_missing_record_exits_2_naming_video_seconds():
    result = run_cli("--platform", "telegram", "--duration", "42")
    assert result.returncode == 2
    assert b"video_seconds" in result.stderr
    assert b"Traceback" not in result.stderr


def test_duration_format_without_record_does_not_fall_back_to_platform():
    # tiktok has a platform video_seconds record, but the video format does not;
    # the named format must resolve, not borrow a wider scope
    result = run_cli("--platform", "tiktok", "--format", "video", "--duration", "60")
    assert result.returncode == 2
    assert b"video_seconds" in result.stderr


# --- media manifest: bytes, dimensions, seconds and file count ---


def _manifest(tmp_path, records):
    path = tmp_path / "media.json"
    path.write_text(json.dumps({"files": records}), encoding="utf-8")
    return path


def test_media_manifest_thumbnail_at_limit_passes(tmp_path):
    manifest = _manifest(
        tmp_path,
        [{"ref": "thumb.jpg", "bytes": 52428800, "width": 3840, "height": 3840}],
    )
    result = run_cli(
        "--platform", "youtube", "--media-manifest", str(manifest)
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert b"ok: youtube media within limits" in result.stdout


def test_media_manifest_thumbnail_over_limit_fails(tmp_path):
    manifest = _manifest(
        tmp_path,
        [{"ref": "thumb.jpg", "bytes": 52428801, "width": 3840, "height": 3840}],
    )
    result = run_cli("--platform", "youtube", "--media-manifest", str(manifest))
    assert result.returncode == 1
    assert result.stdout.strip() == (
        b"thumbnail: 52428801 bytes exceeds 52428800 (thumb.jpg)"
    )


def test_media_manifest_dimension_over_limit_fails(tmp_path):
    manifest = _manifest(
        tmp_path,
        [{"ref": "thumb.jpg", "bytes": 1000, "width": 3841, "height": 2160}],
    )
    result = run_cli("--platform", "youtube", "--media-manifest", str(manifest))
    assert result.returncode == 1
    assert b"thumbnail: 3841 width exceeds 3840 (thumb.jpg)" in result.stdout


def test_media_manifest_missing_record_field_exits_2_naming_it(tmp_path):
    manifest = _manifest(tmp_path, [{"ref": "thumb.jpg", "bytes": 1000}])
    result = run_cli("--platform", "youtube", "--media-manifest", str(manifest))
    assert result.returncode == 2
    assert b"width" in result.stderr
    assert b"thumbnail" in result.stderr
    assert b"Traceback" not in result.stderr


def test_media_manifest_missing_seconds_for_scope_record_exits_2(tmp_path):
    manifest = _manifest(
        tmp_path,
        [{"ref": "thumb.jpg", "bytes": 1000, "width": 1280, "height": 720}],
    )
    result = run_cli(
        "--platform", "youtube", "--format", "short",
        "--media-manifest", str(manifest),
    )
    assert result.returncode == 2
    assert b"seconds" in result.stderr


def test_media_manifest_checks_recorded_video_seconds(tmp_path):
    at_limit = _manifest(tmp_path, [{"ref": "clip.mp4", "seconds": 3600}])
    result = run_cli(
        "--platform", "tiktok", "--format", "video",
        "--media-manifest", str(at_limit),
    )
    assert result.returncode == 0, result.stdout + result.stderr

    over = _manifest(tmp_path, [{"ref": "clip.mp4", "seconds": 3601}])
    result = run_cli(
        "--platform", "tiktok", "--format", "video",
        "--media-manifest", str(over),
    )
    assert result.returncode == 1
    assert result.stdout.strip() == (
        b"video_seconds: 3601 seconds exceeds 3600 (clip.mp4)"
    )


def test_media_manifest_counts_telegram_album_items(tmp_path):
    ten = _manifest(tmp_path, [{"ref": f"{i}.png"} for i in range(10)])
    result = run_cli(
        "--platform", "telegram", "--format", "album",
        "--media-manifest", str(ten),
    )
    assert result.returncode == 0, result.stdout + result.stderr

    eleven = _manifest(tmp_path, [{"ref": f"{i}.png"} for i in range(11)])
    result = run_cli(
        "--platform", "telegram", "--format", "album",
        "--media-manifest", str(eleven),
    )
    assert result.returncode == 1
    assert result.stdout.strip() == b"album_items: 11 files exceeds 10"


def test_media_manifest_enforces_the_album_minimum(tmp_path):
    one = _manifest(tmp_path, [{"ref": "only.png"}])
    result = run_cli(
        "--platform", "telegram", "--format", "album",
        "--media-manifest", str(one),
    )
    assert result.returncode == 1
    assert b"album_items: 1 files is below the minimum 2" in result.stdout


def test_media_manifest_invalid_shape_exits_2(tmp_path):
    manifest = tmp_path / "media.json"
    manifest.write_text(json.dumps({"files": "nope"}), encoding="utf-8")
    result = run_cli("--platform", "youtube", "--media-manifest", str(manifest))
    assert result.returncode == 2
    assert b"files" in result.stderr
    assert b"Traceback" not in result.stderr


# --- hashtags by default, and --all ---


def test_default_run_checks_hashtags_beside_the_format_key(tmp_path):
    caption = tmp_path / "caption.txt"
    caption.write_text(" ".join(f"#tag{i}" for i in range(6)), encoding="utf-8")
    result = run_cli("--platform", "tiktok", "--format", "video", "--text-file", str(caption))
    assert result.returncode == 1
    assert result.stdout.strip() == b"hashtags: 6 hashtags exceeds 5"


def test_all_reports_every_text_and_count_violation(tmp_path):
    caption = tmp_path / "caption.txt"
    caption.write_text("x" * 2201 + " #a #b #c #d #e #f", encoding="utf-8")
    result = run_cli(
        "--platform", "tiktok", "--format", "video", "--text-file", str(caption),
        "--all",
    )
    assert result.returncode == 1
    lines = result.stdout.decode().splitlines()
    assert any(line.startswith("caption:") for line in lines)
    assert any(line.startswith("hashtags:") for line in lines)
    assert len(lines) == 2


def test_all_and_key_are_mutually_exclusive(tmp_path):
    draft = tmp_path / "draft.txt"
    draft.write_text("x", encoding="utf-8")
    result = run_cli(
        "--platform", "tiktok", "--format", "video", "--text-file", str(draft),
        "--all", "--key", "caption",
    )
    assert result.returncode == 2
