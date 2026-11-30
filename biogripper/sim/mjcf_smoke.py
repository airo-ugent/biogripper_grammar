"""Smoke run of a compiled gripper or scene model: tendon ramp, curl, stability, step time.

Used by the Task 14 tests and the `biogripper mjcf --smoke` report. Not the protocol of
Task 20 (that drives the arm through IK); this only checks that a model is numerically sound.
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field

import mujoco
import numpy as np


@dataclass
class SmokeResult:
    steps: int
    ctrl_fraction: float
    warnings: dict[str, int]
    finite: bool
    tip_displacement_mm: dict[str, float]
    max_limit_excess_rad: float
    arm_drift_rad: float
    ms_per_1000_steps: float
    sum_abs_finger_q_rad: float = 0.0
    notes: list[str] = field(default_factory=list)

    @property
    def stable(self) -> bool:
        return self.finite and not any(self.warnings.values())


def _ids(m: mujoco.MjModel, kind: mujoco.mjtObj, n: int) -> list[str]:
    return [mujoco.mj_id2name(m, kind, i) or "" for i in range(n)]


def reset_home(m: mujoco.MjModel, data: mujoco.MjData) -> None:
    k = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_KEY, "home")
    if k >= 0:
        mujoco.mj_resetDataKeyframe(m, data, k)
    else:
        mujoco.mj_resetData(m, data)
    mujoco.mj_forward(m, data)


def tendon_actuators(m: mujoco.MjModel) -> list[int]:
    """Gripper actuators driven by the ramp: finger spools, wrist tendons."""
    names = _ids(m, mujoco.mjtObj.mjOBJ_ACTUATOR, m.nu)
    return [i for i, n in enumerate(names) if (n.endswith("_act") and n != "jaw_act") or n.startswith("w_act_")]


def finger_joints(m: mujoco.MjModel) -> list[int]:
    names = _ids(m, mujoco.mjtObj.mjOBJ_JOINT, m.njnt)
    return [i for i, n in enumerate(names) if n.startswith("f") and "_j" in n]


def arm_joints(m: mujoco.MjModel) -> list[int]:
    names = _ids(m, mujoco.mjtObj.mjOBJ_JOINT, m.njnt)
    return [i for i, n in enumerate(names) if n.startswith(("ur5e/", "gen3/"))]


def curl_run(m: mujoco.MjModel, steps: int = 2000, ctrl_fraction: float = 0.6,
             ramp_steps: int = 500, data: mujoco.MjData | None = None) -> SmokeResult:
    """Ramp every tendon actuator linearly to `ctrl_fraction` of its range over `ramp_steps`,
    hold, and report stability, fingertip displacement and the wall time per 1,000 steps.
    Pass `data` to keep the final state (for a render)."""
    if data is None:
        data = mujoco.MjData(m)
    reset_home(m, data)
    acts = tendon_actuators(m)
    lo = m.actuator_ctrlrange[acts, 0]
    hi = m.actuator_ctrlrange[acts, 1]
    tips = [i for i, n in enumerate(_ids(m, mujoco.mjtObj.mjOBJ_SITE, m.nsite))
            if n.startswith("f") and n.endswith("_tip")]
    p0 = data.site_xpos[tips].copy()
    arm = [m.jnt_qposadr[j] for j in arm_joints(m)]
    q_arm0 = data.qpos[arm].copy()
    t0 = time.perf_counter()
    for k in range(steps):
        data.ctrl[acts] = lo + (hi - lo) * ctrl_fraction * min(1.0, (k + 1) / ramp_steps)
        mujoco.mj_step(m, data)
    wall = time.perf_counter() - t0
    fj = finger_joints(m)
    q = data.qpos[m.jnt_qposadr[fj]] if fj else np.zeros(0)
    excess = float(np.max(q - m.jnt_range[fj, 1])) if fj else 0.0
    warn_names = [n for n in mujoco.mjtWarning.__members__ if n != "mjNWARNING"]
    return SmokeResult(
        steps=steps,
        ctrl_fraction=ctrl_fraction,
        warnings={n: int(data.warning[i].number) for i, n in enumerate(warn_names)},
        finite=bool(np.isfinite(data.qpos).all() and np.isfinite(data.qvel).all()),
        tip_displacement_mm={mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_SITE, s): float(1000 * np.linalg.norm(data.site_xpos[s] - p))
                             for s, p in zip(tips, p0)},
        max_limit_excess_rad=excess,
        arm_drift_rad=float(np.max(np.abs(data.qpos[arm] - q_arm0))) if arm else 0.0,
        ms_per_1000_steps=1000 * wall / steps * 1000,
        sum_abs_finger_q_rad=float(np.sum(np.abs(q))),
    )


def step_time_ms(m: mujoco.MjModel, steps: int = 1000, repeats: int = 3) -> float:
    """Best-of wall time of `steps` mj_step calls at the home key, ms per 1,000 steps."""
    data = mujoco.MjData(m)
    best = float("inf")
    for _ in range(repeats):
        reset_home(m, data)
        t0 = time.perf_counter()
        for _ in range(steps):
            mujoco.mj_step(m, data)
        best = min(best, time.perf_counter() - t0)
    return 1000 * best / steps * 1000
