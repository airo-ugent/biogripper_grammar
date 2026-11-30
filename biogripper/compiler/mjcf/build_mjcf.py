"""MJCF generator: a `Design` tree and the brick YAMLs to one MuJoCo model (spec section 5).

Works from the design and the registry alone, with primitive geoms sized from the brick
parameters; when STL meshes from a compile folder are given (`meshes=`), they are added as
visual geoms on the matching bodies (collision stays on the primitives). With `part_masses=`
(`body_masses(compile.json parts)`, the compiled parts' `mass_g`: the solid's volume and area
through the mass model) the primitive geoms carry the compiled mass instead of their box
density; MuJoCo scales the box's inertia to that mass (`mass=` on the geom).

Conventions (1 unit = 1 m, angles in radians):
- The gripper hangs from body `mount`; its local +z points away from the arm flange.
- Wrist bodies `w_seg{j}` (joints `w_j{j}`) sit between the mount and the hub.
- A finger is built in its root frame: +z distal, +x ventral (towards the gripper axis),
  hinge axis +y, so a positive joint angle curls the finger inwards. Bodies `f{i}_root`,
  `f{i}_seg{j}` (joint `f{i}_j{j}`), `f{i}_tip` (site `f{i}_tip` at the tip end).
- Root box `f{i}_root_geom` (2026-10-28, docs/decisions/2026-10-28-sim-root-box-height.md):
  `base_h_mm` along z, the CAD root's section across (`root_section`: height in x, the first
  segment's built proximal face with the 12 mm floor; width in y, `base_w_mm`). Its sites
  `f{i}_s_root` (flexor) and `f{i}_r_root` (tension strip) stay on segment 0's lines, which are
  `route.offset_mm` under the root's ventral face and t/2 outside its dorsal face unless the root
  is raised to the floor.
- Flexor tendon `f{i}_tendon` runs through sites on the ventral side (`f{i}_s_root`,
  `f{i}_s{j}p`, `f{i}_s{j}`) at a moment arm of `height/2 - route.offset_mm` (min 1 mm), up to
  the anchor segment. Its actuator `f{i}_act` is the spool servo in current (force) mode:
  ctrl in [0, 1] is the fraction of the maximum pull stall_torque / spool_radius. The servo's
  no-load reel-in speed is not a force term (see the comment at the actuator) but the custom
  numeric `f{i}_act_speed_m_s`, for the protocol's ramps.
- Coupler (2026-10-21, docs/decisions/2026-10-21-coupler-mjcf.md): the tendons whose actuator
  is the design's `coupler` share one servo and one spool through a floating yoke, so each
  carries stall / (spool radius x n) at full effort (n the coupled tendons, `CouplerCAD.pull_n`),
  one `f{i}_act` motor per coupled finger with that gear; the protocol drives them with the
  same ctrl, which is the yoke's equal share. The yoke's tilt limit (`CouplerCAD.equalise_mm`,
  beyond which it pulls rigidly) is not modelled. Current mode in both `spool_mode`s.
- Tendon wrist (`wrist`): the pair `w_tendon_a`, `w_tendon_b` with motors `w_act_a`,
  `w_act_b`, maximum pull the wrist servo's stall torque over its drum radius
  (`CalibParams.wrist_tendon_force`, `WristCAD.drive`, 2026-10-21). Geometry from the compiled
  stack (`WristCAD.geometry` at the compiler's hub diameter, 2026-10-21,
  docs/decisions/2026-10-21-wrist-tendon-sites.md): `w_seg0` past the 8 mm ring (on `mount`),
  one body per pitch, the hub seat past the 6 mm plate; section s = min(22 mm, 0.4 x hub);
  tendon sites at `WristCAD.tendon_points` (vertebra channels at s/2 - 1.95 mm); range
  30 deg per joint (vertebra notches); segment geom the vertebra block.
- Joint stiffness: `CalibParams.segment_stiffness` (the family's geometry law in params.yaml
  `joint_stiffness_law`, else the per-family table); joint range: `_range_deg` (range, half
  the wedge, or the template's geometric stop for flexure).
- Joint armature: `joint_armature_kgm2` from params.yaml, raised per joint to 4 k dt^2 where k
  is the joint stiffness plus the maximum tendon pull times the moment arm (`_armature`).
- Every joint limit uses `LIMIT` (stiff, 2 x timestep).
- The return strip antagonist, `strip_model="bending"` (default): a bending stiffness E I / pitch
  on every joint of its finger (E from `antagonist_modulus_mpa`, I = segment width t^3 / 12) and
  `rest_curl_deg` spread over the joints as the spring reference; it is not a separate tendon.
  `strip_model="tension"` (2026-10-19, the bench build glues the strip at both ends): spatial
  tendon `f{i}_strip` along the dorsal faces (sites `f{i}_r_root`, `f{i}_r{j}p`, `f{i}_r{j}d`,
  `f{i}_r_tip`, strip centre line t/2 outside each face), anchored on the root and the tip,
  tension only (`springlength` deadband [0, L_slack]), stiffness E A / L with E from
  `materials.<m>.modulus_mpa`, A = `STRIP_W_MM` x t and L the strip's path length at the
  rest-curl pose; L_slack = L - pretension / (E A / L), so the strip carries `pretension_n` (or
  the `strip_pretension_n` override) at the rest-curl pose; frictionloss `tendon_friction.tpu_strip`.
  No joint bending term in this model.
- `spool_mode="position"` (bench runs; the protocol's `set_grip` needs the default "current"):
  the spool is the servo in position mode on the tendon length, ctrl = target length in m,
  kp = servo kp / r^2, kv = back-EMF damping / r^2 (the torque-speed line), force clipped to
  [-stall / r, 0].
- `dxl_joint` segments: hinge `f{i}_j{j}` with a `<position>` actuator `f{i}_dxl{j}`
  (kp = servo holding stiffness, forcerange = stall torque at the supply voltage,
  ctrlrange = joint range = [-5 deg, range_deg]), joint armature from the gearbox, joint
  damping = stall torque / no-load speed (the speed limit), servo mass in the segment.
  `dxl_wrist`: body `w_seg0`, joint `w_j0`, actuator `w_dxl` the same way.
- The wrist kind (servo, tendon, passive) comes from the brick YAML (`wrist_kind`). A passive
  wrist (`wrist_cross_flexure`, `wrist_waterbomb`) is one body `w_seg0` with `axes` spring
  hinges (default 2: `w_j0` about y, `w_j1` about x), range +/- `range_deg` (default 30 deg),
  stiffness `CalibParams.passive_wrist_stiffness` (the family's geometry law in params.yaml
  `joint_stiffness_law`, each hinge its own pivot; `calibration.PASSIVE_WRIST_K_NMM` with a warning for a
  passive family without a law or table entry), and no actuator. A
  wrist whose YAML `mjcf:` hook says `axial: plateau` (`wrist_waterbomb`) adds the slide
  `w_axial` along the wrist axis with a constant-force plateau from passive springs
  (`axial_plateau`, params.yaml `wrist_axial_force`); `wrist_cross_flexure` has none.
  `wrist_buckle_ring` (2026-10-20): each tilt hinge is the two-branch law of
  `CalibParams.buckle_ring_law` (params.yaml `joint_stiffness_law.wrist_buckle_ring`): joint
  stiffness k_s up to the buckling angle, fixed tendon `w_buckle{j}` with a deadband of +-q_th and
  stiffness -(k_s - k_c) beyond it (`buckle_branches`); no snap hysteresis.
- `rolling_contact` segment (2026-10-20, `_Builder.rolling`, `RollingContactCAD.joint_model`):
  body `f{i}_seg{j}` (proximal block) with a neighbour hinge `f{i}_j{j}` only after a segment
  that is neither the root nor another module (that neighbour's range and stiffness); with
  `rolling_model="two_hinge"` (default) bodies `f{i}_seg{j}_c` and `f{i}_seg{j}_dist` on hinges
  `f{i}_j{j}_c1` (proximal cam centre) and `f{i}_j{j}_c2` (distal cam centre) with the equality
  `f{i}_j{j}_roll` q2 = (R1 / R2) q1 (rolling without slip), limit [-5 deg, range_deg] x
  R2 / (R1 + R2) on q1, the table stiffness split so that the flexion theta = q1 + q2 sees it;
  `rolling_model="single_hinge"` one hinge `f{i}_j{j}_c` on the contact line. Blocks PETG. The
  tension-strip path length assumes one hinge per segment (exact at zero rest curl).
- `tip_nail_scoop` tip: pad box plus the nail as a convex wedge mesh, both from
  `compiler/cad/nail_geometry.py`; with `yield_deg` > 0 the nail is child body
  `f{i}_tip_nail` on the one-way hinge `f{i}_nail_yield` (not a finger joint: no `_j`).
- `tip_corner_scraper` tip: lip and body meshes of the profile (`corner_tip`); with `form: tooth`
  (2026-11-16, docs/decisions/2026-11-16-scraper-lip-hinge-sim.md) the crown is child body
  `f{i}_tip_lip` on the one-way hinge `f{i}_tip_neck` (axis y at the neck, stop at
  `theta_stop_deg`, beam prior `joint_stiffness_law.tip_corner_scraper`; not a finger joint).
- `pad_miura` tip (2026-10-21, docs/decisions/2026-10-21-pad-miura-bench.md): the box of every
  tip with `pad_friction.pad_miura` (`miura_model="box"`, the default); with
  `miura_model="panels"` the backing body plus panel rows on crease hinges (`_Builder.miura_tip`,
  compiler/mjcf/miura.py).
- Passive host jaw (`rq85_finger`, `dg2f_tip` with no tendons): slide joint `jaw` on finger 0
  and `jaw_{i}` on the others (coupled by equality), position actuator `jaw_act`.
- Body masses (2026-10-20, docs/research/2026-10-20-mjcf-masses.md): without `part_masses` every
  primitive geom has the density of its material times `_fill` of its box section, which leaves
  the vertebra bodies 31 to 38 % under the compiled parts (the box is smaller than the solid).
  With `part_masses` (`body_masses`): `mount`, `hub` (plus the spools), `f{i}_root`,
  `f{i}_seg{j}` (all pieces `f{i}_seg{jj}_*` of the segment: jamming beads, dxl_joint frame
  parts; rolling_contact `prox` on the proximal block, `dist` on the distal block, the bands
  halved), `f{i}_tip` (`tip_nail_scoop`: the pad; `f{i}_tip_nail` the nail), and per finger the
  parts with no body (`return` strip, `loops`, lock parts) spread over the segments in
  proportion to their pitch. A `dxl_joint` body is the servo plus its compiled frame. Wrist
  parts (2026-10-21, docs/decisions/2026-10-21-wrist-part-masses.md): the mount-side disk or ring
  and the `dxl_wrist` housing with its servo on `mount`, a part flexing across the first wrist
  hinge half on each side, the rest on `w_seg{j}`; with the compile's BOM the brass inserts and
  the spool servos on the body where they sit (`body_masses`). A body missing from the map
  keeps its density.
- One-piece chain (`vertebra` `chain: one_piece`, 2026-11-04, docs/decisions/2026-11-04-one-piece-chain-mjcf.md;
  the CAD of docs/decisions/2026-11-03-vertebra-chain-integrity.md): `one_piece_bridges` gives,
  per bridged joint `f{i}_j{j}` (the joint into segment j of a run, j > the run's first), the
  entry the compiler writes to `joints.json` (`vertebra.one_piece_joints`,
  `bridge_stiffness_nmm_per_rad` at `materials.tpu95a.modulus_mpa`). The joint gets (a) the two
  bridges' bending stiffness added to the family's law (the bridges act in parallel with
  whatever the law lumps at the joint; the loops it replaces had no MJCF term), springref 0 at
  the printed straight pose; (b) its hinge at the bridges' axis, `pos` x = H/2 + `axis_z_mm`
  in segment j's frame (the CAD aligns the flexion faces, z = 0 there); (c) the extension stop
  where the 0.5 mm print gap closes on the dorsal faces, 2 atan(gap / 2r) with r the smaller
  neighbour's dorsal extent below the axis, instead of LOWER_DEG. The flexor sites of a one-piece
  segment sit at its CAD channel (`one_piece_channels`, `VertebraCAD.geometry` `z_ch`), so the
  moment arm about the moved hinge is the CAD's `moment_arm_mm` (at `offset` under the flexion
  face the distal arms fell to 0.2 mm). The run's root joint (held by the strip and the tendon,
  no bridges) turns about segment 0's proximal apex with the law's stiffness and LOWER_DEG.
  Every loop-chain joint and site is unchanged; the tip stays welded to the last segment, so the
  tip joint's bridges have no MJCF joint. With `part_masses`, the
  chain part `f{i}_chain{a}` (`body_masses`) is split over its members (segments and a fused
  tip) by the volume of each member's single-part solid (`one_piece_member_volumes`), not
  spread by pitch.
- Self-contact inside one finger is excluded (the wedge angle sets the joint range instead);
  fingers still touch each other and the scene.
"""

from __future__ import annotations

import itertools
import math
import pathlib
import re
from dataclasses import dataclass, field

from biogripper.grammar import effective
from biogripper.grammar.bricks import (
    BrickSpec,
    load_registry,
    passive_wrist_depth_mm,
    with_defaults,
    wrist_kind,
)
from biogripper.grammar.effective import (
    fill_fraction,
    print_infill_pct,
    segment_params,
)
from biogripper.grammar.schema import Brick, Design, Finger

from . import miura as _miura
from .calibration import CalibParams

FINGER_MOUNTS = {"rq85_finger", "dg2f_tip"}
HOST_OF_MOUNT = {"rq85_finger": "rq85", "dg2f_tip": "dg2f"}
TIMESTEP = 0.001
LOWER_DEG = -5.0            # small extension stop on every finger joint
DEFAULT_RANGE_DEG = 30.0    # families without a wedge or range parameter
MOUNT_DIMS_M = {             # (radius, thickness) of the mount adapter disc
    "iso50": (0.0315, 0.008),   # ISO 9409-1-50 flange, 63 mm
    "rm49": (0.0300, 0.008),
    "rq85_finger": (0.0250, 0.008),
    "dg2f_tip": (0.0250, 0.008),
}
HUB_THICKNESS_M = 0.006
PASSIVE_WRIST_DIA_M = 0.063  # disk diameter of a passive wrist without `outer_d_mm` (iso50)
HUB_MATERIAL = "pla"
# Joint-limit constraint: time constant 2 x timestep and dmax 0.99, so a 30 N tendon on a
# 0.1 g distal vertebra stays within a few hundredths of a radian of the wedge stop.
LIMIT = ' solreflimit="0.002 1" solimplimit="0.95 0.99 0.001"'
CAD_TO_BODY_QUAT = "0 0.707107 0 0.707107"   # CAD X -> body z, CAD Z -> body x, CAD Y -> -y
ARMATURE_SAFETY = 4.0       # see _armature
SERVO_FRAME_FRACTION = 0.15  # printed frame volume of a dxl_joint, fraction of its bounding box
STRIP_W_MM = 6.0            # return strip width (compiler/cad/tendon.py STRIP_W_MM)
STRIP_INSET = 0.25          # dorsal strip sites at the quarter points of each segment: the strip spans a joint
                            # over half a pitch (a shorter chord makes its geometric stiffness T a^2 / chord
                            # unstable at 1 kHz on the 5 mm distal pitches)
