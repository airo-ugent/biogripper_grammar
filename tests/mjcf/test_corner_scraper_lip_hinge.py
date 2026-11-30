"""tip_corner_scraper `form: tooth` in MJCF (2026-11-16, docs/decisions/2026-11-16-scraper-lip-hinge-sim.md):
the crown on a one-way hinge at `neck_geometry(p)["hinge"]` with the beam prior of params.yaml
`joint_stiffness_law.tip_corner_scraper`; the wedge (no `form`) byte for byte as before; the lip
bending under a load to the free side and stopping at `theta_stop_deg` on the other."""

import hashlib
import json
import math
import pathlib

import mujoco
import numpy as np
import pytest

from biogripper.compiler.cad.tips import NECK_KEY_MM, TipCornerScraperCAD
from biogripper.compiler.mjcf.build_mjcf import CORNER_FREE_DEG, _Builder, corner_tooth_meshes
from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.compiler.mjcf.scene import build_scene
from biogripper.grammar import effective
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.schema import Design
from biogripper.sim import bench as B

FIXTURE = pathlib.Path("tests/fixtures/corner_scraper_finger.json")             # wedge, 951f5850a4ff
LIP = pathlib.Path("tests/cad/data/corner_scraper_lip_f4f2785dc162.json")      # f0 TPU, f1 PETG, form tooth
CAD = TipCornerScraperCAD()
# sha256 of `_Builder.corner_tip` plus its mesh assets on the tips bench before the hinge (commit 5676b5c):
# the default wedge and the first calibration elite of the 2026-10-26 wedge archive
LEGACY_SHA = {"default": "692dca5d9e84d60ed9fe801513b25a3a4cfe57f2d3df0435175ff77e089a7859",
              "elite": "0dc6248468346838f656f5ac327e65ce8e1ffc3da8623bc8833aad13b33783e2"}
ELITE = {"length_mm": 22.445, "lip_width_mm": 8.0, "lip_mm": 3.0, "wedge_deg": 49,
         "lip_radius_mm": 1.164, "material": "petg"}


@pytest.fixture(scope="module")
def reg():
    return load_registry()


@pytest.fixture(scope="module")
def cal():
    return CalibParams.load()


@pytest.fixture(scope="module")
def cfg():
    return B.load_bench_config()


def _bench_tip(params, reg, cal, cfg) -> tuple[str, dict]:
    """The tip XML as the tips bench builds it (`_Builder.corner_tip` on the bench section) and its p."""
    p = B.bench_parts("tip_corner_scraper", params, reg, cfg)[0]
    b = _Builder(B.bench_design("tip_corner_scraper", params, cfg), reg, cal, None, False,
                 part_masses=B.bench_masses("tip_corner_scraper", params, reg, cal, cfg) or None)
    xml = b.corner_tip(0, p, float(p[B.TIP_H_KEY]) / 1000, 0.0, params)
    return xml + "".join(b.parts.assets), p


def _id(m, kind, name):
    return mujoco.mj_name2id(m, kind, name)


# ------------------------------------------------------------------ the prior


def test_neck_prior_is_the_beam_law_and_uncalibrated(cal):
    assert cal.source_of("joint_stiffness_law", "tip_corner_scraper", "factor") == "default-law"
    assert cal.stiffness_law("tip_corner_scraper")["factor"]["value"] == 1.0
    k = cal.corner_neck_stiffness("tpu95a", 16.0, 1.2, NECK_KEY_MM)
    assert k == pytest.approx(26.0 * 16.0 * 1.2 ** 3 / (12 * 1.6))
    assert k == pytest.approx(37.44, abs=0.01)
    assert cal.corner_neck_stiffness("petg", 16.0, 1.2, NECK_KEY_MM) == pytest.approx(2880.0)
    # the template's own estimate (tips.CORNER_E_MPA) agrees while the factor is 1
    ng = CAD.neck_geometry({"form": "tooth", "height_mm": 10.0})
    assert ng["k_nmm_per_rad"] == pytest.approx(k)


# ------------------------------------------------------------------ the hinge


