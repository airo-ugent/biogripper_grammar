import mujoco
import numpy as np
import pytest

from biogripper.grammar.validate import reach_errors
from biogripper.sim import tasks as T


def test_twelve_pairs_five_poses_and_families():
    ts = T.load_tasks()
    assert [t.id for t in ts] == ["S1", "S2", "S3", "S4", "I1", "I2", "I3", "I4", "M1", "M2", "M3", "M4"]
    assert all(len(t.poses) == 5 and t.fixture == T.FIXTURE_STATUS for t in ts)
    assert all(max(abs(j) for p in t.poses for j in p.jitter_m) <= 0.01 for t in ts)
    assert {t.id for t in T.load_tasks("h3")} == {t.id for t in ts if t.in_h3}
    assert [t.id for t in T.load_tasks("I1,M3")] == ["I1", "M3"]
    assert {t.primitive for t in T.load_tasks("media")} == {"pick_place"}
    with pytest.raises(KeyError):
        T.load_tasks("X9")


@pytest.mark.parametrize("pair", ["S1", "S2", "S3", "S4"])
def test_surface_frames_round_trip_and_cells(pair):
    t = T.get_task(pair)
    cells, cell = T.patch_cells(t)
    assert cell == 0.02 and 20 <= len(cells) <= 100
    shift = (0.004, -0.003)
    for u, v in [(-0.05, -0.03), (0.0, 0.0), (0.07, 0.04)]:
        p, n, tu = T.surface_frame(t, u, v, shift)
        assert abs(np.linalg.norm(n) - 1) < 1e-9 and abs(n @ tu) < 1e-9
        assert np.allclose(T.uv_of(t, p, shift)[0], [u, v], atol=1e-6)
    uv = T.raster_uv(t)
    assert np.all(np.abs(np.diff(uv, axis=0)).sum(1) < 1e-4)       # 5 cm/s at 1 kHz


@pytest.mark.parametrize("pair", [t.id for t in T.load_tasks()])
def test_scene_xml_loads_in_worldbody(pair):
    t = T.get_task(pair)
    xml = f"<mujoco><option integrator='discrete'/><worldbody>{T.scene_xml(t, t.poses[0])}</worldbody></mujoco>"
    m = mujoco.MjModel.from_xml_string(xml)
    assert mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, "table") >= 0


def test_poses_reachable_for_a_150_mm_gripper():
    poses = T.all_poses()
    assert set(poses) == {t.id for t in T.load_tasks()} and all(len(v) == 5 for v in poses.values())
    assert reach_errors(150.0, poses) == []


def test_coverage_cells_from_a_swept_pad():
    """A 2 cm pad swept along the five S1 lanes touches every 2 cm cell of the 20 x 20 cm patch;
    one lane alone touches 2 of 10 columns."""
    from biogripper.sim.protocol import cells_touched

    t = T.get_task("S1")
    cells, cell = T.patch_cells(t)
    pad = np.array([(du, dv) for du in (-0.01, 0.0, 0.01) for dv in (-0.01, 0.0, 0.01)])
    hit = np.zeros(len(cells), bool)
    for u, v in T.raster_uv(t)[::50]:
        hit |= cells_touched(cells, cell, pad + [u, v])
    assert hit.mean() == 1.0
    one = np.zeros(len(cells), bool)
    for u in np.linspace(-0.1, 0.1, 41):
        one |= cells_touched(cells, cell, pad + [u, 0.0])
    assert one.mean() == pytest.approx(0.2)


def test_media_parameters_come_from_params_yaml():
    from biogripper.compiler.mjcf.calibration import CalibParams

    cal = CalibParams.load()
    for k in T.MEDIA_DEFAULTS:
        assert cal.source_of("media", k) == "default"
        assert T.media_param(cal, k) == cal._get("media", k)["value"]
    patched = CalibParams({**cal.data, "media": {**cal.data["media"], "pad_young_pa": {"value": 1.0e5, "source": "fitted 2026-11-01"}}})
    assert 'young="100000.0"' in T.pad_xml((0, 0, 1), (0, 0, 1), patched)


