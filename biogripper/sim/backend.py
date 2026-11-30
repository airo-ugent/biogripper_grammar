"""Simulation back end (plan Task 20, decision 2026-10-14-sim-backend: MuJoCo only).

`SimBackend` is the interface the protocol talks to; `MujocoBackend` implements it over
`mujoco` 3.15. No `GenesisBackend` exists: the Task 5 decision names no scene type for it.

Scenes (D6): `build_scene` of `compiler/mjcf/scene.py` (the UR5e on the static platform, the
gripper at `attachment_site`) plus the task's worldbody XML (`sim/tasks.py`). The back end then
applies the scene settings the Task 5 decision hands over, on an `MjSpec` copy (the vendored
files are never touched):
- integrator `discrete` when the scene has an elastic flex (pad, sponge), else
  `implicitfast`; elliptic friction cones; `impratio` per task (10 with a held pad or object,
  1 for the cloth);
- solver settings per task (`task.obj["sim_opt"]`, comparisons only, default absent: the
  compiled scene's Newton solver, 100 iterations, 1 ms): "solver" ("Newton", "CG" or "PGS"),
  "iterations", "tolerance" and "substeps" (k MuJoCo steps of 1 ms / k per protocol step, so
  every protocol timing, filter and controller keeps its 1 ms period;
  docs/research/2026-10-20-sheet-convergence.md);
- `gravcomp` on the arm's bodies: the UR5e controller compensates gravity on the real robot;
  the Menagerie position servos alone sag 7 mm at the TCP under the arm's own weight;
- `arm="none"`: the gripper mount gets a free joint welded to a mocap body (the 2026-10-05
  set-up), used by the bench scenes and for debugging only; the search always runs the arm.

With an arm, `move_tcp(scene, pos, R)` is one damped least-squares iteration (`sim/ik.ArmIK`,
damping 1e-3, limits minus 0.05 rad) from the current joint reference towards the target TCP
pose; the result goes to the UR5e position actuators. Called once per 1 ms step it is the
spike's arm controller. `tcp_local` is the TCP in the flange frame, set by the protocol.

Gripper actuation goes through `set_grip(scene, g)`, g in [0, 1] of each closing actuator's
force: tendon spools in current mode (ctrl = g, governed so the tendon never reels in faster
than the servo's no-load speed `f{i}_act_speed_m_s`); Dynamixel joints, the passive jaw and
the Robotiq 2F-85 in current-limited position control (target fully closed, force range g x
the actuator's maximum, as the Dynamixel current-based position mode and the 2F-85 force
setting do). Wrist actuators hold 0.
Bookkeeping per step: effort (sum over gripper actuators of |force| / max force, integrated),
peak transmitted force per actuator (actuator force x gear: tendon pull in N, servo torque in N m) and
arm joint-limit proximity (within 0.02 rad).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol

import mujoco
import numpy as np

from biogripper.compiler.mjcf.scene import ARMS, build_scene
from biogripper.sim.ik import ArmIK

LIMIT_NEAR_RAD = 0.02
SIM_OPT_KEYS = ("solver", "iterations", "tolerance", "substeps")
ARM_JOINTS = {"ur5e": ("shoulder_pan_joint", "shoulder_lift_joint", "elbow_joint",
                       "wrist_1_joint", "wrist_2_joint", "wrist_3_joint")}
ARM_ACTS = {"ur5e": ("shoulder_pan", "shoulder_lift", "elbow", "wrist_1", "wrist_2", "wrist_3")}


@dataclass
class Contact:
    pos: np.ndarray
    normal: np.ndarray
    force_n: float
    geom_a: str
    geom_b: str


@dataclass
class GripAct:
    id: int
    name: str
    kind: str          # tendon | servo | jaw | rq85 | wrist
    lo: float
    hi: float
    fmax: float
    tendon: int = -1
    v_max: float = 0.0


@dataclass
class Group:
    geoms: np.ndarray              # bool mask over geoms
    flexes: np.ndarray             # bool mask over flexes


@dataclass
class Scene:
    model: mujoco.MjModel
    data: mujoco.MjData
    arm: str
    task: object = None
    pose: object = None
    ik: ArmIK | None = None
    q_ref: np.ndarray | None = None
    arm_qadr: np.ndarray | None = None
    arm_dadr: np.ndarray | None = None
    arm_act: np.ndarray | None = None
    arm_lo: np.ndarray | None = None
    arm_hi: np.ndarray | None = None
    flange_site: int = -1
    flange_body: int = -1
    mocap: int = -1
    gripper: Group | None = None
    grip_acts: list[GripAct] = field(default_factory=list)
    tcp_local: np.ndarray = field(default_factory=lambda: np.zeros(3))
    grip_g: float = 0.0
    steps: int = 0
    limit_steps: int = 0
    effort_int: float = 0.0
    peak_act: np.ndarray | None = None
    ik_err_max: float = 0.0
    substeps: int = 1              # MuJoCo steps per protocol step (`sim_opt` "substeps"; default 1)

    @property
    def dt(self) -> float:
        """The protocol's control period: the MuJoCo timestep x `substeps` (1 ms by default)."""
        return float(self.model.opt.timestep) * self.substeps


