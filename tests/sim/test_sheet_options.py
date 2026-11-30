"""Options of the 2026-10-20 sheet convergence study (docs/research/2026-10-20-sheet-convergence.md):
sheet bending, backend solver settings and substeps, the press grasp and the mass held rule.
Every default stays as it was."""

import pathlib

import mujoco
import numpy as np
import pytest

from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.schema import Design
from biogripper.sim import protocol as P
from biogripper.sim import tasks as T
from biogripper.sim.backend import MujocoBackend

CONTROL = pathlib.Path("tests/sim/data/rq85_pinch_control.json")


def _sheet(elem=0.010, fold="eight", **opts):
    t = T.with_pad_model(T.with_pad(T.get_task("S1"), *T.fold_dims(fold)), "sheet", elem)
    return T.with_sheet_options(t, **opts)


def test_defaults_unchanged():
    assert T.PAD_SHEET_BEND_NM is None and P.PAD_HELD_RULE == "vertices" and P.PAD_GRASP == {"rule": "close"}
    t = _sheet()
    assert T.pad_sheet_bend(t) is None and P.pad_held_rule(t) == "vertices" and P.pad_grasp(t)["rule"] == "close"
    assert "<elasticity" not in T.scene_xml(t, t.poses[0])
    s = P.protocol_settings()
    assert s["PAD_SHEET_BEND_NM"] is None and s["PAD_HELD_RULE"] == "vertices" and s["PAD_GRASP"] == {"rule": "close"}
    assert P.task_pad_model(t) == {"model": "sheet", "sheet_elem_m": 0.010}


def test_option_validation():
    with pytest.raises(ValueError):
        T.with_sheet_options(T.get_task("S1"), bending=1e-3)
    with pytest.raises(ValueError):
        P.pad_held_rule(_sheet(pad_held="area"))
    with pytest.raises(ValueError):
        P.pad_grasp(_sheet(pad_grasp={"rule": "press"}))     # press needs a depth
    with pytest.raises(ValueError):
        P.pad_grasp(_sheet(pad_grasp={"rule": "scoop"}))
    t = _sheet(pad_grasp={"rule": "press", "depth_m": 0.003}, pad_held="mass", pad_bend_nm=1e-3)
    meta = P.task_pad_model(t)
    assert meta["bend_nm"] == 1e-3 and meta["pad_held"] == "mass" and meta["pad_grasp"]["depth_m"] == 0.003


def test_bending_gives_the_requested_flexural_rigidity():
    """The XML Young's modulus makes MuJoCo's bending give D: a 50 mm cantilever strip of the
    folded-in-eight cloth on the 10 mm grid droops by w L^4 / (8 D) within 10 %."""
    t = _sheet(pad_bend_nm=1e-2)
    xml = T.scene_xml(t, t.poses[0])
    assert 'elastic2d="bend"' in xml
    th, sp, D = 0.0056, 0.010, 1e-2
    E = T.sheet_bend_young(D, th, sp)
    assert f'young="{E:.6g}"' in xml
    area_mass, L = 0.012 / (0.05 * 0.1), 0.05
    nx, ny = round(L / sp) + 2, 4
    mass = area_mass * (nx - 1) * sp * (ny - 1) * sp
    pins = " ".join(str(i) for i in range(2 * ny))
    strip = (f'<mujoco><option timestep="0.001" integrator="discrete"/><worldbody>'
             f'<flexcomp name="s" type="grid" dim="2" count="{nx} {ny} 1" spacing="{sp} {sp} 0.01" radius="0.0005" '
             f'mass="{mass}"><edge equality="true" damping="0.0005"/><elasticity young="{E}" poisson="0.3" '
             f'thickness="{th}" elastic2d="bend" damping="0"/><pin id="{pins}"/>'
             f'<contact contype="0" conaffinity="0"/></flexcomp></worldbody></mujoco>')
    m = mujoco.MjModel.from_xml_string(strip)
    d = mujoco.MjData(m)
    for _ in range(6000):
        mujoco.mj_step(m, d)
    V = d.flexvert_xpos
    droop = V[:2 * ny, 2].mean() - V[:, 2].min()
    assert droop == pytest.approx(area_mass * 9.81 * L**4 / (8 * D), rel=0.10)
    assert T.sheet_bend_ratio(0.004) == pytest.approx(0.341 + (0.377 - 0.341) * np.log(0.005 / 0.004) / np.log(2), rel=1e-6)
    assert T.sheet_bend_ratio(0.05) == 0.259   # clamped