STRIP_DAMPING_S = 0.04       # strip damping / stiffness (s): numerical, the spool's kv / kp; no effect on held poses
STRIP_MODELS = ("bending", "tension")
# `tpu_strip` flexor (2026-10-21, docs/decisions/2026-10-21-strip-tendon-mjcf.md)
REEL_RANGE_M = 0.3          # reel travel of a strip flexor: finger travel plus the strip's stretch at stall
STRIP_SPRING_TOKEN = " __strip_flexor_{i}__"   # replaced by the spring attributes after the length probe
# a `tpu_strip` on a coupler (2026-11-04, docs/decisions/2026-11-04-stale-archive-reruns.md
# section 3): the strip's yoke end hangs this far under the palm's lower face. The value is
# `scripts/assembled_render.py` YOKE_DROP (plate underside to the yoke's +Z face, a render
# choice in the 20.3 mm bay); the bay layout is Task 26, so this is not a CAD dimension.
COUPLER_YOKE_DROP_M = 0.012
SPOOL_MODES = ("current", "position")
ROLLING_MODELS = ("two_hinge", "single_hinge")
ROLLING_EQ = ' solref="0.002 1" solimp="0.95 0.99 0.001"'   # cam coupling, as stiff as the joint limits
TINY_INERTIAL = '<inertial pos="0 0 0" mass="1e-6" diaginertia="1e-12 1e-12 1e-12"/>'


def joint_stiffness_key(seg_type: str, p: dict, j: int, locked_after: set[int]) -> str:
    """The params.yaml joint key of the joint at the base of segment `j` (between segment
    `j - 1`, or the root, and segment `j`): `half_round_lock` when a lock sits after joint
    `j - 1` (`Lock(after=j - 1)`, any lock type of the finger), or, except on a rolling_contact
    module, when the segment's own `joint` is `half_round_lock`; else `default`. `p` are the
    segment's effective parameters. The one rule of the segment loop (`MJCFBuilder`) and of the
    calibration coupons' predictions (`compiler.cad.coupons.predict`), so they cannot drift
    (docs/decisions/2026-11-06-segment-bench-noise-floor.md). A dxl_joint gets a key too; its
    joint is the servo's and does not read it."""
    if (j - 1) in locked_after:
        return "half_round_lock"
    if seg_type != "rolling_contact" and p.get("joint") == "half_round_lock":
        return "half_round_lock"
    return "default"


def finger_joint_keys(f: Finger, seg_ps: list[dict]) -> list[str]:
    """`joint_stiffness_key` of every segment of finger `f`; `seg_ps` its effective segment
    parameters (`effective.segment_params`, as the builder uses them)."""
    locked_after = {lk.after for lk in f.locks}
    return [joint_stiffness_key(s.type, p, j, locked_after) for j, (s, p) in enumerate(zip(f.segments, seg_ps))]


def _f(x: float) -> str:
    return f"{x:.9g}"


def _v(*xs: float) -> str:
    return " ".join(_f(x) for x in xs)


@dataclass
class _Parts:
    tendons: list[str] = field(default_factory=list)
    actuators: list[str] = field(default_factory=list)
    equalities: list[str] = field(default_factory=list)
    excludes: list[str] = field(default_factory=list)
    assets: list[str] = field(default_factory=list)
    numerics: list[str] = field(default_factory=list)


def _fill(p: dict, w: float, h: float, material: str, explicit: dict | None = None) -> float:
    """Solid fraction of a printed box section (w x h in m): the shared mass model
    (`effective.fill_fraction`) on a prism of that section, the shell from the section's
    perimeter and the profile's walls, the core at the infill the part prints at (the
    design's explicit `infill_pct`, else the material profile's). Under the old rule
    (`effective.MASS_RULE == "shell35"`) the section's shell is the brick's `wall_mm` (default
    1.2 mm) and the core the plain infill, as before 2026-10-20."""
    if w * h <= 0:
        return 1.0
    if effective.MASS_RULE == "shell35":
        wall = float(p.get("wall_mm", 1.2)) / 1000
        infill = print_infill_pct(material, explicit) / 100
        inner = max(0.0, w - 2 * wall) * max(0.0, h - 2 * wall)
        shell = 1.0 - inner / (w * h)
        return shell + (1 - shell) * infill
    wm, hm = w * 1000, h * 1000
    return fill_fraction(material, explicit, volume_mm3=wm * hm, area_mm2=2 * (wm + hm))


def _part_name_and_mass(part) -> tuple[str, float]:
    if isinstance(part, dict):
        return str(part["name"]), float(part.get("mass_g") or 0.0)
    if isinstance(part, tuple):
        return str(part[0]), float(part[1] or 0.0)
    return str(part.name), float(part.mass_g or 0.0)


def _part_material(part) -> str | None:
    if isinstance(part, dict):
        return part.get("material")
    if isinstance(part, tuple):
        return str(part[2]) if len(part) > 2 else None
    return getattr(part, "material", None)


# inserts per interface (`effective.INSERTS`, `effective.wrist_inserts`; the kit hub pattern puts
# them in the distal part: the wrist's mount-side disk or ring, the palm; the root pattern in the
# palm, or in the root's mount without a palm; spools none)
_HUB_INSERTS, _ROOT_INSERTS, _WRIST_MOUNT_INSERTS, _FOOT_INSERTS = 4, 2, 4, 2


def _wrist_body(name: str, names: set[str], n_wrist_segs: int) -> list[tuple[str, float]]:
    """(body, share) of a compiled wrist part (2026-10-21,
    docs/decisions/2026-10-21-wrist-part-masses.md). Passive wrists (`wrist_disk0` present:
    cross flexure, waterbomb, buckle ring): the mount-side disk on `mount`, the part that flexes
    across the first hinge (`blades0`, the waterbomb or buckle `ring`) half on `mount` and half on
    `w_seg0`, the rest on `w_seg0` (the MJCF's one passive body carries both hinges). `dxl_wrist`:
    the housing (base ring, servo pocket) on `mount`, the output ring on `w_seg0`. Tendon `wrist`:
    the mount ring on `mount`, `seg{jj}` on `w_seg{j}`, the hub-side plate on the last segment."""
    suf = name.removeprefix("wrist_")
    if "wrist_disk0" in names:
        if suf == "disk0":
            return [("mount", 1.0)]
        if suf in ("blades0", "ring"):
            return [("mount", 0.5), ("w_seg0", 0.5)]
        return [("w_seg0", 1.0)]
    if suf == "housing":
        return [("mount", 1.0)]
    if suf == "output":
        return [("w_seg0", 1.0)]
    if suf == "ring":
        return [("mount", 1.0)]
    m = re.fullmatch(r"seg(\d+)", suf)
    if m:
        return [(f"w_seg{int(m.group(1))}", 1.0)]
    if suf == "plate" and n_wrist_segs:
        return [(f"w_seg{n_wrist_segs - 1}", 1.0)]
    return [("_unplaced", 1.0)]


def body_masses(parts, bom=None) -> dict[str, float]:
    """MJCF body masses in kg from compiled parts (`PartRecord`s, compile.json part dicts or
    (name, mass_g[, material]) tuples), for `build_mjcf(part_masses=...)`. Keys: `mount`, `hub`
    (the spools and the coupler sit on the palm), `f{i}_root`, `f{i}_seg{j}` (every piece
    `f{i}_seg{jj}_*`; rolling_contact `dist` goes to `f{i}_seg{j}_dist`, its `bands` half to each
    block), `f{i}_tip`, `f{i}_tip_nail`, `f{i}_spread` (finger parts without a body: return
    strip, link loops, lock parts; spread over the segments by pitch), `f{i}_chain{a}` (a
    one-piece chain part, 2026-11-04: the builder splits it over its members by volume), the wrist bodies
    `w_seg{j}` and the wrist parts on `mount` (`_wrist_body`), and `_unplaced` (anything else).

    With the compile's `bom` (2026-10-21) also the bought parts where they sit: the brass
    inserts (row `heat_set_insert_m3`, mass per insert = row mass / qty) on the part that carries
    them (4 in the palm for the hub pattern and 2 per root, or 2 per root in `f{i}_root` without
    a palm; 4 in the wrist's mount-side disk or ring on `mount`, and 2 per cross-flexure foot
    of PETG or PLA blades: axis 0's mount-side foot on `mount`, the other feet on `w_seg0`), the
    spool and coupler servos (`f{i}_servo{k}`, `hub_coupler_servo`) on `hub` and the `dxl_wrist`
    servo (`wrist_servo`) on `mount` with key `_wrist_servo_on_mount` set, so the builder takes it
    off `w_seg0`. `dxl_joint` servos stay out (the builder puts the servo model's mass on the
    segment); tendons, pins and dowels are not mapped."""
    out: dict[str, float] = {}

    def add(k: str, kg: float) -> None:
        out[k] = out.get(k, 0.0) + kg

    parts = list(parts)
    names = {_part_name_and_mass(p)[0] for p in parts}
    n_wsegs = sum(1 for n in names if re.fullmatch(r"wrist_seg\d+", n))
    for part in parts:
        name, g = _part_name_and_mass(part)
        kg = g / 1000
        if name in ("mount", "hub"):
            add(name, kg)
            continue
        if name.startswith("wrist_"):
            for body, share in _wrist_body(name, names, n_wsegs):
                add(body, kg * share)
            continue
        if name.startswith("hub_"):   # the coupler's yoke and spool in the palm's bay
            add("hub", kg)
            continue
        m = re.fullmatch(r"f(\d+)_seg(\d+)(?:_(\w+))?", name)
        if m:
            body, suf = f"f{int(m.group(1))}_seg{int(m.group(2))}", m.group(3)
            if suf == "dist":
                add(body + "_dist", kg)
            elif suf == "bands":
                add(body, kg / 2)
                add(body + "_dist", kg / 2)
            else:
                add(body, kg)
            continue
        m = re.fullmatch(r"f(\d+)_(root|tip)(?:_(\w+))?", name)
        if m:
            nail = m.group(2) == "tip" and m.group(3) == "nail"
            add(f"f{m.group(1)}_{m.group(2)}" + ("_nail" if nail else ""), kg)
            continue
        if re.fullmatch(r"f\d+_spool\d+(?:_\w+)?", name):
            add("hub", kg)
            continue
        if re.fullmatch(r"f\d+_chain\d+", name):   # a one-piece chain: split by member volume in the builder
            add(name, kg)
            continue
        m = re.fullmatch(r"f(\d+)_\w+", name)
        add(f"f{m.group(1)}_spread" if m else "_unplaced", kg)
    if bom:
        _place_bought(parts, names, bom, add, out)
    return out


def _place_bought(parts, names: set[str], bom, add, out: dict) -> None:
    def row_get(r, k, default=None):
        return r.get(k, default) if isinstance(r, dict) else getattr(r, k, default)

    for r in bom:
        part, g = str(row_get(r, "part")), row_get(r, "mass_g")
        if g is None:
            continue
        kg = float(g) / 1000
        if part == "heat_set_insert_m3":
            qty = int(row_get(r, "qty", 0) or 0)
            if qty <= 0:
                continue
            each = kg / qty
            placed: list[tuple[str, int]] = []
            roots = sorted(n for n in names if re.fullmatch(r"f\d+_root", n))
            if "hub" in names:
                placed.append(("hub", _HUB_INSERTS + _ROOT_INSERTS * len(roots)))
            else:
                placed += [(n, _ROOT_INSERTS) for n in roots]
            if any(n.startswith("wrist_") for n in names):
                placed.append(("mount", _WRIST_MOUNT_INSERTS))
                blades = sorted(n for n in names if re.fullmatch(r"wrist_blades\d+", n))
                mats = {_part_name_and_mass(p)[0]: _part_material(p) for p in parts}
                for b in blades:
                    if mats.get(b) == "tpu95a":
                        continue
                    if b == "wrist_blades0":
                        placed += [("mount", _FOOT_INSERTS), ("w_seg0", _FOOT_INSERTS)]
                    else:
                        placed.append(("w_seg0", 2 * _FOOT_INSERTS))
            n_left = qty
            for body, n in placed:
                n = min(n, n_left)
                if n > 0:
                    add(body, each * n)
                    n_left -= n
            if n_left:
                add("_unplaced", each * n_left)
        elif re.fullmatch(r"f\d+_servo\d+", part) or part == "hub_coupler_servo":
            add("hub", kg * int(row_get(r, "qty", 1) or 1))
        elif part == "wrist_servo":
            add("mount", kg)
            out["_wrist_servo_on_mount"] = 1.0


def compile_masses(compile_json: str | pathlib.Path) -> dict[str, float]:
    """`body_masses` of a compile folder's `compile.json` (the folder or the file), with its
    BOM (inserts and servos where they sit)."""
    import json

    path = pathlib.Path(compile_json)
    if path.is_dir():
        path = path / "compile.json"
    data = json.loads(path.read_text())
    return body_masses(data["parts"], data.get("bom"))


def _poly_area(q: list[tuple[float, float]]) -> float:
    """Area of a simple polygon (shoelace)."""
    return 0.5 * abs(sum(x0 * z1 - x1 * z0 for (x0, z0), (x1, z1) in zip(q, q[1:] + q[:1])))


def corner_meshes(cad, p: dict) -> tuple[list[tuple[float, float]], list[tuple[float, float]]]:
    """The side profile of `tip_corner_scraper` (`TipCornerScraperCAD.profile`, CAD x, z in mm,
    edge at +x, symmetric in z) cut at the lip's end x_b = L/2 - s_b into the lip (edge to x_b)
    and the body (x_b to the proximal face), each closed and counter-clockwise. The lip is cut
    at its own half-thickness at s_b (flank or shoulder), the body at the profile's there (the
    full section where the pin block steps up)."""
    g = cad.geometry(p)
    pts = cad.profile(p)
    s_b = g["s_b"]
    x_b = g["L"] / 2 - s_b
    h_lip = min(g["H"] / 2, max(g["t"] / 2 + s_b * math.tan(g["beta"]),
                                g["hJ"] + (s_b - g["sJ"]) * math.tan(g["gamma"])))
    h_body = cad._h(g, s_b)
    lip = [q for q in pts if q[0] > x_b + 1e-9]
    body = [q for q in pts if q[0] < x_b - 1e-9]
    lip_poly = [q for q in lip if q[1] >= 0] + [(x_b, h_lip), (x_b, -h_lip)] + [q for q in lip if q[1] < 0]
    body_poly = [(x_b, h_body)] + body + [(x_b, -h_body)]
    return lip_poly, body_poly


