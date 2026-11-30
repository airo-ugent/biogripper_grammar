import pathlib

import mujoco
import numpy as np
import pytest

from biogripper.compiler.mjcf.build_mjcf import build_mjcf, meshes_from_dir
from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry, with_defaults
from biogripper.grammar.schema import Brick, Design

FIX = pathlib.Path("tests/fixtures/vertebral_3finger.json")


@pytest.fixture(scope="module")
def reg():
    return load_registry()


@pytest.fixture(scope="module")
def cal():
    return CalibParams.load()


def fixture_design() -> Design:
    return Design.model_validate_json(FIX.read_text())


def _id(m, kind, name):
    return mujoco.mj_name2id(m, kind, name)


def test_fixture_loads_and_curls(reg, cal):
    d = fixture_design()
    m = mujoco.MjModel.from_xml_string(build_mjcf(d, reg, cal))
    assert m.ntendon == 3 and m.nu == 3 and m.njnt == 33
    data = mujoco.MjData(m)
    data.ctrl[:] = 1.0
    for _ in range(500):
        mujoco.mj_step(m, data)
    assert np.sum(np.abs(data.qpos)) > 0.3                       # it curls
    assert np.all(data.qpos <= m.jnt_range[:, 1] + 0.05)        # and stays inside the joint ranges


def test_names_follow_the_plan(reg, cal):
    m = mujoco.MjModel.from_xml_string(build_mjcf(fixture_design(), reg, cal))
    for i in range(3):
        assert _id(m, mujoco.mjtObj.mjOBJ_TENDON, f"f{i}_tendon") >= 0
        assert _id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, f"f{i}_act") >= 0
        assert _id(m, mujoco.mjtObj.mjOBJ_SITE, f"f{i}_tip") >= 0
        for j in range(11):
            assert _id(m, mujoco.mjtObj.mjOBJ_BODY, f"f{i}_seg{j}") >= 0
            assert _id(m, mujoco.mjtObj.mjOBJ_JOINT, f"f{i}_j{j}") >= 0


def test_joint_parameters_come_from_params_yaml(reg, cal):
    m = mujoco.MjModel.from_xml_string(build_mjcf(fixture_design(), reg, cal))
    j = _id(m, mujoco.mjtObj.mjOBJ_JOINT, "f0_j0")
    from biogripper.grammar.effective import segment_params

    p0 = segment_params(fixture_design().fingers[0], reg)[0]
    # the segment's own stiffness is the vertebra law of params.yaml (joint_stiffness_law)
    strip = m.jnt_stiffness[j] - cal.segment_stiffness("vertebra", p0, "half_round_lock") / 1000
    # the return strip adds E w t^3 / 12 / pitch: 26 MPa, 20 mm (segment 0 width in the
    # fixture since 2026-10-14), 3.5 mm, 13.6 mm
    assert strip == pytest.approx(26e6 * 0.020 * 0.0035**3 / 12 / 0.0136, rel=1e-3)
    assert m.dof_damping[m.jnt_dofadr[j]] == pytest.approx(cal.joint_damping("vertebra", "tpu95a") / 1000)
    t = _id(m, mujoco.mjtObj.mjOBJ_TENDON, "f0_tendon")
    assert m.tendon_frictionloss[t] == pytest.approx(cal.tendon_friction("nylon_0_7"))
    g = _id(m, mujoco.mjtObj.mjOBJ_GEOM, "f0_tip_geom")
    assert m.geom_friction[g, 0] == pytest.approx(cal.pad_friction("pad_plain"))


def test_spool_force_is_stall_torque_over_radius(reg, cal):
    m = mujoco.MjModel.from_xml_string(build_mjcf(fixture_design(), reg, cal))
    a = _id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, "f0_act")
    assert -m.actuator_gear[a, 0] == pytest.approx(0.52 / 0.010)   # XL330-M288 at 5 V, 10 mm spool
    speed = m.numeric_data[m.numeric_adr[_id(m, mujoco.mjtObj.mjOBJ_NUMERIC, "f0_act_speed_m_s")]]
    assert speed == pytest.approx(103 * 2 * np.pi / 60 * 0.010)


