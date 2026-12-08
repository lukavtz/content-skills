"""The shipped data must satisfy the JSON Schema, not just the hand-written loader.

Dev-only: ``tools`` never imports this module.
"""

import copy
import json
from pathlib import Path

import pytest

from tools.specs import SpecError, load

jsonschema = pytest.importorskip("jsonschema")

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "platform-specs.json"
SCHEMA = ROOT / "data" / "platform-specs.schema.json"


@pytest.fixture(scope="module")
def schema():
    return json.loads(SCHEMA.read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def shipped():
    return json.loads(DATA.read_text(encoding="utf-8"))


def _first_limit(specs: dict) -> dict:
    for platform in specs["platforms"].values():
        if platform["limits"]:
            return next(iter(platform["limits"].values()))
        for fmt in platform["formats"].values():
            return next(iter(fmt["limits"].values()))
    raise AssertionError("spec file has no limits")


def test_shipped_data_matches_schema(shipped, schema):
    jsonschema.validate(shipped, schema)


def test_missing_required_limit_key_rejected(shipped, schema):
    broken = copy.deepcopy(shipped)
    del _first_limit(broken)["source"]
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.validate(broken, schema)


def test_extra_platform_property_rejected(shipped, schema):
    broken = copy.deepcopy(shipped)
    next(iter(broken["platforms"].values()))["bogus"] = True
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.validate(broken, schema)


def test_bogus_unit_and_counting_fail_schema_and_loader(tmp_path, shipped, schema):
    broken = copy.deepcopy(shipped)
    entry = _first_limit(broken)
    entry["unit"] = "widgets"
    entry["counting"] = "nonsense"

    with pytest.raises(jsonschema.ValidationError):
        jsonschema.validate(broken, schema)

    target = tmp_path / "specs.json"
    target.write_text(json.dumps(broken), encoding="utf-8")
    with pytest.raises(SpecError):
        load(target)

def test_bad_media_field_fails_schema_and_loader(tmp_path, shipped, schema):
    broken = copy.deepcopy(shipped)
    broken["platforms"]["youtube"]["limits"]["thumbnail"]["media"]["guess"] = 1

    with pytest.raises(jsonschema.ValidationError):
        jsonschema.validate(broken, schema)

    target = tmp_path / "specs.json"
    target.write_text(json.dumps(broken), encoding="utf-8")
    from tools.specs import load

    with pytest.raises(SpecError):
        load(target)
