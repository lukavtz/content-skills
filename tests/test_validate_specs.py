"""Behaviour tests for tools/validate_specs.py. One schema rule per test."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import validate_specs as vs  # noqa: E402

FIXTURE = ROOT / "tests" / "fixtures" / "specs.json"
DATA = ROOT / "data" / "platform-specs.json"


def minimal() -> dict:
    return {
        "schema_version": 1,
        "updated": "2026-12-07",
        "platforms": {
            "alpha": {
                "display_name": "Alpha",
                "limits": {
                    "post_text": {
                        "value": 100,
                        "unit": "characters",
                        "source": ["https://example.com/alpha"],
                        "verified": "2026-12-07",
                    }
                },
                "formats": {
                    "post": {
                        "limits": {
                            "post_text": {
                                "value": 40,
                                "unit": "characters",
                                "source": ["https://example.com/alpha/post"],
                                "verified": "2026-12-07",
                            }
                        }
                    }
                },
            }
        },
    }


def test_valid_fixture_is_clean() -> None:
    assert vs.validate(json.loads(FIXTURE.read_text(encoding="utf-8"))) == []


def test_shipped_data_file_is_clean() -> None:
    assert vs.validate(json.loads(DATA.read_text(encoding="utf-8"))) == []
    assert vs.main([str(DATA)]) == 0


def test_minimal_document_is_clean() -> None:
    assert vs.validate(minimal()) == []


def test_missing_source_fails() -> None:
    specs = minimal()
    del specs["platforms"]["alpha"]["limits"]["post_text"]["source"]
    findings = vs.validate(specs)
    assert any("missing required key 'source'" in f for f in findings), findings


def test_non_http_source_fails() -> None:
    specs = minimal()
    specs["platforms"]["alpha"]["limits"]["post_text"]["source"] = ["ftp://example.com/x"]
    findings = vs.validate(specs)
    assert any("bad source" in f for f in findings), findings


def test_research_anchor_source_is_accepted() -> None:
    specs = minimal()
    specs["platforms"]["alpha"]["limits"]["post_text"]["source"] = [
        "docs/research/alpha.md#concrete-limits"
    ]
    assert vs.validate(specs) == []


def test_zero_and_negative_values_fail() -> None:
    for bad in (0, -5):
        specs = minimal()
        specs["platforms"]["alpha"]["limits"]["post_text"]["value"] = bad
        findings = vs.validate(specs)
        assert any("positive integer" in f for f in findings), (bad, findings)


def test_boolean_value_fails() -> None:
    specs = minimal()
    specs["platforms"]["alpha"]["limits"]["post_text"]["value"] = True
    assert any("positive integer" in f for f in vs.validate(specs))


def test_unknown_unit_fails() -> None:
    specs = minimal()
    specs["platforms"]["alpha"]["limits"]["post_text"]["unit"] = "words"
    assert any("must be one of" in f for f in vs.validate(specs))


def test_empty_platforms_fails() -> None:
    specs = minimal()
    specs["platforms"] = {}
    assert any("non-empty object" in f for f in vs.validate(specs))


def test_missing_required_platform_key_fails() -> None:
    specs = minimal()
    del specs["platforms"]["alpha"]["display_name"]
    assert any("display_name" in f and "missing" in f for f in vs.validate(specs))


def test_unexpected_key_fails() -> None:
    specs = minimal()
    specs["platforms"]["alpha"]["limits"]["post_text"]["guess"] = 1
    assert any("unexpected key" in f for f in vs.validate(specs))


def test_bad_verified_date_fails() -> None:
    specs = minimal()
    specs["platforms"]["alpha"]["limits"]["post_text"]["verified"] = "07/12/2026"
    assert any("YYYY-MM-DD" in f for f in vs.validate(specs))


def test_bad_ranking_weight_fails() -> None:
    specs = minimal()
    specs["platforms"]["alpha"]["ranking_signals"] = [
        {"signal": "completion", "weight": "huge", "source": ["https://example.com/a"]}
    ]
    assert any("must be one of" in f for f in vs.validate(specs))


def test_cli_unparsable_json_exits_2(tmp_path: Path) -> None:
    broken = tmp_path / "broken.json"
    broken.write_text("{not json", encoding="utf-8")
    assert vs.main([str(broken)]) == 2


def test_cli_missing_file_exits_2(tmp_path: Path) -> None:
    assert vs.main([str(tmp_path / "absent.json")]) == 2


def test_cli_reports_findings_and_exits_1(tmp_path: Path) -> None:
    specs = minimal()
    del specs["platforms"]["alpha"]["limits"]["post_text"]["source"]
    bad = tmp_path / "bad.json"
    bad.write_text(json.dumps(specs), encoding="utf-8")
    assert vs.main([str(bad)]) == 1


def test_media_block_accepts_bounded_dimensions() -> None:
    specs = minimal()
    specs["platforms"]["alpha"]["limits"]["thumbnail"] = {
        "value": 52428800,
        "unit": "bytes",
        "source": ["https://example.com/thumbnail"],
        "verified": "2026-12-07",
        "media": {"min_width": 640, "max_width": 3840, "max_height": 3840},
    }
    assert vs.validate(specs) == []


def test_media_block_rejects_unknown_and_nonpositive_fields() -> None:
    specs = minimal()
    specs["platforms"]["alpha"]["limits"]["thumbnail"] = {
        "value": 52428800,
        "unit": "bytes",
        "source": ["https://example.com/thumbnail"],
        "verified": "2026-12-07",
        "media": {"max_width": 0, "guess": 1},
    }
    findings = vs.validate(specs)
    assert any("media.guess" in f and "unexpected key" in f for f in findings), findings
    assert any("media.max_width" in f and "positive integer" in f for f in findings), findings


def test_min_greater_than_value_fails() -> None:
    specs = minimal()
    specs["platforms"]["alpha"]["limits"]["post_text"]["min"] = 200
    findings = vs.validate(specs)
    assert any("min" in f and "must not exceed value" in f for f in findings), findings


def test_min_below_value_is_valid() -> None:
    specs = minimal()
    specs["platforms"]["alpha"]["limits"]["post_text"]["min"] = 0
    assert vs.validate(specs) == []