def test_pad_fold_options():
    """The pad is the folded 20 x 20 cm cloth (docs/research/2026-10-17-pad-size.md): eight
    layers 50 x 100 mm by default (Francis, 2026-10-17 14:34), four layers 100 x 100 mm as an
    option, 0.7 mm per layer, the cloth's 12 g."""
    t = T.get_task("S1")
    assert T.PAD_FOLD == "eight"   # Francis, 2026-10-17 14:34
    assert T.pad_dims(t) == pytest.approx((0.050, 0.100, 0.0056))
    assert T.fold_dims("four") == pytest.approx((0.100, 0.100, 0.0028))
    assert T.fold_dims("spike") == pytest.approx((0.020, 0.020, 0.005))
    four = T.with_pad(t, *T.fold_dims("four"))
    xml = T.scene_xml(four, four.poses[0])
    assert 'count="11 11 2"' in xml and 'spacing="0.010000 0.010000 0.002800"' in xml and 'mass="0.012"' in xml
    eight = t
    xml = T.scene_xml(eight, eight.poses[0])
    # grid x along the lanes (world y, 100 mm), grid y across them (world x, 50 mm)
    assert 'count="11 6 2"' in xml and 'spacing="0.010000 0.010000 0.005600"' in xml and 'mass="0.012"' in xml
    m = mujoco.MjModel.from_xml_string(f"<mujoco><worldbody>{xml}</worldbody></mujoco>")
    f = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_FLEX, "pad")
    d = mujoco.MjData(m)
    mujoco.mj_forward(m, d)
    v = d.flexvert_xpos[m.flex_vertadr[f]:m.flex_vertadr[f] + m.flex_vertnum[f]]
    ext = v.max(0) - v.min(0)
    assert ext == pytest.approx((0.050, 0.100, 0.0056), abs=1e-6)
    assert v[:, 1].max() < -0.20 and v[:, 1].min() > -T.TABLE_Y   # on the table, 4 cm clear of the
    # fixtures, which reach y = -0.16 m at most (30 cm tiles and pipe, 1 cm jitter)


def test_pad_size_override_for_comparisons():
    """The spike pad (20 x 20 x 5 mm, 2 g, 5 x 5 x 3 grid) keeps its volume-scaled mass."""
    t = T.get_task("S1")
    spike = T.with_pad(t, *T.fold_dims("spike"))
    assert T.pad_dims(spike) == pytest.approx((0.02, 0.02, 0.005))
    xml = T.scene_xml(spike, spike.poses[0])
    assert 'count="5 5 3"' in xml and 'spacing="0.005000 0.005000 0.002500"' in xml and 'mass="0.002"' in xml
    assert T.pad_dims(T.with_pad(t, 0.04, 0.01)) == (0.04, 0.04, 0.01)


def test_media_contact_priority():
    """Cloth and sponge contacts follow their own contact model, like the pad's."""
    assert T.MEDIA_CONTACT_PRIORITY == 1
    for pid in ("M1", "M3"):
        t = T.get_task(pid)
        assert '<contact priority="1"' in T.scene_xml(t, t.poses[0])


def test_pad_model_sheet():
    """`PAD_MODEL` "sheet": the folded cloth as one 2D flex of the folded size, the folded
    thickness as its vertex radius, the cloth's 12 g, inextensible edges; the block stays the
    default and its XML is unchanged."""
    t = T.get_task("S1")
    assert T.PAD_MODEL == "block" and T.pad_model(t) == "block"
    assert 'dim="3"' in T.scene_xml(t, t.poses[0])
    sheet = T.with_pad_model(t, "sheet")
    assert T.pad_model(sheet) == "sheet" and T.pad_sheet_elem(sheet) == T.PAD_SHEET_ELEM_M
    xml = T.scene_xml(sheet, sheet.poses[0])
    assert 'dim="2"' in xml and 'count="11 6 1"' in xml and 'radius="0.002800"' in xml and 'mass="0.012"' in xml
    assert '<edge equality="true"' in xml and "<elasticity" not in xml
    four = T.with_pad_model(T.with_pad(t, *T.fold_dims("four")), "sheet", 0.005)   # 5 mm needs the 2.8 mm fold
    assert 'count="21 21 1"' in T.scene_xml(four, four.poses[0])
    with pytest.raises(ValueError):          # MuJoCo needs the spacing above the folded thickness
        T.scene_xml(T.with_pad_model(T.with_pad(t, *T.fold_dims("eight")), "sheet", 0.005), t.poses[0])
    eight = T.with_pad_model(T.with_pad(t, *T.fold_dims("eight")), "sheet")
    xml = T.scene_xml(eight, eight.poses[0])
    assert 'count="11 6 1"' in xml and 'radius="0.002800"' in xml
    m = mujoco.MjModel.from_xml_string(f"<mujoco><worldbody>{xml}</worldbody></mujoco>")
    d = mujoco.MjData(m)
    mujoco.mj_forward(m, d)
    v = d.flexvert_xpos
    assert v.max(0)[:2] - v.min(0)[:2] == pytest.approx((0.050, 0.100), abs=1e-6)
    assert v[:, 2].min() - m.flex_radius[0] == pytest.approx(t.table_top + 0.0002, abs=1e-6)   # lies on the tray
    assert float(m.body_mass[m.flex_vertbodyid].sum()) == pytest.approx(0.012)
    with pytest.raises(ValueError):
        T.with_pad_model(t, "towel")



