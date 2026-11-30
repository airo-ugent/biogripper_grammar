"""Simulation protocol (spec 6.2 and 6.3, plan Task 20 step 4): the three scripted primitives on
the UR5e through IK, the force target, the lateral probe for b3.

Per (design, pair, pose) the scene is built fresh (`backend.build`), the objects settle 0.3 s,
and the arm executes the primitive through `move_flange`/`move_tcp` (one IK iteration per 1 ms
step). Every gripper runs the same rules; the only design-specific inputs are its geometry
(where the fingers are, measured from the compiled model settled at rest, `rest_info`) and
the force target. Decisions behind the rules: docs/decisions/2026-10-14-task-20-protocol.md.

Grasp placement (identical rule for every gripper and pair). The gripper's collision geoms are
sampled in the flange frame at rest. The hand comes down the approach axis over the grasp point
(the object's top centre; instruments: the fingertip-gap centre on the object's actual axis
after the jitter moved it; media: plus the jitter as a hand offset) at 10 cm/s from 1 cm
above the object and stops at the first of (a) the planned depth: the fingertips 40 mm below
the object top (`ENGAGE_M`), raised so that no finger point lies over the object's footprint
(0.5 mm clearance) above its top and the lowest finger point stays `TIP_GAP` above the support
(pad 0.4 x its thickness, cloth 1 mm, rigid objects and sponge 3 mm); (b) a contact guard of 1 N between the
gripper and the environment. The arm then gets 0.2 s to arrive before the hand closes.
Yaw: the reference finger (finger 0 root, or the line of the two jaws) points along the patch's
cross-lane direction or world x (across the lying spatula and brush handle), plus the pose yaw.

Force target: the grip level g* in [0, 1] (the fraction of every closing actuator's force, see
`backend.set_grip`) at which the grip force on a fixed rigid 30 mm cylinder (placed by the same
rule) reaches 10 N; grip force = number of fingers x the smallest per-finger normal force, so
one finger pushing on the fixed cylinder is not a grip. Bisection, six halvings after the
full-range check, once per design on the arm scene; a design that cannot reach 10 N uses g* = 1.

- wipe: the gripper picks the loose pad up from the tray (`tasks.PAD_START` "tray", proposed for
  prereg-v1 after request 10, docs/research/2026-10-16-wipe-slip-diagnosis.md): the hand comes
  down over the pad lying on the table to the planned depth (fingers pinching its upper 60 %
  where they straddle it; `PAD_DEPTH_RULE` "straddle": finger points over the pad's footprint
  stay above its top, so a pad wider than the fingertip gap is closed on from above; "press":
  the footprint is ignored and the tips go into its upper 60 % wherever they are; pad size
  `tasks.PAD_FOLD`, docs/research/2026-10-17-pad-size.md) with the contact guard, closes to g* (0.3 s, hold 0.3 s) while yielding upward to the table
  (`K_YIELD`, fingertips that travel down while closing slide along it), and lifts it in the
  carry; optionally the grip rises to `PAD_REGRIP_G` once lifted (default off). With
  `PAD_START` "hand" (the 2026-10-14 proposal) the pad is spawned 15 cm over the tray place with
  the hand around it, held still while the grip closes, then settles 0.5 s under gravity. Then the
  hand carries it at 20 cm/s up to 20 cm over the table, across and down to 1 cm above the raster start of the believed patch (the tool
  turning to the start's normal on the way), descend under the admittance on the surface
  normal until F > 2.5 N, settle 0.5 s, raster the lanes at 5 cm/s, lift 3 cm. F is the wrist
  sensor's reading: the contact normal-force vector of pad and gripper on the fixture and table,
  along the commanded normal, filtered at 5 ms; dz/dt = -0.004 m/(s N) x (5 N - F), at most
  2 cm/s (decision values). Protective stop when the peak force exceeds 3 x the pair's force
  limit. coverage = fraction of patch cells overlapped (by more than 1 mm) by the bounding box
  of the pad's contact points (each > 0.05 N) in samples where the pad carries at least 1 N;
  success = coverage >= 0.9 and peak force < force_limit_n and the pad within 2 cm of its
  grasp frame after the lift; quality = coverage; force_rms_error_n of F - 5 N over the raster.
  With the pad model "sheet" (`tasks.PAD_MODEL`, a draping 2D flex, docs/research/2026-10-17-cloth-sheet.md)
  two rules follow the cloth's change of shape: the tracked point is the mean of the vertices
  within 8 mm of a gripper contact at the end of the close (the flex media rule, below), and
  once the sheet is lifted clear of the table the TCP moves to its lowest point along the tool
  axis (the planned pad bottom assumes a flat pad; the sheet hangs below it).
  Options for the sheet (docs/research/2026-10-20-sheet-convergence.md; comparisons only, the
  defaults keep the rules above): `PAD_HELD_RULE` "mass" judges "pad held" by the share of the
  cloth's weight the gripper carries (vertical part of the full gripper-on-cloth contact force,
  friction included, mean over the last 0.2 s of the final 3 cm raise, held when at least
  `PAD_HELD_MASS_FRAC`) instead of the held vertices' 2 cm drift; `PAD_GRASP` {"rule": "press",
  "depth_m": d} lets the fingertips press d into the cloth before the close: the footprint is
  ignored, the lowest finger point aims at the cloth top minus d (not below the table), the
  descent guard counts the table and fixture only (1 N) plus `PRESS_MAX_N` on the cloth, and the
  hand holds that depth while closing (yielding to the table as before). Both can also travel
  with a task (`obj["pad_held"]`, `obj["pad_grasp"]`, `tasks.with_sheet_options`).
- brush_pass: grasp, lift 10 cm over 1 s, 3 N lateral (world x) at 2 Hz for 5 s at the object's
  far point (`xfrc_applied`), then gravity along +-x, +-y, +-z for 1 s each; success = object
  within 2 cm of its grasp frame (in the flange frame); quality = hold margin.
- pick_place: grasp, lift 10 cm over 1 s, hold 5 s; success and quality as for instruments.
  For a flex medium the tracked point is the mean of the vertices within 8 mm of a gripper
  contact at the end of the close.
Hold margin: a downward force on the object (split over the flex nodes for media) rising 1 N
per 0.5 s from 1 N; the last force held with the object within 2 cm, capped at 30 N, over 30.
peak_force_n = largest 5 ms-filtered total normal force of the gripper (and pad) on the target,
medium or, for the wipe, the fixture and table, from the descent to the start of the margin
test; effort = time mean of the summed |actuator force| / max force over the gripper's
actuators (the arm's are not counted) before the margin test.

Recording (for the videos, `biogripper render protocol`; default off): `run_trial(...,
recorder=Recorder(every))` or `run_protocol(..., record_every=N, record_dir=dir)` stores every N
steps the state a renderer needs (qpos, mocap pose, flex vertex positions), the time, the phase
name and two contact forces, and writes `rec_<pair>_t<pose>.npz`. The recorder only reads the
state after each step; the results are the same with and without it (tests/sim/test_recording.py).
Phase names: settle, descent, arrive, close, lift, carry, descend, press, dwell, raster, raise
(wipe); settle, descent, arrive, close, lift, brush, shake, hold, margin (brush pass, pick and
place).
"""

from __future__ import annotations

import itertools
import math
import time
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict, dataclass, field

import mujoco
import numpy as np

from biogripper.sim import tasks as T
from biogripper.sim.backend import MujocoBackend, Scene, mat_of, quat_of

