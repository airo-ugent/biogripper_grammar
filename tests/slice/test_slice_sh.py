import json
import os
import pathlib
import shutil

import pytest
import trimesh
import yaml

from biogripper.compiler.cad.base import CompileResult, PartRecord
from biogripper.compiler.slice.slice_sh import (
    DEFAULT_SLICE_SH,
    DEFAULT_STUDIO,
    SliceResult,
    _broadcast,
    build_overlay,
    layout_plates,
    load_materials,
    parse_slice_info,
    slice_parts,
)

MATERIALS = "hardware/print-profiles/materials.yaml"
REAL_INFO = """<?xml version="1.0" encoding="UTF-8"?>
<config>
  <plate>
    <metadata key="prediction" value="1385"/>
    <metadata key="weight" value="2.38"/>
    <metadata key="support_used" value="false"/>
    <metadata key="filament_maps" value="2"/>
    <filament id="1" tray_info_idx="GFU98" type="TPU-AMS" color="#00AE42" used_m="0.79" used_g="2.38" group_id="1" nozzle_diameter="0.40" volume_type="Standard" used_for_object="true" used_for_support="false" total_load_time="26.00" total_unload_time="0.00"/>
  </plate>
</config>"""


def _part(tmp_path, name="a", material="pla"):
    return PartRecord(name, str(tmp_path / f"{name}.stl"), "", material, 1.0, 1.0, False, "flat")


def test_missing_slice_sh_is_unavailable_not_exception(monkeypatch, tmp_path):
    monkeypatch.setenv("BIOGRIPPER_SLICE_SH", str(tmp_path / "nope.sh"))
    res = CompileResult(design_id="x", parts=[_part(tmp_path)])
    out = slice_parts(res)
    assert isinstance(out, SliceResult) and out.status == "unavailable" and "slice.sh" in out.reason


def test_parse_slice_info():
    xml = ('<config><plate><metadata key="prediction" value="5432"/><metadata key="weight" value="12.34"/>'
           '<filament id="1" used_g="12.34" support_used_g="1.10"/></plate></config>')
    t, g, sup = parse_slice_info(xml)
    assert t == 5432.0 and g == 12.34 and sup == 1.10


def test_parse_real_slice_info_and_support_filament():
    assert parse_slice_info(REAL_INFO) == (1385.0, 2.38, 0.0)
    with_support = REAL_INFO.replace(
        "</plate>", '<filament id="2" used_g="0.75" used_for_object="false" used_for_support="true"/></plate>')
    assert parse_slice_info(with_support)[2] == 0.75


def test_material_mapping_h2d_external_spools():
    m = yaml.safe_load(pathlib.Path(MATERIALS).read_text())
    # Since 2026-10-15 (request 6): AMS off the printer, TPU 95A on the right nozzle from an
    # external spool, PLA on the left; PETG stays mapped to the right until the AMS returns.
    assert m["tpu95a"]["EXTRUDER"] == 2 and m["tpu95a"]["feed"] == "external"
    assert m["pla"]["EXTRUDER"] == 1 and m["pla"]["feed"] == "external"
    assert m["petg"]["EXTRUDER"] == 2
    assert all("H2D" in m[k]["PRINTER"] for k in ("pla", "petg", "tpu95a"))
    assert m["machine"]["build_volume_mm"] == [350, 320, 325]
    assert set(load_materials(MATERIALS)) == {"pla", "petg", "tpu95a"}
    tpu = m["tpu95a"]["overrides"]
    assert tpu["process"]["outer_wall_speed"] == "20"
    assert float(tpu["filament"]["filament_retraction_length"]) <= 0.8


