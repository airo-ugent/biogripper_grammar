"""Scripted MuJoCo rollouts for the videos, recorded as shape lists at the video frame rate.

Both scripts run on the simulation back end (`sim/backend.MujocoBackend`) and the protocol's
helpers (`sim/protocol`), so the gripper model, actuation (`set_grip`: tendon spools in current
mode with the no-load speed governor) and the arm controller (IK, one iteration per 1 ms step)
are the ones the search scores with. Neither is a protocol trial and neither is scored.

- `curl`: the hand hangs tool-down 0.40 m above the platform top at the work centre; grip level
  g (fraction of every closing actuator's maximum force) holds 0 for 10 % of the clip, ramps
  linearly to `g_max` over 35 %, holds 10 %, ramps back to 0 over 35 %, holds 10 %.
- `grasp`: pair M3 (kitchen sponge 10 x 7 x 3 cm, trilinear 3D flex, `sim/tasks.py`) at
  approach pose 0: the protocol's grasp (settle 0.3 s, descent at 10 cm/s with the 1 N contact
  guard, 0.2 s arrival, close to g over 0.3 s, hold 0.3 s), then a 50 mm lift over 1 s and a hold
  for the rest of the clip. g is the design's force target g* (10 N on the 30 mm test cylinder,
  `protocol.force_target`) unless given. With `press_mm` the descent is a video variant, not the
  protocol: no contact guard, the hand goes down until the deepest gripper point at rest is
  `press_mm` below the sponge top (the protocol keeps finger points over the sponge's footprint
  above its top), then the same close, lift and hold.
"""

from __future__ import annotations

from collections.abc import Callable

import numpy as np

from biogripper.sim import protocol as P
from biogripper.sim import tasks as T
from biogripper.sim.backend import MujocoBackend

from .geoms import Item, MeshCache, extract

LIFT_VIDEO_M = 0.05


class _Recorder:
    def __init__(self, sc, fps: float, snap: Callable[[], list[Item]]):
        self.sc, self.dt_frame, self.snap = sc, 1.0 / fps, snap
        self.next_t = 0.0
        self.frames: list[list[Item]] = []

    def __call__(self) -> None:
        t = self.sc.steps * self.sc.dt
        if t + 1e-9 >= self.next_t:
            self.frames.append(self.snap())
            self.next_t += self.dt_frame


class _RecRun(P._Run):
    rec: _Recorder | None = None

    def go(self, n, target, each=None):
        def each2(k):
            if self.rec is not None:
                self.rec()
            return each(k) if each is not None else False
        return super().go(n, target, each2)


def select_fingers(design, keep: list[int]):
    """A copy of the design with only the fingers `keep` (its design_id changes)."""
    return design.model_copy(update={"fingers": [design.fingers[i] for i in keep]})


def _snapper(sc, cache: MeshCache, materials: dict, subject: tuple[str, ...]):
    import mujoco

    def snap():
        mujoco.mj_kinematics(sc.model, sc.data)   # geom poses after the step (flex verts are current)
        return extract(sc.model, sc.data, cache, materials, subject_bodies=subject)
    return snap


def curl(design, reg, cal, *, arm: str = "none", meshes=None, materials=None, cache: MeshCache,
         fps: float = 24, seconds: float = 6.0, g_max: float = 1.0, platform_height_m: float = 0.75,
         subject: tuple[str, ...] = ("mount",)) -> tuple[list[list[Item]], dict]:
    be = MujocoBackend(arm)
    h = platform_height_m
    sc = be.build(design, reg, cal, None, None, scene_xml="", platform_height_m=h, meshes=meshes)
    info0 = P.gripper_info(be, sc)
    R = P.tool_rotation([0, 0, -1], [1, 0, 0], info0.phi_ref, 0.0)
    flange = P.HAND_AT + np.array([0, 0, h])
    run = _RecRun(be, sc)
    run.start(flange, R)
    rec = _Recorder(sc, fps, _snapper(sc, cache, materials or {}, subject))
    run.rec = rec
    n = P._n(seconds)
    knots_t = np.array([0.0, 0.10, 0.45, 0.55, 0.90, 1.0]) * seconds
    knots_g = np.array([0.0, 0.0, g_max, g_max, 0.0, 0.0])

    def target(k):
        be.set_grip(sc, float(np.interp((k + 1) * sc.dt, knots_t, knots_g)))
        return flange, R

    run.go(n, target)
    tips = {}
    import mujoco

    for i in range(len(design.fingers)):
        s = mujoco.mj_name2id(sc.model, mujoco.mjtObj.mjOBJ_SITE, f"f{i}_tip")
        if s >= 0:
            tips[f"f{i}_tip"] = sc.data.site_xpos[s].tolist()
    b0 = mujoco.mj_name2id(sc.model, mujoco.mjtObj.mjOBJ_BODY, "f0_root")
    hinge = sc.data.xmat[b0].reshape(3, 3)[:, 1].tolist() if b0 >= 0 else [0.0, 1.0, 0.0]
    meta = {"script": "curl", "hinge_axis_world": hinge, "tip_end_world": tips, "arm": arm, "g_max": g_max, "seconds": seconds, "sim_steps": sc.steps,
            "unstable": run.unstable, "frames": len(rec.frames)}
    return rec.frames[: round(seconds * fps)], meta