@pytest.fixture(scope="module")
def lip_model(reg, cal):
    d = Design.model_validate(json.loads(LIP.read_text()))
    xml = build_scene(d, reg, cal, arm="ur5e")
    return d, xml, mujoco.MjModel.from_xml_string(xml)


def test_lip_design_has_the_hinge(lip_model, reg, cal):
    d, xml, m = lip_model
    assert (m.nq, m.nu) == (28, 7)   # 26 for the rigid lip, plus one neck per finger
    for i, f in enumerate(d.fingers):
        j = _id(m, mujoco.mjtObj.mjOBJ_JOINT, f"f{i}_tip_neck")
        assert j >= 0 and m.jnt_type[j] == mujoco.mjtJoint.mjJNT_HINGE
        np.testing.assert_allclose(m.jnt_axis[j], [0, 1, 0])
        b = m.jnt_bodyid[j]
        assert mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_BODY, b) == f"f{i}_tip_lip"
        assert mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_BODY, m.body_parentid[b]) == f"f{i}_tip"
        H = effective.tip_section_mm(f, reg)[1]   # the last segment's section, as the compiler takes it
        p = {**{k: s.default for k, s in reg["tip_corner_scraper"].params.items()}, **f.tip.params,
             "height_mm": H}
        ng = CAD.neck_geometry(p)
        g = CAD.geometry(p)
        # position: body frame x = CAD z, z = CAD x + L/2 (mm); the hinge of the decision entry at the defaults
        hx, hz = ng["hinge"]
        np.testing.assert_allclose(m.body_pos[b] * 1000, [hz, 0, hx + g["L"] / 2], atol=1e-3)
        assert (hx, hz) == pytest.approx((4.04, -1.77), abs=0.01)
        # range: free toward -x (dorsal) to CORNER_FREE_DEG, the stop at theta_stop_deg toward +x
        assert m.jnt_limited[j]
        np.testing.assert_allclose(m.jnt_range[j], [-math.radians(CORNER_FREE_DEG), math.radians(ng["theta_stop_deg"])],
                                   atol=1e-5)
        assert ng["theta_stop_deg"] == pytest.approx(7.8, abs=0.1)
        # stiffness: the beam prior of the tip's material, N m/rad
        k = cal.corner_neck_stiffness(p["material"], g["W"], ng["neck"], NECK_KEY_MM) / 1000
        assert m.jnt_stiffness[j] == pytest.approx(k, rel=1e-4)
        # the crown carries the lip and the shoulder band; the edge site rides on it
        for name in (f"f{i}_tip_lip_geom", f"f{i}_tip_neck_geom"):
            assert m.geom_bodyid[_id(m, mujoco.mjtObj.mjOBJ_GEOM, name)] == b
        assert m.site_bodyid[_id(m, mujoco.mjtObj.mjOBJ_SITE, f"f{i}_tip")] == b
        # no contact between the crown and the rest of its finger
        assert f'<exclude body1="f{i}_tip" body2="f{i}_tip_lip"/>' in xml
    tpu, petg = (m.jnt_stiffness[_id(m, mujoco.mjtObj.mjOBJ_JOINT, f"f{i}_tip_neck")] for i in (0, 1))
    assert tpu == pytest.approx(0.03744, rel=1e-3) and petg == pytest.approx(2.88, rel=1e-3)


def test_three_meshes_cover_the_profile():
    p = {"form": "tooth", "height_mm": 10.0}
    ng = CAD.neck_geometry(p)
    polys = corner_tooth_meshes(CAD, p, ng)

    def area(q):
        return 0.5 * abs(sum(x0 * z1 - x1 * z0 for (x0, z0), (x1, z1) in zip(q, q[1:] + q[:1])))

    assert sum(area(q) for q in polys) == pytest.approx(area(CAD.profile(p)), rel=1e-9)
    lip, band, body = polys
    assert min(x for x, _ in band) == pytest.approx(ng["x_k"]) and max(x for x, _ in body) == pytest.approx(ng["x_k"])


def test_lip_scene_steps(lip_model):
    _, _, m = lip_model
    d = mujoco.MjData(m)
    for _ in range(300):
        mujoco.mj_step(m, d)
    assert not B._warnings(d) and np.isfinite(d.qpos).all()


