"""Per-part slicer settings (`infill_pct` -> `sparse_infill_density`), 2026-10-20."""

import json
import pathlib
import shutil
import zipfile

import pytest
import trimesh

from biogripper.compiler.cad.base import CompileResult, PartRecord, slicer_settings
from biogripper.compiler.slice.slice_sh import (
    DEFAULT_SLICE_SH,
    build_overlay,
    group_tag,
    print_groups,
    slice_parts,
)


def test_slicer_settings_from_explicit_params_only():
    assert slicer_settings({"infill_pct": 30, "length_mm": 18}) == {"sparse_infill_density": "30%"}
    assert slicer_settings({"infill_pct": 12.5, "wall_loops": 4}) == {
        "sparse_infill_density": "12.5%", "wall_loops": "4"}
    assert slicer_settings({}) == {}


def test_group_tag_and_print_groups():
    assert group_tag("tpu95a", {}) == "tpu95a"
    assert group_tag("tpu95a", {"sparse_infill_density": "30%"}) == "tpu95a-infill30"
    assert group_tag("pla", {"wall_loops": "4", "sparse_infill_density": "50%"}) == "pla-infill50-walls4"
    mats = {"tpu95a": {"FILAMENT": "F", "overrides": {"process": {"sparse_infill_density": "8%",
                                                                   "wall_loops": "3"}}}}
    a = PartRecord("a", "a.stl", "", "tpu95a", 1, 1, False, "flat")
    b = PartRecord("b", "b.stl", "", "tpu95a", 1, 1, False, "flat",
                   slicer={"sparse_infill_density": "30%"})
    g = print_groups([a, b], mats)
    assert set(g) == {"tpu95a", "tpu95a-infill30"}
    assert g["tpu95a"] is mats["tpu95a"]  # no settings: the material's own entry
    assert g["tpu95a-infill30"]["overrides"]["process"] == {"sparse_infill_density": "30%",
                                                            "wall_loops": "3"}
    assert mats["tpu95a"]["overrides"]["process"]["sparse_infill_density"] == "8%"  # not mutated


def _compiled(tmp_path, materials):
    folder = tmp_path / "build" / "d1"
    folder.mkdir(parents=True)
    parts = []
    for i, mat in enumerate(materials):
        stl = folder / f"p{i}.stl"
        trimesh.creation.box((10, 8, 6)).export(stl)
        parts.append(PartRecord(f"p{i}", str(stl), "", mat, 480.0, 0.6, False, "flat"))
    return folder, CompileResult(design_id="d1", parts=parts)


def _process_of(target):
    with zipfile.ZipFile(target) as z:
        return z.read("Metadata/env.txt").decode().split("|")[2]


def test_parts_with_infill_get_own_profile_and_plate(fake_slicer, monkeypatch):
    from biogripper.compiler.slice import slice_sh

    monkeypatch.setattr(slice_sh, "_flatten", lambda *a, **k: {})  # the fake has no flatten_profile.py
    tmp_path, mats = fake_slicer
    for kind in ("machine", "process", "filament"):
        (tmp_path / "studio" / "resources" / "profiles" / "BBL" / kind).mkdir(parents=True)
    _, res = _compiled(tmp_path, ("pla", "pla", "pla"))
    res.parts[1].slicer = {"sparse_infill_density": "30%"}
    out = slice_parts(res, materials=str(mats))
    assert out.status == "ok", out.reason
    assert set(out.plates) == {"pla", "pla-infill30"}
    by_plate = {p["plate"]: p for p in out.per_plate}
    assert by_plate["pla"]["parts"] == 2 and "slicer" not in by_plate["pla"]
    assert by_plate["pla-infill30"]["parts"] == 1
    assert by_plate["pla-infill30"]["slicer"] == {"sparse_infill_density": "30%"}
    assert out.per_part[1]["slicer"] == {"sparse_infill_density": "30%"}
    assert _process_of(out.per_part[0]["gcode_3mf"]) == ""  # the material's profile, unchanged
    assert _process_of(out.per_part[1]["gcode_3mf"]).endswith("biogripper pla-infill30")
    assert _process_of(out.plates["pla-infill30"]).endswith("biogripper pla-infill30")


def test_overlay_writes_part_infill_into_derived_process(tmp_path):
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
    (bbl / "process" / "p.json").write_text(json.dumps({"name": "P", "sparse_infill_density": "15%"}))
    studio = tmp_path / "studio" / "AppRun"
    studio.write_text("#!/bin/sh\n")
    mats = {"tpu95a": {"PROCESS": "P", "FILAMENT": "F",
                       "overrides": {"process": {"sparse_infill_density": "8%"}}}}
    parts = [PartRecord("a", "", "", "tpu95a", 1, 1, False, "flat"),
             PartRecord("b", "", "", "tpu95a", 1, 1, False, "flat",
                        slicer={"sparse_infill_density": "40%"})]
    env = build_overlay(str(tools / "slice.sh"), str(studio), print_groups(parts, mats),
                        str(tmp_path / "work"))
    root = pathlib.Path(env["tpu95a"]["BAMBU_STUDIO"]).parent / "resources/profiles/BBL/process"
    base = json.loads((root / f"{env['tpu95a']['PROCESS']}.json").read_text())
    part = json.loads((root / f"{env['tpu95a-infill40']['PROCESS']}.json").read_text())
    assert base["sparse_infill_density"] == "8%" and part["sparse_infill_density"] == "40%"


def test_compile_records_explicit_infill_only(tmp_path):
    from biogripper.compiler.cad.assemble import compile_design
    from biogripper.grammar.bricks import load_registry
    from biogripper.grammar.schema import Design

    raw = json.loads(pathlib.Path("tests/fixtures/first_finger_cfd08e0de7ef.json").read_text())
    f0 = raw["fingers"][0]
    f0["tip"]["params"]["infill_pct"] = 40
    f0["segments"][0]["params"]["infill_pct"] = 25
    d = Design.model_validate(raw)
    res = compile_design(d, load_registry(), root=tmp_path, finger=0)
    by = {p.name: p for p in res.parts}
    assert by["f0_tip"].slicer == {"sparse_infill_density": "40%"}
    assert by["f0_seg00"].slicer == {"sparse_infill_density": "25%"}
    assert by["f0_seg01"].slicer == {}  # brick default: the material profile prints it
    assert by["f0_root"].slicer == {}
