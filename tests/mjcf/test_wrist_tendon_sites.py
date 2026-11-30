"""The tendon `wrist` in the MJCF follows the compiled stack (docs/decisions/2026-10-21-wrist-tendon-sites.md):
tendon sites at `WristCAD.tendon_points`, section and length from `WristCAD.geometry`."""

import json
import math
import pathlib

import mujoco
import numpy as np
import pytest

from biogripper.compiler.cad.wrist import PLATE_T_MM, RING_T_MM, WristCAD
from biogripper.compiler.mjcf.build_mjcf import MOUNT_DIMS_M, build_mjcf
from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.schema import Design
from biogripper.sim.bench import bench, load_bench_config


@pytest.fixture(scope="module")
def reg():
    return load_registry()


@pytest.fixture(scope="module")
def cal():
    return CalibParams.load()


def design(wrist: dict, hub: dict | None = None) -> Design:
    raw = json.loads(pathlib.Path("tests/fixtures/vertebral_3finger.json").read_text())
    raw.pop("design_id", None)
    raw["wrist"] = {"type": "wrist", "params": wrist}
    if hub:
        raw["hub"]["params"].update(hub)
    return Design.model_validate(raw)


def model(d, reg, cal) -> mujoco.MjModel:
    return mujoco.MjModel.from_xml_string(build_mjcf(d, reg, cal))


def tendon_arms_mm(m) -> np.ndarray:
    """d(length of w_tendon_a)/dq per wrist joint at q = 0, mm (finite difference)."""
    d = mujoco.MjData(m)
    ten = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_TENDON, "w_tendon_a")
    js = [j for j in range(m.njnt) if (mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_JOINT, j) or "").startswith("w_j")]
    out = []
    for j in js:
        vals = []
        for e in (0.0, 1e-7):
            d.qpos[:] = m.qpos0
            d.qpos[m.jnt_qposadr[j]] += e
            mujoco.mj_forward(m, d)
            vals.append(float(d.ten_length[ten]))
        out.append(1000 * (vals[1] - vals[0]) / 1e-7)
    return np.array(out)


@pytest.mark.parametrize("fam,arm", [("vertebra", 9.05)])
def test_tendon_arm_is_the_template_hole(reg, cal, fam, arm):
    m = model(design({"family": fam}), reg, cal)
    g = WristCAD().geometry({"family": fam, "hub_diameter_mm": 74.0})
    assert max(abs(z) for _, z in g["tendon_pts"]) == pytest.approx(arm, abs=0.01)
    assert np.allclose(np.abs(tendon_arms_mm(m)), arm, atol=0.01)


def test_hub_diameter_sets_the_section(reg, cal):
    """s = min(22, 0.4 x hub): a 50 mm palm gives s 20 mm and the vertebra arm 8.05 mm."""
    m = model(design({"family": "vertebra"}, hub={"diameter_mm": 50}), reg, cal)
    assert np.allclose(np.abs(tendon_arms_mm(m)), 8.05, atol=0.01)
    gid = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, "w_seg0_geom")
    assert 2 * m.geom_size[gid][0] == pytest.approx(0.020)


@pytest.mark.parametrize("n,pitch", [(2, 10.0), (3, 16.0)])
def test_length_is_ring_pitches_and_plate(reg, cal, n, pitch):
    m = model(design({"family": "vertebra", "segments": n, "pitch_mm": pitch}), reg, cal)
    d = mujoco.MjData(m)
    mujoco.mj_forward(m, d)
    hub = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, "hub")
    mount = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, "mount")
    want = MOUNT_DIMS_M["iso50"][1] + (RING_T_MM + n * pitch + PLATE_T_MM) / 1000
    assert np.linalg.norm(d.xpos[hub] - d.xpos[mount]) == pytest.approx(want, abs=1e-9)


def test_joint_range(reg, cal):
    v = model(design({"family": "vertebra"}), reg, cal)
    j = mujoco.mj_name2id(v, mujoco.mjtObj.mjOBJ_JOINT, "w_j0")
    assert math.degrees(v.jnt_range[j, 1]) == pytest.approx(30.0)


@pytest.mark.parametrize("fam,servo,sign", [("vertebra", "xl330_m288", -1), ("vertebra", "xc330_m288", 1)])
def test_bench_moment_equals_the_task_scene_moment(reg, cal, fam, servo, sign):
    """The bench's available moment (pull x template arm) is now the MJCF's own: the servos
    differ in the task scene as on the bench (XL330 sags, XC330 holds)."""
    r = bench("wrist", {"family": fam, "servo": servo}, cal, reg=reg, cfg=load_bench_config())
    m = model(design({"family": fam, "servo": servo}), reg, cal)
    a = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, "w_act_a")
    mom = -m.actuator_gear[a, 0] * float(np.max(np.abs(tendon_arms_mm(m)))) / 1000
    assert mom == pytest.approx(r.metrics["moment_available_nm"], rel=1e-3)
    assert np.sign(r.metrics["tilt_under_load_deg"]) == sign