def test_passive_fin_ray_on_rq85_closes_with_jaw(reg, cal):
    fin = Brick(type="fin_ray", params={"length_mm": 80.0, "base_mm": 25.0, "rib_count": 6, "rib_mm": 1.2,
                                        "wall_mm": 1.2, "material": "tpu95a", "pitch_mm": 10.0})
    d = Design.model_validate({"mount": {"type": "rq85_finger"}, "fingers": [{"root": {"type": "finger_root"}, "taper": {"type": "taper", "params": {"kind": "sequence"}}, "segments": [fin.model_dump()] * 8, "tip": {"type": "pad_plain"}}] * 2, "provenance": {"agent": "human"}})
    m = mujoco.MjModel.from_xml_string(build_mjcf(d, reg, cal))
    assert mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, "jaw_act") >= 0
    data = mujoco.MjData(m)
    data.ctrl[mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, "jaw_act")] = 0.04
    for _ in range(300):
        mujoco.mj_step(m, data)
    jaw = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_JOINT, "jaw")
    assert abs(data.qpos[m.jnt_qposadr[jaw]]) > 0.01
    jaw1 = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_JOINT, "jaw_1")    # second finger follows
    assert data.qpos[m.jnt_qposadr[jaw1]] == pytest.approx(data.qpos[m.jnt_qposadr[jaw]], abs=0.005)


def test_dxl_joint_finger_moves_under_position_control(reg, cal):
    # Deviation from the plan's test: the servo finger is alone on the hub. With the fixture's
    # other two fingers in place a 0.8 rad flexion of a 90 mm servo chain runs into them
    # (contact, 0.71 rad reached), which tests the contact, not the servo.
    d = fixture_design()
    f = d.fingers[0]
    f.tendons = []
    f.antagonist = None
    f.locks = []
    f.segments = [Brick(type="dxl_joint", params={"servo": "xl330_m288", "pitch_mm": 30, "range_deg": 90})] * 3
    d.fingers = [f]
    m = mujoco.MjModel.from_xml_string(build_mjcf(d, reg, cal))
    a = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, "f0_dxl0")
    assert a >= 0
    data = mujoco.MjData(m)
    data.ctrl[a] = 0.8
    for _ in range(800):
        mujoco.mj_step(m, data)
    j = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_JOINT, "f0_j0")
    assert abs(data.qpos[m.jnt_qposadr[j]] - 0.8) < 0.1


def test_dxl_actuator_carries_servo_limits(reg, cal):
    d = fixture_design()
    f = d.fingers[0]
    f.segments = [Brick(type="dxl_joint", params={"servo": "xm430_w350", "pitch_mm": 40, "range_deg": 120})] + f.segments[1:]
    m = mujoco.MjModel.from_xml_string(build_mjcf(d, reg, cal))
    a = _id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, "f0_dxl0")
    sv = cal.servo("xm430_w350")
    assert m.actuator_forcerange[a].tolist() == pytest.approx([-4.1, 4.1])      # stall at 12 V
    assert m.actuator_gainprm[a, 0] == pytest.approx(sv.kp_nm_per_rad)
    assert m.actuator_ctrlrange[a, 1] == pytest.approx(np.radians(120))
    j = _id(m, mujoco.mjtObj.mjOBJ_JOINT, "f0_j0")
    dof = m.jnt_dofadr[j]
    assert m.dof_armature[dof] == pytest.approx(sv.armature_kgm2)
    # speed limit: damping stall / no-load speed, so the free speed at stall torque is 46 rpm
    assert 4.1 / m.dof_damping[dof] == pytest.approx(46 * 2 * np.pi / 60)
    b = _id(m, mujoco.mjtObj.mjOBJ_BODY, "f0_seg0")
    assert m.body_mass[b] > 0.082                                              # servo mass inside
    # the tendon still runs through the servo segment to the distal vertebrae
    assert _id(m, mujoco.mjtObj.mjOBJ_TENDON, "f0_tendon") >= 0


