"""One-piece vertebra chain in the MJCF (docs/decisions/2026-11-04-one-piece-chain-mjcf.md).

Per bridged joint: the bridges' stiffness added to the law (springref 0), the hinge at the
bridges' axis, the extension stop where the 0.5 mm print gap closes; the chain part's mass split
over its members by volume. Loop-chain designs build the same MJCF as before (no `pos` on a
finger joint, LOWER_DEG extension stop, the chain-free `body_masses`). The AX-12A's kp and
armature from params.yaml."""

import json
import math
import pathlib

import mujoco
import pytest

from biogripper.compiler.cad.assemble import compile_design
from biogripper.compiler.mjcf.build_mjcf import (
    LOWER_DEG,
    body_masses,
    build_mjcf,
    compile_masses,
    one_piece_bridges,
    planar_path_length,
    seg_dims,
)
from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry
from biogripper.compiler.cad.vertebra import VertebraCAD
from biogripper.grammar.effective import segment_context, segment_params
from biogripper.grammar.schema import Design

V3 = pathlib.Path("tests/cad/data/first_finger_v3_ac1f4f7a1a4c.json")
V2 = pathlib.Path("tests/fixtures/first_finger_cfd08e0de7ef.json")


@pytest.fixture(scope="module")
def reg():
    return load_registry()


@pytest.fixture(scope="module")
def cal():
    return CalibParams.load()


@pytest.fixture(scope="module")
def v3():
    d = Design.model_validate_json(V3.read_text())
    assert d.design_id == "ac1f4f7a1a4c"
    return d


@pytest.fixture(scope="module")
def v3_build(v3, reg, tmp_path_factory):
    root = tmp_path_factory.mktemp("v3")
    compile_design(v3, reg, root=root, finger=0)
    return root / v3.design_id


def _one(d):
    return d.model_copy(update={"fingers": [d.fingers[0]]})


def _joint(m, name):
    return mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_JOINT, name)


def test_bridges_equal_the_compilers_joints_json(v3, reg, cal, v3_build):
    doc = json.loads((v3_build / "joints.json").read_text())["fingers"][0]["one_piece"][0]
    br = one_piece_bridges(v3.fingers[0], reg, cal.modulus_mpa("tpu95a"))
    assert sorted(k for k in br if k != "tip") == list(range(1, 11)) and "tip" in br
    for k, jt in enumerate(doc["bridges"]):
        e = br[k + 1 if k < 10 else "tip"]
        for key in jt:
            if key not in ("proximal", "distal"):
                assert e[key] == jt[key], (k, key)
    assert 1.7 < br[10]["stiffness_nmm_per_rad"] < br[1]["stiffness_nmm_per_rad"] < 5.6


def test_extension_stop_from_the_print_gap(v3, reg, cal):
    br = one_piece_bridges(v3.fingers[0], reg, cal.modulus_mpa("tpu95a"))
    stops = [br[j]["ext_stop_deg"] for j in range(1, 11)]
    assert 2.0 < stops[0] < 2.2 and 5.9 < stops[-1] < 6.0      # about 2 deg at seg00, 6 deg distally
    assert stops == sorted(stops)
    # 2 atan(gap / 2r), r = smaller height minus the axis depth (joint 1: 22.0 - 8.2446 mm)
    assert stops[0] == pytest.approx(math.degrees(2 * math.atan(0.5 / (2 * (22.0 - 8.2446)))), abs=1e-6)


def test_v3_joints_carry_bridge_stiffness_axis_and_stop(v3, reg, cal):
    f = v3.fingers[0]
    # tension strip: no bending term on the joints, so the joint stiffness is law + bridges
    m = mujoco.MjModel.from_xml_string(build_mjcf(_one(v3), reg, cal, strip_model="tension"))
    br = one_piece_bridges(f, reg, cal.modulus_mpa("tpu95a"))
    sp = segment_params(f, reg)
    j0 = _joint(m, "f0_j0")   # the run's root joint: no bridges, about segment 0's proximal apex
    apex0 = VertebraCAD().geometry(segment_context(f, reg)[0])["z_apex"]
    assert m.jnt_pos[j0][0] == pytest.approx(apex0 / 1000, abs=1e-7)
    assert m.jnt_range[j0][0] == pytest.approx(math.radians(LOWER_DEG))
    law0 = cal.segment_stiffness("vertebra", sp[0], "half_round_lock" if sp[0].get("joint") == "half_round_lock"
                                 else "default", f.segments[0].params)
    assert m.jnt_stiffness[j0] * 1000 == pytest.approx(law0, rel=1e-5)
    for j in range(1, 11):
        jid = _joint(m, f"f0_j{j}")
        key = "half_round_lock" if sp[j].get("joint") == "half_round_lock" else "default"
        law = cal.segment_stiffness("vertebra", sp[j], key, f.segments[j].params)
        assert m.jnt_stiffness[jid] * 1000 == pytest.approx(law + br[j]["stiffness_nmm_per_rad"], rel=1e-5)
        H = seg_dims("vertebra", sp[j], reg)[2]
        assert m.jnt_pos[jid][0] == pytest.approx(H / 2 + br[j]["axis_z_mm"] / 1000, abs=1e-7)
        assert m.jnt_range[jid][0] == pytest.approx(-math.radians(br[j]["ext_stop_deg"]), abs=1e-6)
        assert m.qpos_spring[m.jnt_qposadr[jid]] == 0.0         # springref 0: the printed straight pose