CORNER_FREE_DEG = 90.0   # free-side bound of the lip's neck hinge (form tooth): the decision's
                         # "-large"; 90 deg is the TPU bend the 2026-11-14 entry reports (59 % strain)


def corner_neck(cad, p: dict) -> dict | None:
    """The lip's neck of a `tip_corner_scraper` with `form: tooth` whose neck fits
    (`TipCornerScraperCAD.neck_geometry`), else None (the wedge, or a tooth that `check()`
    fails: built rigid as the wedge)."""
    ng = cad.neck_geometry(p)
    return ng if ng is not None and ng.get("fits") else None


def corner_tooth_meshes(cad, p: dict, ng: dict) -> tuple[list, list, list]:
    """`tip_corner_scraper` form tooth (2026-11-16): the profile cut into the lip (edge to x_b,
    as `corner_meshes`), the band from x_b back to the keyhole centre x_k (the crown's part of
    the shoulder: `TipCornerScraperCAD._pose` turns it with the lip) and the body behind x_k.
    Keyhole and slit stay filled (`profile()`); CAD x, z in mm, each closed and counter-clockwise.
    `form: tooth_prebent` (2026-11-17, docs/decisions/2026-11-17-scraper-lip-prebend.md): lip and
    band in the as-drawn pose, turned by -`prebend_deg` about the hinge (the joint's zero), so
    the stop at +`theta_stop_deg` puts them back on the wedge outline."""
    g = cad.geometry(p)
    pts = cad.profile(p)
    x_b = g["L"] / 2 - g["s_b"]
    x_k = ng["x_k"]
    lip, _ = corner_meshes(cad, p)
    h_b, h_k = cad._h(g, g["s_b"]), cad._h(g, ng["s_k"])
    mid = [q for q in pts if x_k + 1e-9 < q[0] < x_b - 1e-9]
    band = ([(x_b, h_b)] + [q for q in mid if q[1] >= 0] + [(x_k, h_k), (x_k, -h_k)]
            + [q for q in mid if q[1] < 0] + [(x_b, -h_b)])
    body = [(x_k, h_k)] + [q for q in pts if q[0] < x_k - 1e-9] + [(x_k, -h_k)]
    pre = cad.prebend_deg(ng)
    if pre:
        lip = [cad.turn(q, ng["hinge"], -pre) for q in lip]
        band = [cad.turn(q, ng["hinge"], -pre) for q in band]
    return lip, band, body


def seg_dims(seg_type: str, p: dict, reg: dict[str, BrickSpec] | None = None) -> tuple[float, float, float]:
    """(pitch L, width W, height H) in m. Height is the ventral-dorsal size (local x).

    `p` are the segment's effective parameters (`effective.segment_params`: defaults, taper
    rule, explicit values win). The section is the segment's built bounding section,
    `effective.built_section_mm` (since 2026-10-26, the same value the tip takes from a last
    segment: flexure height = width, fin_ray `width_mm` x `base_mm` with the template's 18 mm
    width (20 before), log_spiral held at 6 mm, dxl_joint the fork envelope (15 x 15 before);
    docs/decisions/2026-10-26-finray-dxl-archive-rerun.md); 15 mm where nothing gives one."""
    L = float(p.get("pitch_mm", 8.0)) / 1000
    w_mm, h_mm = effective.built_section_mm(seg_type, p, reg if reg is not None else load_registry())
    w_mm = 15.0 if w_mm is None else w_mm
    h_mm = 15.0 if h_mm is None else h_mm
    return L, w_mm / 1000, h_mm / 1000


def palm_finger_radius_m(n: int, hp: dict) -> float:
    """Distance in m of each finger root's centre from the palm axis, the CAD palm's pocket
    radius `hub.finger_radius(n, spacing_mm)`: 0 for one finger, spacing / 2 for two,
    spacing / (2 sin(pi / n)) for three or more (0.577 spacing for three, 0.707 for four; the
    bird layouts of four use the radial four's radius as the CAD does). Before 2026-11-04 the
    MJCF put every finger at spacing / 2. `n` is the design's finger count (the MJCF builds
    one root per finger)."""
    from biogripper.compiler.cad.hub import finger_radius

    if n <= 1:
        return 0.0
    s = float(hp.get("spacing_mm", 40))
    if n == 2:
        return s / 2000   # the pre-2026-11-04 expression, kept so two-finger MJCF stays byte-identical
    return finger_radius(n, s) / 1000


def root_section(f: Finger, reg: dict[str, BrickSpec]) -> tuple[float, float]:
    """(width, height) in m of finger `f`'s root box section, the values the CAD root builds
    with (2026-10-28, docs/decisions/2026-10-28-sim-root-box-height.md): `FingerRootCAD.dims`
    on the compiler's root context (`seg_height_mm` = `finger_context["seg_h"]`, the first
    segment's built proximal height `first_segment_height_mm`, ROOT_DEFAULT_H without one; a
    `seg_height_mm` the design sets wins), so width W = max(`base_w_mm`, ROOT_MIN_W_MM) and
    height H = max(seg_h, ROOT_MIN_H_MM). In the root frame the height is local x (ventral +x
    to dorsal -x, as the segments' `seg_dims` height) and the width local y (the hinge axis).
    Before 2026-10-28 the box was `base_w_mm` x `base_w_mm`."""
    from biogripper.compiler.cad.hub import FingerRootCAD

    ctx = effective.finger_context(f, reg)
    rp = effective.with_context(f.root, reg, {"seg_height_mm": ctx["seg_h"]}) if f.root.type in reg \
        else {**f.root.params, "seg_height_mm": f.root.params.get("seg_height_mm", ctx["seg_h"])}
    g = FingerRootCAD().dims(rp)
    return g["W"] / 1000, g["H"] / 1000


def _armature(cal: CalibParams, k_eff: float) -> float:
    """Joint armature: the base value from params.yaml, raised so that a joint of effective
    stiffness `k_eff` (spring plus the largest tendon pull times its moment arm) keeps
    omega x timestep <= 0.5 under the explicit spring force (I >= 4 k dt^2). Modes above
    ~160 Hz cannot be resolved at 1 kHz anyway; static poses are unchanged."""
    return max(cal.joint_armature(), ARMATURE_SAFETY * k_eff * TIMESTEP**2)


def planar_path_length(points: list[tuple[int, float, float]], z_joint: list[float], q: list[float],
                       x_hinge: list[float] | None = None) -> float:
    """Length of a site-to-site path in a planar chain: `points` are (body k, x, z) in body k's
    frame (k = 0 the root, k = j + 1 segment j, the tip welded to the last segment), body j + 1
    sits at z_joint[j] along its parent's z with hinge angle q[j] about +y, the hinge at x
    `x_hinge[j]` of body j + 1's frame (0 when omitted; a one-piece joint's bridge axis)."""
    xh = x_hinge or [0.0] * len(z_joint)

    def world(k: int, x: float, z: float) -> tuple[float, float]:
        for j in range(k - 1, -1, -1):
            c, s_ = math.cos(q[j]), math.sin(q[j])
            x -= xh[j]
            x, z = c * x + s_ * z + xh[j], -s_ * x + c * z + z_joint[j]
        return x, z
    pts = [world(*pt) for pt in points]
    return sum(math.dist(a, b) for a, b in itertools.pairwise(pts))


def one_piece_bridges(f: Finger, reg: dict[str, BrickSpec], modulus_mpa: float) -> dict:
    """Bridged joints of finger `f`'s one-piece runs (2026-11-04): {MJCF joint index j (the joint
    into segment j) or "tip": entry}, the entry being the compiler's `joints.json`
    `one_piece[k].bridges[n]` (same functions and inputs: `effective.segment_context`,
    `links.segment_length`, `effective.tip_section_mm`, `vertebra.one_piece_joints`,
    `bridge_stiffness_nmm_per_rad` at `modulus_mpa`) plus `ext_stop_deg`, the extension angle at
    which the print gap closes on the dorsal faces: 2 atan(gap / 2r), r = the smaller neighbour's
    height minus the axis depth (`-axis_z_mm`; the CAD's chain frame has z = 0 on the flexion
    face, the dorsal face at -H). Empty for a finger without one-piece vertebrae."""
    runs = effective.one_piece_runs(f, reg)
    if not runs:
        return {}
    from biogripper.compiler.cad.base import MissingTemplate, load_cad
    from biogripper.compiler.cad.links import segment_length
    from biogripper.compiler.cad.vertebra import (
        VertebraCAD,
        bridge_stiffness_nmm_per_rad,
        one_piece_joints,
    )

    ctx = effective.segment_context(f, reg)
    x0, x = [], 0.0
    for s, p in zip(f.segments, ctx, strict=True):
        x0.append(x)
        try:
            cad = load_cad(reg[s.type]) if s.type in reg and reg[s.type].cad else None
        except MissingTemplate:
            cad = None
        x += segment_length(cad, p)
    w_last, h_last = effective.tip_section_mm(f, reg)
    v = VertebraCAD()
    out: dict = {}
    for r in runs:
        segs = [{"p": ctx[j], "x0": x0[j]} for j in r["segments"]]
        tip = {"x0": x, "W": w_last, "H": h_last} if r["tip"] else None
        p0 = ctx[r["segments"][0]]
        bridge = float(p0.get("bridge_mm", reg["vertebra"].params["bridge_mm"].default))
        heights = [v.geometry(ctx[j])["H"] for j in r["segments"]] + ([h_last] if tip else [])
        members = list(r["segments"]) + (["tip"] if tip else [])
        for k, jt in enumerate(one_piece_joints(segs, tip, bridge)):
            e = dict(jt)
            e["stiffness_nmm_per_rad"] = round(bridge_stiffness_nmm_per_rad(jt, modulus_mpa), 3)
            depth = min(heights[k], heights[k + 1]) + float(jt["axis_z_mm"])
            e["ext_stop_deg"] = math.degrees(2 * math.atan(float(jt["gap_mm"]) / (2 * max(depth, 0.1))))
            e["piece"] = r["name"]
            out[members[k + 1]] = e
    return out


def one_piece_channels(f: Finger, reg: dict[str, BrickSpec]) -> dict[int, dict]:
    """Per one-piece segment j of finger `f`: the CAD's tendon channel centre `z_ch_mm` and notch
    apex `z_apex_mm` (`VertebraCAD.geometry` on the compiler's context), both in the segment's
    centred frame (z = 0 mid-height, + to the flexion face), which is the MJCF body's local x."""
    from biogripper.compiler.cad.vertebra import VertebraCAD

    ctx = effective.segment_context(f, reg)
    v = VertebraCAD()
    out = {}
    for r in effective.one_piece_runs(f, reg):
        for j in r["segments"]:
            g = v.geometry(ctx[j])
            out[j] = {"z_ch_mm": float(g["z_ch"]), "z_apex_mm": float(g["z_apex"]), "root_joint": j == 0}
    return out


def one_piece_member_volumes(f: Finger, reg: dict[str, BrickSpec], run: dict) -> list[float]:
    """Volume in mm^3 of each member of a one-piece run as a single part (the segment's
    `VertebraCAD.build` on the compiler's context, a fused tip's template on the compiler's tip
    context), in member order: the weights that split the chain part's compiled mass."""
    from biogripper.compiler.cad.base import load_cad

    ctx = effective.segment_context(f, reg)
    vols = [_solid_volume("vertebra", ctx[j], reg) for j in run["segments"]]
    if run["tip"]:
        w, h = effective.tip_section_mm(f, reg)
        ch = effective.finger_context(f, reg)["ch"]
        tp = effective.with_context(f.tip, reg, {"width_mm": w, "height_mm": h, "channel_mm": ch})
        vols.append(_solid_volume(f.tip.type, tp, reg))
    return vols


_VOLUME_CACHE: dict[tuple, float] = {}


def _solid_volume(kind: str, p: dict, reg: dict[str, BrickSpec]) -> float:
    from biogripper.compiler.cad.base import load_cad

    key = (kind, tuple(sorted((k, repr(v)) for k, v in p.items())))
    if key not in _VOLUME_CACHE:
        _VOLUME_CACHE[key] = float(load_cad(reg[kind]).build(p).volume)
    return _VOLUME_CACHE[key]


def _range_deg(p: dict, seg_type: str | None = None) -> float:
    """Flexion stop of a segment joint: `range_deg`, half the `wedge_deg`, or the template's
    geometric stop (flexure: the hinge gap of `hinge_len_mm` closes over the block height
    above the hinge), else DEFAULT_RANGE_DEG (fin_ray, log_spiral, jamming_string have none)."""
    if "range_deg" in p:
        return float(p["range_deg"])
    if "wedge_deg" in p:
        return float(p["wedge_deg"]) / 2
    if seg_type == "flexure" and "hinge_len_mm" in p:
        h = float(p.get("height_mm") or p.get("width_mm", 16.0)) - float(p.get("hinge_mm", 0.8))
        return math.degrees(2 * math.atan(float(p["hinge_len_mm"]) / (2 * max(h, 0.5))))
    return DEFAULT_RANGE_DEG