def test_wrist_chain_and_dxl_wrist(reg, cal):
    d = fixture_design()
    d.wrist = Brick(type="wrist", params={"segments": 3, "pitch_mm": 10.0})
    m = mujoco.MjModel.from_xml_string(build_mjcf(d, reg, cal))
    for j in range(3):
        assert _id(m, mujoco.mjtObj.mjOBJ_BODY, f"w_seg{j}") >= 0
        assert _id(m, mujoco.mjtObj.mjOBJ_JOINT, f"w_j{j}") >= 0
    for side in "ab":
        assert _id(m, mujoco.mjtObj.mjOBJ_TENDON, f"w_tendon_{side}") >= 0
        assert _id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, f"w_act_{side}") >= 0
    hub = _id(m, mujoco.mjtObj.mjOBJ_BODY, "hub")
    assert m.body_parentid[hub] == _id(m, mujoco.mjtObj.mjOBJ_BODY, "w_seg2")
    data = mujoco.MjData(m)
    data.ctrl[_id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, "w_act_a")] = 1.0
    for _ in range(500):
        mujoco.mj_step(m, data)
    assert sum(data.qpos[m.jnt_qposadr[_id(m, mujoco.mjtObj.mjOBJ_JOINT, f"w_j{j}")]] for j in range(3)) > 0.05

    d.wrist = Brick(type="dxl_wrist", params={"servo": "xc330_m288", "axis": "roll", "range_deg": 90})
    m = mujoco.MjModel.from_xml_string(build_mjcf(d, reg, cal))
    a = _id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, "w_dxl")
    assert a >= 0 and m.actuator_forcerange[a, 1] == pytest.approx(0.93)
    j = _id(m, mujoco.mjtObj.mjOBJ_JOINT, "w_j0")
    assert m.jnt_axis[j].tolist() == [0, 0, 1]
    data = mujoco.MjData(m)
    data.ctrl[a] = 0.5
    for _ in range(1000):
        mujoco.mj_step(m, data)
    assert data.qpos[m.jnt_qposadr[j]] == pytest.approx(0.5, abs=0.05)


def test_passive_wrist_has_spring_hinges_and_no_actuator(reg, cal):
    d = fixture_design()
    d.wrist = Brick(type="wrist_cross_flexure")
    m = mujoco.MjModel.from_xml_string(build_mjcf(d, reg, cal))
    for j in range(2):
        assert m.jnt_stiffness[_id(m, mujoco.mjtObj.mjOBJ_JOINT, f"w_j{j}")] > 0
    names = [mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_ACTUATOR, a) or "" for a in range(m.nu)]
    assert not any(n.startswith("w_") for n in names)
    hub = _id(m, mujoco.mjtObj.mjOBJ_BODY, "hub")
    assert m.body_parentid[hub] == _id(m, mujoco.mjtObj.mjOBJ_BODY, "w_seg0")
    d.wrist = Brick(type="wrist_waterbomb")
    mujoco.MjModel.from_xml_string(build_mjcf(d, reg, cal))


def _axial_design(wrist: str, **params) -> Design:
    d = fixture_design()
    d.wrist = Brick(type=wrist, params=params)
    return d