def test_loop_chain_has_no_bridges_and_keeps_its_joints(reg, cal):
    d = Design.model_validate_json(V2.read_text())
    assert one_piece_bridges(d.fingers[0], reg, 26.0) == {}
    xml = build_mjcf(_one(d), reg, cal)
    m = mujoco.MjModel.from_xml_string(xml)
    for j in range(11):
        jid = _joint(m, f"f0_j{j}")
        assert list(m.jnt_pos[jid]) == [0.0, 0.0, 0.0]
        assert m.jnt_range[jid][0] == pytest.approx(math.radians(LOWER_DEG))
    assert 'type="hinge" pos=' not in xml


def test_chain_mass_split_by_member_volume(v3, reg, cal, v3_build):
    pm = compile_masses(v3_build / "compile.json")
    assert "f0_chain00" in pm and "f0_seg0" not in pm
    pm0 = {k: v for k, v in pm.items() if k.startswith("f0_")}
    m = mujoco.MjModel.from_xml_string(build_mjcf(_one(v3), reg, cal, part_masses=pm0))
    names = [f"f0_seg{j}" for j in range(11)] + ["f0_tip"]
    masses = [m.body_mass[mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, n)] for n in names]
    # the chain and the spread return strip, nothing lost
    assert sum(masses) == pytest.approx(pm0["f0_chain00"] + pm0["f0_spread"], rel=1e-6)
    assert masses[0] > masses[5] > masses[10]   # tapered: the proximal vertebrae carry more
    assert masses[-1] > masses[10]              # the fused tip pad outweighs the last vertebra


def test_body_masses_keeps_a_chain_part_whole():
    out = body_masses([("f0_chain00", 15.0), ("f0_return", 3.0), ("f0_seg00", 1.0)])
    assert out == {"f0_chain00": 0.015, "f0_spread": 0.003, "f0_seg0": 0.001}


def test_planar_path_length_about_an_offset_hinge():
    # one joint at z 0.1, hinge at x 0.01 of the child; a point on the hinge axis does not move
    pts = [(0, 0.01, 0.0), (1, 0.01, 0.0)]
    assert planar_path_length(pts, [0.1], [0.7], [0.01]) == pytest.approx(0.1)
    pts = [(0, 0.0, 0.0), (1, 0.0, 0.05)]
    q = 0.3
    # child point (0, 0.05) about the hinge (0.01, 0): rotated, then back to the parent frame
    x, z = -0.01, 0.05
    xw, zw = math.cos(q) * x + math.sin(q) * z + 0.01, -math.sin(q) * x + math.cos(q) * z + 0.1
    assert planar_path_length(pts, [0.1], [q], [0.01]) == pytest.approx(math.hypot(xw, zw))
    assert planar_path_length(pts, [0.1], [q]) == planar_path_length(pts, [0.1], [q], [0.0])


def test_ax12a_kp_and_armature_from_params(cal):
    sv = cal.servo("ax12a")
    step = math.radians(300 / 1023)
    assert sv.kp_nm_per_rad == pytest.approx(sv.stall_torque_nm / (32 * step), rel=2e-3)
    assert sv.sources["kp_nm_per_rad"] == "derived" and sv.sources["armature_kgm2"] == "default"
    assert sv.armature_kgm2 == pytest.approx(254 ** 2 * 2e-8, rel=0.01)
    assert sv.mass_kg == pytest.approx(0.0546) and sv.stall_torque_nm == 1.5


def test_flexor_moment_arms_follow_the_cad_channel_and_axis(v3, reg, cal):
    """At the straight pose the flexor's moment arm about each one-piece joint is the CAD's
    channel-to-axis distance (1.95 mm channel depth, `axis_z_mm`) to within the MJCF's
    centre-line stacking of tapered segments (under 0.45 mm here)."""
    f = v3.fingers[0]
    m = mujoco.MjModel.from_xml_string(build_mjcf(_one(v3), reg, cal, strip_model="tension"))
    data = mujoco.MjData(m)
    mujoco.mj_forward(m, data)
    t = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_TENDON, "f0_tendon")
    J = data.ten_J.reshape(m.ntendon, m.nv)[t]
    arm = [-J[m.jnt_dofadr[_joint(m, f"f0_j{j}")]] * 1000 for j in range(11)]
    br = one_piece_bridges(f, reg, cal.modulus_mpa("tpu95a"))
    ctx = segment_context(f, reg)
    g0 = VertebraCAD().geometry(ctx[0])
    cad = [g0["z_ch"] - g0["z_apex"]]
    for j in range(1, 11):
        gj = VertebraCAD().geometry(ctx[j])
        cad.append((gj["z_ch"] - gj["H"] / 2) - br[j]["axis_z_mm"])   # channel and axis from the flexion face
    assert arm[0] == pytest.approx(cad[0], abs=1e-6)
    for a, c in zip(arm[1:], cad[1:]):
        assert 0.0 <= a - c < 0.45
    assert min(arm) > 1.2                     # distal joints keep the CAD's 1.25 mm
