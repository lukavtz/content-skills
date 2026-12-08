import json
from pathlib import Path

import pytest

from tools.specs import DEFAULT_SPECS_PATH, UnknownLimit, load, limit, platforms

FIXTURE = Path(__file__).resolve().parent / "fixtures" / "specs.json"


def test_load_fixture():
    specs = load(FIXTURE)
    assert specs["schema_version"] == 1
    assert "alpha" in specs["platforms"]


def test_default_specs_path_points_at_data_file():
    assert DEFAULT_SPECS_PATH == Path(__file__).resolve().parents[1] / "data" / "platform-specs.json"


def test_load_malformed_json_raises_spec_error(tmp_path):
    from tools.specs import SpecError

    broken = tmp_path / "broken.json"
    broken.write_text("{not json", encoding="utf-8")
    with pytest.raises(SpecError):
        load(broken)


def test_load_wrong_shape_raises_spec_error(tmp_path):
    from tools.specs import SpecError

    wrong = tmp_path / "wrong.json"
    wrong.write_text(json.dumps({"platforms": "nope"}), encoding="utf-8")
    with pytest.raises(SpecError):
        load(wrong)


def test_load_missing_file_raises_spec_error(tmp_path):
    from tools.specs import SpecError

    with pytest.raises(SpecError):
        load(tmp_path / "absent.json")


def test_limit_platform_level():
    entry = limit(load(FIXTURE), "alpha", "post_text")
    assert entry["value"] == 100
    assert entry["unit"] == "characters"


def test_limit_format_overrides_platform():
    specs = load(FIXTURE)
    assert limit(specs, "alpha", "post_text")["value"] == 100
    assert limit(specs, "alpha", "post_text", "caption")["value"] == 40


def test_limit_format_falls_back_to_platform():
    assert limit(load(FIXTURE), "beta", "post_text", "long")["value"] == 500


def test_limit_unknown_platform():
    with pytest.raises(UnknownLimit) as info:
        limit(load(FIXTURE), "nope", "post_text")
    assert info.value.key == "nope"


def test_limit_unknown_format():
    with pytest.raises(UnknownLimit) as info:
        limit(load(FIXTURE), "alpha", "post_text", "nope")
    assert info.value.key == "nope"


def test_limit_unknown_key():
    with pytest.raises(UnknownLimit) as info:
        limit(load(FIXTURE), "alpha", "nope")
    assert info.value.key == "nope"


def test_platforms_sorted():
    assert platforms(load(FIXTURE)) == ["alpha", "beta"]
