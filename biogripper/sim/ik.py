"""Inverse kinematics of the vendored UR5e on its static platform (D6, validator 7).

Small and self-contained on purpose: it loads `assets/arms/menagerie/universal_robots_ur5e/ur5e.xml`
unchanged, uses MuJoCo's own forward kinematics and site Jacobian, and runs a damped
least-squares solver with restarts inside the joint limits. No scene builder; the sim-engineer
(Task 14/20) may replace it with the scene's IK as long as `reachable` keeps its signature.

Frames. World z is up; the arm base sits on the platform top at `(0, 0, platform_height_m)`.
The tool centre point (TCP) lies `tcp_offset_mm` along the z axis of the UR5e's
`attachment_site` (the flange normal). An approach pose is a TCP position in the world and the
unit direction the tool z axis must point along; roll about the tool axis is free (5 DoF),
which suits the axisymmetric approach poses of the task set. Task 20 fills the five approach
poses of every pair.
"""

from __future__ import annotations

import functools
import math
import pathlib
from dataclasses import dataclass

import mujoco
import numpy as np

UR5E_XML = pathlib.Path(__file__).resolve().parents[2] / "assets/arms/menagerie/universal_robots_ur5e/ur5e.xml"
SITE = "attachment_site"
DEFAULT_PLATFORM_HEIGHT_M = 0.75  # D6 proposed default, fixed per task family at G1
POS_TOL_M = 1e-3
ANG_TOL_RAD = np.deg2rad(1.0)


@dataclass(frozen=True)
class Pose:
    pos: tuple[float, float, float]  # TCP position in the world, m
    approach: tuple[float, float, float] = (0.0, 0.0, -1.0)  # tool z axis, world frame


@dataclass
class IKResult:
    ok: bool
    q: np.ndarray
    pos_err_m: float
    ang_err_rad: float


@functools.lru_cache(maxsize=1)
def _model() -> mujoco.MjModel:
    return mujoco.MjModel.from_xml_path(str(UR5E_XML))


def _limits(m: mujoco.MjModel) -> tuple[np.ndarray, np.ndarray]:
    lo = m.jnt_range[:, 0].copy()
    hi = m.jnt_range[:, 1].copy()
    free = ~m.jnt_limited.astype(bool)
    lo[free], hi[free] = -2 * np.pi, 2 * np.pi
    return lo, hi


def fk(q: np.ndarray, tcp_offset_mm: float = 0.0) -> tuple[np.ndarray, np.ndarray]:
    """TCP position and tool z axis in the arm base frame for joint vector `q`."""
    m = _model(); d = mujoco.MjData(m)
    d.qpos[:] = q
    mujoco.mj_kinematics(m, d)
    sid = m.site(SITE).id
    R = d.site_xmat[sid].reshape(3, 3)
    return d.site_xpos[sid] + R[:, 2] * tcp_offset_mm / 1000.0, R[:, 2].copy()


def solve(pose: Pose, tcp_offset_mm: float, platform_height_m: float = DEFAULT_PLATFORM_HEIGHT_M,
          restarts: int = 12, iters: int = 300, seed: int = 0) -> IKResult:
    """Damped least squares from the home keyframe and `restarts` random seeds within limits."""
    m = _model(); d = mujoco.MjData(m)
    sid = m.site(SITE).id
    lo, hi = _limits(m)
    target = np.asarray(pose.pos, float) - np.array([0.0, 0.0, platform_height_m])
    z_des = np.asarray(pose.approach, float); z_des /= np.linalg.norm(z_des)
    off = tcp_offset_mm / 1000.0
    rng = np.random.default_rng(seed)
    starts = [m.key_qpos[0].copy()] + [rng.uniform(lo, hi) for _ in range(restarts)]
    jp, jr = np.zeros((3, m.nv)), np.zeros((3, m.nv))
    best = IKResult(False, starts[0], np.inf, np.inf)
    for q in starts:
        q = q.copy()
        for _ in range(iters):
            d.qpos[:] = q
            mujoco.mj_kinematics(m, d); mujoco.mj_comPos(m, d)
            R = d.site_xmat[sid].reshape(3, 3); z = R[:, 2]
            r = z * off
            tcp = d.site_xpos[sid] + r
            e_p = target - tcp
            e_r = np.cross(z, z_des)
            ang = float(np.arctan2(np.linalg.norm(e_r), float(z @ z_des)))
            pe = float(np.linalg.norm(e_p))
            if pe < POS_TOL_M and ang < ANG_TOL_RAD:
                return IKResult(True, q.copy(), pe, ang)
            if pe + 0.1 * ang < best.pos_err_m + 0.1 * best.ang_err_rad:
                best = IKResult(False, q.copy(), pe, ang)
            if ang > np.pi / 2:  # cross product vanishes near antiparallel; push along any normal
                e_r = np.cross(z, np.array([1.0, 0.0, 0.0]) if abs(z[0]) < 0.9 else np.array([0.0, 1.0, 0.0]))
            mujoco.mj_jacSite(m, d, jp, jr, sid)
            P = np.eye(3) - np.outer(z, z)  # roll about the tool axis is free
            J = np.vstack([jp - _skew(r) @ jr, P @ jr])
            e = np.concatenate([e_p, e_r])
            lam = 1e-2
            dq = J.T @ np.linalg.solve(J @ J.T + lam**2 * np.eye(6), e)
            n = np.linalg.norm(dq)
            if n > 0.3:
                dq *= 0.3 / n
            q = np.clip(q + dq, lo, hi)
    return best


def _skew(v: np.ndarray) -> np.ndarray:
    return np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])


