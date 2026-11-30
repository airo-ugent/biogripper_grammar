"""DfM critic. Task 11's CompileResult/PartRecord and Task 13's SliceResult are not in main yet;
the stand-ins below carry the plan's field names (Task 11 and Task 13 interfaces)."""
import json
from dataclasses import dataclass, field
from typing import ClassVar

import trimesh
from typer.testing import CliRunner

from biogripper.critics.dfm import dfm_raw, dfm_report


@dataclass
class PartRecord:
    name: str
    stl: str
    step: str
    material: str
    volume_mm3: float
    mass_g: float
    restricted: bool
    orientation: str


@dataclass
class CompileResult:
    design_id: str
    parts: list
    bom: list = field(default_factory=list)
    assembly_steps: int = 0
    inserts: int = 0
    mass_g: float = 0.0
    restricted: bool = False


@dataclass
class SliceResult:
    status: str
    time_s: float = 0.0
    grams: float = 0.0
    support_g: float = 0.0
    per_part: list = field(default_factory=list)
    plates: dict = field(default_factory=dict)
    reason: str = ""


def part(tmp_path, mesh, name="f0_seg00", orientation="flat"):
    p = tmp_path / f"{name}.stl"
    mesh.export(p)
    return PartRecord(name, str(p), "", "tpu95a", 1000, 1.2, False, orientation)


def box(*e):
    return trimesh.creation.box(extents=e)


def test_open_mesh_fails(tmp_path):
    m = box(10, 10, 10)
    m.faces = m.faces[:-1]
    res = CompileResult("x", parts=[part(tmp_path, m)])
    rep = dfm_report(dfm_raw(res, SliceResult("unavailable", reason="no cli"), {}), qwen=None)
    assert rep["status"] == "fail" and any("watertight" in r for r in rep["reasons"])


def test_slicer_unavailable_is_warn_not_fail(tmp_path):
    res = CompileResult("x", parts=[part(tmp_path, box(10, 10, 10))])
    rep = dfm_report(dfm_raw(res, SliceResult("unavailable", reason="no cli"), {}), qwen=None)
    assert rep["status"] == "warn" and rep["per_part"][0]["overhang_fraction"] == 0.0


def test_box_with_slicer_passes_and_carries_slicer_figures(tmp_path):
    res = CompileResult("x", parts=[part(tmp_path, box(10, 10, 10))])
    sl = SliceResult("ok", time_s=1200, grams=3.6, per_part=[{"part": "f0_seg00", "time_s": 1200, "grams": 3.6}])
    rep = dfm_report(dfm_raw(res, sl, {}), qwen=None)
    assert rep["status"] == "pass" and rep["reasons"] == [] and rep["grams"] == 3.6
    pp = rep["per_part"][0]
    assert pp["slicer_grams"] == 3.6 and abs(pp["min_thickness_mm"] - 10) < 0.5 and pp["watertight"]


def test_thin_wall_fails_against_registry_minimum(tmp_path):
    reg = {"vertebra": {"family": "segment", "printability": {"min_wall_mm": {"tpu95a": 1.2}, "max_overhang_deg": 50}}}
    res = CompileResult("x", parts=[part(tmp_path, box(10, 10, 0.6))])
    rep = dfm_report(dfm_raw(res, SliceResult("ok"), reg), qwen=None)
    assert rep["status"] == "fail" and rep["per_part"][0]["min_wall_mm"] == 1.2
    assert any("thickness" in r for r in rep["reasons"])


def test_overhang_at_declared_orientation(tmp_path):
    # a T: the cap overhangs the stem by 10 mm each side when printed flat
    stem = box(4, 4, 10)
    cap = box(24, 4, 2)
    cap.apply_translation((0, 0, 6))
    t = trimesh.util.concatenate([stem, cap])  # 96 of 496 mm2 face down off the bed
    flat = dfm_raw(CompileResult("x", parts=[part(tmp_path, t)]), SliceResult("ok"), {})
    assert abs(flat["parts"][0]["overhang_fraction"] - 96 / 496) < 0.01
    # stood on its side (y up) the cap's underside is vertical; only the -y faces point down,
    # and those of the lowest layer sit on the bed
    side = dfm_raw(CompileResult("x", parts=[part(tmp_path, t, orientation="pin_axis_vertical")]),
                   SliceResult("ok"), {})
    assert side["parts"][0]["overhang_fraction"] == 0.0


def test_unreadable_mesh_is_error(tmp_path):
    res = CompileResult("x", parts=[PartRecord("p", str(tmp_path / "missing.stl"), "", "pla", 1, 1, False, "flat")])
    rep = dfm_report(dfm_raw(res, SliceResult("ok"), {}), qwen=None)
    assert rep["status"] == "error"


def test_qwen_never_changes_status(tmp_path, monkeypatch):
    monkeypatch.setenv("BIOGRIPPER_USAGE", str(tmp_path / "usage.csv"))

    class FakeQwen:
        model = "m"
        last_usage: ClassVar[dict] = {"prompt_tokens": 1, "completion_tokens": 1, "calls": 1}

        def json(self, system, user, schema, retries=1):
            return {"summary": "All parts pass.", "top_reasons": []}

    m = box(10, 10, 10)
    m.faces = m.faces[:-1]
    rep = dfm_report(dfm_raw(CompileResult("x", parts=[part(tmp_path, m)]), SliceResult("ok"), {}), qwen=FakeQwen())
    assert rep["status"] == "fail" and rep["summary"] == "All parts pass."


def test_cli_dfm_no_qwen(tmp_path):
    from biogripper.cli import app

    p = part(tmp_path, box(10, 10, 10))
    cj = tmp_path / "compile.json"
    cj.write_text(json.dumps({"design_id": "d1", "parts": [{**p.__dict__, "stl": "f0_seg00.stl"}]}))
    r = CliRunner().invoke(app, ["dfm", str(cj), "--no-qwen"])
    assert r.exit_code == 0, r.output
    rep = json.loads((tmp_path / "dfm.json").read_text())
    assert rep["status"] == "warn" and rep["design_id"] == "d1"