def test_profile_names_exist_in_bambu_studio():
    profiles = pathlib.Path(os.environ.get("BAMBU_STUDIO", DEFAULT_STUDIO)).parent / "resources/profiles/BBL"
    if not profiles.is_dir():
        pytest.skip("Bambu Studio not installed")
    names = {}
    for kind in ("machine", "process", "filament"):
        names[kind] = {json.loads(f.read_text()).get("name") for f in (profiles / kind).glob("*.json")}
    for k, m in load_materials(MATERIALS).items():
        assert m["PRINTER"] in names["machine"], k
        assert m["PROCESS"] in names["process"], k
        assert m["FILAMENT"] in names["filament"], k


def test_broadcast_matches_profile_shape():
    assert _broadcast(["200", "500", "500"], "20") == ["20", "20", "20"]
    assert _broadcast("0.2", 0.15) == "0.15"
    with pytest.raises(TypeError):
        _broadcast("0", True)


def test_layout_plates_rows_gap_and_split():
    boxes = [trimesh.creation.box((40, 30, 10)) for _ in range(20)]
    plates = layout_plates(boxes, xy=(100, 100), gap=5)
    assert sum(len(p) for p in plates) == 20 and len(plates) == 4  # 2 per row, 3 rows: 6 per plate
    first = plates[0]
    for i, a in enumerate(first):
        assert a.bounds[0][2] == pytest.approx(0)
        for b in first[i + 1:]:  # no overlap, at least the gap apart on one axis
            dx = max(b.bounds[0][0] - a.bounds[1][0], a.bounds[0][0] - b.bounds[1][0])
            dy = max(b.bounds[0][1] - a.bounds[1][1], a.bounds[0][1] - b.bounds[1][1])
            assert max(dx, dy) >= 5 - 1e-6



def _compiled(tmp_path, materials=("pla", "pla")):
    folder = tmp_path / "build" / "d1"
    folder.mkdir(parents=True)
    parts = []
    for i, mat in enumerate(materials):
        stl = folder / f"p{i}.stl"
        trimesh.creation.box((10, 8, 6)).export(stl)
        parts.append(PartRecord(f"p{i}", str(stl), "", mat, 480.0, 0.6, False, "flat"))
    return folder, CompileResult(design_id="d1", parts=parts)


def test_slice_parts_with_fake_slicer(fake_slicer):
    tmp_path, mats = fake_slicer
    folder, res = _compiled(tmp_path)
    out = slice_parts(res, materials=str(mats))
    assert out.status == "ok", out.reason
    assert [r["part"] for r in out.per_part] == ["p0", "p1"]
    assert out.time_s == 1200.0 and out.grams == 3.0
    assert out.support_estimated and all(r["support_estimated"] for r in out.per_part)
    assert out.plates == {"pla": str(folder / "plate-pla.gcode.3mf")}
    assert out.per_plate[0]["parts"] == 2 and (folder / "slice" / "plate-pla.stl").exists()


def test_failed_part_and_unknown_material(fake_slicer):
    tmp_path, mats = fake_slicer
    _, res = _compiled(tmp_path, ("pla", "tpu95a"))
    out = slice_parts(res, materials=str(mats), plates=False)
    assert out.status == "failed" and "p1" in out.reason and len(out.per_part) == 2
    assert [r["status"] for r in out.per_part] == ["ok", "failed"]
    _, res2 = _compiled(tmp_path / "x", ("petg",))
    out2 = slice_parts(res2, materials=str(mats))
    assert out2.status == "failed" and "petg" in out2.reason


def test_cli_writes_slice_json(fake_slicer):
    from typer.testing import CliRunner

    from biogripper.cli import app

    tmp_path, mats = fake_slicer
    folder, res = _compiled(tmp_path)
    (folder / "compile.json").write_text(json.dumps(res.to_dict()))
    r = CliRunner().invoke(app, ["slice", str(folder / "compile.json"), "--materials", str(mats)])
    assert r.exit_code == 0, r.output
    data = json.loads((folder / "slice.json").read_text())
    assert data["status"] == "ok" and data["plates"]["pla"].endswith("plate-pla.gcode.3mf")


