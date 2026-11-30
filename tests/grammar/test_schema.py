import json
import pathlib

import pytest
from pydantic import ValidationError

from biogripper.grammar.schema import Design, export_schema

FIX = pathlib.Path("tests/fixtures/vertebral_3finger.json")


def test_roundtrip_and_id_stable():
    d = Design.model_validate_json(FIX.read_text())
    d2 = Design.model_validate_json(d.model_dump_json())
    assert d.design_id == d2.design_id and len(d.design_id) == 12


def test_id_ignores_provenance():
    d = Design.model_validate_json(FIX.read_text())
    e = d.model_copy(update={"provenance": d.provenance.model_copy(update={"round": 7})})
    assert d.design_id == e.design_id


def test_id_changes_with_params():
    d = Design.model_validate_json(FIX.read_text())
    raw = json.loads(FIX.read_text())
    raw["hub"]["params"]["spacing_mm"] = 41
    assert Design.model_validate(raw).design_id != d.design_id


def test_extra_fields_rejected():
    bad = json.loads(FIX.read_text())
    bad["colour"] = "red"
    with pytest.raises(ValidationError):
        Design.model_validate(bad)


def test_fixture_is_nijs_p5():
    d = Design.model_validate_json(FIX.read_text())
    assert d.mount.type == "iso50" and d.hub.type == "palm"
    assert d.hub.params["finger_count"] == len(d.fingers) == 3
    pitches = [s.params["pitch_mm"] for s in d.fingers[0].segments]
    assert pitches == [13.6, 12.3, 11.5, 10, 9, 7, 6, 5.5, 5, 5, 5]  # 4.5 and 4 -> 5 (2026-10-14 decision)
    assert [lk.after for lk in d.fingers[0].locks] == [0, 1, 2, 3, 4]
    assert d.fingers[0].tendons[0].anchor_segment == 10


def test_dxl_joint_segment_allowed():
    raw = json.loads(FIX.read_text())
    raw["fingers"][0]["segments"][0] = {
        "type": "dxl_joint", "params": {"servo": "xl330_m288", "pitch_mm": 30}}
    d = Design.model_validate(raw)
    assert d.fingers[0].segments[0].type == "dxl_joint"


def test_exported_schema_matches(tmp_path):
    out = tmp_path / "schema.json"
    export_schema(str(out))
    assert json.loads(out.read_text()) == json.loads(pathlib.Path("grammar/schema.json").read_text())
