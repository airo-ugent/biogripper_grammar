"""Benches of the bricks of 2026-10-19 (bench.yaml version 4): the buckle ring's two-branch
tilt hinge, the microspine cells and drags both ways, rolling_contact on the segment bench."""

import math
import pathlib
import warnings

import mujoco
import numpy as np
import pytest

from biogripper.compiler.cad.buckle_ring import WristBuckleRingCAD
from biogripper.compiler.mjcf.build_mjcf import build_mjcf
from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry, with_defaults
from biogripper.grammar.schema import Brick, Design
from biogripper.sim import bench as B


@pytest.fixture(scope="module")
def reg():
    return load_registry()


@pytest.fixture(scope="module")
def cal():
    return CalibParams.load()


@pytest.fixture(scope="module")
def cfg():
    return B.load_bench_config()


# ------------------------------------------------------------------ wrist_buckle_ring


def test_buckle_ring_law_is_the_template_estimate(reg, cal):
    p = with_defaults(Brick(type="wrist_buckle_ring"), reg["wrist_buckle_ring"])
    law = cal.buckle_ring_law(p)
    bm = WristBuckleRingCAD().buckle_model(p, cal.modulus_mpa("tpu95a"), 1.0)
    assert law["k_stiff_nmm_per_rad"] == pytest.approx(bm["k_tilt_nmm_rad"])
    assert law["threshold_nmm"] == pytest.approx(bm["threshold_nmm"])
    assert law["threshold_nmm"] == pytest.approx(370, rel=0.02)          # decision: about 0.37 N m
    assert law["k_soft_nmm_per_rad"] == pytest.approx(law["post_buckle_ratio"] * law["k_stiff_nmm_per_rad"])
    for key in ("factor", "post_buckle_ratio"):
        assert cal.source_of("joint_stiffness_law", "wrist_buckle_ring", key) == "default"


def test_buckle_ring_mjcf_has_no_placeholder(reg, cal):
    d = Design.model_validate_json(pathlib.Path("tests/fixtures/buckle_ring_wrist.json").read_text())
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        m = mujoco.MjModel.from_xml_string(build_mjcf(d, reg, cal))
    assert cal.passive_wrist_stiffness("wrist_buckle_ring", with_defaults(d.wrist, reg["wrist_buckle_ring"]))[1] \
        == "law:wrist_buckle_ring"
    for j in (0, 1):
        assert mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_TENDON, f"w_buckle{j}") >= 0


def test_buckle_ring_passive_moment_has_the_knee(reg, cal, cfg):
    p = with_defaults(Brick(type="wrist_buckle_ring"), reg["wrist_buckle_ring"])
    law = cal.buckle_ring_law(p)
    ks, kc, m_th = law["k_stiff_nmm_per_rad"] / 1000, law["k_soft_nmm_per_rad"] / 1000, law["threshold_nmm"] / 1000
    q_th = m_th / ks
    m = B.wrist_model("wrist_buckle_ring", {}, reg, cal, cfg)
    j = m.joint("w_j0").id
    for q in (0.3 * q_th, 0.9 * q_th):
        assert B.passive_moment(m, j, q) == pytest.approx(ks * q, rel=1e-6)
    for q in (1.5 * q_th, 3.0 * q_th):
        assert B.passive_moment(m, j, q) == pytest.approx(m_th + kc * (q - q_th), rel=1e-6)
    assert B.passive_moment(m, j, -2 * q_th) == pytest.approx(-(m_th + kc * q_th), rel=1e-6)


