"""Parts the slicer cannot place (Task 20 blind smoke): return strips longer than the nozzle
area even on the diagonal, and parts lower than two layers. They are refused before the slicer
with a clear reason, reported per part, kept off the plates, and fail the DfM critic."""

import os
import pathlib

import pytest
import trimesh

from biogripper.compiler.cad.base import CompileResult, PartRecord
from biogripper.compiler.slice.slice_sh import (
    DEFAULT_SLICE_SH,
    DEFAULT_STUDIO,
    bed_limits,
    layer_mm,
    layout_plates,
    slice_parts,
)
from biogripper.critics.dfm import dfm_raw, dfm_report, fits_area, print_fit_problem

MATERIALS = "hardware/print-profiles/materials.yaml"
FIXTURE = pathlib.Path("tests/fixtures/blind_long_return_strip.json")  # blind seed 1001, design 2


def test_bed_limits_and_layer_from_mapping():
    area, z, layer = bed_limits("tpu95a", MATERIALS)
    assert area == (325.0, 320.0) and z == 325.0 and layer == 0.15
    assert bed_limits("pla", MATERIALS)[2] == 0.2
    assert layer_mm({"PROCESS": "0.12mm Fine @BBL H2D"}) == 0.12 and layer_mm({}) == 0.2


def test_fits_area_allows_the_diagonal():
    area = (325.0, 320.0)
    assert fits_area(354.9, 6.0, area)       # sliced alone in the smoke (c0 f1_return)
    assert not fits_area(480.5, 6.0, area)   # refused by the slicer (c4 f2_return)
    assert not fits_area(997.6, 6.0, area)
    assert fits_area(6.0, 300.0, area)


def test_print_fit_problem_reasons():
    assert print_fit_problem((80, 6, 3.4), (325, 320), 325, 0.2) is None
    assert "does not fit" in print_fit_problem((997.6, 6, 4.5), (325, 320), 325, 0.2)
    assert "does not fit" in print_fit_problem((50, 50, 330), (325, 320), 325, 0.2)
    assert "under 2 layers" in print_fit_problem((50, 6, 0.3), (325, 320), 325, 0.2)


def test_layout_puts_an_oversize_part_on_its_own_plate():
    meshes = [trimesh.creation.box((355, 6, 3.4)), trimesh.creation.box((20, 20, 10)),
              trimesh.creation.box((20, 20, 10))]
    plates = layout_plates(meshes)
    assert [len(p) for p in plates] == [2, 1]
    assert plates[1][0].extents[0] == pytest.approx(355)


def _parts(tmp_path, dims):
    folder = tmp_path / "build" / "d1"
    folder.mkdir(parents=True)
    parts = []
    for name, d in dims.items():
        stl = folder / f"{name}.stl"
        trimesh.creation.box(d).export(stl)
        parts.append(PartRecord(name, str(stl), "", "pla", 10.0, 1.0, False, "flat"))
    return folder, CompileResult(design_id="d1", parts=parts)


def test_refused_parts_reported_per_part_and_kept_off_the_plate(fake_slicer):
    tmp_path, mats = fake_slicer
    folder, res = _parts(tmp_path, {"seg": (20, 18, 16), "f0_return": (997.6, 6, 4.53),
                                    "shim": (30, 6, 0.3)})
    out = slice_parts(res, materials=str(mats))
    assert out.status == "failed"
    rows = {r["part"]: r for r in out.per_part}
    assert rows["seg"]["status"] == "ok" and rows["seg"]["grams"] > 0
    assert rows["f0_return"]["status"] == "failed" and "does not fit" in rows["f0_return"]["reason"]
    assert rows["shim"]["status"] == "failed" and "under 2 layers" in rows["shim"]["reason"]
    assert "f0_return: not sliced" in out.reason
    assert out.plates == {"pla": str(folder / "plate-pla.gcode.3mf")} and out.per_plate[0]["parts"] == 1


def test_slicer_message_kept_in_per_part(fake_slicer):
    tmp_path, mats = fake_slicer
    _folder, res = _parts(tmp_path, {"a": (10, 8, 6), "b": (10, 8, 6)})
    res.parts[1].material = "tpu95a"   # the fake slicer fails this filament
    out = slice_parts(res, materials=str(mats), plates=False)
    rows = {r["part"]: r for r in out.per_part}
    assert rows["a"]["status"] == "ok"
    assert rows["b"] == {"part": "b", "material": "tpu95a", "status": "failed", "reason": "slice: failed code -68"}


def test_dfm_fails_the_long_strip(tmp_path):
    _folder, res = _parts(tmp_path, {"seg": (20, 18, 16), "f0_return": (997.6, 6, 4.53)})
    from biogripper.compiler.slice.slice_sh import SliceResult

    rep = dfm_report(dfm_raw(res, SliceResult("unavailable"), {}, materials=MATERIALS), qwen=None)
    assert rep["status"] == "fail"
    assert any(r.startswith("f0_return:") and "does not fit" in r for r in rep["reasons"])
    assert {p["part"]: p["print_fit"] for p in rep["per_part"]}["seg"] is None


@pytest.mark.slow
def test_blind_design_long_return_strip_real(tmp_path):
    """Design 2ea185969dba: eleven 90.7 mm fin rays give finger 0 a 997.6 mm PLA return strip.
    Before the fix the slicer answered code -50 for the strip and for the PLA plate."""
    if not (pathlib.Path(os.environ.get("BIOGRIPPER_SLICE_SH", DEFAULT_SLICE_SH)).exists()
            and os.access(os.environ.get("BAMBU_STUDIO", DEFAULT_STUDIO), os.X_OK)):
        pytest.skip("slice.sh or Bambu Studio not installed")
    from biogripper.compiler.cad.assemble import compile_design
    from biogripper.grammar.bricks import load_registry
    from biogripper.grammar.schema import Design

    d = Design.model_validate_json(FIXTURE.read_text())
    res = compile_design(d, load_registry(), root=tmp_path, finger=0)
    out = slice_parts(res)
    rows = {r["part"]: r for r in out.per_part}
    assert len(rows) == len(res.parts)
    assert rows["f0_return"]["status"] == "failed" and "does not fit" in rows["f0_return"]["reason"]
    assert all(r["status"] == "ok" for n, r in rows.items() if n != "f0_return"), out.reason
    assert out.reason.count("\n") == 0   # the strip only: every plate slices
    assert "pla" in out.plates and pathlib.Path(out.plates["pla"]).exists()