class _Builder:
    def __init__(self, d: Design, reg: dict[str, BrickSpec], cal: CalibParams,
                 meshes: dict[str, str] | None, passive_jaw: bool | None,
                 strip_model: str = "bending", strip_pretension_n: float | None = None,
                 spool_mode: str = "current", rolling_model: str = "two_hinge",
                 part_masses: dict[str, float] | None = None):
        self.masses = dict(part_masses or {})
        if rolling_model not in ROLLING_MODELS:
            raise ValueError(f"rolling_model={rolling_model!r}: one of {ROLLING_MODELS}")
        self.rolling_model = rolling_model
        if strip_model not in STRIP_MODELS:
            raise ValueError(f"strip_model={strip_model!r}: one of {STRIP_MODELS}")
        if spool_mode not in SPOOL_MODES:
            raise ValueError(f"spool_mode={spool_mode!r}: one of {SPOOL_MODES}")
        self.strip_model, self.strip_pretension_n, self.spool_mode = strip_model, strip_pretension_n, spool_mode
        self.d, self.reg, self.cal = d, reg, cal
        self.meshes = {k: str(pathlib.Path(v).resolve()) for k, v in (meshes or {}).items()}
        self.parts = _Parts()
        self.host = HOST_OF_MOUNT.get(d.mount.type)
        if passive_jaw is None:
            passive_jaw = d.mount.type in FINGER_MOUNTS and all(not f.tendons for f in d.fingers)
        self.passive_jaw = passive_jaw
        self.strip_flexors: dict[int, tuple[float, float]] = {}   # finger -> strip (w, t) in m
        self.miura_model = _miura.MIURA_MODEL   # pad_miura: "box" (default) or "panels" (compiler/mjcf/miura.py)

    def inertial(self, key: str, rho: float, extra_kg: float = 0.0) -> str:
        """The geom's `mass` from the compiled parts when `key` is in `part_masses`, else its
        `density` (the box estimate)."""
        if key in self.masses:
            return f'mass="{_f(self.masses[key] + extra_kg)}"'
        return f'density="{_f(rho)}"'

    def params(self, b: Brick) -> dict:
        spec = self.reg.get(b.type)
        return with_defaults(b, spec) if spec is not None else dict(b.params)

    def strip_flexor_section(self, tendon) -> tuple[float, float] | None:
        """(width, thickness) in m of a `tpu_strip` flexor driven by a spool or a coupler: the
        strip that passes the route's channel (`effective.spool_context`, the compiler's rule, so
        the section is the compile's `strip_section_mm`); on a coupler the width is the
        compiler's `coupler_context(...)["input_strip_w_mm"]` of this input (2026-11-04, the
        same rule per route). None for a cord or another actuator (host jaw)."""
        if tendon is None or tendon.actuator.type not in ("spool", "coupler"):
            return None
        ctx = effective.spool_context(self.params(tendon.route))
        if ctx["tendon"] != "tpu_strip":
            return None
        w = float(ctx["strip_w_mm"])
        if tendon.actuator.type == "coupler":
            cc = effective.coupler_context(self.d, self.reg)
            k = next(k for k, t in enumerate(effective.coupler_tendons(self.d)) if t is tendon)
            w = float(cc["input_strip_w_mm"][k])
        return w / 1000, float(ctx["strip_t_mm"]) / 1000

    def coupler_input_local(self, tendon, r_root: float) -> tuple[float, float] | None:
        """Where a coupled strip ends, in the root frame (local x toward the palm axis, z up
        from the palm top), as (x, z) in m: the yoke input on the pitch circle
        (`CouplerCAD` `pitch_radius_mm` at this finger's angle, so r_root - R along local x) at
        the yoke's +Z face, COUPLER_YOKE_DROP_M under the palm's lower face. None unless a
        `tpu_strip` on a coupler."""
        if tendon is None or tendon.actuator.type != "coupler":
            return None
        R = float(self.params(tendon.actuator).get("pitch_radius_mm", 6.0)) / 1000
        return r_root - R, -(HUB_THICKNESS_M + COUPLER_YOKE_DROP_M)

    def visual(self, body: str, center_z: float = 0.0, center_x: float = 0.0) -> str:
        """Visual-only mesh geom for `body` from the compile folder (mm, CAD part frame of
        `compiler/cad/base.py`: centred, +X distal, +Z flexion side). Finger parts are rotated
        into the body frame (+z distal, +x flexion) and centred on the primitive geom; mount,
        hub and wrist parts are centred without rotation. Placement is visual only."""
        if body not in self.meshes:
            return ""
        self.parts.assets.append(
            f'<mesh name="m_{body}" file="{self.meshes[body]}" scale="0.001 0.001 0.001"/>')
        quat = CAD_TO_BODY_QUAT if body.startswith("f") else "1 0 0 0"
        return (f'<geom name="{body}_vis" type="mesh" mesh="m_{body}" pos="{_f(center_x)} 0 {_f(center_z)}" '
                f'quat="{quat}" contype="0" conaffinity="0" group="2" mass="0" rgba="0.9 0.6 0.3 1"/>')

    # --- mount, wrist, hub -------------------------------------------------------------
    def mount(self) -> tuple[str, int]:
        r, t = MOUNT_DIMS_M.get(self.d.mount.type, (0.03, 0.008))
        rho = self.cal.density(HUB_MATERIAL)
        xml = (f'<geom name="mount_geom" type="cylinder" size="{_v(r, t / 2)}" pos="0 0 {_f(t / 2)}" '
               f'{self.inertial("mount", rho * 0.5)} rgba="0.3 0.3 0.35 1"/>' + self.visual("mount", t / 2))
        return xml, 0

    def wrist(self, z0: float) -> tuple[str, float, int]:
        """Returns (opening xml, z of the hub seat in the last wrist body frame, depth)."""
        w = self.d.wrist
        if w is None:
            return "", z0, 0
        p = self.params(w)
        kind = wrist_kind(self.reg[w.type]) if w.type in self.reg else "tendon"
        if kind == "passive":
            return self.passive_wrist(p, z0)
        if kind == "servo":
            sv = self.cal.servo(str(p.get("servo", "xl330_m288")))
            rng = math.radians(float(p.get("range_deg", 90)))
            axis = "0 0 1" if p.get("axis") == "roll" else "0 1 0"
            lo, hi = (-rng / 2, rng / 2)
            bw, bh, bd = sv.body_m
            L = bh
            # the servo plus 10 g of printed rings (estimate); with the compiled parts the output
            # ring alone, the housing and the servo on `mount` (`body_masses`, 2026-10-21)
            m_w = sv.mass_kg + 0.01
            if "w_seg0" in self.masses:
                m_w = self.masses["w_seg0"] + (0.0 if self.masses.get("_wrist_servo_on_mount") else sv.mass_kg)
            xml = (f'<body name="w_seg0" pos="0 0 {_f(z0)}">'
                   f'<joint name="w_j0" type="hinge" axis="{axis}" range="{_v(lo, hi)}"{LIMIT} '
                   f'armature="{_f(sv.armature_kgm2)}" damping="{_f(sv.back_emf_damping)}"/>'
                   f'<geom name="w_seg0_geom" type="box" size="{_v(bd / 2, bw / 2, L / 2)}" pos="0 0 {_f(L / 2)}" '
                   f'mass="{_f(m_w)}" rgba="0.15 0.15 0.15 1"/>' + self.visual("w_seg0", L / 2))
            self.parts.actuators.append(
                f'<position name="w_dxl" joint="w_j0" kp="{_f(sv.kp_nm_per_rad)}" ctrlrange="{_v(lo, hi)}" '
                f'forcerange="{_v(-sv.stall_torque_nm, sv.stall_torque_nm)}"/>')
            return xml, L, 1
        # the compiled stack (2026-10-21, docs/decisions/2026-10-21-wrist-tendon-sites.md):
        # `WristCAD.geometry` with the compiler's hub diameter gives the section, the pitch, the
        # ring and plate and the pair's holes (`tendon_points`)
        from biogripper.compiler.cad.wrist import (
            PLATE_T_MM,
            RING_T_MM,
            WEDGE_DEG,
            WristCAD,
            drum_radius_mm,
        )

        wcad = WristCAD()
        wp = dict(p)
        if "hub_diameter_mm" not in w.params:
            hub_d = None
            if self.d.hub is not None and self.d.hub.type in self.reg:
                hub_d = self.params(self.d.hub).get("diameter_mm")
            wp["hub_diameter_mm"] = float(hub_d or 74.0)
        g = wcad.geometry(wp)
        n = g["n"]
        L = g["pitch"] / 1000
        s = g["s"] / 1000
        ring, plate = RING_T_MM / 1000, PLATE_T_MM / 1000
        # V notches of WEDGE_DEG / 2 on both faces of every vertebra: WEDGE_DEG per joint
        rng = math.radians(WEDGE_DEG)
        gl = 0.96 * L
        fam = "wrist"
        k = self.cal.joint_stiffness(fam, "tpu95a") / 1000
        c = self.cal.joint_damping(fam, "tpu95a") / 1000
        rho = self.cal.density("tpu95a") * _fill({}, s, s, "tpu95a", w.params)
        # the pair's holes, CAD (y, z) -> body (y, x): CAD X is the wrist axis (body z), the pair
        # bends the stack about CAD Y (hinge axis y), so the moment arm is |z|
        (ya, za), (yb, zb) = g["tendon_pts"]
        pa, pb = (za / 1000, ya / 1000), (zb / 1000, yb / 1000)
        arm = max(abs(za), abs(zb)) / 1000
        # the pair's drive (docs/decisions/2026-10-21-wrist-drive-sim.md): the wrist's servo on
        # its drum (`WristCAD.drive`: 7.0 mm on the XL330 and XC330, 11.5 mm on the XM430)
        drive_servo = WristCAD.servo_model(p)
        fmax = self.cal.wrist_tendon_force(drive_servo, drum_radius_mm(drive_servo))
        armature = _armature(self.cal, k + fmax * arm)
        xml = ""
        # entry sites in the ring (rigid on `mount`), 1 mm below its distal face
        sites_a = [f'<site name="w_sa_m" pos="{_v(pa[0], pa[1], z0 + ring - 0.001)}" size="0.001"/>']
        sites_b = [f'<site name="w_sb_m" pos="{_v(pb[0], pb[1], z0 + ring - 0.001)}" size="0.001"/>']
        xml_mount_sites = sites_a[0] + sites_b[0]
        for j in range(n):
            pos = z0 + ring if j == 0 else L
            xml += (f'<body name="w_seg{j}" pos="0 0 {_f(pos)}">'
                    f'<joint name="w_j{j}" type="hinge" axis="0 1 0" range="{_v(-rng, rng)}"{LIMIT} '
                    f'stiffness="{_f(k)}" damping="{_f(c)}" armature="{_f(armature)}"/>'
                    f'<geom name="w_seg{j}_geom" type="box" size="{_v(s / 2, s / 2, gl / 2)}" pos="0 0 {_f(gl / 2)}" '
                    f'{self.inertial(f"w_seg{j}", rho)} rgba="0.5 0.7 0.9 1"/>'
                    f'<site name="w_sa{j}" pos="{_v(pa[0], pa[1], 0.8 * L)}" size="0.001"/>'
                    f'<site name="w_sb{j}" pos="{_v(pb[0], pb[1], 0.8 * L)}" size="0.001"/>' + self.visual(f"w_seg{j}", L / 2))
        for side in ("a", "b"):
            path = f'<site site="w_s{side}_m"/>' + "".join(f'<site site="w_s{side}{j}"/>' for j in range(n))
            self.parts.tendons.append(f'<spatial name="w_tendon_{side}" width="0.0005">{path}</spatial>')
            self.parts.actuators.append(
                f'<motor name="w_act_{side}" tendon="w_tendon_{side}" gear="{_f(-fmax)}" ctrlrange="0 1"/>')
        self._wrist_mount_sites = xml_mount_sites
        # the hub seat: the hub-side plate (rigid on the last segment) past the last pitch
        return xml, L + plate, n

    def passive_wrist(self, p: dict, z0: float) -> tuple[str, float, int]:
        """Passive compliant wrist: `axes` spring hinges in one body, no actuator; with the YAML
        hook `mjcf.axial: plateau` (wrist_waterbomb) also the axial slide `w_axial`."""
        L = passive_wrist_depth_mm(p) / 1000
        r = float(p.get("outer_d_mm", PASSIVE_WRIST_DIA_M * 1000)) / 2000
        mat = str(p.get("material", "petg"))
        fam = self.d.wrist.type
        k = self.cal.passive_wrist_stiffness(fam, p)[0] / 1000   # law, table, else placeholder
        c = self.cal.joint_damping(fam, mat) / 1000
        rng = math.radians(float(p.get("range_deg", DEFAULT_RANGE_DEG)))
        armature = _armature(self.cal, k)
        joints = "".join(
            f'<joint name="w_j{j}" type="hinge" axis="{ax}" range="{_v(-rng, rng)}"{LIMIT} '
            f'stiffness="{_f(k)}" damping="{_f(c)}" armature="{_f(armature)}"/>'
            for j, ax in enumerate(("0 1 0", "1 0 0")[: max(1, min(2, int(p.get("axes", 2))))]))
        if fam == "wrist_buckle_ring":
            self.buckle_branches(p, joints.count("<joint "))
        spec = self.reg.get(fam)
        if spec is not None and str((spec.mjcf or {}).get("axial", "")) == "plateau":
            joints += self.axial_plateau(fam, p)
        xml = (f'<body name="w_seg0" pos="0 0 {_f(z0)}">' + joints +
               f'<geom name="w_seg0_geom" type="cylinder" size="{_v(r, L / 2)}" pos="0 0 {_f(L / 2)}" '
               f'{self.inertial("w_seg0", self.cal.density(mat) * 0.25)} rgba="0.5 0.8 0.6 1"/>' + self.visual("w_seg0", L / 2))
        return xml, L, 1

    def buckle_branches(self, p: dict, n_axes: int) -> None:
        """Two-branch tilt hinge of `wrist_buckle_ring` (`CalibParams.buckle_ring_law`): each
        tilt hinge `w_j{j}` carries the stiff branch k_s as its joint stiffness, and fixed
        tendon `w_buckle{j}` (length = the hinge angle, deadband [-q_th, q_th], stiffness
        -(k_s - k_c)) cancels all but k_c beyond the buckling angle q_th = M_th / k_s:

            M(q) = k_s q                          |q| <= q_th
                   sign(q) M_th + k_c (q - sign(q) q_th)   beyond

        Passive springs only (the waterbomb's `axial_plateau` construction); the net stiffness
        is never negative; the snap-through and its hysteresis are not modelled (unloading
        follows the same curve)."""
        law = self.cal.buckle_ring_law(p)
        ks, kc = law["k_stiff_nmm_per_rad"] / 1000, law["k_soft_nmm_per_rad"] / 1000
        q_th = (law["threshold_nmm"] / 1000) / ks
        for j in range(n_axes):
            self.parts.tendons.append(
                f'<fixed name="w_buckle{j}" springlength="{_v(-q_th, q_th)}" stiffness="{_f(-(ks - kc))}">'
                f'<joint joint="w_j{j}" coef="1"/></fixed>')

    def axial_plateau(self, fam: str, p: dict) -> str:
        """Axial slide `w_axial` of a constant-force wrist (`mjcf.axial: plateau`), q the
        compression along the wrist axis (m, positive toward the mount), with a piecewise-linear
        force law built from passive springs only (params.yaml `wrist_axial_force.<family>`):

            R(q) = k q                      q <= q_on        (onset, k = F_p / q_on)
                   F_p                      q_on < q <= q_d  (plateau)
                   F_p + r k (q - q_d)      q > q_d          (densification, r = densify_ratio)

        q_on, q_d and the hard stop are the onset, end and stop strains times `height_mm`. The
        joint spring gives k q; tendon `w_axial_plateau` (fixed, deadband [-1 m, q_on], stiffness
        -k) cancels it above q_on, so the net stiffness is 0 on the plateau and never negative;
        tendon `w_axial_densify` (deadband [-1 m, q_d], stiffness r k) adds the stiffening.
        Tension (q < 0) is the onset slope down to the stop at -q_on."""
        law = self.cal.wrist_axial_law(fam, p)   # plateau from the geometry (plateau_law)
        h = float(p.get("height_mm", 32.5)) / 1000
        F = law["plateau_n"]
        q_on, q_d = law["onset_strain"] * h, law["end_strain"] * h
        q_stop = law["stop_strain"] * h
        k = F / q_on
        kd = law["densify_ratio"] * k
        self.parts.tendons.append(
            f'<fixed name="w_axial_plateau" springlength="{_v(-1.0, q_on)}" stiffness="{_f(-k)}">'
            f'<joint joint="w_axial" coef="1"/></fixed>')
        self.parts.tendons.append(
            f'<fixed name="w_axial_densify" springlength="{_v(-1.0, q_d)}" stiffness="{_f(kd)}">'
            f'<joint joint="w_axial" coef="1"/></fixed>')
        return (f'<joint name="w_axial" type="slide" axis="0 0 -1" range="{_v(-q_on, q_stop)}"{LIMIT} '
                f'stiffness="{_f(k)}" damping="{_f(law["damping_n_s_per_m"])}" '
                f'armature="{_f(_armature(self.cal, max(k, kd)))}"/>')

    def hub(self) -> tuple[str, dict]:
        hp = self.params(self.d.hub) if self.d.hub else self.params(Brick(type="palm"))
        r = float(hp.get("diameter_mm", 74)) / 2000
        rho = self.cal.density(str(hp.get("material", HUB_MATERIAL))) * 0.5
        xml = (f'<geom name="hub_geom" type="cylinder" size="{_v(r, HUB_THICKNESS_M / 2)}" '
               f'pos="0 0 {_f(HUB_THICKNESS_M / 2)}" {self.inertial("hub", rho)} rgba="0.85 0.85 0.8 1"/>' + self.visual("hub", HUB_THICKNESS_M / 2))
        return xml, hp

    # --- fingers ----------------------------------------------------------------------
    def finger(self, i: int, f: Finger, hp: dict, z_seat: float) -> str:
        n_f = len(self.d.fingers)
        cal = self.cal
        if self.passive_jaw or self.host:
            stroke = cal.host(self.host or "rq85", "stroke_m", 0.085)
            r = stroke / 2 if n_f > 1 else 0.0
        else:
            # the CAD's root centre radius (`hub.finger_radius`): spacing / 2 for two fingers,
            # the circumradius spacing / (2 sin(pi / n)) of the chord for three or more
            # (2026-11-04, docs/decisions/2026-11-04-stale-archive-reruns.md section 2)
            r = palm_finger_radius_m(n_f, hp)
        ang = 2 * math.pi * i / max(1, n_f)
        rp = self.params(f.root)
        splay = math.radians(float(hp.get("angle_deg", 0.0)) + float(rp.get("angle_deg", 0.0)))
        yaw = ang + math.pi
        base_h = float(rp.get("base_h_mm", 20)) / 1000
        # root box section: the CAD root's width and height (first segment's built proximal
        # face, 12 mm floor), local x the height (ventral +x), local y the width (hinge axis)
        root_w, root_h = root_section(f, self.reg)
        root_mat = str(rp.get("material", "petg"))
        tip_p = self.params(f.tip)
        seg_ps = segment_params(f, self.reg)   # the compiler's taper rule
        dims = [seg_dims(s.type, p, self.reg) for s, p in zip(f.segments, seg_ps)]

        # flexor routing
        tendon = f.tendons[0] if f.tendons else None
        offset = 0.003
        if tendon is not None:
            offset = float(self.params(tendon.route).get("offset_mm", 3)) / 1000
        arms = [max(0.001, H / 2 - offset) for (_, _, H) in dims]
        # one-piece runs (2026-11-04): bridged joints, and the chain part's mass split over its members
        bridges = one_piece_bridges(f, self.reg, cal.modulus_mpa("tpu95a"))
        x_hinge = [0.0] * len(dims)
        for j, e in bridges.items():
            if j != "tip":
                x_hinge[j] = dims[j][2] / 2 + float(e["axis_z_mm"]) / 1000
        if bridges:
            # the flexor runs at the CAD channel of each one-piece segment (not `offset` under the
            # flexion face), so the moment arm about the moved hinge is the CAD's `moment_arm_mm`;
            # the run's root joint (strip and tendon only) turns about segment 0's proximal apex,
            # where its end face stops touching the root's, with the law's stiffness and LOWER_DEG
            for j, c in one_piece_channels(f, self.reg).items():
                arms[j] = c["z_ch_mm"] / 1000
                if c["root_joint"]:
                    x_hinge[0] = c["z_apex_mm"] / 1000
        for run in effective.one_piece_runs(f, self.reg) if bridges else []:
            kg = self.masses.pop(f"f{i}_{run['name']}", None)
            if kg is None:
                continue
            vols = one_piece_member_volumes(f, self.reg, run)
            keys = [f"f{i}_seg{j}" for j in run["segments"]] + ([f"f{i}_tip"] if run["tip"] else [])
            for key, vol in zip(keys, vols, strict=True):
                self.masses[key] = self.masses.get(key, 0.0) + kg * vol / sum(vols)
        # finger parts without a body (return strip, loops, locks) spread over the segments by pitch
        spread_kg = self.masses.get(f"f{i}_spread", 0.0)
        spread = [spread_kg * L / sum(d_[0] for d_ in dims) for (L, _, _) in dims] if dims else []
        f_tendon, d_tendon = 0.0, 0.0
        # a `tpu_strip` flexor on a spool (2026-10-21, docs/decisions/2026-10-21-strip-tendon-mjcf.md):
        # (w, t) of the strip in m; the moment arm on the flat drum is r + t / 2 and the strip is
        # an elastic member between the spool and the finger (`_strip_flexor`)
        sflex = self.strip_flexor_section(tendon)
        if tendon is not None:
            ap = self.params(tendon.actuator)
            if tendon.actuator.type == "spool":
                sv = sv_spool = cal.servo(str(ap.get("servo", "xl330_m288")))
                rs = float(ap.get("spool_radius_mm", 10.0)) / 1000
                if sflex is not None:
                    rs += sflex[1] / 2   # the strip's centre line on the flat drum (SpoolCAD r_eff)
                f_tendon = sv.stall_torque_nm / rs
                d_tendon = f_tendon / (sv.no_load_speed_rad_s * rs)
            elif tendon.actuator.type == "coupler":
                # one servo and one spool for every coupled tendon, the pull shared equally
                # through the floating yoke (docs/decisions/2026-10-21-coupler-mjcf.md)
                n_c = max(1, len(effective.coupler_tendons(self.d)))
                sv = cal.servo(str(ap.get("servo", "xl330_m288")))
                rs = float(ap.get("spool_radius_mm", 10.0)) / 1000
                f_tendon = sv.stall_torque_nm / rs / n_c
                # the yoke moves at the spool's reel-in speed w0 r (numeric below); a strip input
                # keeps the moment arm r (the output to the round drum is the cord), and its strip
                # is the elastic member in series between the yoke and the finger (2026-11-04)
                d_tendon = f_tendon / (sv.no_load_speed_rad_s * rs)
            else:  # host_jaw pulls the tendon: force from the host's grip force
                f_tendon = cal.host(self.host or "rq85", "grip_force_max_n", 235.0)
        # tendon springs couple every joint they cross (stiffness k a_i a_j): the armature bound
        # takes the row sum k a_j sum(a) (Gershgorin), so omega dt <= 0.5 holds for the chain
        kp_spool = 0.0
        if tendon is not None and self.spool_mode == "position" and tendon.actuator.type == "spool":
            kp_spool = sv.kp_nm_per_rad / rs ** 2
        k_strip_est = 0.0
        if sflex is not None:
            # upper bound of the strip's E w t / L (L at least the straight run from the palm's
            # lower face to the anchor), for the armature bounds only; the spring takes the exact
            # path length (`_resolve_strip_flexors`)
            run = HUB_THICKNESS_M + base_h * 0.8 + sum(d_[0] for d_ in dims[: tendon.anchor_segment + 1])
            yoke_in = self.coupler_input_local(tendon, r)
            if yoke_in is not None:   # plus the lean from the palm hole down to the yoke input
                run += math.hypot(arms[0] - yoke_in[0], yoke_in[1] + HUB_THICKNESS_M)
            k_strip_est = cal.modulus_mpa("tpu95a") * 1e6 * sflex[0] * sflex[1] / max(run, 1e-3)
            # in series with the servo: the chain never sees more than the strip's stiffness
            kp_spool = max(kp_spool, k_strip_est) if self.spool_mode == "current" else min(kp_spool, k_strip_est)

        # antagonist: distributed bending stiffness and rest curl
        k_ant = [0.0] * len(dims)
        ref = [0.0] * len(dims)
        strip = None   # tension model: (stiffness N/m, slack length m, dorsal offsets m, pretension N, friction N)
        if f.antagonist is not None and f.antagonist.type == "return_strip":
            ap = self.params(f.antagonist)
            smat = str(ap.get("material", "tpu95a"))
            t = float(ap.get("thickness_mm", 3.5)) / 1000
            rest = math.radians(float(ap.get("rest_curl_deg", 0.0))) / max(1, len(dims))
            if self.strip_model == "bending":
                E = cal.antagonist_modulus_pa(smat)
                for j, (L, W, _) in enumerate(dims):
                    k_ant[j] = E * W * t ** 3 / 12 / max(L, 1e-3)
                    ref[j] = rest
            else:
                E = cal.modulus_mpa(smat) * 1e6
                xd = [-(H / 2 + t / 2) for (_, _, H) in dims]
                pts = [(0, xd[0], base_h * 0.5)]
                for j, (L, _, _) in enumerate(dims):
                    pts += [(j + 1, xd[j], STRIP_INSET * L), (j + 1, xd[j], (1 - STRIP_INSET) * L)]
                tl0 = float(tip_p.get("length_mm", 15.0)) / 1000
                pts.append((len(dims), xd[-1], dims[-1][0] + 0.5 * tl0))
                z_joint = [base_h] + [L for (L, _, _) in dims[:-1]]
                length = planar_path_length(pts, z_joint, [rest] * len(dims), x_hinge if bridges else None)
                k_s = E * STRIP_W_MM / 1000 * t / length
                pre = float(self.strip_pretension_n if self.strip_pretension_n is not None
                            else ap.get("pretension_n", 0.0))
                strip = (k_s, length - pre / k_s, xd, pre, cal.tendon_friction("tpu_strip"))

        locked_after = {lk.after for lk in f.locks}
        rho_root = cal.density(root_mat)
        jaw = ""
        if self.passive_jaw and n_f > 1:
            stroke = cal.host(self.host or "rq85", "stroke_m", 0.085)
            name = "jaw" if i == 0 else f"jaw_{i}"
            jaw = (f'<joint name="{name}" type="slide" axis="1 0 0" range="0 {_f(stroke / 2)}"{LIMIT} '
                   f'damping="5" armature="0.01"/>')
            if i > 0:
                self.parts.equalities.append(f'<joint joint1="{name}" joint2="jaw" polycoef="0 1 0 0 0"/>')
        pos = _v(r * math.cos(ang), r * math.sin(ang), z_seat)
        euler = _v(0.0, 0.0, yaw)
        # the root's sites stay on segment 0's lines (`arms[0]` ventral, `xd[0]` dorsal): the
        # printed chain aligns the flexion faces (`FingerRootCAD.pin_holes`), so the tendon runs
        # straight from the root into segment 0; equal to `root_h / 2 - offset` unless the root
        # is raised to ROOT_MIN_H_MM (2026-10-28 entry)
        x_s_root = arms[0]
        xml = (f'<body name="f{i}_root" pos="{pos}" euler="{euler}">' + jaw +
               f'<geom name="f{i}_root_geom" type="box" size="{_v(root_h / 2, root_w / 2, base_h / 2)}" '
               f'pos="0 0 {_f(base_h / 2)}" {self.inertial(f"f{i}_root", rho_root * _fill(rp, root_w, root_h, root_mat, f.root.params))} '
               f'friction="{_f(cal.segment_friction(root_mat))} 0.005 0.0001" rgba="0.85 0.85 0.8 1"/>'
               f'<site name="f{i}_s_root" pos="{_v(x_s_root, 0, base_h * 0.8)}" size="0.001"/>' + self.visual(f"f{i}_root", base_h / 2))
        yoke_in = self.coupler_input_local(tendon, r) if sflex is not None else None
        if sflex is not None:
            # the spool end of the strip: a reel slide at the palm's lower face, under the root's
            # channel; pulling it along -z stretches the strip (tension-only spring) up to the anchor.
            # On a coupler the strip ends at the yoke input (`coupler_input_local`) and passes the
            # palm hole (site `f{i}_s_hole`, the palm's lower face under the root's channel) on the way
            kp_reel = sv_spool.kp_nm_per_rad / rs ** 2 \
                if self.spool_mode == "position" and yoke_in is None else 0.0
            reel_pos = _v(x_s_root, 0, -HUB_THICKNESS_M) if yoke_in is None else _v(yoke_in[0], 0, yoke_in[1])
            if yoke_in is not None:
                xml += f'<site name="f{i}_s_hole" pos="{_v(x_s_root, 0, -HUB_THICKNESS_M)}" size="0.001"/>'
            xml += (f'<body name="f{i}_reel_body" pos="{reel_pos}">'
                    f'<joint name="f{i}_reel" type="slide" axis="0 0 -1" range="{_v(0.0, REEL_RANGE_M)}"{LIMIT} '
                    f'armature="{_f(ARMATURE_SAFETY * (k_strip_est + kp_reel) * TIMESTEP ** 2)}"/>'
                    + TINY_INERTIAL + f'<site name="f{i}_s_spool" pos="0 0 0" size="0.001"/></body>')
        if strip:
            xml += f'<site name="f{i}_r_root" pos="{_v(strip[2][0], 0, base_h * 0.5)}" size="0.001"/>'
        if splay:
            # splay is a fixed tilt of the chain about the hinge axis (negative opens outwards)
            xml += f'<frame euler="{_v(0.0, -splay, 0.0)}">'
        bodies = [f"f{i}_root"]
        depth = 1
        z = base_h
        for j, (s, p) in enumerate(zip(f.segments, seg_ps)):
            L, W, H = dims[j]
            mat = str(p.get("material", "tpu95a"))
            lo = math.radians(LOWER_DEG)
            hi = math.radians(_range_deg(p, s.type))
            body = f"f{i}_seg{j}"
            bodies.append(body)
            xml += f'<body name="{body}" pos="0 0 {_f(z)}">'
            if s.type == "rolling_contact":
                prev = (f.segments[j - 1].type, seg_ps[j - 1], f.segments[j - 1].params) if j else None
                key = joint_stiffness_key(s.type, p, j, locked_after)
                k_arm_extra = kp_spool * arms[j] * sum(arms)
                if strip:
                    k_arm_extra += strip[0] * abs(strip[2][j]) * sum(abs(x) for x in strip[2])
                rx, extra, z_end, opened = self.rolling(i, j, p, prev, key, (L, W, H), arms[j],
                                                        f_tendon, k_arm_extra, k_ant[j], ref[j],
                                                        strip[2][j] if strip else None, s.params,
                                                        spread[j])
                xml += rx
                bodies += extra
                depth += 1 + opened
                if strip and j == len(dims) - 1:
                    z_tip = z_end + 0.5 * float(tip_p.get("length_mm", 15.0)) / 1000
                    xml += f'<site name="f{i}_r_tip" pos="{_v(strip[2][j], 0, z_tip)}" size="0.001"/>'
                z = z_end
                continue
            if s.type == "dxl_joint":
                sv = cal.servo(str(p.get("servo", "xl330_m288")))
                bw, _, bd = sv.body_m
                W, H = max(W, bw), max(H, bd)
                rho = cal.density(mat)
                shell = SERVO_FRAME_FRACTION * L * W * H * rho   # printed frame around the servo
                if body in self.masses:   # the compiled frame parts
                    shell = self.masses[body] + spread[j]
                xml += (f'<joint name="f{i}_j{j}" type="hinge" axis="0 1 0" range="{_v(lo, hi)}"{LIMIT} '
                        f'armature="{_f(sv.armature_kgm2)}" damping="{_f(sv.back_emf_damping)}"/>'
                        f'<geom name="{body}_geom" type="box" size="{_v(H / 2, W / 2, L * 0.48)}" pos="0 0 {_f(L / 2)}" '
                        f'mass="{_f(sv.mass_kg + shell)}" friction="{_f(cal.segment_friction(mat))} 0.005 0.0001" '
                        f'rgba="0.15 0.15 0.15 1"/>')
                self.parts.actuators.append(
                    f'<position name="f{i}_dxl{j}" joint="f{i}_j{j}" kp="{_f(sv.kp_nm_per_rad)}" '
                    f'ctrlrange="{_v(lo, hi)}" forcerange="{_v(-sv.stall_torque_nm, sv.stall_torque_nm)}"/>')
            else:
                key = joint_stiffness_key(s.type, p, j, locked_after)
                k = cal.segment_stiffness(s.type, p, key, s.params) / 1000 + k_ant[j]   # law or table
                hinge_pos, ref_j = "", ref[j]
                if x_hinge[j] and j not in bridges:   # the root joint of a one-piece run
                    hinge_pos = f' pos="{_v(x_hinge[j], 0.0, 0.0)}"'
                if j in bridges:
                    # one-piece joint: the bridges in parallel with the law, about their axis,
                    # spring reference 0 (the printed straight pose), so the joint's one springref
                    # is the stiffness-weighted mean; extension stop at gap closure
                    k_b = float(bridges[j]["stiffness_nmm_per_rad"]) / 1000
                    ref_j = k * ref[j] / (k + k_b)
                    k += k_b
                    hinge_pos = f' pos="{_v(x_hinge[j], 0.0, 0.0)}"'
                    lo = -math.radians(float(bridges[j]["ext_stop_deg"]))
                k_arm = k + kp_spool * arms[j] * sum(arms)
                if strip:
                    k_arm += strip[0] * abs(strip[2][j]) * sum(abs(x) for x in strip[2])
                c = cal.joint_damping(s.type, mat) / 1000
                rho = cal.density(mat) * _fill(p, W, H, mat, s.params)
                springref = f' springref="{_f(ref_j)}"' if ref_j else ""
                xml += (f'<joint name="f{i}_j{j}" type="hinge"{hinge_pos} axis="0 1 0" range="{_v(lo, hi)}"{LIMIT} '
                        f'stiffness="{_f(k)}" damping="{_f(c)}" armature="{_f(_armature(cal, k_arm + f_tendon * arms[j]))}"{springref}/>'
                        f'<geom name="{body}_geom" type="box" size="{_v(H / 2, W / 2, L * 0.48)}" pos="0 0 {_f(L / 2)}" '
                        f'{self.inertial(body, rho, spread[j])} friction="{_f(cal.segment_friction(mat))} 0.005 0.0001" '
                        f'rgba="0.95 0.55 0.2 1"/>')
            xml += (f'<site name="f{i}_s{j}p" pos="{_v(arms[j], 0, 0.2 * L)}" size="0.001"/>'
                    f'<site name="f{i}_s{j}" pos="{_v(arms[j], 0, 0.8 * L)}" size="0.001"/>' + self.visual(body, L / 2))
            if strip:
                xml += (f'<site name="f{i}_r{j}p" pos="{_v(strip[2][j], 0, STRIP_INSET * L)}" size="0.001"/>'
                        f'<site name="f{i}_r{j}d" pos="{_v(strip[2][j], 0, (1 - STRIP_INSET) * L)}" size="0.001"/>')
                if j == len(dims) - 1:   # the distal anchor, on the tip (welded to this segment)
                    z_tip = L + 0.5 * float(tip_p.get("length_mm", 15.0)) / 1000
                    xml += f'<site name="f{i}_r_tip" pos="{_v(strip[2][j], 0, z_tip)}" size="0.001"/>'
            depth += 1
            z = L
        # tip, welded to the last segment, on the last segment's distal section, the CAD tip's
        # (`effective.tip_section_mm`, 2026-10-26)
        W_last, H_last = (v / 1000 for v in effective.tip_section_mm(f, self.reg))
        tl = float(tip_p.get("length_mm", 15.0)) / 1000
        tmat = str(tip_p.get("material", "tpu95a"))
        if f.tip.type == "tip_nail_scoop":
            tip_xml, tip_bodies = self.nail_tip(i, tip_p, W_last, H_last, z, f.tip.params)
            xml += tip_xml
            bodies += tip_bodies
        elif f.tip.type == "tip_corner_scraper":
            tip_xml = self.corner_tip(i, tip_p, H_last, z, f.tip.params)
            xml += tip_xml
            bodies.append(f"f{i}_tip")
            if f'<body name="f{i}_tip_lip"' in tip_xml:   # form tooth: the crown on its neck
                bodies.append(f"f{i}_tip_lip")
        elif f.tip.type == "pad_miura" and self.miura_model == "panels":
            tip_xml, tip_bodies = self.miura_tip(i, tip_p, W_last, H_last, z, f.tip.params)
            xml += tip_xml
            bodies += tip_bodies
        else:
            xml += (f'<body name="f{i}_tip" pos="0 0 {_f(z)}">'
                    f'<geom name="f{i}_tip_geom" type="box" size="{_v(H_last / 2, W_last / 2, tl / 2)}" pos="0 0 {_f(tl / 2)}" '
                    f'{self.inertial(f"f{i}_tip", cal.density(tmat) * _fill(tip_p, W_last, H_last, tmat, f.tip.params))} '
                    f'friction="{_f(cal.pad_friction(f.tip.type, tip_p))} 0.005 0.0001" rgba="0.2 0.6 0.9 1"/>'
                    f'<site name="f{i}_tip" pos="0 0 {_f(tl)}" size="0.002"/>' + self.visual(f"f{i}_tip", tl / 2) + "</body>")
            bodies.append(f"f{i}_tip")
        xml += "</body>" * (depth - 1)
        if splay:
            xml += "</frame>"
        xml += "</body>"

        # contact excludes for every body pair inside the finger (the wedge sets the range)
        for a in range(len(bodies)):
            for b in range(a + 1, len(bodies)):
                self.parts.excludes.append(f'<exclude body1="{bodies[a]}" body2="{bodies[b]}"/>')

        # flexor tendon and its spool
        if tendon is not None:
            anchor = min(tendon.anchor_segment, len(f.segments) - 1)
            path = f'<site site="f{i}_s_root"/>' + "".join(
                f'<site site="f{i}_s{j}p"/><site site="f{i}_s{j}"/>' for j in range(anchor + 1))
            route = self.params(tendon.route)
            fric = cal.tendon_friction(str(route.get("tendon", "nylon_0_7")))
            spring, drive = "", f"f{i}_tendon"
            if sflex is not None:
                hole = f'<site site="f{i}_s_hole"/>' if tendon.actuator.type == "coupler" else ""
                path = f'<site site="f{i}_s_spool"/>' + hole + path
                spring = STRIP_SPRING_TOKEN.format(i=i)   # stiffness and slack length after the probe
                self.strip_flexors[i] = sflex
                drive = f"f{i}_drive"   # the actuator pulls the reel: drive length = -reel travel
                self.parts.tendons.append(f'<fixed name="{drive}"><joint joint="f{i}_reel" coef="-1"/></fixed>')
            self.parts.tendons.append(
                f'<spatial name="f{i}_tendon" width="0.0005" frictionloss="{_f(fric)}"{spring} '
                f'rgba="0.1 0.1 0.9 1">{path}</spatial>')
            # Current-mode spool: pull = F_max ctrl. The servo's speed limit is not modelled on
            # the tendon: a velocity term (tendon damping or actuator kv, d = F_max / (w0 r),
            # 0.5 to 15 kN s/m) diverged at 1 kHz in 20 % of random designs in every
            # integrator (implicitfast and implicit). The no-load reel-in speed w0 r is written as
            # the custom numeric `f{i}_act_speed_m_s` for the protocol's ctrl ramps (Task 20).
            if d_tendon:
                self.parts.numerics.append(
                    f'<numeric name="f{i}_act_speed_m_s" data="{_f(f_tendon / d_tendon)}"/>')
            if self.spool_mode == "position" and tendon.actuator.type == "spool":
                # rs, sv_spool: the spool's moment arm (r, or r + t / 2 for a strip) and servo
                # (above); a strip's drive length is minus the reel travel: ctrl in [-REEL_RANGE_M, 0]
                sv = sv_spool
                crange = _v(-REEL_RANGE_M, 0.0) if sflex is not None else "0 1"
                self.parts.actuators.append(
                    f'<position name="f{i}_act" tendon="{drive}" kp="{_f(sv.kp_nm_per_rad / rs ** 2)}" '
                    f'kv="{_f(sv.back_emf_damping / rs ** 2)}" ctrlrange="{crange}" forcerange="{_v(-f_tendon, 0.0)}"/>')
            else:
                self.parts.actuators.append(
                    f'<motor name="f{i}_act" tendon="{drive}" gear="{_f(-f_tendon)}" ctrlrange="0 1"/>')
        if strip:
            k_s, slack, _, _, fric = strip
            path = (f'<site site="f{i}_r_root"/>' + "".join(
                f'<site site="f{i}_r{j}p"/><site site="f{i}_r{j}d"/>' for j in range(len(dims))) +
                f'<site site="f{i}_r_tip"/>')
            self.parts.tendons.append(
                f'<spatial name="f{i}_strip" width="0.0008" stiffness="{_f(k_s)}" damping="{_f(STRIP_DAMPING_S * k_s)}" '
                f'springlength="{_v(0.0, slack)}" '
                f'frictionloss="{_f(fric)}" rgba="0.9 0.2 0.2 1">{path}</spatial>')
        return xml

    def rolling(self, i: int, j: int, p: dict, prev: tuple[str, dict, dict] | None, key: str,
                dims: tuple[float, float, float], arm: float, f_tendon: float, k_arm_extra: float,
                k_ant: float, ref: float, strip_x: float | None,
                explicit: dict | None = None, spread_kg: float = 0.0) -> tuple[str, list[str], float, int]:
        """Inside body `f{i}_seg{j}` (opened by the caller at the module's proximal face): one
        `rolling_contact` module from `RollingContactCAD.joint_model` (chain frame x along the
        finger, z = 0 on the flexion face; here body z along the finger, body x = chain z + H / 2).

        - Neighbour joint `f{i}_j{j}` at the proximal face: a hinge with the previous segment's
          range and stiffness (a vertebra's half-notch, a flexure's gap, ...); none after the
          finger root or another module (flat end faces abut: stiff in flexion).
        - `two_hinge` (exact): body `f{i}_seg{j}_c` (line of centres, no mass) on hinge
          `f{i}_j{j}_c1` at the proximal cam centre c1, body `f{i}_seg{j}_dist` on hinge
          `f{i}_j{j}_c2` at the distal cam centre c2 = c1 + (R1 + R2); equality q2 = (R1 / R2) q1,
          so the flexion theta = q1 + q2 and the distal cam rolls on the proximal one without
          slip; limit [-5 deg, range_deg] x R2 / (R1 + R2) on q1. The module's joint stiffness k
          (params.yaml table, no law yet) is split so that k1 q1^2 + k2 q2^2 = k theta^2:
          k1 = k2 = k / (s1^2 + s2^2), s1 = R2 / (R1 + R2), s2 = R1 / (R1 + R2); the return-strip
          bending term and rest curl the same way; damping the same split.
        - `single_hinge` (fallback): body `f{i}_seg{j}_dist` on hinge `f{i}_j{j}_c` on the
          contact line at mid-module, range [-5 deg, range_deg] (`single_hinge_error_mm` off at
          the stop).
        Geoms: `f{i}_seg{j}_geom` the proximal block (z 0 to L/2), `f{i}_seg{j}_dist_geom` the
        distal block; the tendon sites at 0.2 L and 0.8 L of the module as for any segment.
        Returns (xml, extra body names, z of the module's distal face in the innermost body,
        bodies opened beyond `f{i}_seg{j}`)."""
        from biogripper.compiler.cad.rolling import RollingContactCAD

        cal = self.cal
        L, W, H = dims
        jm = RollingContactCAD().joint_model({**p, "pitch_mm": L * 1000, "cam_d_mm": H * 1000})
        R1, R2 = jm["R1"] / 1000, jm["R2"] / 1000
        lo, hi = math.radians(-jm["ext_deg"]), math.radians(jm["range_deg"])
        rho = cal.density("petg") * _fill(p, W, H, "petg", explicit)   # PETG blocks
        fr = f'friction="{_f(cal.segment_friction("petg"))} 0.005 0.0001"'
        k = cal.segment_stiffness("rolling_contact", p, key) / 1000 + k_ant
        c = cal.joint_damping("rolling_contact", str(p.get("band_material", "tpu95a"))) / 1000
        xml = ""
        if prev is not None and prev[0] != "rolling_contact":
            pt, pp, pe = prev
            pk = "half_round_lock" if pp.get("joint") == "half_round_lock" else "default"
            kn = cal.segment_stiffness(pt, pp, pk, pe) / 1000
            cn = cal.joint_damping(pt, str(pp.get("material", "tpu95a"))) / 1000
            xml += (f'<joint name="f{i}_j{j}" type="hinge" axis="0 1 0" '
                    f'range="{_v(lo, math.radians(_range_deg(pp, pt)))}"{LIMIT} stiffness="{_f(kn)}" '
                    f'damping="{_f(cn)}" armature="{_f(_armature(cal, kn + k_arm_extra + f_tendon * arm))}"/>')
        xml += (f'<geom name="f{i}_seg{j}_geom" type="box" size="{_v(H / 2, W / 2, L * 0.24)}" pos="0 0 {_f(L / 4)}" '
                f'{self.inertial(f"f{i}_seg{j}", rho, spread_kg / 2)} {fr} rgba="0.95 0.55 0.2 1"/>'
                f'<site name="f{i}_s{j}p" pos="{_v(arm, 0, 0.2 * L)}" size="0.001"/>')
        if strip_x is not None:
            xml += f'<site name="f{i}_r{j}p" pos="{_v(strip_x, 0, STRIP_INSET * L)}" size="0.001"/>'
        if self.rolling_model == "single_hinge":
            pairs = [("c", L / 2, 1.0, lo, hi)]
        else:
            s1, s2 = R2 / (R1 + R2), R1 / (R1 + R2)
            pairs = [("c1", L / 2 - R1, s1, lo * s1, hi * s1), ("c2", R1 + R2, s2, lo * s2, hi * s2)]
            self.parts.equalities.append(
                f'<joint name="f{i}_j{j}_roll" joint1="f{i}_j{j}_c2" joint2="f{i}_j{j}_c1" '
                f'polycoef="0 {_f(R1 / R2)} 0 0 0"{ROLLING_EQ}/>')
        norm = sum(sh ** 2 for _, _, sh, _, _ in pairs)
        extra = []
        for n_, (tag, z_h, sh, a_lo, a_hi) in enumerate(pairs):
            name = f"f{i}_seg{j}_dist" if n_ == len(pairs) - 1 else f"f{i}_seg{j}_c"
            extra.append(name)
            kh, ch = k / norm, c / norm
            spref = f' springref="{_f(ref * sh)}"' if ref else ""
            # the coupled hinge carries no limit: the limit on q1 and the equality bound it
            lim = f' range="{_v(a_lo, a_hi)}"{LIMIT}' if n_ == 0 else ""
            xml += (f'<body name="{name}" pos="0 0 {_f(z_h)}">'
                    f'<joint name="f{i}_j{j}_{tag}" type="hinge" axis="0 1 0"{lim} stiffness="{_f(kh)}" '
                    f'damping="{_f(ch)}" armature="{_f(_armature(cal, kh + (k_arm_extra + f_tendon * arm) * sh))}"{spref}/>')
            if n_ < len(pairs) - 1:
                xml += TINY_INERTIAL
        z0 = 0.0 if self.rolling_model == "single_hinge" else -R2   # the contact line in the distal frame
        xml += (f'<geom name="f{i}_seg{j}_dist_geom" type="box" size="{_v(H / 2, W / 2, L * 0.24)}" '
                f'pos="0 0 {_f(z0 + L / 4)}" {self.inertial(f"f{i}_seg{j}_dist", rho, spread_kg / 2)} {fr} rgba="0.95 0.55 0.2 1"/>'
                f'<site name="f{i}_s{j}" pos="{_v(arm, 0, z0 + 0.3 * L)}" size="0.001"/>')
        if strip_x is not None:
            xml += f'<site name="f{i}_r{j}d" pos="{_v(strip_x, 0, z0 + (0.5 - STRIP_INSET) * L)}" size="0.001"/>'
        return xml, extra, z0 + L / 2, len(pairs)

    def nail_tip(self, i: int, tip_p: dict, W: float, H: float, z: float,
                 explicit: dict | None = None) -> tuple[str, list[str]]:
        """`tip_nail_scoop`: body `f{i}_tip` with the TPU pad as a box (`f{i}_tip_geom`) and the
        nail as a convex mesh of its side profile (`f{i}_tip_nail_geom`, the wedge exact), sized
        by `compiler/cad/nail_geometry.py` from the last segment's section (W, H in m). With
        `yield_deg` > 0 the nail sits in child body `f{i}_tip_nail` on hinge `f{i}_nail_yield`
        (axis y at the template's hinge, range [-stop, 0]: the edge turns to the dorsal side
        only, 0 is the rigid stop) with the side-web beam law (params.yaml
        `joint_stiffness_law.tip_nail_scoop`). Site `f{i}_tip` at the edge."""
        from biogripper.compiler.cad.nail_geometry import (
            hinge_stiffness_nmm,
            nail_profile,
            nail_scoop_geometry,
        )

        cal = self.cal
        g = nail_scoop_geometry({**tip_p, "width_mm": W * 1000, "height_mm": H * 1000})
        mm = 1e-3
        L, Lp, Wp, Hh = g["L"] * mm, (g["x_p"] - g["x0"]) * mm, g["Wp"] * mm, g["H"] * mm
        nmat = str(tip_p.get("material", "petg"))
        h = g["hinge"]
        # hinge origin in the tip body frame: CAD X -> body z from the proximal face, CAD Z -> body x
        ox, oz = (h["z_h"] * mm, (h["x_c"] - g["x0"]) * mm) if h is not None else (0.0, 0.0)
        verts: list[float] = []
        for cx, cz in nail_profile(g):
            for y in (-g["nail_w"] / 2, g["nail_w"] / 2):
                verts += [cz * mm - ox, y * mm, (cx - g["x0"]) * mm - oz]
        mesh = f"f{i}_tip_nail_m"
        self.parts.assets.append(f'<mesh name="{mesh}" vertex="{_v(*verts)}"/>')
        nail = (f'<geom name="f{i}_tip_nail_geom" type="mesh" mesh="{mesh}" {self.inertial(f"f{i}_tip_nail", cal.density(nmat))} '
                f'friction="{_f(cal.segment_friction(nmat))} 0.005 0.0001" rgba="0.95 0.95 0.9 1"/>')
        x_edge = (g["z_t"] - g["edge"] / 2) * mm
        xml = (f'<body name="f{i}_tip" pos="0 0 {_f(z)}">'
               f'<geom name="f{i}_tip_geom" type="box" size="{_v(Hh / 2, Wp / 2, Lp / 2)}" pos="0 0 {_f(Lp / 2)}" '
               f'{self.inertial(f"f{i}_tip", cal.density("tpu95a") * _fill(tip_p, Wp, Hh, "tpu95a", explicit))} '
               f'friction="{_f(cal.pad_friction("tip_nail_scoop"))} 0.005 0.0001" rgba="0.2 0.6 0.9 1"/>'
               f'<site name="f{i}_tip" pos="{_v(x_edge, 0, L)}" size="0.002"/>' + self.visual(f"f{i}_tip", L / 2))
        if h is None:
            return xml + nail + self.visual(f"f{i}_tip_nail", L / 2) + "</body>", [f"f{i}_tip"]
        law = cal.stiffness_law("tip_nail_scoop") or {}
        factor = law.get("factor")
        factor = float(factor.get("value", 1.0)) if isinstance(factor, dict) else 1.0
        k = factor * hinge_stiffness_nmm(g, cal.modulus_mpa("tpu95a")) / 1000      # N m/rad
        stop = math.radians(h["stop_deg"])
        xml += (f'<body name="f{i}_tip_nail" pos="{_v(ox, 0, oz)}">'
                f'<joint name="f{i}_nail_yield" type="hinge" axis="0 1 0" range="{_v(-stop, 0.0)}"{LIMIT} '
                f'stiffness="{_f(k)}" damping="{_f(cal.joint_damping("tip_nail_scoop", "tpu95a") / 1000)}" '
                f'armature="{_f(_armature(cal, k))}"/>' + nail
                + self.visual(f"f{i}_tip_nail", L / 2 - oz, -ox) + "</body></body>")
        return xml, [f"f{i}_tip", f"f{i}_tip_nail"]

    def corner_tip(self, i: int, tip_p: dict, H: float, z: float, explicit: dict | None = None) -> str:
        """`tip_corner_scraper` (2026-10-26, docs/decisions/2026-10-26-tip-corner-scraper-bench.md):
        body `f{i}_tip` welded to the last segment as every tip, with two convex meshes of
        `TipCornerScraperCAD.profile()` extruded over `lip_width_mm` (the tip's own width, not the
        segment's), on the last segment's section H (m): `f{i}_tip_lip_geom` the lip (edge plane to
        s_b, nose and flanks) and `f{i}_tip_geom` the body behind it (shoulder and pin block).
        MuJoCo collides the convex hull of each; against a plane or a flat tile the hull's support
        equals the profile's, so the seat in a corner and the body-to-wall gap are those of
        `corner_gap` (the hull only fills the reflex corner at J and the block step). Friction
        `pad_friction.tip_corner_scraper` (TPU 95A; PETG takes `segment_friction.petg`,
        `CalibParams.pad_friction`). Mass: the density of the material times `_fill`, or the
        compiled part's mass split between the two meshes by profile area. Site `f{i}_tip` on
        the edge.

        `form: tooth` (2026-11-16, docs/decisions/2026-11-16-scraper-lip-hinge-sim.md): the crown
        is child body `f{i}_tip_lip` on hinge `f{i}_tip_neck` (`corner_tooth_tip`)."""
        from biogripper.compiler.cad.tips import TipCornerScraperCAD

        cal = self.cal
        cad = TipCornerScraperCAD()
        p = {**tip_p, "height_mm": H * 1000}
        ng = corner_neck(cad, p)
        if ng is not None:
            return self.corner_tooth_tip(i, tip_p, H, z, explicit, cad, p, ng)
        lip, body = corner_meshes(cad, p)
        g = cad.geometry(p)
        mm = 1e-3
        L, W = g["L"] * mm, g["W"] * mm
        mat = str(tip_p.get("material", "tpu95a"))
        rho = cal.density(mat) * _fill(tip_p, W, H, mat, explicit)
        a_lip, a_body = _poly_area(lip), _poly_area(body)
        if f"f{i}_tip" in self.masses:
            kg = self.masses[f"f{i}_tip"]
            inert = [f'mass="{_f(kg * a / (a_lip + a_body))}"' for a in (a_lip, a_body)]
        else:
            inert = [f'density="{_f(rho)}"'] * 2
        fr = f'friction="{_f(cal.pad_friction("tip_corner_scraper", tip_p))} 0.005 0.0001"'
        xml = f'<body name="f{i}_tip" pos="0 0 {_f(z)}">'
        for tag, poly, inertial, rgba in (("_lip", lip, inert[0], "0.95 0.95 0.9 1"), ("", body, inert[1], "0.2 0.6 0.9 1")):
            verts: list[float] = []
            for cx, cz in poly:   # CAD X (distal) -> body z from the proximal face, CAD Z -> body x
                for y in (-g["W"] / 2, g["W"] / 2):
                    verts += [cz * mm, y * mm, cx * mm + L / 2]
            mesh = f"f{i}_tip{tag}_m"
            self.parts.assets.append(f'<mesh name="{mesh}" vertex="{_v(*verts)}"/>')
            xml += (f'<geom name="f{i}_tip{tag}_geom" type="mesh" mesh="{mesh}" {inertial} {fr} rgba="{rgba}"/>')
        return (xml + f'<site name="f{i}_tip" pos="0 0 {_f(L)}" size="0.002"/>'
                + self.visual(f"f{i}_tip", L / 2) + "</body>")

    def corner_tooth_tip(self, i: int, tip_p: dict, H: float, z: float, explicit: dict | None,
                         cad, p: dict, ng: dict) -> str:
        """`tip_corner_scraper` with `form: tooth` (the catfish-tooth lip of 2026-11-14): body
        `f{i}_tip` holds the body mesh behind the keyhole centre x_k (`f{i}_tip_geom`); the crown
        is child body `f{i}_tip_lip` at the neck's hinge (`neck_geometry(p)["hinge"]`, CAD x, z)
        on hinge `f{i}_tip_neck`, axis y, with the lip mesh (`f{i}_tip_lip_geom`, edge to x_b) and
        the shoulder band x_b to x_k (`f{i}_tip_neck_geom`). Positive angle: the edge toward
        +x (CAD +Z, the flexion side), onto the stop; range [-CORNER_FREE_DEG, theta_stop_deg]
        (the limit is the stop; the free side bends to the dorsal side). Stiffness
        `CalibParams.corner_neck_stiffness` (params.yaml `joint_stiffness_law.tip_corner_scraper`,
        a beam prior until the neck_bend coupon), damping `joint_damping_nmm_s_per_rad` of the
        family (the `default` entry). Mass and friction as the wedge; the compiled part's mass
        split over the three meshes by profile area. Site `f{i}_tip` on the edge, on the crown.
        Bodies inside one tip do not collide (parent and child)."""
        from biogripper.compiler.cad.tips import NECK_KEY_MM

        cal = self.cal
        g = cad.geometry(p)
        mm = 1e-3
        L, W = g["L"] * mm, g["W"] * mm
        mat = str(tip_p.get("material", "tpu95a"))
        lip, band, body = corner_tooth_meshes(cad, p, ng)
        polys = {"_lip": lip, "_neck": band, "": body}
        areas = {k: _poly_area(v) for k, v in polys.items()}
        if f"f{i}_tip" in self.masses:
            kg = self.masses[f"f{i}_tip"]
            inert = {k: f'mass="{_f(kg * a / sum(areas.values()))}"' for k, a in areas.items()}
        else:
            rho = cal.density(mat) * _fill(tip_p, W, H, mat, explicit)
            inert = {k: f'density="{_f(rho)}"' for k in polys}
        fr = f'friction="{_f(cal.pad_friction("tip_corner_scraper", tip_p))} 0.005 0.0001"'
        hx, hz = ng["hinge"]   # CAD x, z (mm); body frame: x = CAD z, z = CAD x + L/2

        def geom(tag: str, ox: float, oz: float, rgba: str) -> str:
            """Mesh of `polys[tag]` in a body whose origin is (ox, 0, oz) m in the tip body frame."""
            verts: list[float] = []
            for cx, cz in polys[tag]:
                for y in (-g["W"] / 2, g["W"] / 2):
                    verts += [cz * mm - ox, y * mm, cx * mm + L / 2 - oz]
            mesh = f"f{i}_tip{tag}_m"
            self.parts.assets.append(f'<mesh name="{mesh}" vertex="{_v(*verts)}"/>')
            return f'<geom name="f{i}_tip{tag}_geom" type="mesh" mesh="{mesh}" {inert[tag]} {fr} rgba="{rgba}"/>'

        k = cal.corner_neck_stiffness(mat, g["W"], ng["neck"], NECK_KEY_MM) / 1000   # N m/rad
        c = cal.joint_damping("tip_corner_scraper", mat) / 1000
        stop = math.radians(ng["theta_stop_deg"])   # from the as-drawn pose (tooth_prebent too)
        ox, oz = hz * mm, (hx + g["L"] / 2) * mm   # the hinge in the tip body frame (m)
        ex, ez = g["L"] / 2, 0.0                   # the edge, CAD x, z (mm)
        if cad.prebend_deg(ng):
            ex, ez = cad.turn((ex, ez), (hx, hz), -cad.prebend_deg(ng))
        xml = (f'<body name="f{i}_tip" pos="0 0 {_f(z)}">' + geom("", 0.0, 0.0, "0.2 0.6 0.9 1")
               + self.visual(f"f{i}_tip", L / 2)
               + f'<body name="f{i}_tip_lip" pos="{_v(ox, 0, oz)}">'
               f'<joint name="f{i}_tip_neck" type="hinge" axis="0 1 0" '
               f'range="{_v(-math.radians(CORNER_FREE_DEG), stop)}"{LIMIT} stiffness="{_f(k)}" '
               f'damping="{_f(c)}" armature="{_f(_armature(cal, k))}"/>'
               + geom("_lip", ox, oz, "0.95 0.95 0.9 1") + geom("_neck", ox, oz, "0.95 0.95 0.9 1")
               + f'<site name="f{i}_tip" pos="{_v((ez - hz) * mm, 0, (ex - hx) * mm)}" size="0.002"/>'
               + "</body></body>")
        return xml

    def miura_tip(self, i: int, tip_p: dict, W: float, H: float, z: float,
                  explicit: dict | None = None) -> tuple[str, list[str]]:
        """`pad_miura` with `miura_model="panels"` (compiler/mjcf/miura.py): body `f{i}_tip` is
        the backing (H - panel_t thick, TPU), the anchor panel row is a geom on it and every other
        row a child body `f{i}_tip_row{k}` on hinge `f{i}_tip_crease{k}` (axis y, on the crease
        line at the backing's face, stiffness `miura.hinge_nmm`, range `miura.hinge_range`). Panels in
        the brick's material, friction `pad_friction.pad_miura`. Fewer than two rows: the box."""
        miura = _miura
        cal = self.cal
        rs = miura.rows(tip_p)
        tl = float(tip_p.get("length_mm", 36.0)) / 1000
        if not miura.rows_ok(rs):
            return self._box_tip(i, "pad_miura", tip_p, W, H, z, explicit), [f"f{i}_tip"]
        pt = float(tip_p.get("panel_t_mm", 2.4)) / 1000
        pmat = str(tip_p.get("material", "pla"))
        mu = cal.pad_friction("pad_miura", tip_p)
        k = miura.hinge_nmm(tip_p, W * 1000, cal.modulus_mpa("tpu95a"), miura.hinge_factor(cal)) / 1000   # N m/rad
        c = cal.joint_damping("pad_miura", "tpu95a") / 1000
        stops = miura.fold_stops(tip_p)
        x_face = H / 2 - pt          # backing face (body x); the panels stand pt proud of it
        rho_p = cal.density(pmat)

        def zc(x_mm: float) -> float:   # pad frame (mm, centred, +x distal) -> body z (m)
            return tl / 2 + x_mm / 1000

        def panel(name: str, r: tuple[float, float], origin: tuple[float, float]) -> str:
            a, b = r
            return (f'<geom name="{name}" type="box" size="{_v(pt / 2, W / 2, (b - a) / 2000)}" '
                    f'pos="{_v(x_face + pt / 2 - origin[0], 0, zc((a + b) / 2) - origin[1])}" density="{_f(rho_p)}" '
                    f'friction="{_f(mu)} 0.005 0.0001" rgba="0.95 0.9 0.6 1"/>')

        order = miura.chain(rs)
        a_row = order[0][0]
        xml = (f'<body name="f{i}_tip" pos="0 0 {_f(z)}">'
               f'<geom name="f{i}_tip_geom" type="box" size="{_v((H - pt) / 2, W / 2, tl / 2)}" pos="{_v(-pt / 2, 0, tl / 2)}" '
               f'{self.inertial(f"f{i}_tip", cal.density("tpu95a") * _fill(tip_p, W, H - pt, "tpu95a", explicit))} '
               f'friction="{_f(mu)} 0.005 0.0001" rgba="0.2 0.6 0.9 1"/>'
               + panel(f"f{i}_tip_row{a_row}_geom", rs[a_row], (0.0, 0.0))
               + f'<site name="f{i}_tip" pos="0 0 {_f(tl)}" size="0.002"/>' + self.visual(f"f{i}_tip", tl / 2))
        names = [f"f{i}_tip"]

        def side(ks: list[tuple[int, int | None, float]]) -> str:
            out, close = "", 0
            prev = (0.0, 0.0)
            for kk, _, xc in ks:
                o = (x_face, zc(xc))
                out += (f'<body name="f{i}_tip_row{kk}" pos="{_v(o[0] - prev[0], 0, o[1] - prev[1])}">'
                        f'<joint name="f{i}_tip_crease{kk}" type="hinge" axis="0 1 0" range="{_v(*miura.hinge_range(kk, a_row, stops))}"{LIMIT} '
                        f'stiffness="{_f(k)}" damping="{_f(c)}" armature="{_f(_armature(cal, k))}"/>'
                        + panel(f"f{i}_tip_row{kk}_geom", rs[kk], o))
                names.append(f"f{i}_tip_row{kk}")
                prev, close = o, close + 1
            return out + "</body>" * close

        xml += side([r for r in order[1:] if r[0] > a_row]) + side([r for r in order[1:] if r[0] < a_row])
        return xml + "</body>", names

    def _box_tip(self, i: int, ttype: str, tip_p: dict, W: float, H: float, z: float, explicit: dict | None) -> str:
        cal = self.cal
        tl = float(tip_p.get("length_mm", 15.0)) / 1000
        tmat = str(tip_p.get("material", "tpu95a"))
        return (f'<body name="f{i}_tip" pos="0 0 {_f(z)}">'
                f'<geom name="f{i}_tip_geom" type="box" size="{_v(H / 2, W / 2, tl / 2)}" pos="0 0 {_f(tl / 2)}" '
                f'{self.inertial(f"f{i}_tip", cal.density(tmat) * _fill(tip_p, W, H, tmat, explicit))} '
                f'friction="{_f(cal.pad_friction(ttype, tip_p))} 0.005 0.0001" rgba="0.2 0.6 0.9 1"/>'
                f'<site name="f{i}_tip" pos="0 0 {_f(tl)}" size="0.002"/>' + self.visual(f"f{i}_tip", tl / 2) + "</body>")

    def gripper(self) -> str:
        mount_xml, _ = self.mount()
        _, t_mount = MOUNT_DIMS_M.get(self.d.mount.type, (0.03, 0.008))
        self._wrist_mount_sites = ""
        wrist_open, z_hub, wdepth = self.wrist(t_mount)
        if wdepth:
            # the first wrist body sits on the mount face; on an arm flange MuJoCo's parent filter
            # keeps them apart, but a mount welded to the world (standalone, benches) has no
            # filter, and an axial slide compresses the wrist into the mount
            self.parts.excludes.append('<exclude body1="mount" body2="w_seg0"/>')
        hub_xml, hp = self.hub()
        hub_pos = z_hub if wdepth else t_mount
        fingers = "".join(self.finger(i, f, hp, HUB_THICKNESS_M) for i, f in enumerate(self.d.fingers))
        if self.passive_jaw:
            stroke = self.cal.host(self.host or "rq85", "stroke_m", 0.085)
            fmax = self.cal.host(self.host or "rq85", "grip_force_max_n", 235.0)
            kp = self.cal.host(self.host or "rq85", "jaw_kp_n_per_m", 2000.0)
            self.parts.actuators.append(
                f'<position name="jaw_act" joint="jaw" kp="{_f(kp)}" ctrlrange="0 {_f(stroke / 2)}" '
                f'forcerange="{_v(-fmax, fmax)}"/>')
        return ('<body name="mount">' + mount_xml + self._wrist_mount_sites + wrist_open +
                f'<body name="hub" pos="0 0 {_f(hub_pos)}">' + hub_xml + fingers + "</body>" +
                "</body>" * wdepth + "</body>")