F_TARGET_N = 10.0
TEST_CYL_R, TEST_CYL_H = 0.015, 0.10
PROBE_N = 5.0
# b3 probe displacement cap (mm). 100 mm since 2026-10-23 (prereg item 4, decided by silence;
# docs/decisions/2026-10-23-b3-probe.md): a probe axis that loses the cylinder reads 100 mm, the
# mean of the two axes is then above 50 mm and b3 below 0.1 N/mm, the first inner edge of
# descriptors.yaml, so bin 0 means "lost on at least one axis or no grasp" (the sentinel, see
# `b3_lost`); both axes lost or no grasp: exactly 5 / 100 = 0.05 N/mm (`B3_LOST_N_PER_MM`).
# 50 mm (`PROBE_CAP_T20_MM`, the 2026-10-14 T20 value) put a lost cylinder at 0.1 N/mm, bin 1,
# and left bin 0 empty (experiments/archive/b3-bin-analysis.md). `PROBE_CAP_OPTION_MM` names the
# other value (50 mm now) for the diagnosis scripts that loop over both.
PROBE_CAP_MM, PROBE_CAP_T20_MM = 100.0, 50.0
PROBE_CAP_OPTION_MM = PROBE_CAP_T20_MM
WIPE_F, K_ADM, V_ADM_MAX, F_TAU = 5.0, 0.004, 0.02, 0.005
SETTLE_S, CLOSE_S, CLOSE_HOLD_S, ARRIVE_S, PAD_SETTLE_S = 0.3, 0.3, 0.3, 0.2, 0.5
RASTER_SPEED, TRANSIT_SPEED, HOVER_M, SAFE_Z_M = 0.05, 0.20, 0.01, 0.20
DESCENT_SPEED, GUARD_N, CLEAR_M = 0.10, 1.0, 0.0005
K_YIELD = 0.01           # m/(s N): the hand yields to the support during a tray close (wipe pad)
LIFT_M, LIFT_S, HOLD_S = 0.10, 1.0, 5.0
BRUSH_N, BRUSH_HZ, BRUSH_S, SHAKE_S = 3.0, 2.0, 5.0, 1.0
MARGIN_STEP_N, MARGIN_DT_S, MARGIN_CAP_N, SLIP_M = 1.0, 0.5, 30.0, 0.02
COVERAGE_OK, CELL_TOL_M = 0.9, 0.001
ENGAGE_M = 0.04          # fingertips at most 40 mm below the object top
PROTECTIVE_STOP_X = 3.0  # wipe stops when the contact force exceeds 3 x the pair's force limit
TIP_GAP = {"pad": 0.4, "rigid": 0.003, "sponge": 0.003, "cloth": 0.001}   # lowest finger point above the support, m (pad: x its thickness)
PAD_REGRIP_G: float | None = None   # wipe: grip level after the lift off the tray (None: keep the grasp's)
PAD_DEPTH_RULE = "straddle"   # "straddle": no finger point over the pad's footprint above its top; "press": tips press in
# Sheet options (docs/research/2026-10-20-sheet-convergence.md), defaults unchanged:
PAD_HELD_RULE = "vertices"    # "vertices": held vertices within 2 cm (SLIP_M); "mass": weight share carried
PAD_HELD_RULES = ("vertices", "mass")
PAD_HELD_MASS_FRAC = 0.5      # "mass": held when the gripper carries at least this share of the cloth's weight
PAD_GRASP: dict = {"rule": "close"}   # "close": the depth rule above; {"rule": "press", "depth_m": d}: press d into the cloth
PRESS_MAX_N = 10.0            # "press": the descent stops when the gripper pushes on the cloth with more than this
# Media options (docs/research/2026-10-20-media-models.md), defaults unchanged, one code path with
# the pad's (`held_set`, `contact_min_n`, `weight_share`):
# - `MEDIA_HELD_RULE` (or `obj["media_held"]`): "vertices" (default): a flex medium (cloth, sponge)
#   is held when the mean of its held vertices stays within 2 cm (SLIP_M) of its place in the
#   hand; "mass": when the gripper carries at least `PAD_HELD_MASS_FRAC` of its weight (vertical
#   part of the full contact force, mean over the last 0.2 s of the hold or, for a brush pass,
#   of the lift); the hold-margin test then measures the drift from where the point is when the
#   margin test starts.
# - `CONTACT_THRESHOLD` (or `obj["contact_threshold"]`): "contact" (default): a pad contact
#   counts for coverage above `CONTACT_MIN_N` = 0.05 N, a held vertex needs a gripper contact of
#   any force within 8 mm; "pressure": both need `CONTACT_MIN_N` per 1 cm2 of vertex area
#   (`tasks.media_vertex_area`): 0.05 N on the 10 mm pad grid, 0.2 N on the 20 mm cloth grid.
MEDIA_HELD_RULE = "vertices"
CONTACT_THRESHOLDS = ("contact", "pressure")
CONTACT_THRESHOLD = "contact"
CONTACT_MIN_N = 0.05
HELD_NEAR_M = 0.008           # a held vertex lies within this of a gripper contact at the end of the close
ENV_GEOMS = ("table", "surface", "target", "support", "pipe_block")
MEDIA_FLEX = ("pad", "cloth", "sponge")
# b3 probe procedure (docs/research/2026-10-20-probe-diagnosis.md). Default "held_ramp" since
# 2026-10-23 (prereg item 4; docs/decisions/2026-10-23-b3-probe.md). "step" (the
# 2026-10-14 T20 protocol, default until 2026-10-23): a 20 g cylinder with the averaged contact defaults, held by its pose
# during the close, 5 N at its centre of mass switched on for 0.5 s per axis, both axes on one
# grasp. "held_ramp" (proposed): the solid-PLA mass of a 30 x 100 mm cylinder (88 g), the stiff
# Task 5 contact through solmix (friction stays the pair maximum, `_cylinder_xml`), 5 N applied at the centroid of the finger contacts (the grasp frame, no
# moment about it), ramped in over 0.5 s and held 0.3 s, each axis on its own grasp, and a held
# check before the probe (rest drift below PROBE_HELD_M with the gripper in contact; otherwise
# probe_grasp "none", no probe, b3 the lost value 5 N / cap).
PROBE_MODE = "held_ramp"
PROBE_MODES = {
    "step": {"cyl_mass_kg": 0.02, "cyl_contact": "default", "close_hold": "pose", "ramp_s": 0.0, "push_s": 0.5,
             "held_check": False, "fresh_axes": False, "force_n": PROBE_N, "apply_at": "com",
             "engage_m": ENGAGE_M, "center": "axis"},
    "held_ramp": {"cyl_mass_kg": 0.088, "cyl_contact": "solmix", "close_hold": "pose", "ramp_s": 0.5, "push_s": 0.3,
                  "held_check": True, "fresh_axes": True, "force_n": PROBE_N, "apply_at": "contact",
                  "engage_m": ENGAGE_M, "center": "axis"},
}
PROBE_REST_S, PROBE_HELD_M = 0.3, 0.005
# The b3 sentinel (prereg item 4, docs/decisions/2026-10-23-b3-probe.md): "no grasp" and a lost
# axis are a flag in the record (`probe_grasp` "none", `probe_lost_axes` >= 1, `b3_lost` True)
# with the lost value in b3, so the design enters b3 bin 0 like any other candidate (the
# composition archive stores the raw b3; no new column). Both axes lost or no grasp: b3 is
# exactly PROBE_N / cap.
B3_LOST_N_PER_MM = PROBE_N / PROBE_CAP_MM


def b3_lost(rec: dict) -> bool:
    """True when the probe record's b3 is the sentinel, not a measured stiffness: no grasp at
    rest, or the cylinder lost (displacement at the cap) on at least one axis."""
    return int(rec.get("probe_lost_axes", 0)) >= 1   # a "none" grasp under the held check records 2
# Test-cylinder placement for the force target and the probe. "default": rule 5 of the T20
# decision (top at most ENGAGE_M = 40 mm above the deepest gripper point, on the tool axis).
# "deep_gap" (docs/research/2026-10-20-probe-diagnosis.md): up to the cylinder's 100 mm height,
# under the centre of the fingertip sites. Default "deep_gap" since 2026-10-23 (prereg item 4,
# the cylinder in the fingertip gap; docs/decisions/2026-10-23-b3-probe.md); it sets g* for the
# trials too (one test cylinder for the force target and the probe, `design_calibration`).
CALIB_PLACE = "deep_gap"
CALIB_PLACES = {"default": {}, "deep_gap": {"engage_m": 0.10, "center": "gap"}}


@dataclass
class TrialResult:
    design_id: str
    task_id: str
    pose_idx: int
    success: bool
    quality: float
    peak_force_n: float
    effort: float
    retained: bool
    coverage: float | None = None
    force_rms_error_n: float | None = None
    joint_limit_hit: bool = False
    reached: bool = True
    hold_margin_n: float | None = None
    sim_s: float = 0.0
    wall_s: float = 0.0
    reason: str = ""
    pad_support: float | None = None    # wipe: share of the pad's weight the gripper carries at the end
    medium_support: float | None = None  # brush pass, pick and place: share of the object's weight carried (end of hold or lift)
    peak_actuator: dict = field(default_factory=dict)

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class GripperInfo:
    points: np.ndarray        # (N, 3) gripper collision-geom samples in the flange frame
    d_max: float              # deepest point along the tool axis, m
    phi_ref: float            # angle of the reference finger in the flange xy plane
    gap_xy: np.ndarray = field(default_factory=lambda: np.zeros(2))   # fingertip gap centre, flange xy


class Unreachable(RuntimeError):
    pass


# ---------------------------------------------------------------- geometry helpers

def gripper_info(be: MujocoBackend, sc: Scene) -> GripperInfo:
    """Sample the gripper's collision geoms in the flange frame in the scene's current state."""
    m, d = sc.model, sc.data
    mujoco.mj_kinematics(m, d)
    pf, Rf = be.flange_pose(sc)
    grid = np.array(np.meshgrid(*[np.linspace(-1, 1, 5)] * 3)).reshape(3, -1).T   # odd: includes the centre
    pts = []
    for g in np.flatnonzero(sc.gripper.geoms):
        c, h = m.geom_aabb[g][:3], m.geom_aabb[g][3:]
        local = c + grid * h
        world = d.geom_xpos[g] + local @ d.geom_xmat[g].reshape(3, 3).T
        pts.append((world - pf) @ Rf)
    P = np.vstack(pts) if pts else np.zeros((1, 3))
    roots = []
    for name in ("f0_root", "f1_root"):
        b = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, name)
        if b >= 0:
            roots.append((d.xpos[b] - pf) @ Rf)
    if len(roots) == 2 and len(_finger_roots(m)) == 2:
        a = roots[0] - roots[1]          # two fingers: the jaw line
    elif roots:
        a = roots[0]
    else:
        a = np.array([1.0, 0, 0])
    phi = math.atan2(a[1], a[0]) if np.hypot(a[0], a[1]) > 1e-4 else 0.0
    gap = np.zeros(2)
    tips = []
    for i in _finger_roots(m):        # centre of the fingertip sites, the middle of the gap
        sid = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_SITE, f"f{i}_tip")
        if sid >= 0:
            tips.append((d.site_xpos[sid] - pf) @ Rf)
    if len(tips) >= 2:
        gap = np.mean(tips, axis=0)[:2]
    return GripperInfo(P, float(P[:, 2].max()), phi, gap)


def _finger_roots(m) -> list[int]:
    out, i = [], 0
    while mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, f"f{i}_root") >= 0:
        out.append(i)
        i += 1
    return out


def tool_rotation(z_world, x_ref, phi_ref: float, yaw_deg: float) -> np.ndarray:
    """Flange rotation with tool axis `z_world` whose reference finger direction (angle
    `phi_ref` in the flange xy plane) points along `x_ref` turned by `yaw_deg` about the axis."""
    z = np.asarray(z_world, float)
    z = z / np.linalg.norm(z)
    x = np.asarray(x_ref, float) - z * (z @ x_ref)
    x /= np.linalg.norm(x)
    x = T._rot_about(z, x, math.radians(yaw_deg) - phi_ref)
    return np.c_[x, np.cross(z, x), z]


