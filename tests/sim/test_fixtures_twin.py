"""Digital twins of the surface fixtures (plan Task 19): `hardware/fixtures/fixtures.yaml` read at
scene build under `FIXTURE_GEOMETRY` "twin"; the placeholder stays the default."""

import pathlib

import mujoco
import numpy as np
import pytest
import yaml

from biogripper.grammar.validate import reach_errors
from biogripper.sim import tasks as T

YAML = pathlib.Path(__file__).resolve().parents[2] / "hardware/fixtures/fixtures.yaml"
FX = yaml.safe_load(YAML.read_text())["fixtures"]
SURF = ["S1", "S2", "S3", "S4"]


def _tw(key):
    return {k: v["value"] for k, v in FX[key]["twin"].items()}


def _worldbody(t, pose):
    xml = f"<mujoco><option integrator='discrete'/><worldbody>{T.scene_xml(t, pose)}</worldbody></mujoco>"
    m = mujoco.MjModel.from_xml_string(xml)
    d = mujoco.MjData(m)
    mujoco.mj_forward(m, d)
    return m, d


def _gpos(m, d, name):
    return d.geom_xpos[mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, name)]


def _gsize(m, name):
    return m.geom_size[mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, name)]


def _walk(node, path=""):
    if isinstance(node, dict):
        if "value" in node:
            yield path, node
        for k, v in node.items():
            if k != "value":
                yield from _walk(v, f"{path}.{k}")


def test_yaml_covers_every_pair_and_every_number_has_a_source():
    pairs = {p for f in FX.values() for p in f.get("pairs", [])}
    assert pairs == {t.id for t in T.load_tasks()}
    doc = yaml.safe_load(YAML.read_text())
    n = 0
    for path, node in _walk(doc):
        assert str(node.get("source", "")).strip(), f"{path} has no source"
        n += 1
    assert n > 100


def test_placeholder_is_the_default_and_the_switch():
    assert T.FIXTURE_GEOMETRY == "placeholder"
    t = T.get_task("S2")
    assert t.fixture == T.FIXTURE_STATUS and T.geom(t) is T.PLACEHOLDER_GEOMETRY["bowl"]
    tw = T.with_fixture_geometry(t, "twin")
    assert tw.fixture == T.TWIN_STATUS and T.geom(tw)["rim_radius"] == _tw("S2_bowl")["rim_radius"]
    with pytest.raises(ValueError):
        T.with_fixture_geometry(t, "cad")


@pytest.mark.parametrize("pair", SURF)
@pytest.mark.parametrize("geometry", ["placeholder", "twin"])
def test_lanes_stay_on_the_fixture_surface(pair, geometry):
    """Every raster sample, shifted by each pose's jitter, lies on a fixture geom: a ray from 2 cm
    along the normal hits the fixture body (not the table) within 1 mm of the point."""
    t = T.with_fixture_geometry(T.get_task(pair), geometry)
    gid = np.zeros(1, np.int32)
    for pose in t.poses:
        m, d = _worldbody(t, pose)
        fb = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, "fixture")
        shift = T.fixture_shift(t, pose)
        uv = T.raster_uv(t)[::100]
        if pair == "S4":   # the crease lane lies on the boxes' common edge: test it 0.5 mm either side
            seam = np.abs(uv[:, 1]) < 1e-9
            uv = np.vstack([uv[~seam], uv[seam] + [0, -0.0005], uv[seam] + [0, 0.0005]])
        for u, v in uv:
            p, n, _ = T.surface_frame(t, u, v, shift)
            dist = mujoco.mj_ray(m, d, p + 0.02 * n, -n, None, 1, -1, gid)
            assert m.geom_bodyid[gid[0]] == fb, (pair, u, v)
            assert abs(dist - 0.02) < 0.001, (pair, u, v, dist)


@pytest.mark.parametrize("pair", SURF)
@pytest.mark.parametrize("geometry", ["placeholder", "twin"])
def test_tray_place_clear_of_every_fixture(pair, geometry):
    """The pad on the tray (100 mm along y around y = -0.27 m) keeps 3 cm from every fixture geom
    at every pose."""
    t = T.with_fixture_geometry(T.get_task(pair), geometry)
    pad_inner = T.PAD_TRAY_XY[1] + T.pad_dims(t)[1] / 2
    for pose in t.poses:
        m, d = _worldbody(t, pose)
        fb = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, "fixture")
        lo = min((d.geom_xpos[g] + d.geom_xmat[g].reshape(3, 3) @ m.geom_aabb[g, :3])[1]
                 - (np.abs(d.geom_xmat[g].reshape(3, 3)) @ m.geom_aabb[g, 3:])[1]
                 for g in range(m.ngeom) if m.geom_bodyid[g] == fb)
        assert lo - pad_inner > 0.03, (pair, pose.idx, lo)