def grasp(design, reg, cal, *, arm: str = "none", meshes=None, materials=None, cache: MeshCache,
          fps: float = 24, seconds: float = 7.0, g: float | None = None, pose_idx: int = 0,
          platform_height_m: float = 0.75, subject: tuple[str, ...] = ("mount",),
          press_mm: float | None = None) -> tuple[list[list[Item]], dict]:
    import mujoco

    be = MujocoBackend(arm)
    task = T.get_task("M3", platform_height_m)
    pose = task.poses[pose_idx]
    info = P.rest_info(design, reg, cal, be, task.platform_height_m)
    ft = None
    if g is None:
        ft = P.force_target(design, reg, cal, be, info, task.platform_height_m)
        g = float(ft["g_star"])
    sc = be.build(design, reg, cal, task, pose, meshes=meshes)
    run = _RecRun(be, sc)
    o = task.obj
    h_top = T.object_top(task)
    center = np.array([T.X0, 0.0])
    R = P.tool_rotation([0, 0, -1], [1, 0, 0], info.phi_ref, pose.yaw_deg)
    grasp_xy = center + np.array(pose.jitter_m)
    z_plan = P.plan_depth(info, R, o.get("footprint"), center, grasp_xy, h_top, P.TIP_GAP[o["kind"]], P.ENGAGE_M)
    z_protocol = z_plan
    if press_mm is not None:
        # video variant: the deepest gripper point `press_mm` below the sponge top (no guard)
        z_plan = info.d_max - press_mm / 1000
    top = np.array([grasp_xy[0], grasp_xy[1], task.table_top + h_top])
    up = max(info.d_max + 0.01 - z_plan, 0.0)

    def flange_at(z_up):
        return top + np.array([0, 0, z_plan + z_up])

    run.start(flange_at(up), R)
    sc.tcp_local = np.array([0.0, 0.0, z_plan])
    run.rec = _Recorder(sc, fps, _snapper(sc, cache, materials or {}, subject))
    if press_mm is None:
        P._grasp(run, flange_at, R, g, up)
    else:
        run.go(P._n(P.SETTLE_S), lambda k: (flange_at(up), R))
        n_d = P._n(up / P.DESCENT_SPEED)
        run.go(n_d, lambda k: (flange_at(up * (1 - (k + 1) / n_d)), R))
        run.go(P._n(P.ARRIVE_S), lambda k: (flange_at(0.0), R))
        n_c = P._n(P.CLOSE_S)

        def close(k):
            be.set_grip(sc, g * min(1.0, (k + 1) / n_c))
            return flange_at(0.0), R
        run.go(n_c + P._n(P.CLOSE_HOLD_S), close)
        run.hold_up = 0.0
    base = flange_at(run.hold_up)
    n_l = P._n(1.0)
    run.go(n_l, lambda k: (base + np.array([0, 0, LIFT_VIDEO_M * (k + 1) / n_l]), R))
    rest = seconds - sc.steps * sc.dt
    if rest > 0:
        run.go(P._n(rest) + 2, lambda k: (base + np.array([0, 0, LIFT_VIDEO_M]), R))
    f = mujoco.mj_name2id(sc.model, mujoco.mjtObj.mjOBJ_FLEX, "sponge")
    va, vn = sc.model.flex_vertadr[f], sc.model.flex_vertnum[f]
    z_sponge = float(sc.data.flexvert_xpos[va:va + vn, 2].min() - task.table_top)
    meta = {"script": "grasp", "task": "M3", "pose": pose_idx, "arm": arm, "g": g, "press_mm": press_mm,
            "tip_below_top_protocol_mm": round(1000 * (info.d_max - z_protocol), 1),
            "tip_below_top_used_mm": round(1000 * (info.d_max - z_plan), 1),
            "descent_stop_above_plan_mm": round(1000 * run.hold_up, 1),
            "force_target": {k: v for k, v in (ft or {}).items() if k != "info"},
            "sponge_lowest_point_above_table_m": z_sponge, "unstable": run.unstable,
            "sim_s": sc.steps * sc.dt, "frames": len(run.rec.frames)}
    return run.rec.frames[: round(seconds * fps)], meta