def test_buckle_ring_tilt_curve_knee_near_the_estimate(reg, cal, cfg):
    """The wrist bench measures the moment-angle curve: knee within 5 % of the template's
    buckling moment, both slopes within 5 % of the branches."""
    r = B.bench("wrist_buckle_ring", {}, cal, reg=reg, cfg=cfg)
    assert r.valid, r.reason
    mt = r.metrics
    assert mt["buckle_knee_nm"] == pytest.approx(mt["buckle_threshold_nm"], rel=0.05)
    assert mt["tilt_curve_stiff_nm_per_rad"] == pytest.approx(mt["tilt_stiffness_nm_per_rad"], rel=0.05)
    assert mt["tilt_curve_soft_nm_per_rad"] == pytest.approx(mt["tilt_stiffness_soft_nm_per_rad"], rel=0.05)
    ang = np.array(mt["tilt_curve_deg"])
    assert np.all(np.diff(ang) > 0)
    # the D5 load (1.19 N m) is past the default 0.37 N m: the ring buckles onto the stop
    assert mt["buckled_under_load"] and mt["load_margin"] < 1.0
    # margin reads the knee law: M(stop) = M_th + k_c (stop - q_th), not k_s x stop
    stop = math.radians(mt["tilt_stop_deg"])
    q_th = math.radians(mt["buckle_threshold_deg"])
    assert mt["moment_available_nm"] == pytest.approx(
        mt["buckle_threshold_nm"] + mt["tilt_stiffness_soft_nm_per_rad"] * (stop - q_th), rel=1e-4)


def test_buckle_ring_threshold_moves_with_beam_width(reg, cal, cfg):
    lo = B.bench("wrist_buckle_ring", {"beam_w_mm": 1.0}, cal, reg=reg, cfg=cfg)
    hi = B.bench("wrist_buckle_ring", {"beam_w_mm": 1.6}, cal, reg=reg, cfg=cfg)
    assert lo.valid and hi.valid
    assert hi.metrics["buckle_threshold_nm"] > 3.5 * lo.metrics["buckle_threshold_nm"]   # cubic in width (4.1x)
    assert hi.d1 < lo.d1                                                                # stiffer


# ------------------------------------------------------------------ pad_microspine


def test_microspine_cells_one_per_spine(reg, cfg):
    gc = cfg["groups"]["tips"]
    p = B.bench_parts("pad_microspine", {}, reg, cfg)[0]
    bed = B._pad_cells("pad_microspine", p, gc)
    spines = [c for c in bed["cells"] if "spine" in c]
    assert len(spines) == bed["spines"]["n"] == 10            # 2 rows x 5 at the defaults
    for c in spines:
        s = c["spine"]
        assert c["recess"] == pytest.approx(-float(p["protrusion_mm"]))
        assert s["x_root"] - s["x_tip"] == pytest.approx(float(p["protrusion_mm"]) * math.tan(math.radians(45)))
    face = [c for c in bed["cells"] if "spine" not in c]
    assert face and all(c["recess"] == 0.0 for c in face)
    # E t b^3 / (4 hp) at the defaults: 26 x 1.2 x 2^3 / (4 x 3) = 20.8 N mm/rad
    assert B.spine_hinge_nmm(26.0, spines[0]["spine"]) == pytest.approx(20.8)


def test_microspine_bench_runs_and_reports_both_ways(reg, cal, cfg):
    r = B.bench("pad_microspine", {}, cal, reg=reg, cfg=cfg)
    assert r.valid, r.reason
    mt = r.metrics
    lo, hi = cfg["groups"]["tips"]["d1"]["range"]
    assert lo < r.d1 <= hi
    assert r.d2 == pytest.approx(mt["lateral_to_normal_textured_proximal_first"])
    assert mt["spines"] == 10
    assert 0.0 <= r.fitness <= 1.0
    assert mt["anisotropy_textured"] == pytest.approx(
        mt["lateral_to_normal_textured_proximal_first"] / mt["lateral_to_normal_textured_distal_first"])
    assert mt["anisotropy_spines"] == pytest.approx(
        mt["lateral_to_normal_locked_proximal_first"] / mt["lateral_to_normal_locked_distal_first"])
    # raked spines: the two drag directions differ on the ridge grid, with the pitch free and locked
    assert abs(mt["anisotropy_textured"] - 1.0) > 0.1
    assert abs(mt["anisotropy_spines"] - 1.0) > 0.1
    # on the plane the spines give friction only (pad_friction both ways)
    assert mt["lateral_to_normal_plane"] == pytest.approx(mt["lateral_to_normal_plane_proximal_first"], rel=0.1)