def build_mjcf(d: Design, reg: dict[str, BrickSpec], cal: CalibParams, objects_xml: str = "", *,
               scene_xml: str = "", meshes: dict[str, str] | None = None,
               passive_jaw: bool | None = None, mount_pos: tuple[float, float, float] = (0.0, 0.0, 0.5),
               mount_quat: tuple[float, float, float, float] = (0.0, 1.0, 0.0, 0.0),
               strip_model: str = "bending", strip_pretension_n: float | None = None,
               spool_mode: str = "current", rolling_model: str = "two_hinge",
               part_masses: dict[str, float] | None = None, miura_model: str | None = None) -> str:
    """Standalone gripper model: the mount hangs at `mount_pos` with its +z pointing down
    (`mount_quat`), above a floor at z = 0. `scene_xml` (Task 19 fixtures and media) or the
    plan's older `objects_xml` is inserted in the worldbody. `meshes` maps body names
    (`mount`, `hub`, `w_seg{j}`, `f{i}_root`, `f{i}_seg{j}`, `f{i}_tip`) to STL paths.
    `passive_jaw=False` builds `rq85_finger` fingers without the jaw (the scene's Robotiq
    model drives them). `part_masses` (`body_masses` or `compile_masses`) gives the bodies the
    compiled parts' masses (module docstring, "Body masses")."""
    # strip_model, strip_pretension_n, spool_mode: see the module docstring (return strip as
    # bending stiffness or as a dorsal tension member; spool in current or position mode)
    # rolling_model: `rolling_contact` modules as two coupled hinges at the cam centres
    # (default) or one hinge on the contact line (module docstring)
    b = _Builder(d, reg, cal, meshes, passive_jaw, strip_model, strip_pretension_n, spool_mode, rolling_model,
                 part_masses)
    if miura_model is not None:   # pad_miura tips: "box" (default MIURA_MODEL) or "panels" (compiler/mjcf/miura.py)
        if miura_model not in _miura.MIURA_MODELS:
            raise ValueError(f"miura_model={miura_model!r}: one of {_miura.MIURA_MODELS}")
        b.miura_model = miura_model
    grip = b.gripper()
    grip = grip.replace('<body name="mount">',
                        f'<body name="mount" pos="{_v(*mount_pos)}" quat="{_v(*mount_quat)}">', 1)
    p = b.parts
    extra = scene_xml or objects_xml
    xml = f"""<mujoco model="{d.design_id}">
  <compiler angle="radian" autolimits="true"/>
  <option timestep="{TIMESTEP}" gravity="0 0 -9.81" integrator="implicitfast"/>
  <custom>{''.join(p.numerics)}</custom>
  <asset>{''.join(dict.fromkeys(p.assets))}</asset>
  <worldbody>
    <light name="top" pos="0 0 1.5" dir="0 0 -1"/>
    <geom name="floor" type="plane" size="1 1 0.1" rgba="0.8 0.8 0.8 1"/>
    {grip}
    {extra}
  </worldbody>
  <contact>{''.join(p.excludes)}</contact>
  <equality>{''.join(p.equalities)}</equality>
  <tendon>{''.join(p.tendons)}</tendon>
  <actuator>{''.join(p.actuators)}</actuator>
</mujoco>"""
    return _resolve_strip_flexors(xml, b.strip_flexors, cal)