def test_twin_fixtures_sit_where_the_yaml_says():
    h = 0.75
    jit = {p: T.get_task(p).poses[0].jitter_m for p in SURF}
    x0 = FX["S1_tile"]["centre_xy"]["value"][0]
    assert x0 == T.X0

    tile = _tw("S1_tile")
    t = T.with_fixture_geometry(T.get_task("S1"), "twin")
    m, d = _worldbody(t, t.poses[0])
    jx, jy = jit["S1"]
    assert np.allclose(_gpos(m, d, "surface_tile"), [x0 + jx, jy, h + tile["thickness"] / 2])
    assert np.allclose(_gsize(m, "surface_tile"), [tile["side_x"] / 2, tile["side_y"] / 2, tile["thickness"] / 2])
    assert T.surface_frame(t, 0, 0)[0][2] == pytest.approx(h + tile["thickness"])

    bowl = _tw("S2_bowl")
    t = T.with_fixture_geometry(T.get_task("S2"), "twin")
    m, d = _worldbody(t, t.poses[0])
    jx, jy = jit["S2"]
    base = _gpos(m, d, "surface_bowl_base")
    assert base[2] + _gsize(m, "surface_bowl_base")[1] == pytest.approx(h + bowl["base_z"])
    assert np.allclose(base[:2], [x0 + jx, jy])
    assert T.surface_frame(t, 0.0, bowl["flat_base_radius"] - 0.005)[0][2] == pytest.approx(h + bowl["base_z"])
    rim = T.surface_frame(t, 0.0, bowl["rim_radius"])[0]
    assert rim[2] - (h + bowl["base_z"]) == pytest.approx(bowl["depth"], abs=1e-6)
    # the outermost tile ring reaches the rim (within one tile pitch) and not beyond 1 cm over it
    tiles = [g for g in range(m.ngeom) if mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_GEOM, g).startswith("surface_bowl")
             and g != mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, "surface_bowl_base")]
    r = np.hypot(d.geom_xpos[tiles, 0] - x0 - jx, d.geom_xpos[tiles, 1] - jy)
    assert bowl["rim_radius"] - T.BOWL_TILE_ARC_M < r.max() < bowl["rim_radius"] + 0.01

    pipe = _tw("S3_pipe")
    t = T.with_fixture_geometry(T.get_task("S3"), "twin")
    m, d = _worldbody(t, t.poses[0])
    jx, jy = jit["S3"]
    assert np.allclose(_gpos(m, d, "surface_pipe"), [x0 + jx, jy, h + pipe["bottom_height"] + pipe["radius"]])
    assert np.allclose(_gsize(m, "surface_pipe")[:2], [pipe["radius"], pipe["length"] / 2])
    for k, s in enumerate((-1, 1)):
        sp = _gpos(m, d, f"pipe_block{k}")
        assert np.allclose(sp, [x0 + jx, jy + s * pipe["saddle_y"], h + pipe["saddle_size_xyz"][2] / 2])
        assert sp[2] + _gsize(m, f"pipe_block{k}")[2] == pytest.approx(h + pipe["bottom_height"])   # under the pipe

    cor = _tw("S4_corner")
    t = T.with_fixture_geometry(T.get_task("S4"), "twin")
    m, d = _worldbody(t, t.poses[0])
    jx, jy = jit["S4"]
    wall, ws = _gpos(m, d, "surface_wall"), _gsize(m, "surface_wall")
    assert wall[0] - ws[0] == pytest.approx(x0 + cor["wall_dx"] + jx)          # the wall face
    assert wall[2] - ws[2] == pytest.approx(h)                                  # stands on the plate
    assert FX["S4_corner"]["crease_x"]["value"] == pytest.approx(x0 + cor["wall_dx"])
    fl, fs = _gpos(m, d, "surface_floor"), _gsize(m, "surface_floor")
    assert fl[2] + fs[2] == pytest.approx(h + cor["tile_thickness"]) and fl[0] + fs[0] == pytest.approx(wall[0] - ws[0])


@pytest.mark.parametrize("pair", SURF)
def test_twin_scene_builds_with_the_arm(pair):
    from biogripper.compiler.mjcf.calibration import CalibParams
    from biogripper.grammar.bricks import load_registry
    from biogripper.grammar.schema import Design
    from biogripper.sim.backend import MujocoBackend

    d = Design.model_validate_json(pathlib.Path("tests/fixtures/vertebral_3finger.json").read_text())
    t = T.with_fixture_geometry(T.get_task(pair), "twin")
    sc = MujocoBackend().build(d, load_registry(), CalibParams.load(), t, t.poses[0])
    assert mujoco.mj_name2id(sc.model, mujoco.mjtObj.mjOBJ_BODY, "fixture") >= 0
    assert mujoco.mj_name2id(sc.model, mujoco.mjtObj.mjOBJ_FLEX, "pad") >= 0


def test_twin_poses_reachable_and_patches_unchanged():
    assert reach_errors(150.0, T.all_poses(geometry="twin")) == []
    for pid in SURF:
        a = T.patch_cells(T.get_task(pid))[0]
        b = T.patch_cells(T.with_fixture_geometry(T.get_task(pid), "twin"))[0]
        assert np.array_equal(a, b)
