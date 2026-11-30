"""Print orientation keys (decision docs/decisions/2026-10-14-print-orientation-keys.md): every
key a brick declares resolves to an up vector in `ORIENT_UP`, and an unknown key fails the DfM
critic, the slicer wrapper and the validator instead of falling back to `flat`."""
import pathlib

import numpy as np
import pytest
import trimesh
import yaml

from biogripper.compiler.cad.base import CompileResult, PartRecord
from biogripper.compiler.slice.slice_sh import oriented_mesh, slice_parts
from biogripper.critics.dfm import (
    ORIENT_UP,
    UnknownOrientation,
    dfm_raw,
    dfm_report,
    orient_up,
)
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.validate import orientation_errors

BRICKS = sorted(pathlib.Path("grammar/bricks").glob("*.yaml"))


@pytest.mark.parametrize("path", BRICKS, ids=lambda p: p.stem)
def test_every_declared_orientation_resolves(path):
    key = (yaml.safe_load(path.read_text()).get("printability") or {}).get("orientation")
    if key is None:          # no printed part (taper, host_jaw)
        return
    up = orient_up(str(key))
    assert np.linalg.norm(up) == pytest.approx(1.0)


def test_registry_has_no_orientation_errors():
    reg = load_registry()
    assert [e for spec in reg.values() for e in orientation_errors(spec)] == []


def test_flange_frames_per_template():
    # mounts and palm: robot or mount side -Z on the bed; wrists: +X along the flange normal
    assert list(orient_up("flange_down")) == [0, 0, 1]
    assert list(orient_up("flange_up")) == [0, 0, -1]
    assert list(orient_up("proximal_down")) == [1, 0, 0]
    reg = load_registry()
    want = {"iso50": "flange_up", "rm49": "flange_down", "rq85_finger": "flange_down",
            "dg2f_tip": "flange_down", "palm": "flange_down", "finger_root": "proximal_down",
            "wrist": "wrist_axis_vertical", "dxl_wrist": "wrist_axis_reversed", "dxl_joint": "flat"}
    assert {n: reg[n].printability["orientation"] for n in want} == want


def test_unknown_key_raises():
    with pytest.raises(UnknownOrientation, match="flange_sideways"):
        orient_up("flange_sideways")


def test_dfm_fails_an_unknown_orientation(tmp_path):
    stl = tmp_path / "p.stl"
    trimesh.creation.box(extents=(10, 10, 10)).export(stl)
    res = CompileResult("x", parts=[PartRecord("w_ring", str(stl), "", "petg", 1000, 1.2, False, "nope")])
    rep = dfm_report(dfm_raw(res, type("S", (), {"status": "ok", "reason": ""})(), {}), qwen=None)
    assert rep["status"] == "fail"
    assert any("w_ring: unknown print orientation 'nope'" in r for r in rep["reasons"])


@pytest.mark.parametrize("key,up_axis", [("edge_flat", 1), ("wrist_axis_vertical", 0),
                                          ("wrist_axis_reversed", 0), ("flange_down", 2),
                                          ("proximal_down", 0)])
def test_slicer_wrapper_turns_each_key(tmp_path, key, up_axis):
    # a box 10 x 20 x 30: the slicer wrapper stands the part's up axis along +Z
    stl = tmp_path / "b.stl"
    trimesh.creation.box(extents=(10, 20, 30)).export(stl)
    m = oriented_mesh(str(stl), key)
    assert m.extents[2] == pytest.approx((10, 20, 30)[up_axis])
    assert m.bounds[0][2] == pytest.approx(0.0)


def test_slicer_wrapper_reversed_flips_the_part(tmp_path):
    # a step block: the wide end at +X; wrist_axis_reversed puts it on the bed
    wide = trimesh.creation.box(extents=(4, 20, 20))
    wide.apply_translation((3, 0, 0))
    thin = trimesh.creation.box(extents=(6, 6, 6))
    thin.apply_translation((-2, 0, 0))
    stl = tmp_path / "s.stl"
    trimesh.util.concatenate([wide, thin]).export(stl)
    m = oriented_mesh(str(stl), "wrist_axis_reversed")
    low = m.vertices[m.vertices[:, 2] < 1e-6]
    assert np.ptp(low[:, 0]) == pytest.approx(20, abs=0.01)


def test_slicer_refuses_an_unknown_orientation(fake_slicer):
    tmp_path, mats = fake_slicer
    folder = tmp_path / "build" / "d1"
    folder.mkdir(parents=True)
    parts = []
    for name, key in (("ok", "flat"), ("bad", "flange_sideways")):
        stl = folder / f"{name}.stl"
        trimesh.creation.box(extents=(10, 8, 6)).export(stl)
        parts.append(PartRecord(name, str(stl), "", "pla", 10.0, 1.0, False, key))
    out = slice_parts(CompileResult(design_id="d1", parts=parts), materials=str(mats), plates=False)
    rows = {r["part"]: r for r in out.per_part}
    assert out.status == "failed" and rows["ok"]["status"] == "ok"
    assert rows["bad"]["status"] == "failed" and "unknown print orientation" in rows["bad"]["reason"]


def test_validator_rejects_an_unknown_orientation():
    spec = load_registry()["iso50"].model_copy(deep=True)
    spec.printability["orientation"] = "flange_sideways"
    assert orientation_errors(spec) == ["print_orientation: iso50 declares unknown orientation 'flange_sideways'"]
    assert set(ORIENT_UP) >= {"edge_flat", "wrist_axis_vertical", "wrist_axis_reversed"}