def test_axial_slide_only_for_the_waterbomb_from_its_yaml(reg, cal):
    assert (reg["wrist_waterbomb"].mjcf or {}).get("axial") == "plateau"
    assert "axial" not in (reg["wrist_cross_flexure"].mjcf or {})
    cf = mujoco.MjModel.from_xml_string(build_mjcf(_axial_design("wrist_cross_flexure"), reg, cal))
    assert _id(cf, mujoco.mjtObj.mjOBJ_JOINT, "w_axial") == -1
    wb = mujoco.MjModel.from_xml_string(build_mjcf(_axial_design("wrist_waterbomb"), reg, cal))
    j = _id(wb, mujoco.mjtObj.mjOBJ_JOINT, "w_axial")
    assert j >= 0 and wb.jnt_type[j] == mujoco.mjtJoint.mjJNT_SLIDE
    assert wb.jnt_bodyid[j] == _id(wb, mujoco.mjtObj.mjOBJ_BODY, "w_seg0")
    assert wb.jnt_axis[j].tolist() == [0, 0, -1]                     # along the wrist axis, toward the mount
    assert wb.ntendon == cf.ntendon + 2 and wb.nu == cf.nu           # two spring tendons, no actuator
    # the tilt hinges take the ring law (joint_stiffness_law.wrist_waterbomb)
    p = with_defaults(Brick(type="wrist_waterbomb"), reg["wrist_waterbomb"])
    k, src = cal.passive_wrist_stiffness("wrist_waterbomb", p)
    assert src == "law:wrist_waterbomb"
    assert wb.jnt_stiffness[_id(wb, mujoco.mjtObj.mjOBJ_JOINT, "w_j0")] == pytest.approx(k / 1000, rel=1e-5)


@pytest.mark.parametrize("family,params", [
    ("wrist_cross_flexure", {"axes": 1, "blade_t_mm": 2.0, "taper": 0.6}),
    ("wrist_cross_flexure", {"axes": 2, "blade_t_mm": 0.9, "material": "pla"}),
    ("wrist_waterbomb", {"panels": 3, "crease_mm": 0.8, "facet_mm": 1.8}),
])
def test_passive_wrist_hinges_follow_the_law(family, params, reg, cal):
    """Each tilt hinge carries its own pivot's (or the ring's) stiffness from the law, and a
    fitted factor scales it (docs/decisions/2026-10-14-passive-wrist-stiffness-laws.md)."""
    import copy

    p = with_defaults(Brick(type=family, params=params), reg[family])
    k, src = cal.passive_wrist_stiffness(family, p)
    assert src == f"law:{family}"
    m = mujoco.MjModel.from_xml_string(build_mjcf(_axial_design(family, **params), reg, cal))
    n = int(p.get("axes", 2))
    hinges = [_id(m, mujoco.mjtObj.mjOBJ_JOINT, f"w_j{j}") for j in range(2)]
    assert [h >= 0 for h in hinges] == [True, n == 2]
    for h in hinges[:n]:
        assert m.jnt_stiffness[h] == pytest.approx(k / 1000, rel=1e-6)   # N m/rad
    scaled = CalibParams(copy.deepcopy(cal.data), cal.servo_data)
    scaled.data["joint_stiffness_law"][family]["factor"]["value"] = 0.25
    m2 = mujoco.MjModel.from_xml_string(build_mjcf(_axial_design(family, **params), reg, scaled))
    assert m2.jnt_stiffness[hinges[0]] == pytest.approx(0.25 * k / 1000, rel=1e-6)