def reachable(design_tcp_offset_mm: float, poses: list[Pose], scene: str = "ur5e_platform",
              platform_height_m: float = DEFAULT_PLATFORM_HEIGHT_M) -> list[bool]:
    """One flag per pose: an IK solution within the joint limits exists."""
    if scene != "ur5e_platform":
        raise ValueError(f"scene {scene!r}: only ur5e_platform is implemented")
    return [solve(p, design_tcp_offset_mm, platform_height_m).ok for p in poses]


# ---------------------------------------------------------------- task-scene IK (Task 20)
# Lifted from the Task 5 spike (scripts/spike/scene_arm_wipe.py, decision 2026-10-14-sim-backend):
# damped least squares on a kinematics-only copy of the UR5e, damping 1e-3, joint limits minus
# 0.05 rad, one iteration per 1 ms step while the arm follows a primitive. The scene's arm base
# sits at (0, 0, platform_height_m) with the Menagerie base orientation, so the scene frame is
# the standalone model's frame shifted up by the platform height.

IK_DAMPING = 1e-3
IK_LIMIT_MARGIN_RAD = 0.05
Q_SEED = np.array([0.0, -1.5708, 1.5708, -1.5708, -1.5708, 0.0])  # spike seed; pan set per target
ELBOW_MIN_M = 0.1


def rot_err(R_cur: np.ndarray, R_des: np.ndarray) -> np.ndarray:
    """Rotation vector that takes R_cur to R_des (world frame)."""
    q_cur, q_des, q_inv, q_err, v = np.zeros(4), np.zeros(4), np.zeros(4), np.zeros(4), np.zeros(3)
    mujoco.mju_mat2Quat(q_cur, np.ascontiguousarray(R_cur).ravel())
    mujoco.mju_mat2Quat(q_des, np.ascontiguousarray(R_des).ravel())
    mujoco.mju_negQuat(q_inv, q_cur)
    mujoco.mju_mulQuat(q_err, q_des, q_inv)
    mujoco.mju_quat2Vel(v, q_err, 1.0)
    return v


class ArmIK:
    """6-D differential IK of the UR5e flange (`attachment_site`) in the scene frame."""

    def __init__(self, platform_height_m: float = DEFAULT_PLATFORM_HEIGHT_M,
                 damping: float = IK_DAMPING, margin: float = IK_LIMIT_MARGIN_RAD):
        self.m = _model()
        self.d = mujoco.MjData(self.m)
        self.base = np.array([0.0, 0.0, float(platform_height_m)])
        lo, hi = _limits(self.m)
        self.lo, self.hi = lo + margin, hi - margin
        self.sid = self.m.site(SITE).id
        self.damping = damping
        self.jp, self.jr = np.zeros((3, self.m.nv)), np.zeros((3, self.m.nv))

    def fk(self, q: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        """Flange position (scene frame) and rotation matrix for joint vector q."""
        self.d.qpos[:] = q
        mujoco.mj_kinematics(self.m, self.d)
        return self.d.site_xpos[self.sid] + self.base, self.d.site_xmat[self.sid].reshape(3, 3).copy()

    def step(self, q: np.ndarray, p_des: np.ndarray, R_des: np.ndarray,
             gain: float = 1.0) -> tuple[np.ndarray, np.ndarray]:
        p, R = self.fk(q)
        mujoco.mj_comPos(self.m, self.d)
        mujoco.mj_jacSite(self.m, self.d, self.jp, self.jr, self.sid)
        J = np.vstack([self.jp, self.jr])
        e = np.r_[np.asarray(p_des) - p, rot_err(R, R_des)]
        dq = J.T @ np.linalg.solve(J @ J.T + self.damping * np.eye(6), gain * e)
        return np.clip(q + dq, self.lo, self.hi), e

    def seed_for(self, p_des: np.ndarray) -> np.ndarray:
        """Elbow-up seed with the shoulder panned towards the target (the Menagerie base faces
        -x at pan 0, so the pan is the target bearing plus pi)."""
        q = Q_SEED.copy()
        rel = np.asarray(p_des, float) - self.base
        q[0] = math.atan2(rel[1], rel[0]) + math.pi
        return q

    def elbow_up(self, q: np.ndarray) -> bool:
        """The elbow (forearm_link origin) at least 0.1 m above the arm base: no link reaches
        down into the platform or the table on the way to a task pose."""
        self.fk(q)
        return float(self.d.xpos[self.m.body("forearm_link").id][2]) > ELBOW_MIN_M

    def solve(self, p_des: np.ndarray, R_des: np.ndarray, q0: np.ndarray | None = None,
              iters: int = 400, restarts: int = 6, seed: int = 0,
              tol_m: float = POS_TOL_M, tol_rad: float = ANG_TOL_RAD) -> tuple[np.ndarray, bool, float, float]:
        """(q, ok, position error m, angle error rad): from q0 (default `seed_for`), then
        random restarts inside the limits; the first elbow-up start within tolerance wins."""
        rng = np.random.default_rng(seed)
        starts = [self.seed_for(p_des) if q0 is None else np.asarray(q0, float)]
        starts += [rng.uniform(np.maximum(self.lo, -np.pi), np.minimum(self.hi, np.pi)) for _ in range(restarts)]
        best = (starts[0], False, np.inf, np.inf)
        for q in starts:
            q = q.copy()
            for _ in range(iters):
                q, e = self.step(q, p_des, R_des, gain=0.5)
                if np.linalg.norm(e[:3]) < 1e-6 and np.linalg.norm(e[3:]) < 1e-6:
                    break
            pe, ae = float(np.linalg.norm(e[:3])), float(np.linalg.norm(e[3:]))
            if pe < tol_m and ae < tol_rad and self.elbow_up(q):
                return q, True, pe, ae
            if pe + 0.1 * ae < best[2] + 0.1 * best[3]:
                best = (q, False, pe, ae)
        return best