# ------------------------------------------------------------------ legacy byte for byte


@pytest.mark.parametrize("tag,params", [("default", {}), ("elite", ELITE)])
def test_wedge_tip_xml_is_unchanged(tag, params, reg, cal, cfg):
    xml, _ = _bench_tip(params, reg, cal, cfg)
    assert hashlib.sha256(xml.encode()).hexdigest() == LEGACY_SHA[tag]
    assert "tip_neck" not in xml and "f0_tip_lip\"" not in xml


def test_wedge_fixture_has_no_hinge(reg, cal):
    d = Design.model_validate(json.loads(FIXTURE.read_text()))
    xml = build_scene(d, reg, cal, arm="none")
    assert "_tip_neck" not in xml and 'body name="f0_tip_lip"' not in xml
    m = mujoco.MjModel.from_xml_string(xml)
    assert _id(m, mujoco.mjtObj.mjOBJ_BODY, "f0_tip_lip") == -1


# ------------------------------------------------------------------ the lip bends one way and stops


def _hold(params, reg, cal, cfg, force_x: float, steps: int = 3000):
    """The bench tip fixed in the world (gravity off), a force along body x (N) at the edge site,
    fixed in the world: + pushes the edge toward the flexion side (the stop), - to the dorsal side.
    Returns (angle in rad, moment of the force about the hinge axis in N m, model, p)."""
    tip, p = _bench_tip(params, reg, cal, cfg)
    i = tip.index("<mesh ")
    body, assets = tip[:i], tip[i:]
    m = mujoco.MjModel.from_xml_string(
        f'<mujoco><compiler angle="radian"/><option timestep="{0.001}" gravity="0 0 0" integrator="implicitfast"/>'
        f'<asset>{assets}</asset><worldbody>{body}</worldbody>'
        # the tip is welded to the world here, which MuJoCo's parent filter does not cover; the
        # finger builder and the bench exclude the pair (or filter it as parent and child)
        f'<contact><exclude body1="f0_tip" body2="f0_tip_lip"/></contact></mujoco>')
    d = mujoco.MjData(m)
    site = _id(m, mujoco.mjtObj.mjOBJ_SITE, "f0_tip")
    crown = _id(m, mujoco.mjtObj.mjOBJ_BODY, "f0_tip_lip")
    j = _id(m, mujoco.mjtObj.mjOBJ_JOINT, "f0_tip_neck")
    F = np.array([force_x, 0.0, 0.0])
    for k in range(steps):
        mujoco.mj_forward(m, d)
        d.qfrc_applied[:] = 0
        mujoco.mj_applyFT(m, d, F * min(1.0, (k + 1) / 500), np.zeros(3), d.site_xpos[site], crown, d.qfrc_applied)
        mujoco.mj_step(m, d)
    mujoco.mj_forward(m, d)
    r = d.site_xpos[site] - d.xanchor[j]
    tau = float(np.cross(r, F)[1])
    return float(d.qpos[m.jnt_qposadr[j]]), tau, m, p


def test_lip_bends_to_the_free_side_under_load(reg, cal, cfg):
    """1 N on the edge toward the dorsal side: the TPU neck bends about 7 deg and holds the
    moment with its spring (k |q| = |M| within 2 %), short of the free bound."""
    q, tau, m, _ = _hold({"form": "tooth"}, reg, cal, cfg, -1.0)
    k = m.jnt_stiffness[0]
    assert q < -math.radians(3) and q > -math.radians(CORNER_FREE_DEG)
    assert tau < 0 and k * abs(q) == pytest.approx(abs(tau), rel=0.02)


def test_lip_stops_at_the_stop(reg, cal, cfg):
    """5 N toward the flexion side (a spring alone would take about 36 deg): the crown stops at
    theta_stop_deg (the limit's softness allows 0.3 deg)."""
    q, tau, m, p = _hold({"form": "tooth"}, reg, cal, cfg, 5.0)
    stop = CAD.neck_geometry(p)["theta_stop_deg"]
    assert m.jnt_stiffness[0] * 1000 * math.radians(stop) < tau * 1000   # the spring alone would pass the stop
    assert math.degrees(q) == pytest.approx(stop, abs=0.3)