def plan_depth(info: GripperInfo, R: np.ndarray, footprint, center_xy, grasp_xy, h_top: float,
               tip_gap: float, engage: float = 1.0) -> float:
    """Depth of the object top along the tool axis when the hand stops (tool vertical)."""
    P = info.points
    w = (P @ R.T)[:, :2] + np.asarray(grasp_xy)
    rel = w - np.asarray(center_xy)
    if footprint is None:
        inside = np.zeros(len(P), bool)
    elif footprint[0] == "circle":
        inside = np.hypot(rel[:, 0], rel[:, 1]) < footprint[1] + CLEAR_M
    else:
        inside = (np.abs(rel[:, 0]) < footprint[1] + CLEAR_M) & (np.abs(rel[:, 1]) < footprint[2] + CLEAR_M)
    z = max(info.d_max + tip_gap - h_top, info.d_max - engage)
    if inside.any():
        z = max(z, float(P[inside, 2].max()) + CLEAR_M)
    return z


def cells_touched(cells: np.ndarray, cell: float, uv: np.ndarray) -> np.ndarray:
    """Cells (centres in (u, v), side `cell`) overlapped by more than 1 mm by the bounding box
    of the contact points `uv` of one sample."""
    if len(uv) == 0:
        return np.zeros(len(cells), bool)
    lo, hi = uv.min(0), uv.max(0)
    return ((cells[:, 0] + cell / 2 > lo[0] + CELL_TOL_M) & (cells[:, 0] - cell / 2 < hi[0] - CELL_TOL_M)
            & (cells[:, 1] + cell / 2 > lo[1] + CELL_TOL_M) & (cells[:, 1] - cell / 2 < hi[1] - CELL_TOL_M))


def _body_dofs(m, bodies) -> tuple[np.ndarray, np.ndarray]:
    qa, va = [], []
    for b in bodies:
        for j in range(m.body_jntadr[b], m.body_jntadr[b] + m.body_jntnum[b]):
            qa.append(m.jnt_qposadr[j])
            va.append(m.jnt_dofadr[j])
    return np.array(qa, int), np.array(va, int)


def _flex_bodies(m, name: str) -> np.ndarray:
    """Node bodies of a trilinear flex, or vertex bodies of a full one."""
    f = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_FLEX, name)
    if m.flex_nodenum[f] > 0:
        return np.array(m.flex_nodebodyid[m.flex_nodeadr[f]:m.flex_nodeadr[f] + m.flex_nodenum[f]])
    return np.array(m.flex_vertbodyid[m.flex_vertadr[f]:m.flex_vertadr[f] + m.flex_vertnum[f]])


def flex_mass(m, flex: int) -> float:
    """Mass of a flex: its vertex bodies, or its node bodies for an interpolated (trilinear) flex."""
    va, vn = m.flex_vertadr[flex], m.flex_vertnum[flex]
    na, nn = m.flex_nodeadr[flex], m.flex_nodenum[flex]
    bodies = np.unique(np.r_[m.flex_vertbodyid[va:va + vn], m.flex_nodebodyid[na:na + nn]])
    return float(m.body_mass[bodies[bodies > 0]].sum())


def _filt(prev: float, x: float, dt: float) -> float:
    return prev + dt / (F_TAU + dt) * (x - prev)


# ---------------------------------------------------------------- recording

class Recorder:
    """State samples every `every` steps for a re-render: time, phase, qpos, mocap pose, flex
    vertex positions, and two forces: `force_n`, the run's filtered peak-pair force (wipe: pad and
    gripper on the fixture and table; holds: gripper on the object; NaN before the pair is set),
    and `grip_n`, the gripper's total normal force on the trial's object (pad, medium or target).
    It reads `mjData` after each step and writes nothing into it."""

    def __init__(self, every: int = 10):
        if every < 1:
            raise ValueError("every must be >= 1")
        self.every = int(every)
        self.t: list[float] = []
        self.phase: list[str] = []
        self.qpos: list[np.ndarray] = []
        self.mocap_pos: list[np.ndarray] = []
        self.mocap_quat: list[np.ndarray] = []
        self.flexvert: list[np.ndarray] = []
        self.force_n: list[float] = []
        self.grip_n: list[float] = []

    def __call__(self, run: _Run) -> None:
        sc, d = run.sc, run.d
        if sc.steps % self.every:
            return
        self.t.append(sc.steps * sc.dt)
        self.phase.append(run.phase)
        self.qpos.append(d.qpos.copy())
        self.mocap_pos.append(d.mocap_pos.copy())
        self.mocap_quat.append(d.mocap_quat.copy())
        self.flexvert.append(d.flexvert_xpos.copy())
        self.force_n.append(float(run.f_peak_filt) if run.peak_pair is not None else math.nan)
        g = run.target_group
        self.grip_n.append(run.be.force_between(sc, sc.gripper, g)[0] if g is not None else math.nan)

    def arrays(self) -> dict[str, np.ndarray]:
        names = list(dict.fromkeys(self.phase))
        return {"t": np.array(self.t), "phase_idx": np.array([names.index(p) for p in self.phase], np.int16),
                "phase_names": np.array(names), "qpos": np.array(self.qpos),
                "mocap_pos": np.array(self.mocap_pos), "mocap_quat": np.array(self.mocap_quat),
                "flexvert_xpos": np.array(self.flexvert), "force_n": np.array(self.force_n),
                "grip_n": np.array(self.grip_n), "every_steps": np.array(self.every)}

    def save(self, path, meta: dict | None = None) -> None:
        """`.npz` with the arrays above and `meta` (JSON string: design, pair, trial, result)."""
        import json
        import pathlib

        path = pathlib.Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        np.savez_compressed(path, **self.arrays(), meta=np.array(json.dumps(meta or {}, default=float)))


def load_recording(path) -> dict:
    """Arrays of a saved recording plus `meta` (dict) and `phase` (list of names per sample)."""
    import json

    with np.load(path, allow_pickle=False) as z:
        out = {k: z[k] for k in z.files}
    out["meta"] = json.loads(str(out["meta"]))
    names = [str(s) for s in out["phase_names"]]
    out["phase"] = [names[i] for i in out["phase_idx"]]
    return out


def fold_name(dims) -> str:
    """The `PAD_FOLDS` key whose dimensions match `dims` (x, y, thickness), else "custom"."""
    for k in T.PAD_FOLDS:
        if np.allclose(T.fold_dims(k), list(dims), atol=1e-9):
            return k
    return "custom"


def protocol_settings(*, probe_mode: str | None = None, probe_cap_mm: float | None = None,
                      calib_place: str | None = None, pad_task=None, budget_rule: str | None = None) -> dict:
    """The protocol state a result was produced under (prereg-v1 draft section 12 item 4): the
    wipe and media parameters (2026-10-16 diagnosis, 2026-10-17 pad size), the fixture and media
    geometry, the b3 probe (mode, cap, cylinder placement), the S2 lane clipping and the budget
    rule. Keyword arguments carry a run's overrides (the CLI options): None keeps the module
    default; `pad_task` (a surface pair) gives the pad model, fold and dimensions it runs with.
    Without arguments the module defaults, as a recording made under them stores."""
    from biogripper.search.budget import DEFAULT_RULE, RULES

    mode = PROBE_MODE if probe_mode is None else probe_mode
    cap = PROBE_CAP_MM if probe_cap_mm is None else float(probe_cap_mm)
    place = CALIB_PLACE if calib_place is None else calib_place
    rule = DEFAULT_RULE if budget_rule is None else budget_rule
    if mode not in PROBE_MODES:
        raise ValueError(f"probe_mode must be one of {sorted(PROBE_MODES)}, not {mode!r}")
    if place not in CALIB_PLACES:
        raise ValueError(f"calib_place must be one of {sorted(CALIB_PLACES)}, not {place!r}")
    if rule not in RULES:
        raise ValueError(f"budget_rule must be one of {sorted(RULES)}, not {rule!r}")
    pad_model, pad_elem, pad_bend = T.PAD_MODEL, T.PAD_SHEET_ELEM_M, T.PAD_SHEET_BEND_NM
    dims, fold = list(T.fold_dims()), T.PAD_FOLD
    if pad_task is not None and pad_task.obj.get("kind") == "pad":
        pm = task_pad_model(pad_task)
        pad_model = pm["model"]
        if pad_model == "sheet":
            pad_elem, pad_bend = pm["sheet_elem_m"], pm.get("bend_nm", pad_bend)
        dims = list(task_pad_dims(pad_task))
        fold = fold_name(dims)
    return {"PAD_START": T.PAD_START, "PAD_CONTACT_PRIORITY": T.PAD_CONTACT_PRIORITY, "K_YIELD": K_YIELD,
            "PAD_REGRIP_G": PAD_REGRIP_G, "PAD_FOLD": fold, "PAD_DIMS_M": dims,
            "PAD_DEPTH_RULE": PAD_DEPTH_RULE, "MEDIA_CONTACT_PRIORITY": T.MEDIA_CONTACT_PRIORITY,
            "PAD_MODEL": pad_model, "PAD_SHEET_ELEM_M": pad_elem,
            "PAD_SHEET_BEND_NM": pad_bend, "PAD_HELD_RULE": PAD_HELD_RULE, "PAD_GRASP": dict(PAD_GRASP),
            "MEDIA_HELD_RULE": MEDIA_HELD_RULE, "CONTACT_THRESHOLD": CONTACT_THRESHOLD,
            "FIXTURE_GEOMETRY": T.FIXTURE_GEOMETRY, "MEDIA_GEOMETRY": T.MEDIA_GEOMETRY,
            "CLIP_LANES_TO_RIM": T.CLIP_LANES_TO_RIM,
            "PROBE_MODE": mode, "PROBE_CAP_MM": cap, "CALIB_PLACE": place,
            "BUDGET_RULE": rule, "BUDGET_RULE_TEXT": RULES[rule]}


def task_pad_model(task) -> dict | None:
    """Pad model of a surface pair ("block" or "sheet", with the sheet's vertex spacing in m),
    None for the other pairs."""
    if task.obj.get("kind") != "pad":
        return None
    model = T.pad_model(task)
    out = {"model": model, "sheet_elem_m": T.pad_sheet_elem(task) if model == "sheet" else None}
    if model == "sheet" and T.pad_sheet_bend(task) is not None:
        out["bend_nm"] = T.pad_sheet_bend(task)
    for k in ("pad_grasp", "pad_held", "sim_opt"):
        if k in task.obj:
            out[k] = task.obj[k]
    return out


