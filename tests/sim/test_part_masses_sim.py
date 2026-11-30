"""Compiled part masses in the protocol back end and the brick benches
(docs/research/2026-10-20-mjcf-masses.md)."""

import pathlib
from types import SimpleNamespace

import mujoco
import pytest

from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.schema import Design
from biogripper.sim import bench as B
from biogripper.sim import protocol as P
from biogripper.sim.backend import MujocoBackend

FIX = pathlib.Path("tests/fixtures/vertebral_3finger.json")


@pytest.fixture(scope="module")
def setup():
    return Design.model_validate_json(FIX.read_text()), load_registry(), CalibParams.load()


def _mass(m, name):
    return float(m.body_mass[mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, name)])


def test_backend_builds_a_design_with_its_compiled_masses(setup):
    d, reg, cal = setup
    be = MujocoBackend(arm="none")
    pm = {"f0_seg0": 0.004, "f0_tip": 0.001}
    be2 = be.with_part_masses(d.design_id, pm)
    assert be.part_masses == {} and be2.arm == "none"
    m0 = be.build(d, reg, cal, None, None, scene_xml="").model
    m1 = be2.build(d, reg, cal, None, None, scene_xml="").model
    assert _mass(m1, "f0_seg0") == pytest.approx(0.004) and _mass(m1, "f0_tip") == pytest.approx(0.001)
    assert _mass(m1, "f1_seg0") == _mass(m0, "f1_seg0")
    assert _mass(m0, "f0_seg0") != pytest.approx(0.004)
    # another design id: box estimate
    other = be.with_part_masses("not-this-design", pm)
    assert _mass(other.build(d, reg, cal, None, None, scene_xml="").model, "f0_seg0") == _mass(m0, "f0_seg0")


def test_protocol_trial_jobs_carry_the_masses(setup, monkeypatch):
    d, reg, cal = setup
    seen = []

    def fake_run_trial(design, reg_, cal_, task, pose, backend, g_star, info, recorder=None):
        seen.append(backend.part_masses.get(design.design_id))
        return "ok"

    monkeypatch.setattr(P, "run_trial", fake_run_trial)
    be = MujocoBackend(arm="none").with_part_masses(d.design_id, {"f0_seg0": 0.004})

    task = SimpleNamespace(platform_height_m=0.75, poses=[object()])
    out = P.run_protocol(d, reg, cal, [task], be, poses=1, g_star=0.5, calib={"info": object(), "g_star": 0.5})
    assert out == ["ok"] and seen == [{"f0_seg0": 0.004}]


def test_bench_masses_follow_the_cad_pieces(setup):
    _, reg, cal = setup
    cfg = B.load_bench_config()
    params = {"pitch_mm": 9.0}
    assert B.bench_masses("vertebra", params, reg, cal, {**cfg, "body_mass": "box"}) == {}
    comp = {**cfg, "body_mass": "compiled"}
    bm = B.bench_masses("vertebra", params, reg, cal, comp)
    n = int(cfg["groups"]["segments"]["n_segments"])
    assert sorted(bm) == sorted(f"f0_seg{j}" for j in range(n))
    grams = B.print_grams("vertebra", B.bench_parts("vertebra", params, reg, cfg), reg, cal, params)
    assert 1000 * sum(bm.values()) == pytest.approx(grams, rel=1e-9)
    m = B.segment_model("vertebra", params, reg, cal, comp)
    for j in range(n):
        assert _mass(m, f"f0_seg{j}") == pytest.approx(bm[f"f0_seg{j}"], rel=1e-6)
    # tip_nail_scoop: pad and nail
    tm = B.bench_masses("tip_nail_scoop", {}, reg, cal, comp)
    assert set(tm) == {"f0_tip", "f0_tip_nail"} and all(v > 0 for v in tm.values())
    sm, _ = B.scoop_model("tip_nail_scoop", {}, reg, cal, comp)
    assert _mass(sm, "f0_tip") + (_mass(sm, "f0_tip_nail") if mujoco.mj_name2id(
        sm, mujoco.mjtObj.mjOBJ_BODY, "f0_tip_nail") >= 0 else 0.0) == pytest.approx(sum(tm.values()), rel=1e-6)
