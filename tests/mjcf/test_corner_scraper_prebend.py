"""tip_corner_scraper `form: tooth_prebent` in MJCF and the tips bench (2026-11-17,
docs/decisions/2026-11-17-scraper-lip-prebend.md): the crown's meshes, cloth strips and site in
the as-drawn pose (the joint's zero), the stop at +theta_stop_deg putting them back on the wedge
outline; the corner run's gap equal to the wedge's on the stop. The tooth and the wedge models
are pinned to main in tests/cad/test_tip_corner_scraper_prebend.py."""

import math

import mujoco
import numpy as np
import pytest

from biogripper.compiler.cad.tips import TipCornerScraperCAD
from biogripper.compiler.mjcf.build_mjcf import corner_tooth_meshes
from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry
from biogripper.sim import bench as B

CAD = TipCornerScraperCAD()
FAM = "tip_corner_scraper"


@pytest.fixture(scope="module")
def ctx():
    return load_registry(), CalibParams.load(), B.load_bench_config()


def _pose(m, q):
    d = mujoco.MjData(m)
    d.qpos[m.jnt_qposadr[mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_JOINT, "f0_tip_neck")]] = q
    mujoco.mj_kinematics(m, d)
    return d


def test_meshes_are_the_tooth_meshes_turned(ctx):
    reg, _, cfg = ctx
    p = B.bench_parts(FAM, {"form": "tooth_prebent"}, reg, cfg)[0]
    t = B.bench_parts(FAM, {"form": "tooth"}, reg, cfg)[0]
    ng, ngt = CAD.neck_geometry(p), CAD.neck_geometry(t)
    lip, band, body = corner_tooth_meshes(CAD, p, ng)
    lip_t, band_t, body_t = corner_tooth_meshes(CAD, t, ngt)
    assert body == body_t
    pre = ng["prebend_deg"]
    for a, b in ((lip, lip_t), (band, band_t)):
        back = [CAD.turn(q, ng["hinge"], pre) for q in a]
        assert np.allclose(back, b, atol=1e-12)


def test_stop_puts_site_and_crown_on_the_wedge(ctx):
    reg, cal, cfg = ctx
    mp, _ = B.corner_model(FAM, {"form": "tooth_prebent"}, reg, cal, cfg, 0.0)
    mt, _ = B.corner_model(FAM, {"form": "tooth"}, reg, cal, cfg, 0.0)
    j = mujoco.mj_name2id(mp, mujoco.mjtObj.mjOBJ_JOINT, "f0_tip_neck")
    stop = mp.jnt_range[j][1]
    p = B.bench_parts(FAM, {"form": "tooth_prebent"}, reg, cfg)[0]
    assert math.degrees(stop) == pytest.approx(CAD.neck_geometry(p)["theta_stop_deg"], abs=1e-6)
    assert mp.jnt_range[j][0] == pytest.approx(mt.jnt_range[j][0])            # the free side as the tooth
    dp, dt = _pose(mp, stop), _pose(mt, 0.0)
    s = mujoco.mj_name2id(mp, mujoco.mjtObj.mjOBJ_SITE, "f0_tip")
    assert np.allclose(dp.site_xpos[s], dt.site_xpos[s], atol=1e-9)
    # as drawn (q = 0) the edge stands lower (dorsal) than the wedge's
    d0 = _pose(mp, 0.0)
    assert np.linalg.norm(d0.site_xpos[s] - dt.site_xpos[s]) > 3e-4
    # the cloth strips on the crown come back onto the tooth's
    for i in range(mp.nbody):
        name = mujoco.mj_id2name(mp, mujoco.mjtObj.mjOBJ_BODY, i)
        if name and name.startswith("cs"):
            k = mujoco.mj_name2id(mt, mujoco.mjtObj.mjOBJ_BODY, name)
            assert np.allclose(dp.xpos[i], dt.xpos[k], atol=2e-6), name   # strip pos written to 1 um


@pytest.mark.parametrize("tilt,gap", [(0.0, 2.00), (5.0, 1.61), (10.0, 1.21)])
def test_corner_run_on_the_stop_restores_the_wedge_gap(ctx, tilt, gap):
    """The 5 N press closes the slit (neck on its stop every scored step) and the body gap is
    the wedge's: 1.21 mm at +10 deg against 0.44 for the tooth (2026-11-16 entry)."""
    reg, cal, cfg = ctx
    m, info = B.corner_model(FAM, {"form": "tooth_prebent"}, reg, cal, cfg, tilt)
    r = B._corner(m, info, cfg["groups"]["tips"])
    assert r["neck_on_stop_fraction"] == 1.0
    assert r["body_gap_mm"] == pytest.approx(gap, abs=0.02)
    assert r["touch_fraction"] == 0.0
    p = B.bench_parts(FAM, {"form": "tooth_prebent"}, reg, cfg)[0]
    assert r["body_gap_mm"] == pytest.approx(CAD.corner_gap(p, tilt, r["neck_deg"]), abs=0.03)