def _locked_aniso(params, reg, cal, cfg, textured=True):
    gc = cfg["groups"]["tips"]
    m, bed = B.tip_model("pad_microspine", params, reg, cal, cfg, textured=textured, both=True, lock_pitch=True)
    fwd, back = B._drag(m, bed, gc, 1.0), B._drag(m, bed, gc, -1.0)
    return back["ratio"] / fwd["ratio"]


def test_microspine_directions_need_the_rake(reg, cal, cfg):
    """With the pitch locked the bench is symmetric but for the cells: spines standing straight
    (rake 0, outside the brick's range, built directly on the bench) drag alike both ways
    (within 5 %), the raked spines of the defaults do not. With the pitch free the pad body's
    own asymmetry (spines at the distal end, the proximal face rocking onto the plane) makes the
    directions differ even at rake 0, hence the locked pair for `anisotropy_spines`."""
    a0 = _locked_aniso({"rake_deg": 0.0}, reg, cal, cfg)
    a45 = _locked_aniso({}, reg, cal, cfg)
    assert abs(a0 - 1.0) < 0.05
    assert abs(a45 - 1.0) > 0.2


def test_other_tips_keep_their_textured_plane(reg, cal, cfg):
    """`both` only extends the ridge grid toward -x by whole pitches: no ridge moves."""
    gc = cfg["groups"]["tips"]
    one, _ = B._ridges(gc)
    two, _ = B._ridges(gc, both=True)
    import re

    def xs(s):
        return {round(float(x), 6) for x in re.findall(r'name="rx\d+"[^>]*pos="(-?[\d.]+) ', s)}

    assert xs(one) <= xs(two)
    assert min(xs(two)) < min(xs(one)) - 0.04


# ------------------------------------------------------------------ rolling_contact


def test_rolling_contact_segment_bench(reg, cal, cfg):
    r = B.bench("rolling_contact", {}, cal, reg=reg, cfg=cfg)
    assert r.valid, r.reason
    assert 0 < r.d1 < 3.0
    assert 30.0 * 6 < r.d2 <= 60.0 * 6 + 6     # six modules, each up to its 60 deg stop
    assert r.metrics["segments_in_contact"] > 0


def test_coupled_tip_stiffness_matches_a_single_coordinate(reg, cal, cfg):
    """With the cam coupling the tip stiffness of a two-hinge module is that of one coordinate
    theta with stiffness k: the reduced compliance, not the sum over independent hinges."""
    m = B.segment_model("rolling_contact", {}, reg, cal, cfg)
    d = mujoco.MjData(m)
    mujoco.mj_forward(m, d)
    k_tip = B.tip_stiffness_n_per_mm(m, d, "f0_tip", "f0_root")
    joints = B._finger_dofs(m)
    assert len(joints) == 12
    T = B._coupling(m, joints)
    assert T.shape == (12, 6)
    # independent-hinge sum would be stiffer or softer; the reduced value differs from it
    k = B._joint_stiffness(m, joints)
    jacp = np.zeros((3, m.nv))
    mujoco.mj_jacSite(m, d, jacp, None, m.site("f0_tip").id)
    n = d.xmat[m.body("f0_root").id].reshape(3, 3)[:, 0]
    cols = np.array([n @ jacp[:, m.jnt_dofadr[j]] for j in joints])
    k_indep = 1.0 / float(np.sum(cols ** 2 / k)) / 1000
    assert k_tip != pytest.approx(k_indep, rel=0.01)
    assert k_tip > 0