def test_waterbomb_axial_force_law_has_the_plateau(reg, cal):
    from biogripper.sim.bench import axial_curve

    h = 40.0
    p = with_defaults(Brick(type="wrist_waterbomb", params={"height_mm": h}), reg["wrist_waterbomb"])
    law = cal.wrist_axial_law("wrist_waterbomb", p)          # the plateau follows the geometry
    assert cal.source_of("wrist_axial_force", "wrist_waterbomb", "plateau_n") == "default"
    m = mujoco.MjModel.from_xml_string(build_mjcf(_axial_design("wrist_waterbomb", height_mm=h), reg, cal))
    F, on, end = law["plateau_n"], law["onset_strain"], law["end_strain"]
    e = np.array([-0.05, 0.0, on / 2, on, 0.3, end, end + 0.05])
    f = axial_curve(m, e, h)
    k = F / (on * h / 1000)
    assert f == pytest.approx([-k * 0.05 * h / 1000, 0.0, F / 2, F, F, F, F + law["densify_ratio"] * k * 0.05 * h / 1000],
                              abs=1e-6)
    # dynamics: an axial push under the plateau settles on the onset slope; 5 % over it runs
    # through the plateau into the densification region
    jadr = m.jnt_qposadr[_id(m, mujoco.mjtObj.mjOBJ_JOINT, "w_axial")]
    hub = _id(m, mujoco.mjtObj.mjOBJ_BODY, "hub")
    m.opt.gravity[:] = 0
    for push, want in ((0.5 * F, 0.5 * on * h / 1000),
                       (1.05 * F, end * h / 1000 + 0.05 * F / (law["densify_ratio"] * k))):
        d = mujoco.MjData(m)
        for _ in range(3000):
            mujoco.mj_forward(m, d)
            axis = d.xmat[_id(m, mujoco.mjtObj.mjOBJ_BODY, "w_seg0")].reshape(3, 3)[:, 2]
            d.xfrc_applied[hub, :3] = -push * axis          # toward the mount
            mujoco.mj_step(m, d)
        assert d.qpos[jadr] == pytest.approx(want, abs=2e-4), push


def test_scene_xml_is_inserted(reg, cal):
    xml = build_mjcf(fixture_design(), reg, cal,
                     scene_xml='<body name="cup" pos="0 0 0.05"><geom type="box" size="0.02 0.02 0.02"/></body>')
    m = mujoco.MjModel.from_xml_string(xml)
    assert _id(m, mujoco.mjtObj.mjOBJ_BODY, "cup") >= 0


def test_meshes_from_a_compile_folder_are_visual_only(reg, cal, tmp_path):
    import trimesh

    box = trimesh.creation.box(extents=(10.0, 18.0, 20.0))   # mm, CAD part frame
    for name in ("f0_seg00", "f0_seg10", "hub"):
        box.export(tmp_path / f"{name}.stl")
    meshes = meshes_from_dir(tmp_path)
    assert set(meshes) == {"f0_seg0", "f0_seg10", "hub"}
    plain = mujoco.MjModel.from_xml_string(build_mjcf(fixture_design(), reg, cal))
    m = mujoco.MjModel.from_xml_string(build_mjcf(fixture_design(), reg, cal, meshes=meshes))
    assert m.nmesh == 3
    g = _id(m, mujoco.mjtObj.mjOBJ_GEOM, "f0_seg0_vis")
    assert m.geom_contype[g] == 0 and m.geom_conaffinity[g] == 0
    assert m.body_subtreemass[1] == pytest.approx(plain.body_subtreemass[1])


def test_segment_geoms_follow_the_compiler_taper_rule(reg, cal):
    # explicit width_mm / height_mm win over taper.ratio; the ratio scales only unset values
    from biogripper.compiler.cad.assemble import segment_params

    d = fixture_design()
    f = d.fingers[0]
    f.taper.params["ratio"] = 0.9
    f.segments[3].params.pop("width_mm")
    m = mujoco.MjModel.from_xml_string(build_mjcf(d, reg, cal))
    sp = segment_params(f, reg)
    for j, p in enumerate(sp):
        h_half, w_half, _ = m.geom_size[_id(m, mujoco.mjtObj.mjOBJ_GEOM, f"f0_seg{j}_geom")]
        assert 2 * w_half == pytest.approx(p["width_mm"] / 1000), j
        assert 2 * h_half == pytest.approx(p["height_mm"] / 1000), j


