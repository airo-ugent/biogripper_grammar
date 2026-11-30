"""Media and instrument models (docs/research/2026-10-20-media-models.md): the `MEDIA_GEOMETRY`
twin builds every instrument and medium at the values of `hardware/fixtures/fixtures.yaml`; the
media options (contact priority, held rule, contact threshold, sponge grid, placement) travel
with the task; every default stays as it was."""

import pathlib

import mujoco
import numpy as np
import pytest
import yaml

from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.schema import Design
from biogripper.sim import protocol as P
from biogripper.sim import tasks as T
from biogripper.sim.backend import MujocoBackend

ROOT = pathlib.Path(__file__).resolve().parents[2]
FX = yaml.safe_load((ROOT / "hardware/fixtures/fixtures.yaml").read_text())["fixtures"]
CONTROL = ROOT / "tests/sim/data/rq85_pinch_control.json"


def _v(key, field):
    return FX[key][field]["value"]


def _build(task):
    cal = CalibParams.load()
    xml = f"<mujoco><worldbody>{T.scene_xml(task, task.poses[0], cal)}</worldbody></mujoco>"
    m = mujoco.MjModel.from_xml_string(xml)
    d = mujoco.MjData(m)
    mujoco.mj_forward(m, d)
    return m, d, cal


def _twin(pid):
    return T.with_media_geometry(T.get_task(pid), "twin")


def _target(m, d):
    """(extent xyz, mass) of the rigid target body, from its geoms' boxes in the world frame."""
    b = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, "target")
    corners = np.array([[x, y, z] for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)], float)
    pts = np.vstack([d.geom_xpos[g] + (m.geom_aabb[g][:3] + corners * m.geom_aabb[g][3:]) @ d.geom_xmat[g].reshape(3, 3).T
                     for g in range(m.ngeom) if m.geom_bodyid[g] == b])
    return pts.max(0) - pts.min(0), float(m.body_subtreemass[b])


def _flex(m, d):
    va, vn = m.flex_vertadr[0], m.flex_vertnum[0]
    V = d.flexvert_xpos[va:va + vn]
    return V.max(0) - V.min(0) + 2 * m.flex_radius[0], float(m.flex_radius[0])


def test_defaults_unchanged():
    assert T.MEDIA_GEOMETRY == "placeholder" and T.MEDIA_CONTACT_PRIORITY == 1 and T.SPONGE_GRID == (6, 5, 3)
    assert P.MEDIA_HELD_RULE == "vertices" and P.CONTACT_THRESHOLD == "contact"
    assert P.CALIB_PLACE == "deep_gap"   # since 2026-10-23, prereg item 4 (docs/decisions/2026-10-23-b3-probe.md)
    for t in T.load_tasks():
        if t.family != "surface":
            assert T.media_geometry(t) == "placeholder" and "media_geometry" not in t.obj
    xml = T.scene_xml(T.get_task("M3"), T.get_task("M3").poses[0])
    assert 'dof="trilinear" count="6 5 3"' in xml and 'spacing="0.020000 0.017500 0.015000"' in xml
    xml = T.scene_xml(T.get_task("M1"), T.get_task("M1").poses[0])
    assert 'count="11 11 1"' in xml and 'radius="0.001"' in xml
    s = P.protocol_settings()
    assert s["MEDIA_HELD_RULE"] == "vertices" and s["CONTACT_THRESHOLD"] == "contact" and s["MEDIA_GEOMETRY"] == "placeholder"


@pytest.mark.parametrize("pid,key,dims", [("I1", "I1_tube", ("diameter", "diameter", "length")),
                                          ("I2", "I2_petri", ("diameter", "diameter", "height")),
                                          ("I3", "I3_bottle", ("diameter", "diameter", "height"))])
def test_twin_cylinders_at_the_fixture_values(pid, key, dims):
    m, d, _ = _build(_twin(pid))
    ext, mass = _target(m, d)
    assert np.allclose(ext, [_v(key, f) for f in dims], atol=1e-6)
    assert mass == pytest.approx(_v(key, "mass"))


def test_twin_spatula_at_the_fixture_values():
    m, d, _ = _build(_twin("I4"))
    ext, mass = _target(m, d)
    assert np.allclose(ext, [_v("I4_spatula", "width"), _v("I4_spatula", "length"), _v("I4_spatula", "thickness")])
    assert mass == pytest.approx(_v("I4_spatula", "mass"))
    sx, sy, sz = _v("I4_spatula", "supports_size_xyz")
    ys = []
    for k in (0, 1):
        g = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, f"support{k}")
        assert np.allclose(2 * m.geom_size[g], [sx, sy, sz])
        ys.append(d.geom_xpos[g][1])
    assert (ys[1] - ys[0]) / 2 == pytest.approx(_v("I4_spatula", "supports_y"))   # the pose jitter moves both


@pytest.mark.parametrize("pid", ["M1", "M2"])
def test_twin_cloth_at_the_fixture_values(pid):
    t = _twin(pid)
    m, d, _ = _build(t)
    ext, r = _flex(m, d)
    side, th = _v("M1_M2_cloth", "side"), _v("M1_M2_cloth", "layer_thickness")
    assert r == pytest.approx(th / 2)
    assert ext[0] == pytest.approx(side + th) and ext[1] == pytest.approx(side + th)   # vertex centres span the side
    assert P.flex_mass(m, 0) == pytest.approx(_v("M1_M2_cloth", "mass"))
    assert T.cloth_dims(T.get_task(pid))[2] == 0.001                                   # placeholder: 2 mm sheet