def test_overlay_derives_profiles(tmp_path):
    flatten = pathlib.Path(DEFAULT_SLICE_SH).parent / "flatten_profile.py"
    if not flatten.exists():
        pytest.skip("bambu-agent not installed")
    tools = tmp_path / "tools"
    tools.mkdir()
    shutil.copy(flatten, tools / "flatten_profile.py")
    (tools / "slice.sh").write_text("#!/bin/sh\n")
    bbl = tmp_path / "studio" / "resources" / "profiles" / "BBL"
    for kind in ("machine", "process", "filament"):
        (bbl / kind).mkdir(parents=True)
    (bbl / "process" / "base.json").write_text(json.dumps({"name": "P base", "outer_wall_speed": ["200", "500"]}))
    (bbl / "process" / "p.json").write_text(json.dumps({"name": "P", "inherits": "P base", "layer_height": "0.2"}))
    (bbl / "filament" / "f.json").write_text(json.dumps({"name": "F", "nozzle_temperature": ["230"]}))
    studio = tmp_path / "studio" / "AppRun"
    studio.write_text("#!/bin/sh\n")
    mats = {"tpu95a": {"PROCESS": "P", "FILAMENT": "F", "overrides": {
        "process": {"outer_wall_speed": "20", "layer_height": "0.15"},
        "filament": {"nozzle_temperature": "240"}}},
        "pla": {"PROCESS": "P", "FILAMENT": "F"}}
    env = build_overlay(str(tools / "slice.sh"), str(studio), mats, str(tmp_path / "work"))
    assert set(env) == {"tpu95a"}
    e = env["tpu95a"]
    root = pathlib.Path(e["BAMBU_STUDIO"]).parent
    assert os.path.realpath(e["BAMBU_STUDIO"]) == os.path.realpath(studio)
    proc = json.loads((root / "resources/profiles/BBL/process" / f"{e['PROCESS']}.json").read_text())
    assert proc["inherits"] == "P" and proc["outer_wall_speed"] == ["20", "20"] and proc["layer_height"] == "0.15"
    fil = json.loads((root / "resources/profiles/BBL/filament" / f"{e['FILAMENT']}.json").read_text())
    assert fil["nozzle_temperature"] == ["240"]
    assert (root / "resources/profiles/BBL/process/p.json").is_symlink()


@pytest.mark.slow
def test_slice_vertebral_finger_real(tmp_path):
    """The eleven vertebrae of finger 0 of the fixture through the real slice.sh."""
    if not (pathlib.Path(os.environ.get("BIOGRIPPER_SLICE_SH", DEFAULT_SLICE_SH)).exists()
            and os.access(os.environ.get("BAMBU_STUDIO", DEFAULT_STUDIO), os.X_OK)):
        pytest.skip("slice.sh or Bambu Studio not installed")
    from biogripper.compiler.cad.assemble import compile_design
    from biogripper.grammar.bricks import load_registry
    from biogripper.grammar.schema import Design

    d = Design.model_validate_json(pathlib.Path("tests/fixtures/vertebral_3finger.json").read_text())
    res = compile_design(d, load_registry(), root=tmp_path, finger=0)
    segs = [p for p in res.parts if "_seg" in p.name]
    assert len(segs) == 11
    out = slice_parts(res)
    assert out.status == "ok", out.reason
    assert len(out.per_part) == len(res.parts)
    assert all(r["time_s"] > 0 and r["grams"] > 0 for r in out.per_part)
    # since Task 12 finger 0 also has its PETG root, PLA spool, TPU tip and TPU return strip;
    # since 2026-10-16 its TPU link-loop sheet (docs/decisions/2026-10-16-chain-joint-links.md)
    plate = next(pl for pl in out.per_plate if pl["material"] == "tpu95a")
    assert plate["parts"] == 14 and plate["grams"] > 0
    assert pathlib.Path(out.plates["tpu95a"]).exists()