def pad_held_rule(task) -> str:
    rule = task.obj.get("pad_held", PAD_HELD_RULE)
    if rule not in PAD_HELD_RULES:
        raise ValueError(f"pad held rule must be one of {PAD_HELD_RULES}, not {rule!r}")
    return rule


def held_rule(task) -> str:
    """Held rule of a trial's flex object: the pad's (`pad_held_rule`) for the wipe, else
    `obj["media_held"]` or `MEDIA_HELD_RULE`."""
    if task.obj.get("kind") == "pad":
        return pad_held_rule(task)
    rule = task.obj.get("media_held", MEDIA_HELD_RULE)
    if rule not in PAD_HELD_RULES:
        raise ValueError(f"media held rule must be one of {PAD_HELD_RULES}, not {rule!r}")
    return rule


def contact_threshold(task) -> str:
    rule = task.obj.get("contact_threshold", CONTACT_THRESHOLD)
    if rule not in CONTACT_THRESHOLDS:
        raise ValueError(f"contact threshold must be one of {CONTACT_THRESHOLDS}, not {rule!r}")
    return rule


def contact_min_n(task, use: str) -> float:
    """Smallest contact normal force that counts, N. `use` "coverage" (a pad contact on the
    patch) or "held" (a gripper contact that marks held vertices). "contact": 0.05 N and 0 N;
    "pressure": `CONTACT_MIN_N` x vertex area / 1 cm2 for both."""
    if contact_threshold(task) == "pressure":
        area = T.media_vertex_area(task)
        if area is not None:
            return CONTACT_MIN_N * area / 1e-4
    return CONTACT_MIN_N if use == "coverage" else 0.0


def held_set(V: np.ndarray, pts: np.ndarray, fn: np.ndarray, f_min: float = 0.0) -> np.ndarray:
    """Indices of the vertices `V` within `HELD_NEAR_M` of a gripper contact point whose normal
    force exceeds `f_min` (`f_min` 0: every contact); all vertices when there is none."""
    keep = pts[fn > f_min] if f_min > 0 else pts
    if len(keep):
        near = np.flatnonzero(np.min(np.linalg.norm(V[:, None, :] - keep[None, :, :], axis=2), axis=1) < HELD_NEAR_M)
        if len(near):
            return near
    return np.arange(len(V))


def weight_share(be, sc, grip, grp, weight_n: float) -> float:
    """Share of an object's weight the gripper carries: vertical part of the full contact force
    (friction included) of the gripper on the object, over its weight."""
    return float(be.force_vector_full(sc, grip, grp)[2]) / weight_n


def pad_grasp(task) -> dict:
    g = dict(task.obj.get("pad_grasp", PAD_GRASP))
    if g.get("rule", "close") not in ("close", "press"):
        raise ValueError(f"pad grasp rule must be 'close' or 'press', not {g.get('rule')!r}")
    if g.get("rule") == "press" and float(g.get("depth_m", -1.0)) < 0:
        raise ValueError("pad grasp 'press' needs depth_m >= 0")
    return g


def task_pad_dims(task) -> list[float] | None:
    """(x, y, thickness) of a surface pair's wipe pad in m, None for the other pairs."""
    return list(T.pad_dims(task)) if task.obj.get("kind") == "pad" else None


def recording_name(pair: str, trial: int) -> str:
    return f"rec_{pair}_t{trial}.npz"


# ---------------------------------------------------------------- runner state

class _Run:
    """One trial: scene, timing, helpers shared by the primitives."""

    def __init__(self, be: MujocoBackend, sc: Scene):
        self.be, self.sc = be, sc
        self.m, self.d = sc.model, sc.data
        self.env = be.group(sc, geom_prefixes=ENV_GEOMS, flexes=MEDIA_FLEX)
        self.t0 = time.perf_counter()
        self.unstable = False
        self.peak_pair = None          # (group a, group b): peak of the filtered normal force
        self.f_peak_filt = 0.0
        self.peak = 0.0
        self.effort_snapshot = None
        self.debug = None              # list: per-step (k, admittance offset, force, flange xyz) in the wipe
        self.hold_up = 0.0             # height above the planned grasp where the descent stopped
        self.pad_slip_m = None
        self.force_log = None
        self.recorder: Recorder | None = None   # None: no recording (default)
        self.phase = "settle"                    # phase name, read only by the recorder
        self.target_group = None                 # the trial's object (pad, medium, target), for the recorder
        self.sheet_tcp_m = None                  # wipe with the sheet: TCP depth measured after the lift

    def start(self, flange_pos, R) -> None:
        if self.sc.arm == "none":
            self.be.place_flange(self.sc, flange_pos, R)
            return
        q, ok, pe, ae = self.sc.ik.solve(flange_pos, R)
        if not ok:
            raise Unreachable(f"IK residual {pe * 1e3:.1f} mm, {math.degrees(ae):.1f} deg")
        self.be.set_arm_q(self.sc, q)

    def go(self, n: int, target, each=None) -> int:
        """n steps; `target(k)` -> (flange pos, R) or None; `each(k)` -> True stops early."""
        for k in range(n):
            tg = target(k) if target is not None else None
            if tg is not None:
                self.be.move_flange(self.sc, *tg)
            self.be.step(self.sc)
            if self.peak_pair is not None:
                tot = self.be.force_between(self.sc, *self.peak_pair)[0]
                self.f_peak_filt = _filt(self.f_peak_filt, tot, self.sc.dt)
                self.peak = max(self.peak, self.f_peak_filt)
            if self.recorder is not None:
                self.recorder(self)
            if each is not None and each(k):
                return k + 1
            if self.sc.steps % 100 == 0 and not np.isfinite(self.d.qacc).all():
                self.unstable = True
                return k + 1
        return n

    def flange(self):
        return self.be.flange_pose(self.sc)

    def in_flange(self, p):
        pf, Rf = self.flange()
        return (np.asarray(p) - pf) @ Rf


def _n(seconds: float, dt: float = 0.001) -> int:
    return max(1, round(seconds / dt))


def _grasp(run: _Run, flange_at, R, g_star: float, plan_up: float, yield_to=None, guards=None) -> None:
    """Settle, descend with the guard, close to g*, hold. `flange_at(z)`: flange position with
    the object top at depth z (z grows as the hand rises: z = plan + up). `yield_to` (a group,
    e.g. the table): during the close and hold the hand rises while the gripper presses on it
    with more than the guard's 1 N, dz/dt = K_YIELD x (F - 1 N), at most the descent speed
    (fingertips that travel down while closing, like the 2F-85's, slide along the support).
    `guards`: (group, threshold N) pairs for the descent guard (default the environment at 1 N)."""
    run.phase = "settle"
    run.go(_n(SETTLE_S), lambda k: (flange_at(plan_up), R))
    run.phase = "descent"
    n_desc = _n(plan_up / DESCENT_SPEED)
    guards = guards or [(run.env, GUARD_N)]
    f = [0.0] * len(guards)

    def guard(k):
        hit = False
        for i, (grp, lim) in enumerate(guards):
            tot, _, _ = run.be.force_between(run.sc, run.sc.gripper, grp)
            f[i] = _filt(f[i], tot, run.sc.dt)
            hit |= f[i] > lim
        return hit

    stop = {"k": n_desc}

    def tgt(k):
        return flange_at(plan_up * (1 - min(k, n_desc) / n_desc)), R

    k = run.go(n_desc + 50, tgt, guard)
    stop["k"] = min(k, n_desc)
    hold_up = plan_up * (1 - stop["k"] / n_desc)
    run.phase = "arrive"
    run.go(_n(ARRIVE_S), lambda k: (flange_at(hold_up), R))   # let the arm arrive before closing
    run.phase = "close"
    n_close = _n(CLOSE_S)
    rise = {"z": 0.0, "f": 0.0}

    def close(k):
        run.be.set_grip(run.sc, g_star * min(1.0, (k + 1) / n_close))
        if yield_to is not None:
            tot = run.be.force_between(run.sc, run.sc.gripper, yield_to)[0]
            rise["f"] = _filt(rise["f"], tot, run.sc.dt)
            rise["z"] += float(np.clip(K_YIELD * (rise["f"] - GUARD_N), 0.0, DESCENT_SPEED)) * run.sc.dt
        return flange_at(hold_up + rise["z"]), R

    run.go(n_close + _n(CLOSE_HOLD_S), close)
    run.hold_up = hold_up + rise["z"]


# ---------------------------------------------------------------- wipe

def _slerp(R0: np.ndarray, R1: np.ndarray, lam: float) -> np.ndarray:
    q0, q1 = quat_of(R0), quat_of(R1)
    if q0 @ q1 < 0:
        q1 = -q1
    ang = math.acos(min(1.0, float(q0 @ q1)))
    if ang < 1e-6:
        return R1
    q = (math.sin((1 - lam) * ang) * q0 + math.sin(lam * ang) * q1) / math.sin(ang)
    return mat_of(q / np.linalg.norm(q))