def test_flexure_geom_height_matches_the_cad_template(reg, cal, tmp_path):
    # FlexureCAD: height = height_mm if given, else width_mm (after the taper); the MJCF geom
    # used to fall back to 15 mm. Compile both and compare segment by segment.
    import trimesh

    from biogripper.compiler.cad.assemble import compile_design

    flex = {"type": "flexure", "params": {"pitch_mm": 12.0, "width_mm": 20.0, "material": "tpu95a"}}
    last = {"type": "flexure", "params": {"pitch_mm": 12.0, "height_mm": 11.0}}
    finger = {"root": {"type": "finger_root"},
              "taper": {"type": "taper", "params": {"kind": "log_spiral", "ratio": 0.9}},
              "segments": [flex] * 2 + [{"type": "flexure", "params": {"pitch_mm": 12.0}}, last],
              "tip": {"type": "pad_plain"}}
    d = Design.model_validate({"mount": {"type": "rq85_finger"}, "fingers": [finger] * 2,
                               "provenance": {"agent": "human"}})
    res = compile_design(d, reg, root=tmp_path, finger=0)
    m = mujoco.MjModel.from_xml_string(build_mjcf(d, reg, cal))
    stls = {p.name: p.stl for p in res.parts}
    heights = []
    for j in range(4):
        cad_h = trimesh.load(stls[f"f0_seg{j:02d}"], force="mesh").extents[2]   # part frame Z
        h_half = m.geom_size[_id(m, mujoco.mjtObj.mjOBJ_GEOM, f"f0_seg{j}_geom")][0]
        assert 2 * h_half * 1000 == pytest.approx(cad_h, abs=1e-3), j
        heights.append(cad_h)
    # explicit width 20 mm; segment 2 the tapered default width 16 x 0.9^2; segment 3 explicit height
    assert heights == pytest.approx([20.0, 20.0, 16.0 * 0.81, 11.0], abs=1e-3)
def _nail_design(**params) -> Design:
    d = fixture_design()
    for f in d.fingers:
        f.tip = Brick(type="tip_nail_scoop", params=params)
    return d


def test_nail_scoop_tip_is_pad_box_and_wedge_mesh(reg, cal):
    m = mujoco.MjModel.from_xml_string(build_mjcf(_nail_design(), reg, cal))
    assert m.njnt == 33                                    # rigid nail: no extra joint
    pad = _id(m, mujoco.mjtObj.mjOBJ_GEOM, "f0_tip_geom")
    nail = _id(m, mujoco.mjtObj.mjOBJ_GEOM, "f0_tip_nail_geom")
    assert m.geom_type[nail] == mujoco.mjtGeom.mjGEOM_MESH
    assert m.geom_bodyid[nail] == m.geom_bodyid[pad] == _id(m, mujoco.mjtObj.mjOBJ_BODY, "f0_tip")
    assert m.geom_friction[pad, 0] == pytest.approx(cal.pad_friction("tip_nail_scoop"))
    assert m.geom_friction[nail, 0] == pytest.approx(cal.segment_friction("petg"))
    # pad 16 mm long (length 18 - protrusion 2), the site on the edge 18 mm from the segment
    assert 2 * m.geom_size[pad, 2] == pytest.approx(0.016)
    site = _id(m, mujoco.mjtObj.mjOBJ_SITE, "f0_tip")
    assert m.site_pos[site, 2] == pytest.approx(0.018)
    data = mujoco.MjData(m)
    data.ctrl[:] = 1.0
    for _ in range(500):
        mujoco.mj_step(m, data)
    assert np.isfinite(data.qpos).all() and np.sum(np.abs(data.qpos)) > 0.3


