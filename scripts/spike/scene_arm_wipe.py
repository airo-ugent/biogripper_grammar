"""Spike scene 4 (D6): the scene-2 pad holder on the UR5e, the arm on a static 0.4 x 0.4 m
platform box whose top is at 0.75 m, running the scene-2 raster through differential inverse
kinematics with the 5 N admittance on the surface normal.

The UR5e comes unchanged from assets/arms/menagerie/universal_robots_ur5e/ur5e.xml; the scene
builder (MjSpec) adds the platform, the task table and the holder, which attaches at the arm's
attachment_site (the iso50 mount face). The task surface is a table whose top height is a
parameter (default 0.75 m, the platform top); the raster runs along world y at x = 0.45 m.

Measures: force tracking error, joint-limit hits, actuator saturation, wall time per raster
against scene 2 without the arm.

  uv run python scripts/spike/scene_arm_wipe.py [--side 0.02 --th 0.005 --platform-top 0.75]
"""
from __future__ import annotations

import argparse
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import common as C
import scene_wipe as W

PLATFORM = (0.4, 0.4)
RASTER_X = 0.45
ARM_JOINTS = ["shoulder_pan_joint", "shoulder_lift_joint", "elbow_joint", "wrist_1_joint", "wrist_2_joint", "wrist_3_joint"]
Q_HOME = np.array([0.0, -1.5708, 1.5708, -1.5708, -1.5708, 0.0])
# tcp frame target: tool (holder -z) pointing down, holder x along world y (lanes run along
# world y, so the drag acts along the finger faces as in scene 2): rotation of 90 deg about z.
R_TARGET = np.array([[0.0, -1.0, 0.0], [1.0, 0.0, 0.0], [0.0, 0.0, 1.0]])
IK_DAMPING = 1e-3


def world_xml(platform_top: float, surface_top: float, pad: str = "", option: bool = True) -> str:
    opt = '<option timestep="%g" integrator="discrete" cone="elliptic" impratio="10"/>' % C.DT if option else ""
    return f"""<mujoco model="spike_arm_wipe">
  <compiler angle="radian" autolimits="true"/>
  {opt}
  <worldbody>
    <light pos="0 0 3"/>
    <geom name="ground" type="plane" size="2 2 0.01" rgba=".6 .6 .6 1"/>
    <geom name="platform" type="box" size="{PLATFORM[0] / 2} {PLATFORM[1] / 2} {platform_top / 2}" pos="0 0 {platform_top / 2}" rgba=".35 .35 .4 1"/>
    <geom name="table" {C.CSOFT} type="box" size="0.2 0.3 {surface_top / 2}" pos="{RASTER_X} 0 {surface_top / 2}"
          friction="{C.p('pad_friction')} 0.005 0.0001" rgba=".8 .8 .8 1"/>
    <frame name="arm_mount" pos="0 0 {platform_top}"/>
    {pad}
  </worldbody>
</mujoco>"""


def holder_spec_xml(side: float, th: float) -> str:
    body, _, _ = C.holder_mjcf(side, th)
    return f"""<mujoco model="holder"><compiler angle="radian" autolimits="true"/>
  <worldbody>{body}</worldbody><actuator>{C.holder_actuators()}</actuator></mujoco>"""


def build_spec(side: float, th: float, platform_top: float, surface_top: float, pad: str = ""):
    import mujoco
    spec = mujoco.MjSpec.from_string(world_xml(platform_top, surface_top, pad))
    arm = mujoco.MjSpec.from_file(str(C.UR5E_XML))
    arm.meshdir = str(C.UR5E_XML.parent / "assets")  # vendored file untouched; absolute mesh path for the attach
    spec.frame("arm_mount").attach_body(arm.body("base"), "ur_", "")
    holder = mujoco.MjSpec.from_string(holder_spec_xml(side, th))
    spec.site("ur_attachment_site").attach_body(holder.body("h_iso50"), "g_", "")
    # attachment_site z points out of the flange; the holder's tool axis is its -z: flip about x
    spec.body("g_h_iso50").quat = [0.0, 1.0, 0.0, 0.0]
    return spec