def test_petg_lip_is_in_effect_rigid(reg, cal, cfg):
    q, tau, m, _ = _hold({"form": "tooth", "material": "petg"}, reg, cal, cfg, -1.0)
    assert abs(math.degrees(q)) < 0.2 and m.jnt_stiffness[0] * abs(q) == pytest.approx(abs(tau), rel=0.02)


# ------------------------------------------------------------------ the corner run


@pytest.mark.parametrize("tilt", [0.0, 5.0])
def test_corner_run_puts_the_lip_on_its_stop(tilt, reg, cal, cfg):
    """The press turns the TPU crown onto its stop (the decision entry's estimate), the cloth strips
    ahead of the keyhole ride on the crown, and the run's body gap is TipCornerScraperCAD.corner_gap
    with the crown bent by the run's neck angle (1.39 mm aligned, 0.94 mm at 5 deg: body touch)."""
    params = {"form": "tooth"}
    m, info = B.corner_model("tip_corner_scraper", params, reg, cal, cfg, tilt)
    assert any(info["on_crown"]) and not all(info["on_crown"])
    r = B._corner(m, info, cfg["groups"]["tips"])
    assert isinstance(r, dict), r
    assert r["neck_on_stop_fraction"] == 1.0
    assert r["neck_deg"] == pytest.approx(info["theta_stop_deg"], abs=0.3)
    p = B.bench_parts("tip_corner_scraper", params, reg, cfg)[0]
    assert r["body_gap_mm"] == pytest.approx(CAD.corner_gap(p, tilt, r["neck_deg"]), abs=0.05)
    assert (r["touch_fraction"] == 1.0) == (tilt > 0)


def test_bare_corner_run_counts_the_band_and_reports_the_neck(reg, cal, cfg):
    """cloth_layers 0 (the bare tip, `corner_cloth_mm`): no strips, so `info["on_crown"]` is an empty
    list. Before the 2026-11-16 fix `_corner` took the empty list for a wedge: it left the shoulder band
    out of the body gap (0.57 mm, the body alone, against the band's 0.43) and did not report the neck.
    docs/decisions/2026-11-16-scraper-lip-tilt-wall-contact.md"""
    import copy

    bare = copy.deepcopy(cfg)
    bare["groups"]["tips"]["corner"]["cloth_layers"] = 0
    m, info = B.corner_model("tip_corner_scraper", {"form": "tooth"}, reg, cal, bare, 10.0)
    assert info["on_crown"] == [] and info["strips"] == []
    r = B._corner(m, info, bare["groups"]["tips"])
    assert isinstance(r, dict), r
    assert r["neck_on_stop_fraction"] > 0.95   # 0.98: the bare nose on the tile chatters off the stop now and then
    p = B.bench_parts("tip_corner_scraper", {"form": "tooth"}, reg, bare)[0]
    assert r["body_gap_mm"] == pytest.approx(CAD.corner_gap(p, 10.0, r["neck_deg"]), abs=0.05)
    band = _id(m, mujoco.mjtObj.mjOBJ_GEOM, "f0_tip_neck_geom")
    assert band >= 0 and r["body_gap_mm"] < 0.5


def test_bench_refuses_a_lip_whose_neck_does_not_fit_the_bench_section(reg, cal, cfg):
    """The validator checks the tip on the bench design's 20 mm section; the corner run builds it on
    the 10 mm bench section, where this lip has no room for its keyhole. It would be simulated as the
    rigid wedge, so the bench marks it invalid (the first run of the 2026-11-16 archive kept one as an
    elite)."""
    params = {"form": "tooth", "length_mm": 15.075, "lip_width_mm": 8.067, "lip_mm": 2.957, "wedge_deg": 60,
              "lip_radius_mm": 0.863, "material": "tpu95a", "neck_mm": 0.867}
    assert B.brick_errors("tip_corner_scraper", params, reg, cfg) == []
    r = B.bench("tip_corner_scraper", params, cal, reg=reg, cfg=cfg)
    assert not r.valid and "no neck fits on the 10 mm bench section" in r.reason