@pytest.mark.parametrize("geo", ["placeholder", "twin"])
def test_clipped_bowl_lanes_keep_the_pad_inside_the_rim(monkeypatch, geo):
    """CLIP_LANES_TO_RIM (prereg Q3, on by default since 2026-10-23): every pad corner along every
    clipped S2 lane stays within the rim radius; off the 100 mm pad reaches 15.6 cm on the 12 cm
    rim."""
    monkeypatch.setattr(T, "FIXTURE_GEOMETRY", geo)
    t = T.get_task("S2")
    assert T.CLIP_LANES_TO_RIM is True and T.lanes(t) == T.lanes(t, clip_to_rim=True)
    px, py, _ = T.pad_dims(t)
    rim = T.geom(t)["rim_radius"]
    off = T.bowl_lane_report(t, clip_to_rim=False)
    assert off["pad_reach_m"] > rim + 0.03 and off["swept_cells"] == off["patch_cells"] == 80
    clipped = T.lanes(t, clip_to_rim=True)
    unclipped = T.lanes(t, clip_to_rim=False)
    assert clipped and all(abs(b) < abs(b0) for (_, _, b), (_, _, b0) in zip(clipped, unclipped, strict=True))
    for v, a, b in clipped:
        for u in np.linspace(a, b, 21):
            for du in (-py / 2, py / 2):
                for dv in (-px / 2, px / 2):
                    assert np.hypot(u + du, v + dv) <= rim + 1e-9
    on = T.bowl_lane_report(t, clip_to_rim=True)
    assert on["pad_reach_m"] <= rim + 1e-9 and on["swept_cells"] == 76 and on["patch_cells"] == 80
    assert [lane["half_m"] for lane in on["lanes"]] == [0.0081, 0.0509, 0.0674, 0.0509, 0.0081]
    # directions still alternate, and the switch drives the default
    assert [np.sign(b - a) for _, a, b in clipped] == [1, -1, 1, -1, 1][:len(clipped)]
    monkeypatch.setattr(T, "CLIP_LANES_TO_RIM", False)
    assert T.lanes(t) == unclipped
    assert T.lanes(T.get_task("S1")) == T.lanes(T.get_task("S1"), clip_to_rim=False)   # bowl only


def test_lane_clipping_changes_the_bowl_only():
    """Q3 clipping (docs/decisions/2026-10-23-s2-lane-clipping.md): S1, S3 and S4 keep their
    lanes under both fixture geometries and both cloth folds; only S2 changes."""
    for geo in T.FIXTURE_GEOMETRIES:
        for fold in ("four", "eight"):
            for t in T.load_tasks("surface"):
                tt = T.with_pad(T.with_fixture_geometry(t, geo), *T.fold_dims(fold))
                same = T.lanes(tt, clip_to_rim=True) == T.lanes(tt, clip_to_rim=False)
                assert same == (t.id != "S2"), (geo, fold, t.id)


@pytest.mark.parametrize("depth", [0.05, 0.06, 0.07])
def test_clipped_lanes_on_the_decided_bowl_depths(monkeypatch, depth):
    """The decided shallow bowl (Q3: 5 to 7 cm deep at the 24 cm rim): with the twin profile at
    each depth the clipped lanes keep the pad inside the rim and sweep 76 of the 80 cells; the
    clip depends on the rim radius and the pad only."""
    g = dict(T._twin_geometry(str(T.FIXTURES_YAML))["bowl"])
    rim, rb = g["rim_radius"], g["flat_base_radius"]
    g["wall_radius"] = ((rim - rb) ** 2 + depth * depth) / (2 * depth)
    orig = T.geom
    monkeypatch.setattr(T, "geom", lambda task: g if task.obj["surface"] == "bowl" else orig(task))
    t = T.with_fixture_geometry(T.get_task("S2"), "twin")
    s = rim - rb
    assert g["wall_radius"] - np.sqrt(g["wall_radius"] ** 2 - s * s) == pytest.approx(depth)
    rep = T.bowl_lane_report(t)
    assert rep["clip_to_rim"] is True and rep["pad_reach_m"] <= rim + 1e-9
    assert rep["swept_cells"] == 76 and rep["patch_cells"] == 80