def _wipe(run: _Run, task, pose, info: GripperInfo, g_star: float, res: TrialResult) -> None:
    be, sc, d = run.be, run.sc, run.d
    shift = T.fixture_shift(task, pose)
    # 1. grasp the pad on the tray (flat on the table, the same for every surface pair)
    p_g = T.pad_spawn_point(task)      # pad bottom centre; the pad starts between the fingertips
    n_g = np.array([0.0, 0.0, 1.0])
    R_g = tool_rotation(-n_g, [1.0, 0.0, 0.0], info.phi_ref, pose.yaw_deg)
    sx, sy, th = T.pad_dims(task)
    grasp_opt = pad_grasp(task)
    press = grasp_opt.get("rule") == "press"
    fp = ("rect", sx / 2, sy / 2) if PAD_DEPTH_RULE == "straddle" and not press else None
    tip_gap = max(th - float(grasp_opt["depth_m"]), 0.0) if press else TIP_GAP["pad"] * th
    z_plan = plan_depth(info, R_g, fp, p_g[:2], p_g[:2], th, tip_gap)
    pad_top = p_g + n_g * th
    flange_at = lambda z_up: pad_top + n_g * (z_plan + z_up)
    pad = be.group(sc, flexes=("pad",))
    surf = be.group(sc, geom_prefixes=("surface",))
    tool = be.group(sc, flexes=("pad",))          # pad and gripper: what the wrist sensor feels
    tool.geoms = sc.gripper.geoms.copy()
    grip = be.group(sc)
    grip.geoms = sc.gripper.geoms.copy()
    env = be.group(sc, geom_prefixes=("table", "surface", "pipe_block"))   # fixture and table
    run.target_group = pad
    stop_n = PROTECTIVE_STOP_X * task.force_limit_n
    if T.PAD_START == "tray":
        # 1. the pad lies loose on the tray: the hand comes down from 1 cm over the planned
        # depth with the contact guard, closes to g*, holds (`_grasp`), and lifts it in the carry
        up = max(info.d_max + 0.01 - z_plan, 0.0)
        run.start(flange_at(up), R_g)
        sc.tcp_local = np.array([0.0, 0.0, z_plan + th])   # pad bottom centre
        guards = None
        if press:   # the cloth does not stop the descent until it pushes back with PRESS_MAX_N
            guards = [(be.group(sc, geom_prefixes=("table", "surface", "pipe_block")), GUARD_N), (pad, PRESS_MAX_N)]
        _grasp(run, flange_at, R_g, g_star, up, yield_to=be.group(sc, geom_prefixes=("table",)), guards=guards)
        z_plan += run.hold_up
        sc.tcp_local = np.array([0.0, 0.0, z_plan + th])
    else:
        run.start(flange_at(0.0), R_g)
        sc.tcp_local = np.array([0.0, 0.0, z_plan + th])   # pad bottom centre
        # 1. the pad starts in the grasp (proposed 2026-10-14): the hand at the planned depth
        # around it; the pad is held still while the grip closes to g*, then settles 0.5 s under
        # gravity
        pad_bodies = _flex_bodies(run.m, "pad")
        qa, va = _body_dofs(run.m, pad_bodies)
        q_hold = d.qpos[qa].copy()
        n_close = _n(CLOSE_S)
        run.phase = "close"

        def freeze(k):
            d.qpos[qa] = q_hold
            d.qvel[va] = 0.0
            return False

        run.go(n_close + _n(CLOSE_HOLD_S),
               lambda k: (be.set_grip(sc, g_star * min(1.0, (k + 1) / n_close)), (flange_at(0.0), R_g))[1], freeze)
        run.phase = "settle"
        run.go(_n(PAD_SETTLE_S), lambda k: (flange_at(0.0), R_g))
    flex = mujoco.mj_name2id(run.m, mujoco.mjtObj.mjOBJ_FLEX, "pad")
    va, vn = run.m.flex_vertadr[flex], run.m.flex_vertnum[flex]
    sheet = T.pad_model(task) == "sheet"
    sel = np.arange(vn)
    if sheet:
        # a draping sheet changes shape when lifted: track the vertices the gripper holds (within
        # 8 mm of a gripper contact at the end of the close, the rule of the flex media)
        _, pts, fn = be.force_between(sc, grip, pad)
        sel = held_set(d.flexvert_xpos[va:va + vn], pts, fn, contact_min_n(task, "held"))
    pad_c = lambda: d.flexvert_xpos[va:va + vn][sel].mean(0)
    off0 = run.in_flange(pad_c())
    run.peak_pair = (tool, env)
    cov_min = contact_min_n(task, "coverage")
    x_ref = lambda n, t: np.cross(t, n)

    def frame(u, v, s, sh=(0.0, 0.0)):
        p, n, t = T.surface_frame(task, u, v, sh)
        R = tool_rotation(-n, x_ref(n, t), info.phi_ref, pose.yaw_deg)
        return p + n * s, R

    def flange_for(u, v, s, sh=(0.0, 0.0)):
        P, R = frame(u, v, s, sh)
        return P - R @ sc.tcp_local, R

    # 2. carry it: up to 20 cm over the table, across to the raster start of the believed
    # patch (turning the tool to the start's normal on the way), down to 1 cm over it
    uv = T.raster_uv(task, RASTER_SPEED, sc.dt)
    us, vs = uv[0]
    P_hover, R_s = frame(us, vs, HOVER_M)
    z_safe = task.table_top + SAFE_Z_M
    pad_now = p_g + n_g * th * 0.5
    wps = [(pad_now, R_g), (np.array([pad_now[0], pad_now[1], z_safe]), R_g),
           (np.array([P_hover[0], P_hover[1], max(z_safe, P_hover[2])]), R_s), (P_hover, R_s)]
    for i_seg, ((Pa, Ra), (Pb, Rb)) in enumerate(itertools.pairwise(wps)):
        run.phase = ("lift", "carry", "descend")[i_seg]
        if i_seg == 1 and sheet:
            # the sheet hangs below the planned pad bottom once lifted: the TCP moves to its
            # lowest point along the tool axis (vertex radius included), measured in the hand
            pf, Rf = run.flange()
            low = float(((d.flexvert_xpos[va:va + vn] - pf) @ Rf)[:, 2].max()) + float(run.m.flex_radius[flex])
            sc.tcp_local = np.array([0.0, 0.0, max(low, float(sc.tcp_local[2]))])
            run.sheet_tcp_m = float(sc.tcp_local[2])
            Pa = pf + Rf @ sc.tcp_local
        n_seg = max(_n(0.1), _n(float(np.linalg.norm(Pb - Pa)) / TRANSIT_SPEED))

        def seg(k, Pa=Pa, Ra=Ra, Pb=Pb, Rb=Rb, n_seg=n_seg):
            lam = (k + 1) / n_seg
            R = _slerp(Ra, Rb, lam)
            return Pa + (Pb - Pa) * lam - R @ sc.tcp_local, R

        run.go(n_seg, seg)
        if i_seg == 0 and PAD_REGRIP_G is not None and PAD_REGRIP_G > sc.grip_g:
            # lifted clear of the table: raise the grip over CLOSE_S, hold CLOSE_HOLD_S
            g0, n_r = sc.grip_g, _n(CLOSE_S)
            hold_at = (Pb - Rb @ sc.tcp_local, Rb)
            run.phase = "regrip"
            run.go(n_r + _n(CLOSE_HOLD_S),
                   lambda k, g0=g0, n_r=n_r, hold_at=hold_at:
                   (be.set_grip(sc, g0 + (PAD_REGRIP_G - g0) * min(1.0, (k + 1) / n_r)), hold_at)[1])

    # admittance on the surface normal (total force of pad and gripper, the wrist sensor's
    # reading), descent until 2.5 N, settle 0.5 s, raster; coverage from the pad's contacts
    cells, cell = T.patch_cells(task)
    hit = np.zeros(len(cells), bool)
    s = HOVER_M
    f_reg = 0.0
    log_f = []
    phase = {"contact": None, "i": 0, "stop": False}
    n_settle = _n(0.5)
    n_raster = len(uv)

    def step_target(k):
        nonlocal s, f_reg
        u, v = uv[min(phase["i"], n_raster - 1)]
        _, n, _ = T.surface_frame(task, u, v)
        # wrist-sensor reading: what the environment and the pad push on the gripper, along n
        tot = float((be.force_vector(sc, env, grip) + be.force_vector(sc, pad, grip)) @ n)
        f_reg = _filt(f_reg, tot, sc.dt)
        if run.f_peak_filt > stop_n:
            phase["stop"] = True
        s += float(np.clip(-K_ADM * (WIPE_F - f_reg), -V_ADM_MAX, V_ADM_MAX)) * sc.dt
        if phase["contact"] is None and f_reg > 0.5 * WIPE_F:
            phase["contact"] = k
        run.phase = ("press" if phase["contact"] is None
                     else "dwell" if k - phase["contact"] < n_settle else "raster")
        if phase["contact"] is not None and k - phase["contact"] >= n_settle:
            log_f.append(f_reg)
            if k % 5 == 0:
                f_pad, pts, fn = be.force_between(sc, pad, surf, direction=n)
                q = T.uv_of(task, pts[fn > cov_min], shift) if f_pad >= 1.0 and len(pts) else np.zeros((0, 2))
                np.logical_or(hit, cells_touched(cells, cell, q), out=hit)
            phase["i"] += 1
        u, v = uv[min(phase["i"], n_raster - 1)]
        if run.debug is not None:
            run.debug.append((k, s, f_reg, *be.flange_pose(sc)[0]))
        return flange_for(u, v, s)

    run.go(_n(6.0) + n_settle + n_raster, step_target, lambda k: phase["i"] >= n_raster or phase["stop"])
    reached_contact = phase["contact"] is not None
    u_e, v_e = uv[min(phase["i"], n_raster - 1)]
    n_up = _n(0.5)
    s_end = s
    run.phase = "raise"
    support = []
    n_sup = _n(0.2)
    w_pad = flex_mass(run.m, flex) * float(-run.m.opt.gravity[2])

    def raise_each(k):
        if k >= n_up - n_sup:
            support.append(weight_share(be, sc, grip, pad, w_pad))
        return False

    run.go(n_up, lambda k: flange_for(u_e, v_e, s_end + 0.03 * (k + 1) / n_up), raise_each)
    slip = float(np.linalg.norm(run.in_flange(pad_c()) - off0))
    cov = float(hit.mean()) if reached_contact else 0.0
    res.coverage = cov
    res.quality = cov
    res.pad_support = float(np.mean(support)) if support else None
    if sheet and pad_held_rule(task) == "mass":
        res.retained = bool(res.pad_support is not None and res.pad_support >= PAD_HELD_MASS_FRAC)
    else:
        res.retained = slip < SLIP_M
    e = np.array(log_f) - WIPE_F
    res.force_rms_error_n = float(np.sqrt(np.mean(e**2))) if len(e) else None
    res.success = bool(cov >= COVERAGE_OK and run.peak < task.force_limit_n and res.retained)
    if phase["stop"]:
        res.reason = f"protective stop: contact force over {stop_n:.0f} N"
    elif not reached_contact:
        res.reason = "contact force never reached 2.5 N"
    elif phase["i"] < n_raster:
        res.reason = "raster not completed"
    run.pad_slip_m = slip
    run.force_log = log_f