def ids(m, names, kind):
    import mujoco
    return np.array([mujoco.mj_name2id(m, kind, n) for n in names])


def rot_err(R_cur: np.ndarray, R_des: np.ndarray) -> np.ndarray:
    import mujoco
    q_cur, q_des, q_err = np.zeros(4), np.zeros(4), np.zeros(4)
    mujoco.mju_mat2Quat(q_cur, R_cur.ravel())
    mujoco.mju_mat2Quat(q_des, R_des.ravel())
    q_inv = np.zeros(4)
    mujoco.mju_negQuat(q_inv, q_cur)
    mujoco.mju_mulQuat(q_err, q_des, q_inv)
    v = np.zeros(3)
    mujoco.mju_quat2Vel(v, q_err, 1.0)
    return v


class ArmIK:
    """Damped least-squares differential IK on a kinematics-only model (arm and holder)."""

    def __init__(self, m):
        import mujoco
        self.mj = mujoco
        self.m = m
        self.d = mujoco.MjData(m)
        self.qadr = np.array([m.jnt_qposadr[j] for j in ids(m, ["ur_" + n for n in ARM_JOINTS], mujoco.mjtObj.mjOBJ_JOINT)])
        self.dadr = np.array([m.jnt_dofadr[j] for j in ids(m, ["ur_" + n for n in ARM_JOINTS], mujoco.mjtObj.mjOBJ_JOINT)])
        self.site = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_SITE, "g_tcp")
        rng = m.jnt_range[ids(m, ["ur_" + n for n in ARM_JOINTS], mujoco.mjtObj.mjOBJ_JOINT)]
        self.lo, self.hi = rng[:, 0] + 0.05, rng[:, 1] - 0.05  # IK keeps 0.05 rad off the limits
        self.jp, self.jr = np.zeros((3, m.nv)), np.zeros((3, m.nv))

    def fk(self, q):
        self.d.qpos[self.qadr] = q
        self.mj.mj_kinematics(self.m, self.d)
        return self.d.site_xpos[self.site].copy(), self.d.site_xmat[self.site].reshape(3, 3).copy()

    def step(self, q, p_des, R_des, gain=1.0):
        p, R = self.fk(q)
        self.mj.mj_comPos(self.m, self.d)
        self.mj.mj_jacSite(self.m, self.d, self.jp, self.jr, self.site)
        J = np.vstack([self.jp[:, self.dadr], self.jr[:, self.dadr]])
        e = np.r_[p_des - p, rot_err(R, R_des)]
        dq = J.T @ np.linalg.solve(J @ J.T + IK_DAMPING * np.eye(6), gain * e)
        return np.clip(q + dq, self.lo, self.hi), e

    def solve(self, q0, p_des, R_des, iters=500, tol=1e-6):
        q = q0.copy()
        for _ in range(iters):
            q, e = self.step(q, p_des, R_des, gain=0.5)
            if np.linalg.norm(e) < tol:
                break
        return q, float(np.linalg.norm(e))