def test_sim_opt_solver_and_substeps():
    """`sim_opt` sets the solver; substeps keep the protocol's 1 ms period with k MuJoCo steps."""
    reg, cal, be = load_registry(), CalibParams.load(), MujocoBackend(arm="none")
    d = Design.model_validate_json(CONTROL.read_text())
    t = _sheet(sim_opt={"solver": "CG", "substeps": 2, "iterations": 50})
    sc = be.build(d, reg, cal, t, t.poses[0])
    assert sc.model.opt.solver == mujoco.mjtSolver.mjSOL_CG and sc.model.opt.iterations == 50
    assert sc.model.opt.timestep == pytest.approx(0.0005) and sc.dt == pytest.approx(0.001)
    t0 = sc.data.time
    be.step(sc, 10)
    assert sc.steps == 10 and sc.data.time - t0 == pytest.approx(0.010)
    ref = be.build(d, reg, cal, _sheet(), t.poses[0])
    assert ref.model.opt.solver == mujoco.mjtSolver.mjSOL_NEWTON and ref.dt == pytest.approx(0.001) and ref.substeps == 1
    with pytest.raises(ValueError):
        be.build(d, reg, cal, _sheet(sim_opt={"timestep": 0.0005}), t.poses[0])


def test_full_contact_force_carries_the_resting_sheet():
    """`force_vector_full` (friction included) of the table on the sheet lying on the tray is its
    weight; the normal-only `force_vector` agrees on a flat table."""
    reg, cal, be = load_registry(), CalibParams.load(), MujocoBackend(arm="none")
    d = Design.model_validate_json(CONTROL.read_text())
    t = _sheet()
    sc = be.build(d, reg, cal, t, t.poses[0])
    be.step(sc, 300)
    pad, table = be.group(sc, flexes=("pad",)), be.group(sc, geom_prefixes=("table",))
    fz = be.force_vector_full(sc, table, pad)[2]
    assert fz == pytest.approx(0.012 * 9.81, rel=0.05)
    assert be.force_vector(sc, table, pad)[2] == pytest.approx(fz, rel=0.02)


def test_flex_mass_block_and_sheet():
    """The pad's mass: the sheet's vertex bodies, the trilinear block's node bodies (its vertices
    share them), 12 g both."""
    cal = CalibParams.load()
    t = T.get_task("S1")
    for model in ("block", "sheet"):
        tt = T.with_pad_model(T.with_pad(t, *T.fold_dims("eight")), model)
        m = mujoco.MjModel.from_xml_string(f"<mujoco><worldbody>{T.scene_xml(tt, tt.poses[0], cal)}</worldbody></mujoco>")
        assert P.flex_mass(m, mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_FLEX, "pad")) == pytest.approx(0.012)


def test_press_grasp_and_mass_rule_trial():
    """One sheet trial (S1 pose 0, fold eight, 12.5 mm grid) with the press grasp and the mass
    held rule: it completes, reports the weight share carried at the end and judges "held" by it."""
    reg, cal, be = load_registry(), CalibParams.load(), MujocoBackend()
    d = Design.model_validate_json(CONTROL.read_text())
    t = _sheet(0.0125, pad_grasp={"rule": "press", "depth_m": 0.0028}, pad_held="mass")
    info = P.rest_info(d, reg, cal, be)
    r = P.run_trial(d, reg, cal, t, t.poses[0], be, 0.1406, info)
    assert r.reached and r.pad_support is not None and np.isfinite(r.pad_support)
    assert r.retained == (r.pad_support >= P.PAD_HELD_MASS_FRAC)