# ---------------------------------------------------------------- brush pass and pick and place

def _target_tracker(run: _Run, task):
    """Function returning the tracked point (world) and the force bodies for the margin test."""
    m, d = run.m, run.d
    kind = task.obj["kind"]
    if kind == "rigid":
        b = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, "target")
        return (lambda: d.xipos[b].copy()), [b], run.be.group(run.sc, bodies=("target",))
    name = "cloth" if kind == "cloth" else "sponge"
    f = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_FLEX, name)
    va, vn = m.flex_vertadr[f], m.flex_vertnum[f]
    if m.flex_nodenum[f] > 0:
        na = m.flex_nodeadr[f]
        bodies = list(m.flex_nodebodyid[na:na + m.flex_nodenum[f]])
    else:
        bodies = list(m.flex_vertbodyid[va:va + vn])
    grp = run.be.group(run.sc, flexes=(name,))
    gp = run.be.group(run.sc)
    gp.geoms = run.sc.gripper.geoms
    _, pts, fn = run.be.force_between(run.sc, gp, grp)
    sel = held_set(d.flexvert_xpos[va:va + vn], pts, fn, contact_min_n(task, "held"))
    return (lambda: d.flexvert_xpos[va:va + vn][sel].mean(0)), bodies, grp


def _set_crumpled(run: _Run, task, pose) -> None:
    m, d = run.m, run.d
    f = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_FLEX, "cloth")
    va, vn = m.flex_vertadr[f], m.flex_vertnum[f]
    X = T.crumpled_cloth(task.platform_height_m, pose.idx, task)
    for k, b in enumerate(m.flex_vertbodyid[va:va + vn]):
        qa = m.jnt_qposadr[m.body_jntadr[b]]
        d.qpos[qa:qa + 3] = X[k] - m.body_pos[b]
    mujoco.mj_forward(m, d)


def _hold(run: _Run, task, pose, info: GripperInfo, g_star: float, res: TrialResult) -> None:
    be, sc, m, d = run.be, run.sc, run.m, run.d
    o = task.obj
    if o["kind"] == "cloth" and o.get("crumpled"):
        _set_crumpled(run, task, pose)
        f = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_FLEX, "cloth")
        V = d.flexvert_xpos[m.flex_vertadr[f]:m.flex_vertadr[f] + m.flex_vertnum[f]]
        h_top = float(V[:, 2].max() + T.cloth_dims(task)[2] - task.table_top)
        center = V[:, :2].mean(0)
    else:
        h_top = T.object_top(task)
        center = np.array([T.X0, 0.0])
    R = tool_rotation([0, 0, -1], [1, 0, 0], info.phi_ref, pose.yaw_deg)
    place = placement(task)
    if task.family == "instrument":
        # the jitter moved the object; the hand centres its fingertip gap on the actual axis
        b = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, "target")
        center = d.xpos[b][:2].copy()
        grasp_xy = center - (R @ np.r_[info.gap_xy, 0.0])[:2]
    elif place.get("center") == "gap":
        # media under "deep_gap": the fingertip-gap centre, not the flange axis, over the object
        grasp_xy = center + np.array(pose.jitter_m) - (R @ np.r_[info.gap_xy, 0.0])[:2]
    else:
        grasp_xy = center + np.array(pose.jitter_m)
    engage = float(place.get("engage_m", ENGAGE_M))
    mgrasp = media_grasp(task)
    press = mgrasp.get("rule") == "press"
    tip_gap = TIP_GAP[o["kind"]]
    if press:     # the pad's press rule on the cloth: tips down to the cloth top minus depth_m (default: the table)
        tip_gap = max(h_top - float(mgrasp.get("depth_m", h_top)), 0.0)
    z_plan = plan_depth(info, R, o.get("footprint"), center, grasp_xy, h_top, tip_gap, engage)
    top = np.array([grasp_xy[0], grasp_xy[1], task.table_top + h_top])
    up = max(info.d_max + 0.01 - z_plan, 0.0)
    flange_at = lambda z_up: top + np.array([0, 0, z_plan + z_up])
    gp = be.group(sc)
    gp.geoms = sc.gripper.geoms
    tgt = (be.group(sc, bodies=("target",)) if o["kind"] == "rigid"
           else be.group(sc, flexes=("cloth" if o["kind"] == "cloth" else "sponge",)))
    run.peak_pair = (gp, tgt)
    run.target_group = tgt
    run.start(flange_at(up), R)
    sc.tcp_local = np.array([0.0, 0.0, z_plan])
    if press:
        # as the pad's press grasp: the guard counts the table and supports at 1 N and the
        # medium only above PRESS_MAX_N, and the hand yields to the table while closing
        _grasp(run, flange_at, R, g_star, up, yield_to=be.group(sc, geom_prefixes=("table",)),
               guards=[(be.group(sc, geom_prefixes=ENV_GEOMS), GUARD_N), (tgt, PRESS_MAX_N)])
    else:
        _grasp(run, flange_at, R, g_star, up)
    point, bodies, _ = _target_tracker(run, task)
    g0 = run.in_flange(point())
    base = flange_at(run.hold_up)
    n_l = _n(LIFT_S)
    if o["kind"] == "rigid":
        m_obj = float(sum(m.body_mass[bb] for bb in bodies))
    else:
        m_obj = flex_mass(m, mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_FLEX, "cloth" if o["kind"] == "cloth" else "sponge"))
    w_obj = m_obj * float(-m.opt.gravity[2])
    support: list[float] = []
    n_sup = _n(0.2)

    def sample_support(n_phase):
        def each(k):
            if k >= n_phase - n_sup:
                support.append(weight_share(be, sc, gp, tgt, w_obj))
            return False
        return each

    run.phase = "lift"
    run.go(n_l, lambda k: (base + np.array([0, 0, LIFT_M * (k + 1) / n_l]), R),
           sample_support(n_l) if task.primitive == "brush_pass" else None)
    hold = (base + np.array([0, 0, LIFT_M]), R)
    if task.primitive == "brush_pass":
        b = bodies[0]
        far = np.asarray(o["far"], float)

        def brush(k):
            t = (k + 1) * sc.dt
            F = np.array([BRUSH_N * math.sin(2 * math.pi * BRUSH_HZ * t), 0.0, 0.0])
            p_far = d.xpos[b] + d.xmat[b].reshape(3, 3) @ far
            d.xfrc_applied[b, :3] = F
            d.xfrc_applied[b, 3:] = np.cross(p_far - d.xipos[b], F)
            return False

        run.phase = "brush"
        run.go(_n(BRUSH_S), lambda k: hold, brush)
        d.xfrc_applied[b] = 0
        g_save = m.opt.gravity.copy()
        run.phase = "shake"
        for axis in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
            m.opt.gravity[:] = 9.81 * np.array(axis, float)
            run.go(_n(SHAKE_S), lambda k: hold)
        m.opt.gravity[:] = g_save
    else:
        run.phase = "hold"
        run.go(_n(HOLD_S), lambda k: hold, sample_support(_n(HOLD_S)))
    disp = float(np.linalg.norm(run.in_flange(point()) - g0))
    res.medium_support = float(np.mean(support)) if support else None
    if o["kind"] in ("cloth", "sponge") and held_rule(task) == "mass":
        res.retained = bool(res.medium_support is not None and res.medium_support >= PAD_HELD_MASS_FRAC)
        g0 = run.in_flange(point())     # the margin test measures the drift from here
    else:
        res.retained = disp < SLIP_M
    run.hold_disp_m = disp
    res.success = bool(res.retained and not run.unstable)
    run.effort_snapshot = (sc.effort_int, sc.steps * sc.dt)
    run.peak_pair = None              # the margin test is a probe, not part of the task
    margin = 0.0
    if res.success:
        F = MARGIN_STEP_N
        per = _n(MARGIN_DT_S)
        run.phase = "margin"
        while F <= MARGIN_CAP_N:
            for bb in bodies:
                d.xfrc_applied[bb, :3] = [0.0, 0.0, -F / len(bodies)]
            run.go(per, lambda k: hold)
            if run.unstable or np.linalg.norm(run.in_flange(point()) - g0) >= SLIP_M:
                break
            margin = F
            F += MARGIN_STEP_N
        for bb in bodies:
            d.xfrc_applied[bb] = 0
    res.hold_margin_n = margin
    res.quality = margin / MARGIN_CAP_N


# ---------------------------------------------------------------- per-design calibration

CYL_CONTACTS = ("default", "priority", "solmix")
CYL_SOLMIX = 1000.0


def _cylinder_xml(pos, free: bool, mass: float = 0.02, contact: str = "default") -> str:
    """The 30 mm test cylinder. `contact`: "default" (the 2026-10-14 protocol: its contacts
    average MuJoCo's default solref and solimp with the gripper geoms'), "priority" (the pad's
    treatment, docs/research/2026-10-16-wipe-slip-diagnosis.md: priority 1 with the stiff Task 5
    contact `tasks.SOFT`; its own friction 0.5 then replaces the finger pads' params.yaml
    friction), or "solmix" (`tasks.SOFT` weighted `CYL_SOLMIX`:1 against the gripper's values at
    equal priority: as stiff as "priority", while the friction stays MuJoCo's maximum of the pair,
    the pad friction from params.yaml where that is larger)."""
    if contact not in CYL_CONTACTS:
        raise ValueError(f"cylinder contact must be one of {CYL_CONTACTS}, not {contact!r}")
    if free:
        con = {"default": "", "priority": f' priority="1" {T.SOFT}',
               "solmix": f' solmix="{CYL_SOLMIX:g}" {T.SOFT}'}[contact]
        return (f'<body name="target" pos="{pos[0]:.6f} {pos[1]:.6f} {pos[2]:.6f}"><freejoint name="target_free"/>'
                f'<geom name="target_cyl" type="cylinder" size="{TEST_CYL_R} {TEST_CYL_H / 2}" mass="{mass}" '
                f'friction="0.5 0.005 0.0001"{con}/></body>')
    return (f'<geom name="target_cyl" type="cylinder" pos="{pos[0]:.6f} {pos[1]:.6f} {pos[2]:.6f}" '
            f'size="{TEST_CYL_R} {TEST_CYL_H / 2}" friction="0.5 0.005 0.0001"/>')