class ArmWipe(W.WipeRun):
    surface_geom = "table"
    tcp_name = "g_tcp"
    hold_prefix = "g_"

    def __init__(self, side=0.02, th=0.005, platform_top=0.75, surface_top=None):
        import mujoco
        surface_top = platform_top if surface_top is None else surface_top
        self.pad_side = side
        kin = build_spec(side, th, platform_top, surface_top).compile()
        self.ik = ArmIK(kin)
        wp = C.raster_waypoints(RASTER_X, 0.0, "y")
        p0 = np.r_[wp[0], surface_top + W.START_GAP]
        q0, err = self.ik.solve(Q_HOME, p0, R_TARGET)
        if err > 1e-4:
            raise RuntimeError(f"IK to the raster start failed: residual {err:.2e}")
        # pad placed where the holder holds it at q0
        _, _, pad_bot_local = C.holder_mjcf(side, th)
        pad_c = (p0[0], p0[1], p0[2] + th / 2)
        spec = build_spec(side, th, platform_top, surface_top, pad=C.pad_flexcomp(pad_c, side, th))
        m = spec.compile()
        d = mujoco.MjData(m)
        self.qadr = np.array([m.jnt_qposadr[j] for j in ids(m, ["ur_" + n for n in ARM_JOINTS], mujoco.mjtObj.mjOBJ_JOINT)])
        self.jids = ids(m, ["ur_" + n for n in ARM_JOINTS], mujoco.mjtObj.mjOBJ_JOINT)
        self.aids = ids(m, ["ur_" + n for n in ("shoulder_pan", "shoulder_lift", "elbow", "wrist_1", "wrist_2", "wrist_3")],
                        mujoco.mjtObj.mjOBJ_ACTUATOR)
        d.qpos[self.qadr] = q0
        d.ctrl[self.aids] = q0
        mujoco.mj_forward(m, d)
        self.q_ref = q0.copy()
        self.q0, self.p0 = q0, p0
        self.z_start = p0[2]
        self.limit_steps = 0
        self.sat_steps = 0
        self.ik_err_max = 0.0
        self.steps_seen = 0
        self.info = {"q0": q0.tolist(), "tcp0": p0.tolist(), "platform_top": platform_top, "surface_top": surface_top,
                     "nq": int(m.nq), "nv": int(m.nv), "nbody": int(m.nbody)}
        super().__init__(m, d, C.raster_path(wp), "y")
        rng = m.jnt_range[self.jids]
        self.lo, self.hi = rng[:, 0], rng[:, 1]
        self.frc = np.abs(m.actuator_forcerange[self.aids, 1])

    def set_target(self, x, y, z):
        self.q_ref, e = self.ik.step(self.q_ref, np.array([x, y, z]), R_TARGET)
        self.ik_err_max = max(self.ik_err_max, float(np.linalg.norm(e[:3])))
        self.d.ctrl[self.aids] = self.q_ref
        q = self.d.qpos[self.qadr]
        self.steps_seen += 1
        if np.any((q < self.lo + 0.02) | (q > self.hi - 0.02)):
            self.limit_steps += 1
        if np.any(np.abs(self.d.actuator_force[self.aids]) > 0.98 * self.frc):
            self.sat_steps += 1

    def extra(self):
        return {"joint_limit_hit_steps": self.limit_steps, "actuator_saturation_steps": self.sat_steps,
                "ik_pos_err_max_mm": self.ik_err_max * 1e3, "q_end": self.d.qpos[self.qadr].tolist(), **self.info}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--side", type=float, default=0.02)
    ap.add_argument("--th", type=float, default=0.005)
    ap.add_argument("--platform-top", type=float, default=0.75)
    ap.add_argument("--surface-top", type=float, default=None)
    ap.add_argument("--save-xml", action="store_true", help="write the composed scene to build/spike/arm_scene.xml")
    a = ap.parse_args()
    import json

    import mujoco
    run = ArmWipe(a.side, a.th, a.platform_top, a.surface_top)
    r = run.run()
    r.update({"engine": "mujoco", "mujoco_version": mujoco.__version__, "pad_side_m": a.side, "pad_th_m": a.th})
    s2 = C.OUT / "scene2_wipe_mujoco.json"
    if s2.exists():
        ref = json.loads(s2.read_text())
        r["arm_over_stage_wall_ratio"] = r["wall_s"] / ref["wall_s"]
    path = C.save("scene4_arm_wipe_mujoco", r)
    print({k: v for k, v in r.items() if k not in ("params", "pad_offset_xy_trace_m")})
    print("wrote", path)


if __name__ == "__main__":
    main()