def test_nail_scoop_hinge_yields_one_way(reg, cal):
    from biogripper.compiler.cad.nail_geometry import (
        hinge_stiffness_nmm,
        nail_scoop_geometry,
    )
    from biogripper.grammar.bricks import with_defaults
    from biogripper.grammar.effective import section_mm, segment_params

    d = _nail_design(yield_deg=20)
    m = mujoco.MjModel.from_xml_string(build_mjcf(d, reg, cal))
    m.opt.gravity[:] = 0
    j = _id(m, mujoco.mjtObj.mjOBJ_JOINT, "f0_nail_yield")
    assert j >= 0 and m.njnt == 36                         # one hinge per finger, not a `_j` joint
    assert m.jnt_range[j] == pytest.approx([-np.radians(20), 0.0])
    w, h = section_mm(segment_params(d.fingers[0], reg)[-1])
    g = nail_scoop_geometry({**with_defaults(d.fingers[0].tip, reg["tip_nail_scoop"]),
                             "width_mm": w, "height_mm": h})
    assert m.jnt_stiffness[j] == pytest.approx(hinge_stiffness_nmm(g, cal.modulus_mpa("tpu95a")) / 1000)
    b = _id(m, mujoco.mjtObj.mjOBJ_BODY, "f0_tip_nail")
    qa = m.jnt_qposadr[j]

    def push(sign: float) -> float:
        data = mujoco.MjData(m)
        mujoco.mj_forward(m, data)
        dorsal = -data.xmat[b].reshape(3, 3)[:, 0]          # body -x: toward the dorsal side
        for _ in range(800):
            data.xfrc_applied[b, :3] = sign * 0.5 * dorsal
            mujoco.mj_step(m, data)
        return float(data.qpos[qa])

    assert push(+1.0) < -np.radians(2)                     # a dorsal push on the blade yields
    assert push(-1.0) > -np.radians(0.5)                   # toward the contact side: the stop


def test_nail_scoop_wedge_follows_the_shifted_hinge(reg, cal):
    # 2026-10-20 hinge shift (docs/decisions/2026-10-20-nail-scoop-hinge-shift.md): elite (2, 1)
    # of the 2026-10-14 archive on the tips bench's 18 x 20 mm vertebra; the hinge moves 3.4 mm
    import re

    from biogripper.compiler.cad.nail_geometry import TAIL, nail_scoop_geometry
    from biogripper.grammar.effective import brick_contexts
    from biogripper.sim.bench import bench_design

    params = {"length_mm": 21.913, "nail_width_mm": 15.764, "protrusion_mm": 1.321, "edge_mm": 1.172,
                  "wedge_deg": 20, "pad_mm": 3.709, "yield_deg": 30}
    d = bench_design("tip_nail_scoop", params)
    g = nail_scoop_geometry(brick_contexts(d, reg, antagonists=False)[id(d.fingers[0].tip)])
    h = g["hinge"]
    assert h["shift"] == pytest.approx(3.371, abs=1e-3)
    xml = build_mjcf(d, reg, cal)
    m = mujoco.MjModel.from_xml_string(xml)
    b = _id(m, mujoco.mjtObj.mjOBJ_BODY, "f0_tip_nail")
    # hinge origin in the tip body: CAD Z -> body x, CAD X from the proximal face -> body z
    assert m.body_pos[b] == pytest.approx([h["z_h"] * 1e-3, 0.0, (h["x_c"] - g["x0"]) * 1e-3])
    j = _id(m, mujoco.mjtObj.mjOBJ_JOINT, "f0_nail_yield")
    assert m.jnt_bodyid[j] == b and m.jnt_pos[j] == pytest.approx([0.0, 0.0, 0.0])
    # the wedge mesh in the hinge frame: the tail TAIL proximal of the hinge, the edge at L/2
    v = np.array([float(x) for x in re.search(r'<mesh name="f0_tip_nail_m" vertex="([^"]+)"',
                                               xml).group(1).split()]).reshape(-1, 3)
    assert v[:, 2].min() == pytest.approx(-TAIL * 1e-3, abs=1e-9)
    assert v[:, 2].max() == pytest.approx((g["L"] / 2 - h["x_c"]) * 1e-3, abs=1e-9)