def test_twin_sponge_at_the_fixture_values():
    m, d, _ = _build(_twin("M3"))
    ext, r = _flex(m, d)
    assert np.allclose(ext - 2 * r, _v("M3_sponge", "size_xyz"))
    assert P.flex_mass(m, 0) == pytest.approx(_v("M3_sponge", "mass"))


def test_twin_brush_at_the_fixture_values():
    m, d, _ = _build(_twin("M4"))
    ext, mass = _target(m, d)
    assert ext[1] == pytest.approx(_v("M4_brush", "length"))
    assert ext[2] == pytest.approx(_v("M4_brush", "handle_diameter"))
    assert ext[0] == pytest.approx(_v("M4_brush", "head_xyz")[0])
    assert mass == pytest.approx(_v("M4_brush", "mass"))
    m0, d0, _ = _build(T.get_task("M4"))
    assert _target(m0, d0)[0][1] == pytest.approx(0.2925)                             # placeholder


def test_media_geometry_round_trip_keeps_options():
    t = T.with_media_options(_twin("M1"), media_priority=0)
    back = T.with_media_geometry(t, "placeholder")
    assert T.cloth_dims(back) == (T.CLOTH_SIDE, T.CLOTH_N, T.CLOTH_R) and back.obj["media_priority"] == 0
    with pytest.raises(ValueError):
        T.with_media_geometry(T.get_task("S1"), "twin")
    with pytest.raises(ValueError):
        T.with_media_geometry(T.get_task("M1"), "scan")


def test_media_options():
    t = T.get_task("M3")
    with pytest.raises(ValueError):
        T.with_media_options(t, grid=(1, 2, 3))
    with pytest.raises(ValueError):
        T.with_media_options(t, media_priority=2)
    with pytest.raises(ValueError):
        T.with_media_options(t, sponge_grid=(1, 5, 3))
    with pytest.raises(ValueError):
        P.held_rule(T.with_media_options(t, media_held="area"))
    with pytest.raises(ValueError):
        P.contact_threshold(T.with_media_options(t, contact_threshold="area"))
    with pytest.raises(ValueError):
        P.placement(T.with_media_options(t, placement="anywhere"))
    t2 = T.with_media_options(t, sponge_grid=(11, 8, 4), media_priority=0, sponge_dof="quadratic")
    xml = T.scene_xml(t2, t2.poses[0])
    assert 'dof="quadratic" count="11 8 4"' in xml and '<contact priority="0"' in xml
    assert P.placement(T.with_media_options(T.get_task("I3"), placement="deep_gap"))["engage_m"] == 0.10
    assert P.placement(T.get_task("I3")) == {}
    assert P.placement(T.with_media_options(T.get_task("I4"), placement={"engage_m": 0.01})) == {"engage_m": 0.01}
    with pytest.raises(ValueError):
        P.placement(T.with_media_options(T.get_task("I4"), placement={"engage_m": 0.5}))
    assert P.media_grasp(T.get_task("M1")) == {"rule": "close"}
    assert P.media_grasp(T.with_media_options(T.get_task("M1"), media_grasp={"rule": "press"}))["rule"] == "press"
    with pytest.raises(ValueError):
        P.media_grasp(T.with_media_options(t, media_grasp={"rule": "press"}))   # the sponge
    with pytest.raises(ValueError):
        P.media_grasp(T.with_media_options(T.get_task("M1"), media_grasp={"rule": "scoop"}))


def test_contact_thresholds_and_held_set():
    m1 = T.get_task("M1")
    assert P.contact_min_n(m1, "coverage") == 0.05 and P.contact_min_n(m1, "held") == 0.0
    pr = T.with_media_options(m1, contact_threshold="pressure")
    assert P.contact_min_n(pr, "held") == pytest.approx(0.2)          # 20 mm grid: 4 cm2 per vertex
    s1 = T.with_sheet_options(T.get_task("S1"))
    s1p =T.with_media_options(s1, contact_threshold="pressure")
    assert P.contact_min_n(s1p, "coverage") == pytest.approx(0.05)    # 10 mm pad grid: the 0.05 N of today
    V = np.array([[0.0, 0, 0], [0.005, 0, 0], [0.05, 0, 0]])
    pts, fn = np.array([[0.0, 0, 0.001], [0.05, 0, 0.001]]), np.array([1.0, 0.1])
    assert list(P.held_set(V, pts, fn)) == [0, 1, 2]
    assert list(P.held_set(V, pts, fn, 0.2)) == [0, 1]
    assert list(P.held_set(V, pts[:0], fn[:0])) == [0, 1, 2]


def test_mass_rule_on_a_pick_and_place_trial():
    """The control pinches the flat cloth; under the mass rule the trial reports the weight share
    and `retained` follows it."""
    reg, cal, be = load_registry(), CalibParams.load(), MujocoBackend()
    design = Design.model_validate_json(CONTROL.read_text())
    info = P.rest_info(design, reg, cal, be)
    t = T.with_media_options(T.get_task("M1"), media_priority=0, media_held="mass", contact_threshold="pressure")
    res = P.run_trial(design, reg, cal, t, t.poses[0], be, 0.140625, info)
    assert res.medium_support is not None
    assert res.retained == (res.medium_support >= P.PAD_HELD_MASS_FRAC)