HAND_AT = np.array([T.X0, 0.0, 0.40])   # flange position over the platform top for calibration


def _calib_scene(design, reg, cal, be, info: GripperInfo, free: bool, h: float = 0.75,
                 cyl_mass: float = 0.02, cyl_contact: str = "default", engage_m: float = ENGAGE_M,
                 center: str = "axis"):
    """The test cylinder under the hand pointing down. Placement (rule 5 of the T20 decision):
    its top `engage_m` above the deepest gripper point, or just below the deepest gripper point
    inside its footprint when that is lower; on the tool axis (`center` "axis", default) or
    under the centre of the fingertip sites (`center` "gap", diagnosis only)."""
    R = tool_rotation([0, 0, -1], [1, 0, 0], info.phi_ref, 0.0)
    fp = ("circle", TEST_CYL_R)
    off = (R @ np.array([*info.gap_xy, 0.0]))[:2] if center == "gap" else np.zeros(2)
    z_plan = plan_depth(info, R, fp, off, (0, 0), 1.0, 0.0, engage_m)
    flange = HAND_AT + np.array([0, 0, h])
    top = flange - np.array([0, 0, z_plan]) + np.array([*off, 0.0])
    c = top - np.array([0, 0, TEST_CYL_H / 2])
    sc = be.build(design, reg, cal, None, None, scene_xml=_cylinder_xml(c, free, cyl_mass, cyl_contact),
                  platform_height_m=h)
    run = _Run(be, sc)
    run.env = be.group(sc, geom_prefixes=("target",))
    run.start(flange, R)
    sc.tcp_local = np.array([0.0, 0.0, z_plan])
    return run, (flange, R)


def force_at(design, reg, cal, be, info, g: float, h: float = 0.75, place: dict | None = None) -> float:
    """`place`: `engage_m` and `center` of `_calib_scene` (None: the defaults; diagnosis only)."""
    run, tg = _calib_scene(design, reg, cal, be, info, free=False, h=h, **(place or {}))
    sc = run.sc
    cyl = be.group(sc, geom_prefixes=("target",))
    fingers = be.finger_groups(sc)
    n_ramp = _n(0.2)
    fs = []

    def each(k):
        be.set_grip(sc, g * min(1.0, (k + 1) / n_ramp))
        if k >= _n(0.35):
            # grip force: fingers x the smallest per-finger normal force (a squeeze, not one
            # finger pushing on the fixed cylinder)
            per = [be.force_between(sc, f, cyl)[0] for f in fingers] or [0.0]
            fs.append(len(per) * min(per))
        return False

    run.go(_n(0.4), lambda k: tg, each)
    return float(np.mean(fs)) if fs else 0.0


def force_target(design, reg, cal, be, info, h: float = 0.75, place: dict | None = None) -> dict:
    """Grip level g* at which the gripper squeezes the fixed 30 mm cylinder with 10 N."""
    f1 = force_at(design, reg, cal, be, info, 1.0, h, place)
    if f1 < F_TARGET_N:
        return {"g_star": 1.0, "force_at_g_star_n": f1, "reaches_10n": False}
    lo, hi, f_hi = 0.0, 1.0, f1
    for _ in range(6):
        mid = 0.5 * (lo + hi)
        f = force_at(design, reg, cal, be, info, mid, h, place)
        if f >= F_TARGET_N:
            hi, f_hi = mid, f
        else:
            lo = mid
    return {"g_star": hi, "force_at_g_star_n": f_hi, "reaches_10n": True}


def _probe_settings(mode: str | None, opts: dict | None) -> dict:
    mode = PROBE_MODE if mode is None else mode
    if mode not in PROBE_MODES:
        raise ValueError(f"probe mode must be one of {sorted(PROBE_MODES)}, not {mode!r}")
    s = {**PROBE_MODES[mode], **(opts or {})}
    unknown = set(s) - set(PROBE_MODES["step"])
    if unknown:
        raise ValueError(f"unknown probe settings {sorted(unknown)}")
    return {**s, "mode": mode}


def _probe_grasp(design, reg, cal, be, info, g_star: float, h: float, s: dict):
    """Close at g* on the free cylinder, release it, rest PROBE_REST_S. Returns the run, the
    flange target, the cylinder body, its position after the rest (flange frame) and the drift
    over the rest in metres."""
    run, tg = _calib_scene(design, reg, cal, be, info, free=True, h=h, cyl_mass=s["cyl_mass_kg"],
                           cyl_contact=s["cyl_contact"], engage_m=s["engage_m"], center=s["center"])
    sc, d = run.sc, run.d
    b = mujoco.mj_name2id(sc.model, mujoco.mjtObj.mjOBJ_BODY, "target")
    n_ramp = _n(CLOSE_S)
    j = sc.model.body_jntadr[b]
    qa, va = sc.model.jnt_qposadr[j], sc.model.jnt_dofadr[j]
    q_hold = d.qpos[qa:qa + 7].copy()
    weight = -sc.model.body_subtreemass[b] * sc.model.opt.gravity

    def hold(k):
        if s["close_hold"] == "pose":     # pose and velocity reset every step (2026-10-14 protocol)
            d.qpos[qa:qa + 7] = q_hold
            d.qvel[va:va + 6] = 0.0
        else:                             # "gravcomp": free, its weight cancelled during the close
            d.xfrc_applied[b, :3] = weight
        return False

    run.go(n_ramp + _n(CLOSE_HOLD_S), lambda k: (be.set_grip(sc, g_star * min(1.0, (k + 1) / n_ramp)), tg)[1], hold)
    d.xfrc_applied[b] = 0
    p_rel = run.in_flange(d.xipos[b])
    run.go(_n(PROBE_REST_S), lambda k: tg)
    p_rest = run.in_flange(d.xipos[b])
    return run, tg, b, p_rest, float(np.linalg.norm(p_rest - p_rel))


def _probe(design, reg, cal, be, info, g_star: float, h: float = 0.75, cap_mm: float | None = None,
           mode: str | None = None, opts: dict | None = None) -> dict:
    """See `probe_compliance`. `mode` selects `PROBE_MODES` (None: `PROBE_MODE`), `opts`
    overrides single settings of that mode (diagnosis only)."""
    cap = float(PROBE_CAP_MM if cap_mm is None else cap_mm)
    s = _probe_settings(mode, opts)
    run, tg, b, p0, drift = _probe_grasp(design, reg, cal, be, info, g_star, h, s)
    cyl = be.group(run.sc, geom_prefixes=("target",))
    in_contact = be.force_between(run.sc, run.sc.gripper, cyl)[0] > 0.0
    grasp = "held" if (drift < PROBE_HELD_M and in_contact) else "none"
    out = {"probe_mode": s["mode"], "probe_grasp": grasp, "probe_rest_drift_mm": drift * 1000.0, "probe_cap_mm": cap}
    if s["held_check"] and grasp == "none":
        # no grasp: no probe; b3 takes the lost value of both axes (5 N / cap), so the design
        # goes wherever the grid puts a cylinder lost on both axes (bin 1 at 50 mm, bin 0 at 100 mm)
        return {**out, "lateral_stiffness_n_per_mm": s["force_n"] / cap, "probe_disp_mm": [cap, cap],
                "probe_held": False, "probe_disp_raw_mm": [float("nan"), float("nan")], "probe_lost_axes": 2,
                "b3_lost": True}
    disp, raw, held = [], [], True
    n_ramp, n_push = _n(s["ramp_s"]) if s["ramp_s"] > 0 else 0, _n(s["push_s"])
    for col in (0, 1):
        if col == 1 and s["fresh_axes"]:
            run, tg, b, p0, _ = _probe_grasp(design, reg, cal, be, info, g_star, h, s)
        sc, d = run.sc, run.d
        direc = be.flange_pose(sc)[1][:, col]
        base = run.in_flange(d.xipos[b])
        # point of application in the cylinder frame: its centre of mass, or ("contact") the
        # force-weighted centroid of the gripper-cylinder contacts at the start of the push
        r_body = np.zeros(3)
        if s["apply_at"] == "contact":
            _, pts, fn = be.force_between(sc, sc.gripper, be.group(sc, geom_prefixes=("target",)))
            if len(fn) and fn.sum() > 0:
                c = (pts * fn[:, None]).sum(0) / fn.sum()
                r_body = (c - d.xipos[b]) @ d.xmat[b].reshape(3, 3)

        def apply(i, direc=direc, d=d, r_body=r_body, b=b):
            """The probe load for step i (0-based) of the push: on from the first step."""
            lam = min(1.0, (i + 1) / n_ramp) if n_ramp else 1.0
            f = lam * s["force_n"] * direc
            d.xfrc_applied[b, :3] = f
            d.xfrc_applied[b, 3:] = np.cross(d.xmat[b].reshape(3, 3) @ r_body, f)
            return False

        apply(0)
        run.go(n_ramp + n_push, lambda k, tg=tg: tg, lambda k: apply(k + 1))
        moved = run.in_flange(d.xipos[b]) - base
        raw.append(float(moved[col] * 1000.0))
        disp.append(float(np.clip(raw[-1], 0.01, cap)))
        d.xfrc_applied[b] = 0
        run.go(_n(0.3), lambda k, tg=tg: tg)
        held &= bool(np.linalg.norm(run.in_flange(d.xipos[b]) - p0) < SLIP_M)
    lost = int(sum(r >= cap for r in raw))
    return {**out, "lateral_stiffness_n_per_mm": s["force_n"] / float(np.mean(disp)), "probe_disp_mm": disp,
            "probe_held": held, "probe_disp_raw_mm": raw, "probe_lost_axes": lost, "b3_lost": lost >= 1}