class SimBackend(Protocol):
    def build(self, design, reg, cal, task, pose) -> Scene: ...
    def step(self, scene: Scene, n: int = 1) -> None: ...
    def set_mocap(self, scene: Scene, pos, quat) -> None: ...
    def move_tcp(self, scene: Scene, pos, rot) -> None: ...
    def set_ctrl(self, scene: Scene, name: str, value: float) -> None: ...
    def contacts(self, scene: Scene) -> list[Contact]: ...
    def body_pos(self, scene: Scene, name: str) -> np.ndarray: ...


def _subtree(m: mujoco.MjModel, roots: list[int]) -> np.ndarray:
    inside = np.zeros(m.nbody, bool)
    inside[roots] = True
    for b in range(1, m.nbody):        # parents precede children in MuJoCo's body order
        if inside[m.body_parentid[b]]:
            inside[b] = True
    return inside


def quat_of(R: np.ndarray) -> np.ndarray:
    q = np.zeros(4)
    mujoco.mju_mat2Quat(q, np.ascontiguousarray(R).ravel())
    return q


def mat_of(quat) -> np.ndarray:
    R = np.zeros(9)
    mujoco.mju_quat2Mat(R, np.asarray(quat, float))
    return R.reshape(3, 3)


class MujocoBackend:
    """`SimBackend` over MuJoCo. `arm` is `ur5e` (default, D6), `gen3` (only if the lab mounts
    one; no IK yet) or `none` (mocap-welded mount). `part_masses` maps a design_id to its body
    masses from the compiled parts (`build_mjcf.body_masses`); a design not in it is built with
    the box estimate (docs/research/2026-10-20-mjcf-masses.md)."""

    def __init__(self, arm: str = "ur5e", part_masses: dict[str, dict[str, float]] | None = None):
        if arm not in (*ARMS, "none"):
            raise ValueError(f"arm must be one of {sorted(ARMS)} or 'none', not {arm!r}")
        if arm == "gen3":
            raise NotImplementedError("gen3 scenes have no IK in sim/ik.py; the lab mounts no Gen3 (D6)")
        self.arm = arm
        self.part_masses = dict(part_masses or {})

    def with_part_masses(self, design_id: str, masses: dict[str, float] | None) -> MujocoBackend:
        """A copy of this backend that builds `design_id` with the compiled body masses."""
        pm = dict(self.part_masses)
        if masses:
            pm[design_id] = dict(masses)
        else:
            pm.pop(design_id, None)
        return MujocoBackend(self.arm, pm)

    # ------------------------------------------------------------------ build
    def build(self, design, reg, cal, task=None, pose=None, *, scene_xml: str | None = None,
              platform_height_m: float | None = None, impratio: float | None = None,
              meshes: dict[str, str] | None = None) -> Scene:
        from biogripper.sim import tasks as T

        h = platform_height_m if platform_height_m is not None else (task.platform_height_m if task else 0.75)
        if scene_xml is None:
            scene_xml = T.scene_xml(task, pose, cal) if task is not None else ""
        xml = build_scene(design, reg, cal, self.arm, h, scene_xml, meshes=meshes,   # meshes: visual only
                          part_masses=self.part_masses.get(design.design_id))
        spec = mujoco.MjSpec.from_string(xml)
        spec.option.cone = mujoco.mjtCone.mjCONE_ELLIPTIC
        spec.option.impratio = float(impratio if impratio is not None else (task.impratio if task else 10.0))
        has_flex = "<elasticity" in scene_xml   # elastic flex needs discrete (Task 5)
        spec.option.integrator = (mujoco.mjtIntegrator.mjINT_DISCRETE if has_flex
                                  else mujoco.mjtIntegrator.mjINT_IMPLICITFAST)
        opt = (task.obj.get("sim_opt") if task is not None else None) or {}
        unknown = set(opt) - set(SIM_OPT_KEYS)
        if unknown:
            raise ValueError(f"sim_opt keys must be among {SIM_OPT_KEYS}, not {sorted(unknown)}")
        substeps = int(opt.get("substeps", 1))
        if substeps < 1:
            raise ValueError("sim_opt substeps must be at least 1")
        if "solver" in opt:
            spec.option.solver = getattr(mujoco.mjtSolver, f"mjSOL_{str(opt['solver']).upper()}")
        if "iterations" in opt:
            spec.option.iterations = int(opt["iterations"])
        if "tolerance" in opt:
            spec.option.tolerance = float(opt["tolerance"])
        spec.option.timestep = spec.option.timestep / substeps
        for key in list(spec.keys):
            spec.delete(key)
        if self.arm == "none":
            mount = spec.body("mount")
            mount.add_freejoint(name="mount_free")
            spec.worldbody.add_body(name="mocap", mocap=True, pos=list(mount.pos), quat=list(mount.quat))
            weld = spec.add_equality(type=mujoco.mjtEq.mjEQ_WELD, name1="mocap", name2="mount",
                                     objtype=mujoco.mjtObj.mjOBJ_BODY)
            # anchor 0, relpose from the initial poses (an all-zero quaternion), torque scale 1
            weld.data[:] = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
            weld.solref = [0.004, 1]
        else:
            prefix = ARMS[self.arm][3]
            for b in spec.bodies:
                if b.name.startswith(prefix):
                    b.gravcomp = 1.0
        m = spec.compile()
        d = mujoco.MjData(m)
        sc = Scene(model=m, data=d, arm=self.arm, task=task, pose=pose, substeps=substeps)
        self._index(sc)
        mujoco.mj_forward(m, d)
        return sc

    def _index(self, sc: Scene) -> None:
        m = sc.model
        n2i = lambda kind, name: mujoco.mj_name2id(m, kind, name)
        if self.arm == "none":
            sc.mocap = int(m.body_mocapid[n2i(mujoco.mjtObj.mjOBJ_BODY, "mocap")])
            sc.flange_body = n2i(mujoco.mjtObj.mjOBJ_BODY, "mount")
            roots = [sc.flange_body]
        else:
            prefix = ARMS[self.arm][3]
            sc.flange_site = n2i(mujoco.mjtObj.mjOBJ_SITE, prefix + ARMS[self.arm][2])
            jids = [n2i(mujoco.mjtObj.mjOBJ_JOINT, prefix + j) for j in ARM_JOINTS[self.arm]]
            sc.arm_qadr = np.array([m.jnt_qposadr[j] for j in jids])
            sc.arm_dadr = np.array([m.jnt_dofadr[j] for j in jids])
            sc.arm_act = np.array([n2i(mujoco.mjtObj.mjOBJ_ACTUATOR, prefix + a) for a in ARM_ACTS[self.arm]])
            sc.arm_lo, sc.arm_hi = m.jnt_range[jids, 0].copy(), m.jnt_range[jids, 1].copy()
            sc.ik = ArmIK(platform_height_m=float(self._platform_top(m)))
            roots = [b for b in (n2i(mujoco.mjtObj.mjOBJ_BODY, "mount"),
                                 n2i(mujoco.mjtObj.mjOBJ_BODY, "rq85/base_mount")) if b >= 0]
        inside = _subtree(m, roots)
        gmask = inside[m.geom_bodyid] & ((m.geom_contype | m.geom_conaffinity) != 0)
        sc.gripper = Group(gmask, np.zeros(m.nflex, bool))
        sc.grip_acts = self._grip_acts(m)
        sc.peak_act = np.zeros(m.nu)

    @staticmethod
    def _platform_top(m) -> float:
        g = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, "platform_geom")
        return float(2 * m.geom_size[g][2])

    @staticmethod
    def _grip_acts(m) -> list[GripAct]:
        out = []
        speeds = {m.numeric(i).name: float(m.numeric_data[m.numeric_adr[i]]) for i in range(m.nnumeric)}
        for a in range(m.nu):
            name = m.actuator(a).name
            if "/" in name and not name.startswith("rq85/"):
                continue  # arm
            lo, hi = m.actuator_ctrlrange[a]
            # actuator-space maximum: force range, else gain x largest ctrl (motor: 1)
            if m.actuator_forcelimited[a]:
                fmax = float(np.max(np.abs(m.actuator_forcerange[a])))
            else:
                fmax = float(abs(m.actuator_gainprm[a][0]) * max(abs(lo), abs(hi)))
            if name.startswith("w_"):
                kind = "wrist"
            elif name.startswith("rq85/"):
                kind = "rq85"
            elif name == "jaw_act":
                kind = "jaw"
            elif "_dxl" in name:
                kind = "servo"
            else:
                kind = "tendon"
            ten = int(m.actuator_trnid[a][0]) if m.actuator_trntype[a] == mujoco.mjtTrn.mjTRN_TENDON else -1
            out.append(GripAct(a, name, kind, float(lo), float(hi), max(fmax, 1e-9), ten,
                               speeds.get(f"{name}_speed_m_s", 0.0)))
        return out

    # ------------------------------------------------------------------ arm
    def flange_pose(self, sc: Scene) -> tuple[np.ndarray, np.ndarray]:
        d = sc.data
        if sc.flange_site >= 0:
            return d.site_xpos[sc.flange_site].copy(), d.site_xmat[sc.flange_site].reshape(3, 3).copy()
        return d.xpos[sc.flange_body].copy(), d.xmat[sc.flange_body].reshape(3, 3).copy()

    def set_arm_q(self, sc: Scene, q: np.ndarray) -> None:
        """Teleport the arm to q (joint reference and actuator targets too); forward kinematics."""
        if sc.arm == "none":
            raise RuntimeError("no arm in this scene")
        sc.q_ref = np.asarray(q, float).copy()
        sc.data.qpos[sc.arm_qadr] = sc.q_ref
        sc.data.qvel[sc.arm_dadr] = 0
        sc.data.ctrl[sc.arm_act] = sc.q_ref
        mujoco.mj_forward(sc.model, sc.data)

    def place_flange(self, sc: Scene, pos, R) -> None:
        """arm none: put the mount (and its mocap) at the flange pose."""
        q = quat_of(R)
        sc.data.mocap_pos[sc.mocap] = pos
        sc.data.mocap_quat[sc.mocap] = q
        j = sc.model.body_jntadr[sc.flange_body]
        a = sc.model.jnt_qposadr[j]
        sc.data.qpos[a:a + 3] = pos
        sc.data.qpos[a + 3:a + 7] = q
        mujoco.mj_forward(sc.model, sc.data)

    def set_mocap(self, sc: Scene, pos, quat) -> None:
        if sc.mocap < 0:
            raise RuntimeError("set_mocap needs arm='none'; with an arm use move_tcp")
        sc.data.mocap_pos[sc.mocap] = pos
        sc.data.mocap_quat[sc.mocap] = quat

    def move_flange(self, sc: Scene, pos, R) -> None:
        if sc.arm == "none":
            self.set_mocap(sc, pos, quat_of(R))
            return
        sc.q_ref, e = sc.ik.step(sc.q_ref, np.asarray(pos, float), np.asarray(R, float))
        sc.ik_err_max = max(sc.ik_err_max, float(np.linalg.norm(e[:3])))
        sc.data.ctrl[sc.arm_act] = sc.q_ref

    def move_tcp(self, sc: Scene, pos, rot) -> None:
        """Target TCP pose (position, rotation matrix or quaternion): one IK iteration."""
        R = np.asarray(rot, float)
        if R.shape == (4,):
            R = mat_of(R)
        self.move_flange(sc, np.asarray(pos, float) - R @ sc.tcp_local, R)

    # ------------------------------------------------------------------ gripper
    def set_ctrl(self, sc: Scene, name: str, value: float) -> None:
        a = mujoco.mj_name2id(sc.model, mujoco.mjtObj.mjOBJ_ACTUATOR, name)
        if a < 0:
            raise KeyError(f"actuator {name!r} not in the scene")
        sc.data.ctrl[a] = value

    def set_grip(self, sc: Scene, g: float) -> None:
        sc.grip_g = float(np.clip(g, 0.0, 1.0))
        self._apply_grip(sc)

    def _apply_grip(self, sc: Scene) -> None:
        d, g = sc.data, sc.grip_g
        for a in sc.grip_acts:
            if a.kind == "wrist":
                d.ctrl[a.id] = 0.0
            elif a.kind == "tendon":
                u = g
                if a.v_max > 0 and a.tendon >= 0:
                    v = -float(d.ten_velocity[a.tendon])   # reel-in speed
                    if v > a.v_max:
                        u *= float(np.clip(2.0 - v / a.v_max, 0.0, 1.0))
                d.ctrl[a.id] = u * a.hi
            else:
                # current-limited position control: target fully closed, force limit g x max
                # (Dynamixel current-based position mode; the 2F-85 force setting)
                # (g = 0: held open at full force)
                sc.model.actuator_forcelimited[a.id] = 1
                if g > 0:
                    d.ctrl[a.id] = a.hi
                    sc.model.actuator_forcerange[a.id] = (-g * a.fmax, g * a.fmax)
                else:
                    d.ctrl[a.id] = a.lo if a.kind == "rq85" else 0.0
                    sc.model.actuator_forcerange[a.id] = (-a.fmax, a.fmax)

    # ------------------------------------------------------------------ stepping
    def step(self, sc: Scene, n: int = 1) -> None:
        m, d = sc.model, sc.data
        gi = np.array([a.id for a in sc.grip_acts], int)
        fmax = np.array([a.fmax for a in sc.grip_acts])
        gear = np.abs(m.actuator_gear[:, 0])     # transmission force: N on tendons, N m on joints
        governed = any(a.kind == "tendon" and a.v_max > 0 for a in sc.grip_acts)
        for _ in range(n):
            for _ in range(sc.substeps):
                if governed:
                    self._apply_grip(sc)
                mujoco.mj_step(m, d)
                f = np.abs(d.actuator_force)
                np.maximum(sc.peak_act, f * gear, out=sc.peak_act)
                if len(gi):
                    sc.effort_int += float(np.sum(f[gi] / fmax)) * m.opt.timestep
            sc.steps += 1
            if sc.arm_qadr is not None:
                q = d.qpos[sc.arm_qadr]
                if np.any((q < sc.arm_lo + LIMIT_NEAR_RAD) | (q > sc.arm_hi - LIMIT_NEAR_RAD)):
                    sc.limit_steps += 1

    # ------------------------------------------------------------------ queries
    def body_pos(self, sc: Scene, name: str) -> np.ndarray:
        b = mujoco.mj_name2id(sc.model, mujoco.mjtObj.mjOBJ_BODY, name)
        if b < 0:
            raise KeyError(f"body {name!r} not in the scene")
        return sc.data.xpos[b].copy()

    def contacts(self, sc: Scene) -> list[Contact]:
        m, d = sc.model, sc.data
        out, f6 = [], np.zeros(6)
        for i in range(d.ncon):
            c = d.contact[i]
            if c.efc_address < 0:
                continue
            mujoco.mj_contactForce(m, d, i, f6)
            names = []
            for g, fl in zip(c.geom, c.flex, strict=True):
                if g >= 0:
                    names.append(m.geom(g).name)
                else:
                    names.append(f"flex:{mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_FLEX, fl)}" if fl >= 0 else "?")
            out.append(Contact(c.pos.copy(), c.frame[:3].copy(), float(f6[0]), names[0], names[1]))
        return out

    def group(self, sc: Scene, geom_prefixes=(), flexes=(), bodies=()) -> Group:
        m = sc.model
        gm = np.zeros(m.ngeom, bool)
        for i in range(m.ngeom):
            nm = m.geom(i).name
            if nm and any(nm.startswith(p) for p in geom_prefixes):
                gm[i] = True
        if bodies:
            bids = [mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, b) for b in bodies]
            gm |= np.isin(m.geom_bodyid, [b for b in bids if b >= 0])
        fm = np.zeros(m.nflex, bool)
        for i in range(m.nflex):
            if mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_FLEX, i) in flexes:
                fm[i] = True
        return Group(gm, fm)

    def finger_groups(self, sc: Scene) -> list[Group]:
        """One group per finger: the collision geoms in the subtree of `f{i}_root`."""
        m, out, i = sc.model, [], 0
        while (b := mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, f"f{i}_root")) >= 0:
            inside = _subtree(m, [b])
            out.append(Group(inside[m.geom_bodyid] & sc.gripper.geoms, np.zeros(m.nflex, bool)))
            i += 1
        return out

    @staticmethod
    def _member(grp: Group, g: np.ndarray, fl: np.ndarray) -> np.ndarray:
        out = np.zeros(len(g), bool)
        gi = g >= 0
        out[gi] = grp.geoms[g[gi]]
        fi = fl >= 0
        out[fi] |= grp.flexes[fl[fi]]
        return out

    def force_vector(self, sc: Scene, a: Group, b: Group) -> np.ndarray:
        """Sum of the contact normal-force vectors that group a exerts on group b (world)."""
        d = sc.data
        n = d.ncon
        if n == 0:
            return np.zeros(3)
        con = d.contact
        g, fl = con.geom[:n], con.flex[:n]
        a0, a1 = self._member(a, g[:, 0], fl[:, 0]), self._member(a, g[:, 1], fl[:, 1])
        b0, b1 = self._member(b, g[:, 0], fl[:, 0]), self._member(b, g[:, 1], fl[:, 1])
        adr = con.efc_address[:n]
        fwd = a0 & b1 & (adr >= 0)      # normal points from side 0 (a) to side 1 (b): pushes b along +n
        rev = a1 & b0 & (adr >= 0)
        out = np.zeros(3)
        if fwd.any():
            out += d.efc_force[adr[fwd]] @ con.frame[:n][fwd][:, :3]
        if rev.any():
            out -= d.efc_force[adr[rev]] @ con.frame[:n][rev][:, :3]
        return out

    def force_vector_full(self, sc: Scene, a: Group, b: Group) -> np.ndarray:
        """Like `force_vector` with the friction forces included (`mj_contactForce`): the total
        contact force group a exerts on group b (world)."""
        m, d = sc.model, sc.data
        n = d.ncon
        out = np.zeros(3)
        if n == 0:
            return out
        con = d.contact
        g, fl = con.geom[:n], con.flex[:n]
        a0, a1 = self._member(a, g[:, 0], fl[:, 0]), self._member(a, g[:, 1], fl[:, 1])
        b0, b1 = self._member(b, g[:, 0], fl[:, 0]), self._member(b, g[:, 1], fl[:, 1])
        adr = con.efc_address[:n]
        f6 = np.zeros(6)
        for i in np.flatnonzero(((a0 & b1) | (a1 & b0)) & (adr >= 0)):
            mujoco.mj_contactForce(m, d, int(i), f6)
            fw = con.frame[i].reshape(3, 3).T @ f6[:3]      # on side 1, from side 0
            out += fw if a0[i] else -fw
        return out

    def force_between(self, sc: Scene, a: Group, b: Group | None = None,
                      direction: np.ndarray | None = None) -> tuple[float, np.ndarray, np.ndarray]:
        """Sum of contact normal forces between groups a and b (b None: anything not in a),
        projected on `direction` when given (absolute value of the cosine); also the contact
        points and their normal forces. Elliptic cones: the normal force is the first row."""
        d = sc.data
        n = d.ncon
        if n == 0:
            return 0.0, np.zeros((0, 3)), np.zeros(0)
        con = d.contact
        g, fl = con.geom[:n], con.flex[:n]
        a0, a1 = self._member(a, g[:, 0], fl[:, 0]), self._member(a, g[:, 1], fl[:, 1])
        if b is None:
            mask = a0 ^ a1
        else:
            b0, b1 = self._member(b, g[:, 0], fl[:, 0]), self._member(b, g[:, 1], fl[:, 1])
            mask = (a0 & b1) | (a1 & b0)
        adr = con.efc_address[:n]
        mask &= adr >= 0
        if not mask.any():
            return 0.0, np.zeros((0, 3)), np.zeros(0)
        fn = d.efc_force[adr[mask]]
        if direction is not None:
            fn = fn * np.abs(con.frame[:n][mask][:, :3] @ np.asarray(direction, float))
        return float(fn.sum()), con.pos[:n][mask].copy(), fn

    def warnings(self, sc: Scene) -> dict[str, int]:
        return {str(mujoco.mjtWarning(i)).split(".")[-1]: int(sc.data.warning[i].number)
                for i in range(len(sc.data.warning)) if sc.data.warning[i].number}