def _resolve_strip_flexors(xml: str, flexors: dict[int, tuple[float, float]], cal: CalibParams) -> str:
    """Spring of every `tpu_strip` flexor (2026-10-21, docs/decisions/2026-10-21-strip-tendon-mjcf.md):
    L is the path length of `f{i}_tendon` from the reel site (the palm's lower face) to the
    anchor with every joint at 0 (one probe compile of the model without the springs), the
    axial stiffness E w t / L with E = `materials.tpu95a.modulus_mpa` (params.yaml), tension
    only (deadband [0, L]: slack below its straight length, no pretension), damping
    STRIP_DAMPING_S x k (numerical, as the return strip's). No-op without strip flexors, so a
    cord design's XML is the same string as before."""
    if not flexors:
        return xml
    import mujoco

    probe = xml
    for i in flexors:
        probe = probe.replace(STRIP_SPRING_TOKEN.format(i=i), "")
    m = mujoco.MjModel.from_xml_string(probe)
    data = mujoco.MjData(m)
    mujoco.mj_forward(m, data)
    E = cal.modulus_mpa("tpu95a") * 1e6
    for i, (w, t) in flexors.items():
        L = float(data.ten_length[mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_TENDON, f"f{i}_tendon")])
        k = strip_flexor_stiffness(E, w, t, L)
        xml = xml.replace(STRIP_SPRING_TOKEN.format(i=i),
                          f' stiffness="{_f(k)}" damping="{_f(STRIP_DAMPING_S * k)}" springlength="{_v(0.0, L)}"')
    return xml