def probe_compliance(design, reg, cal, backend, g_star: float | None = None, h: float = 0.75,
                     cap_mm: float | None = None, mode: str | None = None, opts: dict | None = None) -> dict:
    """The 5 N lateral probe at the grasp frame (D5 b3): the gripper closes at the force target
    on a free 30 mm, 20 g cylinder; 5 N along the flange x then y axes (horizontal, the tool
    pointing down), 0.5 s each; stiffness = 5 N over the displacement relative to the flange
    (mm, clipped to 0.01 mm and `cap_mm`, default `PROBE_CAP_MM` = 100 mm since 2026-10-23); b3 =
    5 N over the mean of the two displacements. A cylinder that is not held gives the cap on that
    axis (both axes: the floor, 0.05 N/mm at 100 mm, 0.1 N/mm at 50 mm). The record keeps the
    unclipped displacements (`probe_disp_raw_mm`), the number of axes at the cap
    (`probe_lost_axes`) and the sentinel flag `b3_lost` (at least one axis lost, or no grasp).

    `mode` (None: `PROBE_MODE` = "held_ramp" since 2026-10-23; "step" is the above) selects a
    procedure in `PROBE_MODES`;
    "held_ramp" uses an 88 g cylinder with the stiff Task 5 contact, applies the 5 N at the
    centroid of the finger contacts, ramps it in over 0.5 s and holds it 0.3 s, regrasps for each
    axis, and first checks that the cylinder is held
    at rest: if not, `probe_grasp` is "none", no probe runs and b3 is the both-axes lost value
    5 N / cap. Every mode records `probe_mode`, `probe_grasp` and `probe_rest_drift_mm`."""
    info = rest_info(design, reg, cal, backend, h)
    if g_star is None:
        g_star = force_target(design, reg, cal, backend, info, h)["g_star"]
    return _probe(design, reg, cal, backend, info, g_star, h, cap_mm, mode, opts)


def rest_info(design, reg, cal, be, h: float = 0.75) -> GripperInfo:
    """Gripper geometry at rest: the hand pointing down over the platform, grip 0, settled for
    0.5 s under gravity (springs with a rest curl, e.g. a return strip, curl the fingers)."""
    sc = be.build(design, reg, cal, None, None, scene_xml="", platform_height_m=h)
    info0 = gripper_info(be, sc)
    R = tool_rotation([0, 0, -1], [1, 0, 0], info0.phi_ref, 0.0)
    run = _Run(be, sc)
    flange = HAND_AT + np.array([0, 0, h])
    run.start(flange, R)
    run.go(_n(0.5), lambda k: (flange, R))
    info = gripper_info(be, sc)
    info.phi_ref = info0.phi_ref
    return info


# ---------------------------------------------------------------- trials

def run_trial(design, reg, cal, task, pose, backend: MujocoBackend, g_star: float,
              info: GripperInfo | None = None, recorder: Recorder | None = None) -> TrialResult:
    """One (pair, pose) trial. `recorder` (optional) samples the state for a re-render."""
    t0 = time.perf_counter()
    res = TrialResult(design.design_id, task.id, pose.idx, False, 0.0, 0.0, 0.0, False)
    if info is None:
        info = rest_info(design, reg, cal, backend, task.platform_height_m)
    sc = backend.build(design, reg, cal, task, pose)
    run = _Run(backend, sc)
    run.recorder = recorder
    try:
        if task.primitive == "wipe":
            _wipe(run, task, pose, info, g_star, res)
        else:
            _hold(run, task, pose, info, g_star, res)
    except Unreachable as e:
        res.reached = False
        res.reason = f"unreachable: {e}"
    if run.unstable:
        res.success = False
        res.reason = (res.reason + "; " if res.reason else "") + "simulation unstable (non-finite accelerations)"
    eff, t_eff = run.effort_snapshot or (sc.effort_int, sc.steps * sc.dt)
    res.effort = float(eff / t_eff) if t_eff > 0 else 0.0
    res.joint_limit_hit = sc.limit_steps > 0
    res.sim_s = sc.steps * sc.dt
    res.wall_s = time.perf_counter() - t0
    res.peak_actuator = {a.name: float(sc.peak_act[a.id]) for a in sc.grip_acts}
    res.peak_force_n = float(run.peak)
    res.reason = res.reason or ""
    return res


def _mp_context():
    """`forkserver` with this module preloaded: no fork of a threaded parent, and each worker
    starts from an interpreter that has MuJoCo and the package imported already."""
    import multiprocessing as mp

    ctx = mp.get_context("forkserver")
    ctx.set_forkserver_preload(["biogripper.sim.protocol"])
    return ctx


def _trial_job(args):
    design, reg, cal, task, pose, arm, g_star, info, rec_every, rec_dir, masses, *rest = args
    probe = rest[0] if rest else {}
    be = MujocoBackend(arm=arm, part_masses={design.design_id: masses} if masses else None)
    if not rec_every:
        return run_trial(design, reg, cal, task, pose, be, g_star, info)
    import pathlib

    rec = Recorder(rec_every)
    res = run_trial(design, reg, cal, task, pose, be, g_star, info, recorder=rec)
    rec.save(pathlib.Path(rec_dir) / recording_name(task.id, pose.idx),
             {"design_id": design.design_id, "pair": task.id, "trial": pose.idx, "arm": arm, "g_star": g_star,
              "platform_height_m": task.platform_height_m, "d_max_m": info.d_max if info else None,
              "protocol": protocol_settings(**probe), "pad_dims_m": task_pad_dims(task),
              "pad_model": task_pad_model(task), "result": res.to_dict()})
    return res


def media_grasp(task) -> dict:
    """Grasp rule of a cloth pick (`obj["media_grasp"]`): {"rule": "close"} (default, the depth
    rule with `TIP_GAP`) or {"rule": "press"} with an optional "depth_m" (the pad's press rule:
    lowest finger point at the cloth top minus depth_m, default the table top). Other media and
    instruments: always "close"."""
    g = dict(task.obj.get("media_grasp", {"rule": "close"}))
    if g.get("rule", "close") not in ("close", "press"):
        raise ValueError(f"media grasp rule must be 'close' or 'press', not {g.get('rule')!r}")
    if g.get("rule") == "press" and task.obj.get("kind") != "cloth":
        raise ValueError("the media press grasp applies to the cloth (M1, M2)")
    return g


def placement(task) -> dict:
    """Grasp placement rule of a brush pass or pick and place: `CALIB_PLACES[obj["placement"]]`
    (default {}: `ENGAGE_M`, instruments centred on the fingertip gap, media on the flange axis).
    "deep_gap": fingertips up to 100 mm below the object top, and media too under the gap centre.
    A dict {"engage_m": e} sets the engagement depth alone (diagnosis only)."""
    key = task.obj.get("placement", "default")
    if isinstance(key, dict):
        if set(key) != {"engage_m"} or not 0.0 < float(key["engage_m"]) <= 0.2:
            raise ValueError("a placement dict carries engage_m in (0, 0.2] m only")
        return {"engage_m": float(key["engage_m"])}
    if key not in CALIB_PLACES:
        raise ValueError(f"placement must be one of {sorted(CALIB_PLACES)}, not {key!r}")
    return CALIB_PLACES[key]


def design_calibration(design, reg, cal, backend, h: float = 0.75, probe_cap_mm: float | None = None,
                       probe_mode: str | None = None, calib_place: str | None = None) -> dict:
    """Force target and probe for one design (cached in the row by the runner); `probe_cap_mm`
    and `probe_mode` as `cap_mm` and `mode` of `probe_compliance` (None: `PROBE_CAP_MM`,
    `PROBE_MODE`); `calib_place` a key of `CALIB_PLACES` for the test cylinder of both the
    force target and the probe (None: `CALIB_PLACE`, "deep_gap" since 2026-10-23; "default" is
    rule 5)."""
    key = CALIB_PLACE if calib_place is None else calib_place
    if key not in CALIB_PLACES:
        raise ValueError(f"calib_place must be one of {sorted(CALIB_PLACES)}, not {key!r}")
    place = CALIB_PLACES[key]
    info = rest_info(design, reg, cal, backend, h)
    ft = force_target(design, reg, cal, backend, info, h, place or None)
    pr = _probe(design, reg, cal, backend, info, ft["g_star"], h, probe_cap_mm, probe_mode, place or None)
    return {**ft, **pr, "calib_place": key, "info": info}


def run_protocol(design, reg, cal, tasks, backend, poses: int = 5, seed: int = 0, jobs: int = 1,
                 g_star: float | None = None, calib: dict | None = None, record_every: int = 0,
                 record_dir=None) -> list[TrialResult]:
    """Every (pair, pose) of `tasks` with the first `poses` pre-sampled poses. The poses and
    the policy are deterministic; `seed` is kept for the interface (no random draw remains).
    With `jobs > 1` the trials run in a `forkserver` pool, which re-imports the caller's main
    module: a script calling this needs the `if __name__ == "__main__":` guard.
    `calib` (from `design_calibration`) carries g* and the rest geometry when already known.
    `record_every` > 0 writes a `Recorder` sample every that many steps per trial into
    `record_dir/rec_<pair>_t<pose>.npz` (default 0: no recording)."""
    if record_every and record_dir is None:
        raise ValueError("record_every needs record_dir")
    h = tasks[0].platform_height_m if tasks else 0.75
    info = calib.get("info") if calib else None
    if info is None:
        info = rest_info(design, reg, cal, backend, h)
    if g_star is None:
        g_star = calib["g_star"] if calib else force_target(design, reg, cal, backend, info, h)["g_star"]
    masses = getattr(backend, "part_masses", {}).get(design.design_id)
    probe = {k: calib[k] for k in ("probe_mode", "probe_cap_mm", "calib_place") if calib and k in calib}
    jobs_list = [(design, reg, cal, t, p, backend.arm, g_star, info, record_every, record_dir, masses, probe)
                 for t in tasks for p in t.poses[:poses]]
    if jobs <= 1 or len(jobs_list) == 1:
        return [_trial_job(a) for a in jobs_list]
    with ProcessPoolExecutor(max_workers=min(jobs, len(jobs_list)), mp_context=_mp_context()) as ex:
        return list(ex.map(_trial_job, jobs_list))
