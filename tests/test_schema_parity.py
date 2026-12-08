"""The shipped data must satisfy the JSON Schema, not just the hand-written loader.

Dev-only: ``tools`` never imports this module.
"""

import copy
import json
from pathlib import Path

import pytest
import yaml

from tools.check_voice import load_profile
from tools.specs import SpecError, load

jsonschema = pytest.importorskip("jsonschema")

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "platform-specs.json"
SCHEMA = ROOT / "data" / "platform-specs.schema.json"
VOICE_SCHEMA = ROOT / "data" / "voice-profile.schema.json"
QUEUE_SCHEMA = ROOT / "data" / "queue-entry.schema.json"
METRICS_SCHEMA = ROOT / "data" / "metrics.schema.json"
VOICE_PROFILE = ROOT / "tests" / "fixtures" / "voice" / "profile.md"
QUEUE_FIXTURES = ROOT / "tests" / "fixtures" / "queue"
METRICS_FIXTURES = ROOT / "tests" / "fixtures" / "metrics"


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def read_yaml(path: Path) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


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


# --- the three schemas added for the executable layer ------------------------------


def test_voice_fixture_matches_schema_through_the_tool_parser():
    profile = load_profile(VOICE_PROFILE)
    jsonschema.validate(profile.data, read_json(VOICE_SCHEMA))


def test_voice_schema_rejects_a_missing_required_block():
    profile = load_profile(VOICE_PROFILE)
    broken = copy.deepcopy(profile.data)
    del broken["register"]
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.validate(broken, read_json(VOICE_SCHEMA))


@pytest.mark.parametrize("name", ["valid.yaml", "valid-multi-cap.yaml"])
def test_queue_fixtures_match_schema(name: str):
    entry = read_yaml(QUEUE_FIXTURES / name)
    jsonschema.validate(entry, read_json(QUEUE_SCHEMA))


def test_queue_schema_rejects_a_missing_required_key():
    broken = read_yaml(QUEUE_FIXTURES / "valid.yaml")
    del broken["asset_id"]
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.validate(broken, read_json(QUEUE_SCHEMA))


@pytest.mark.parametrize("name", ["week.json", "baseline.json"])
def test_metrics_fixtures_match_schema(name: str):
    metrics = read_json(METRICS_FIXTURES / name)
    jsonschema.validate(metrics, read_json(METRICS_SCHEMA))


def test_metrics_schema_rejects_a_missing_required_key():
    broken = read_json(METRICS_FIXTURES / "week.json")
    del broken["assets"]
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.validate(broken, read_json(METRICS_SCHEMA))