def coupler_strip_springs(d: Design, reg: dict[str, BrickSpec], cal: CalibParams) -> dict[int, dict]:
    """The elastic strips of the design's coupler as the MJCF builds them (2026-11-04,
    docs/decisions/2026-11-04-stale-archive-reruns.md section 3): per coupled finger whose first
    tendon is a `tpu_strip`, the strip's axial stiffness `k_n_per_m` = E w t / L and its free
    length `L_m` from the yoke input through the palm hole to the anchor (every joint at 0), with
    the section `w_mm`, `t_mm`. Empty for a cord coupler or no coupler (no model is built)."""
    if not effective.coupler_tendons(d):
        return {}
    b = _Builder(d, reg, cal, None, None, "bending", None, "current", "two_hinge", None)
    # the builder models each finger's first tendon only
    fingers = [i for i, f in enumerate(d.fingers) if f.tendons and f.tendons[0].actuator.type == "coupler"
               and b.strip_flexor_section(f.tendons[0]) is not None]
    if not fingers:
        return {}
    import mujoco

    m = mujoco.MjModel.from_xml_string(build_mjcf(d, reg, cal))
    out = {}
    for i in fingers:
        t = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_TENDON, f"f{i}_tendon")
        w, th = b.strip_flexor_section(d.fingers[i].tendons[0])
        out[i] = {"k_n_per_m": float(m.tendon_stiffness[t]), "L_m": float(m.tendon_lengthspring[t, 1]),
                  "w_mm": round(w * 1000, 6), "t_mm": round(th * 1000, 6)}
    return out


def strip_flexor_stiffness(E_pa: float, w_m: float, t_m: float, L_m: float) -> float:
    """Axial stiffness E w t / L (N/m) of a strip of section w x t and length L."""
    return E_pa * w_m * t_m / max(L_m, 1e-6)


def meshes_from_dir(folder: str | pathlib.Path) -> dict[str, str]:
    """Map the STL files of a compile folder (`compiler/cad`: `mount.stl`, `hub.stl`,
    `wrist.stl`, `f0_root.stl`, `f0_seg03.stl`, `f0_tip.stl`) to body names (`f0_seg3`)."""
    out: dict[str, str] = {}
    for p in sorted(pathlib.Path(folder).glob("*.stl")):
        m = re.fullmatch(r"f(\d+)_seg(\d+)", p.stem)
        name = f"f{int(m.group(1))}_seg{int(m.group(2))}" if m else ("w_seg0" if p.stem == "wrist" else p.stem)
        out[name] = str(p.resolve())
    return out
