"""Rules the compiler and the validator share, so the two cannot drift.

The CAD compiler (`biogripper.compiler.cad.assemble`) builds parts from these rules and the
validator (`biogripper.grammar.validate`) budgets with them; neither keeps its own copy.
Pure Python, no CAD import. Decision `docs/decisions/2026-10-14-task-12-templates.md`.

- Taper (`segment_params`): segment j's pitch is its own `pitch_mm`; its section keys
  (`SECTION_KEYS`) are the YAML default times `taper.ratio ** j` unless the segment sets them
  explicitly, which wins. `log_spiral` scales its own section by its `index`, `dxl_joint` has
  the servo's envelope (`NO_TAPER`). The MJCF builder sizes its geoms from the same values
  (`section_mm`).
- Inserts (`insert_count`): the palm carries the mount pattern (4) and the two inserts of each
  finger root (the root pattern bolts the root on); without a hub the root's two sit in the
  finger mount; a wrist carries the mount pattern (4); a `wrist_cross_flexure` also two per
  blade-set foot unless its blades are TPU 95A (thread-forming screws in pilot holes);
  spools (on the servo horn), roots and `dxl_joint` carry none.
- Printed parts (`part_count`): one part per emitted brick, `parts_of` for the multi-part
  templates; servos and tendons are BOM items, not parts; an `intervertebral` lock is a
  feature of its segments and a `host_jaw` is never emitted. Bricks whose template is missing
  or pending a drawing still count (the compiler skips them; the budget stays honest). A finger
  with at least one pin-linked joint (`linked_joints`) adds one loop sheet (`f<i>_loops`).
- Infill (`print_infill_pct`, `fill_fraction`): the model follows the print. A part's infill is
  the design's explicit `infill_pct` (`Brick.params`, the value the slicer also gets), else its
  material profile's `sparse_infill_density` in hardware/print-profiles/materials.yaml (TPU 95A
  8 %), else the H2D system process default (15 %). A brick YAML default for `infill_pct` is not
  the print and is ignored. Compile masses, the validator, the MJCF densities and the brick
  benches read it (docs/decisions/2026-10-20-default-infill.md).
- Mass model (`fill_fraction` with `volume_mm3` and `area_mm2`, since 2026-10-20, fitted to
  617 sliced parts, docs/research/2026-10-20-mass-model.md): the shell is the part's surface
  area times `shell_mm` (the profile's wall loops at its layer height, deposited cross-section
  per loop (w - h) h + pi h^2 / 4 over h, times the fitted `SHELL_SCALE`), capped at the
  volume; the rest prints at the infill times the fitted `INFILL_SCALE` (sparse infill plus the
  internal solid infill under the skins), capped at solid. Without geometry, or with
  `rule="shell35"`, the old rule (a fixed 0.35 shell share) is returned.
"""

from __future__ import annotations

import functools
import itertools
import math
import pathlib
from typing import TYPE_CHECKING

import yaml

from .bricks import with_defaults, wrist_kind

if TYPE_CHECKING:  # pragma: no cover
    from .bricks import BrickSpec
    from .schema import Design, Finger

SECTION_KEYS = ("width_mm", "height_mm", "side_mm", "base_mm", "bead_mm")
NO_TAPER = {"log_spiral", "dxl_joint"}   # own section law, or a servo envelope
INSERTS = {"hub": 4, "per_root_in_hub": 2, "root_without_hub": 2, "spool": 0, "wrist": 4,
           "dxl_wrist": 4}
FEATURE_LOCKS = {"intervertebral"}   # lock families that are segment features, not parts
LOCK_FAMILY_SEGMENTS = {"vertebra"}  # templates that implement lock_in / lock_out
EMITTED_ACTUATORS = {"spool"}        # tendon actuators that are printed parts
# templates with `pin_holes(p)`: a joint between two of them gets two `link_loop`s, printed as
# one loop sheet per finger (docs/decisions/2026-10-16-chain-joint-links.md)
PIN_LINKED = {"finger_root", "vertebra", "pad_plain", "pad_scales", "pad_pocket", "pad_bristle",
              "pad_microspine", "pad_tread", "pad_core", "pad_miura", "rolling_contact",
              "tip_bistable", "tip_nail_scoop", "tip_corner_scraper"}   # corner scraper 2026-10-26


MATERIALS_YAML = pathlib.Path(__file__).resolve().parents[2] / "hardware/print-profiles/materials.yaml"
# sparse_infill_density of "0.20mm Standard @BBL H2D" (Bambu Studio 02.08.02.61, read
# 2026-10-20): what a material prints at when its profile does not override it
SYSTEM_INFILL_PCT = 15.0
SHELL_FRACTION = 0.35       # the old rule's solid share of a part (walls, top and bottom)
# process values of "0.20mm Standard @BBL H2D" (Bambu Studio 02.08.02.61, flattened 2026-10-20)
# that a material profile may override in materials.yaml
SYSTEM_PROCESS = {"layer_height": 0.2, "wall_loops": 2}
LINE_W_OUTER_MM = 0.42      # outer_wall_line_width of that process
LINE_W_INNER_MM = 0.45      # inner_wall_line_width
# fitted 2026-10-20 to the slicer's per-part extrusion (617 parts, log least squares,
# docs/research/2026-10-20-mass-model.md, scripts/mass_model_fit.py)
SHELL_SCALE = 0.794         # effective shell thickness over the deposited wall thickness
INFILL_SCALE = 1.655        # printed fill of the core over the sparse infill density
MASS_RULES = ("shell_area", "shell35")
MASS_RULE = "shell_area"    # "shell35": the fixed 0.35 share, kept for comparison


@functools.cache
def profile_infill_pct(material: str | None) -> float:
    """`sparse_infill_density` (percent) the material's profile in materials.yaml prints at:
    its `overrides.process` value, else the system process default (`SYSTEM_INFILL_PCT`)."""
    data = yaml.safe_load(MATERIALS_YAML.read_text()) or {}
    entry = data.get(str(material or "pla")) or {}
    v = ((entry.get("overrides") or {}).get("process") or {}).get("sparse_infill_density")
    return SYSTEM_INFILL_PCT if v is None else float(str(v).strip().rstrip("%"))


def print_infill_pct(material: str | None, explicit: dict | None = None) -> float:
    """The infill (percent) this part prints at: the design's explicit `infill_pct` (what
    `slicer_settings` sends), else the material profile's (`profile_infill_pct`)."""
    v = (explicit or {}).get("infill_pct")
    return float(v) if v is not None else profile_infill_pct(material)


@functools.cache
def profile_process(material: str | None) -> dict[str, float]:
    """`layer_height` (mm) and `wall_loops` the material's profile prints with: its
    `overrides.process` in materials.yaml, else the system process (`SYSTEM_PROCESS`)."""
    data = yaml.safe_load(MATERIALS_YAML.read_text()) or {}
    entry = data.get(str(material or "pla")) or {}
    proc = (entry.get("overrides") or {}).get("process") or {}
    return {k: float(proc.get(k, v)) for k, v in SYSTEM_PROCESS.items()}


def _loop_mm(w: float, h: float) -> float:
    """Deposited thickness of one wall loop of width `w` at layer height `h`: the slicer's
    flow cross-section (w - h) h + pi h^2 / 4, over h."""
    return (w - h) + math.pi * h / 4


def wall_mm(material: str | None, explicit: dict | None = None) -> float:
    """Deposited thickness (mm) of a part's walls: the outer loop plus the profile's inner
    loops (an explicit `wall_loops` wins, as it does in `slicer_settings`). TPU 95A profile
    (3 loops at 0.15 mm) 1.223 mm, PLA and PETG (2 at 0.2 mm) 0.784 mm."""
    proc = profile_process(material)
    n = (explicit or {}).get("wall_loops")
    n = proc["wall_loops"] if n is None else float(n)
    h = proc["layer_height"]
    return _loop_mm(LINE_W_OUTER_MM, h) + max(n - 1, 0.0) * _loop_mm(LINE_W_INNER_MM, h)


def shell_mm(material: str | None, explicit: dict | None = None) -> float:
    """Effective shell thickness (mm) of the mass model, `wall_mm` x `SHELL_SCALE`: TPU 95A
    profile 0.971 mm, PLA and PETG 0.622 mm."""
    return SHELL_SCALE * wall_mm(material, explicit)


def fill_fraction(material: str | None, explicit: dict | None = None, *,
                  volume_mm3: float | None = None, area_mm2: float | None = None,
                  rule: str | None = None) -> float:
    """Solid fraction of a printed part (mass = volume x density x this).

    With the part's `volume_mm3` and surface `area_mm2` (rule "shell_area", the default): shell
    share s = min(1, area x `shell_mm` / volume), core printed at min(1, `INFILL_SCALE` x
    infill), fraction s + (1 - s) x core. Without them, or with `rule="shell35"`: the old
    0.35 + 0.65 x infill."""
    rule = rule or MASS_RULE
    if rule not in MASS_RULES:
        raise ValueError(f"mass rule {rule!r}: one of {MASS_RULES}")
    infill = print_infill_pct(material, explicit) / 100.0
    if rule == "shell35" or not volume_mm3 or area_mm2 is None:
        return SHELL_FRACTION + (1 - SHELL_FRACTION) * infill
    s = min(1.0, float(area_mm2) * shell_mm(material, explicit) / float(volume_mm3))
    return s + (1 - s) * min(1.0, INFILL_SCALE * infill)


def box_area_mm2(length: float, width: float, height: float) -> float:
    """Surface area of a box: the area estimate where no solid is built (validator, MJCF,
    `b3_predicted`)."""
    return 2 * (length * width + length * height + width * height)


def web_fill_fraction(material: str | None, explicit: dict | None = None, *,
                      thickness_mm: float) -> float:
    """Solid fraction of a flat web of thickness `thickness_mm` (two faces, edges neglected):
    `fill_fraction` with area over volume 2 / thickness. The vertebra stiffness law reads it;
    a TPU 95A web up to 2 x 0.971 = 1.94 mm thick prints solid at any infill."""
    return fill_fraction(material, explicit, volume_mm3=float(thickness_mm), area_mm2=2.0)


def _eff(b, reg: dict) -> dict:
    return with_defaults(b, reg[b.type]) if b.type in reg else dict(b.params)


def segment_params(f: Finger, reg: dict[str, BrickSpec]) -> list[dict]:
    """Effective parameters of each segment of finger `f` (defaults, taper, explicit values)."""
    ratio = float(_eff(f.taper, reg).get("ratio", 1.0))
    out, spiral = [], 0
    for j, s in enumerate(f.segments):
        p = _eff(s, reg)
        if s.type not in NO_TAPER:
            for k in SECTION_KEYS:
                if k in p and k not in s.params:
                    p[k] = float(p[k]) * ratio ** j
        if s.type == "log_spiral":
            p.setdefault("index", spiral)
            spiral += 1
        out.append(p)
    return out


def segment_context(f: Finger, reg: dict[str, BrickSpec]) -> list[dict]:
    """The parameters each segment template of finger `f` gets from the compiler: the taper
    rule (`segment_params`), the route's `channel_mm` unless the segment sets it, the lock
    flags of a vertebra (`Lock(after=j)` of type `intervertebral`: boss `lock_out` on segment j,
    recess `lock_in` on j + 1, neither elsewhere, whatever `joint` says; the lock's
    `boss_r_mm` as `lock_r_mm`). The validator's
    `brick_geometry` checks segments with these, so a segment is checked as it is built."""
    route = f.tendons[0].route if f.tendons else None
    ch = float(_eff(route, reg).get("channel_mm", 1.5)) if route is not None else 1.5
    locks = {lk.after: lk for lk in f.locks if lk.type in FEATURE_LOCKS}
    sp = segment_params(f, reg)
    out = []
    for j, s in enumerate(f.segments):
        p = dict(sp[j])
        if "channel_mm" not in s.params:
            p["channel_mm"] = ch
        if s.type in LOCK_FAMILY_SEGMENTS:
            p["lock_out"] = j in locks
            p["lock_in"] = (j - 1) in locks
            lk = locks.get(j) or locks.get(j - 1)
            if lk is not None:
                lp = _eff(lk, reg)
                if "boss_r_mm" in lp:
                    p["lock_r_mm"] = float(lp["boss_r_mm"])
        if s.type == "vertebra" and str(p.get("chain") or "loops") == "one_piece":
            # printed in place with its neighbours: the lock boss keeps the print gap to the
            # next segment's flank (2026-11-03)
            p["lock_clearance_mm"] = ONE_PIECE_GAP_MM
        out.append(p)
    return out


def section_mm(p: dict) -> tuple[float | None, float | None]:
    """(width, height) in mm of a segment's section from its effective parameters, if it has
    one (`log_spiral`: `start_mm * ratio ** index`)."""
    w = p.get("width_mm", p.get("side_mm", p.get("bead_mm")))
    # rolling_contact: the module is as high as its proximal cam (cam_d_mm)
    h = p.get("height_mm", p.get("side_mm", p.get("base_mm", p.get("bead_mm", p.get("cam_d_mm")))))
    if "start_mm" in p:
        s = float(p["start_mm"]) * float(p.get("ratio", 0.88)) ** int(p.get("index", 0))
        w = w if w is not None else s
        h = h if h is not None else s
    return (None if w is None else float(w)), (None if h is None else float(h))


def parts_of(brick: str, p: dict) -> int:
    """Printed parts one brick emits, from its effective parameters (the template's `parts()`
    count; `tests/cad/test_assemble.py` pins the two together)."""
    if brick == "jamming_string":
        n = int(p.get("bead_count", 8))
        if str(p.get("collar") or "none") == "tpu":       # TPU collars between beads (2026-10-20)
            from biogripper.compiler.cad.jamming_string import JammingStringCAD

            if JammingStringCAD().dims(p)["collar"]:
                n += n - 1
        return n
    if brick == "ratchet":
        return 2                                         # strip and pawl
    if brick == "wrist":
        return int(p.get("segments", 2)) + 2             # ring, segments, plate
    if brick == "dxl_joint":
        return 4 if str(p.get("horn", "axial")) == "offset" else 2   # housing, fork (+ crank, link)
    if brick == "dxl_wrist":
        return 2                                         # housing, output
    if brick == "rolling_contact":
        return 3                                         # proximal and distal block, band sheet
    if brick == "tip_nail_scoop":
        return 2                                         # pad, nail
    if brick == "tip_bistable":                          # frame and leaf with a frame (2026-10-21)
        return 1 if str(p.get("frame") or "none") == "none" else 2
    if brick == "pad_miura":                             # TPU body and 2 panels per row (2026-10-21)
        from biogripper.compiler.cad.tips import MIURA_COLS, miura_rows

        return 1 + MIURA_COLS * miura_rows(p)["rows"]
    if brick == "wrist_cross_flexure":
        return 2 * int(p.get("axes", 2)) + 1             # axes + 1 disks, one blade set per axis
    if brick in ("wrist_waterbomb", "wrist_buckle_ring"):
        return 3                                         # mount disk, TPU ring, hub disk
    return 1


def wrist_drive_parts(brick: str, reg: dict[str, BrickSpec]) -> int:
    """Printed parts of a wrist's drive that the compiler emits beside the brick's own
    `parts()`: the drum (`wrist_drum`, a `spool` part) of a tendon wrist, since 2026-10-21
    (docs/decisions/2026-10-21-wrist-servo.md); its bay is placed at Task 26 and not counted."""
    return 1 if brick in reg and wrist_kind(reg[brick]) == "tendon" and "spool" in reg else 0


def wrist_inserts(brick: str, p: dict) -> int:
    """Heat-set inserts of a wrist brick: the mount pattern (4), plus for the cross-axis
    flexure two per blade-set foot (two feet per axis) unless the blades are TPU 95A."""
    n = INSERTS.get(brick, 4)
    if brick == "wrist_cross_flexure" and str(p.get("material", "petg")) != "tpu95a":
        n += 4 * int(p.get("axes", 2))
    return n


def insert_count(d: Design, reg: dict[str, BrickSpec], finger: int | None = None) -> int:
    """Heat-set inserts of design `d` (or of finger `finger` alone, as the compiler's
    single-finger build counts them)."""
    n = 0
    if finger is None:
        if d.wrist is not None:
            n += wrist_inserts(d.wrist.type, _eff(d.wrist, reg))
        if d.hub is not None:
            n += INSERTS["hub"]
    for i, f in enumerate(d.fingers):
        if finger is not None and i != finger:
            continue
        n += INSERTS["per_root_in_hub"] if d.hub is not None else INSERTS["root_without_hub"]
        n += sum(INSERTS["spool"] for t in f.tendons if t.actuator.type == "spool")
    return n


# One-piece vertebra chains (2026-11-03, docs/decisions/2026-11-03-vertebra-chain-integrity.md):
# a run of consecutive `vertebra` segments with `chain: one_piece` is one printed TPU part,
# neighbours joined by two side bridges at the joint axis (`VertebraCAD.one_piece`). The tip
# joins the run's part when the run ends at the last segment and the tip is one TPU body that
# prints on its side like the chain (`ONE_PIECE_TIPS`). The run's joint to the root (a hard part)
# gets no link loops: the return strip's yoke on the root pin and the tendon hold it.
ONE_PIECE_TIPS = {"pad_plain"}
ONE_PIECE_GAP_MM = 0.5   # print gap between neighbours of a one-piece chain (faces, lock boss)


def _is_one_piece(b, reg) -> bool:
    return b.type == "vertebra" and str(_eff(b, reg).get("chain") or "loops") == "one_piece"


def one_piece_runs(f: Finger, reg: dict[str, BrickSpec]) -> list[dict]:
    """The one-piece parts of finger `f`: [{"name": "chain<a>", "segments": [a, ..., b],
    "tip": bool}] for every run of consecutive one-piece vertebrae (empty for every finger
    before 2026-11-03)."""
    runs: list[dict] = []
    cur: dict | None = None
    for j, s in enumerate(f.segments):
        if _is_one_piece(s, reg):
            if cur is None:
                cur = {"name": f"chain{j:02d}", "segments": []}
                runs.append(cur)
            cur["segments"].append(j)
        else:
            cur = None
    for r in runs:
        r["tip"] = (r["segments"][-1] == len(f.segments) - 1 and f.tip.type in ONE_PIECE_TIPS
                    and str(_eff(f.tip, reg).get("material") or "tpu95a") == "tpu95a")
    return runs


def joint_kinds(f: Finger, reg: dict[str, BrickSpec] | None = None) -> list[str]:
    """Per joint of finger `f` (root, segments, tip in order): `loops` (two link loops, the
    2026-10-16 rule), `bridge` (inside a one-piece part), `strip` (the root joint of a one-piece
    run: return strip and tendon only) or `none` (a side without pin2 holes)."""
    chain = [f.root.type, *[s.type for s in f.segments], f.tip.type]
    piece: dict[int, str] = {}   # chain position -> one-piece part
    if reg is not None:
        for r in one_piece_runs(f, reg):
            for j in r["segments"]:
                piece[j + 1] = r["name"]
            if r["tip"]:
                piece[len(chain) - 1] = r["name"]
    out = []
    for a, (ta, tb) in enumerate(itertools.pairwise(chain)):
        if a in piece and piece.get(a) == piece.get(a + 1):
            out.append("bridge")
        elif a == 0 and (a + 1) in piece:
            out.append("strip")
        elif ta in PIN_LINKED and tb in PIN_LINKED:
            out.append("loops")
        else:
            out.append("none")
    return out


def linked_joints(f: Finger, reg: dict[str, BrickSpec] | None = None) -> int:
    """Joints of finger `f` (root, segments, tip in order) whose two sides both carry pin2
    holes the joint rule links (`PIN_LINKED`); each gets two link loops. With `reg`, the joints
    inside a one-piece chain and its root joint (`joint_kinds`) are not looped."""
    return sum(1 for k in joint_kinds(f, reg) if k == "loops")


def finger_part_count(f: Finger, reg: dict[str, BrickSpec]) -> int:
    """Printed parts of finger `f`: root, segments, printed locks, the tip at its own count
    (`parts_of`: pad_miura 1 + 2 rows, tip_nail_scoop 2, a framed tip_bistable 2), antagonist,
    spools and loop sheet. `part_count` sums it; `rules._fit_parts` holds a derived finger to
    its share of the part cap with it (2026-10-21, docs/decisions/2026-10-21-part-budget-per-tip.md)."""
    def eff(b) -> dict:
        return _eff(b, reg)

    runs = one_piece_runs(f, reg)                        # one part per one-piece run (2026-11-03)
    fused = {j for r in runs for j in r["segments"]}
    n = 1                                                # root
    n += sum(parts_of(s.type, eff(s)) for j, s in enumerate(f.segments) if j not in fused)
    n += len(runs)
    n += sum(parts_of(lk.type, eff(lk)) for lk in f.locks
             if lk.type not in FEATURE_LOCKS and lk.type in reg and reg[lk.type].cad)
    if not any(r["tip"] for r in runs):
        n += parts_of(f.tip.type, eff(f.tip))            # tip (pad and nail for tip_nail_scoop)
    if f.antagonist is not None:
        n += 1
    n += sum(1 for t in f.tendons if t.actuator.type in EMITTED_ACTUATORS)
    if linked_joints(f, reg) and "link_loop" in reg:
        n += 1                                           # loop sheet
    return n


def part_count(d: Design, reg: dict[str, BrickSpec], finger: int | None = None) -> int:
    """Printed parts of design `d` (or of finger `finger` with its root and spools)."""
    n = 0
    if finger is None:
        n += 1                                           # mount
        if d.wrist is not None:
            n += parts_of(d.wrist.type, _eff(d.wrist, reg))
            n += wrist_drive_parts(d.wrist.type, reg)
        if d.hub is not None:
            n += 1
    for i, f in enumerate(d.fingers):
        if finger is not None and i != finger:
            continue
        n += finger_part_count(f, reg)
    if finger is None and coupler_tendons(d):
        n += 2                                           # coupler yoke and its spool
    return n


TIP_DEFAULT_WH = (16.0, 10.0)     # tip section when the last segment has none


def tip_section_mm(f: Finger, reg: dict[str, BrickSpec]) -> tuple[float, float]:
    """(width, height) in mm the compiler gives finger `f`'s tip: the distal section of the
    last segment (2026-10-26, docs/decisions/2026-10-26-tip-height-on-flexures.md). A template
    with `distal_section(p)` reports it (flexure: height = width unless `height_mm` is passed;
    log_spiral: the built section, held at 6 mm; fin_ray: the ray's bounding section, its
    distal end being a 2 mm edge; dxl_joint: the fork's cross plate); the others are
    `section_mm` of the last segment's effective parameters (vertebra, rolling_contact,
    jamming_string). TIP_DEFAULT_WH without segments or a section. One rule
    for the compiler, the validator's tip context, the couplings (`rules._tip_section`), the
    readiness critic and the MJCF tip."""
    sp = segment_params(f, reg)
    if not sp:
        return TIP_DEFAULT_WH
    w, h = built_section_mm(f.segments[-1].type, sp[-1], reg)
    return float(w or TIP_DEFAULT_WH[0]), float(h or TIP_DEFAULT_WH[1])


def built_section_mm(kind: str, p: dict, reg: dict[str, BrickSpec]) -> tuple[float | None, float | None]:
    """(width, height) in mm of a segment of family `kind` as its template builds it, from its
    effective parameters `p` (`segment_params`): the template's `distal_section(p)` where it
    has one, else `section_mm(p)` (None where neither gives a value).

    For the four templates with `distal_section` (flexure, fin_ray, log_spiral, dxl_joint) the
    distal section is also the segment's bounding section across and dorso-ventrally, measured
    on the built parts on 2026-10-26 (docs/decisions/2026-10-26-finray-dxl-archive-rerun.md):
    flexure and log_spiral are prisms; fin_ray's `distal_section` is defined as the ray's
    bounding section `width_mm` x `base_mm`; dxl_joint's fork cross plate is wider than the
    housing (37 against 32.15 mm, XL330 axial) and as high. So one value serves the tip
    (`tip_section_mm`, the distal face) and the MJCF segment box (`build_mjcf.seg_dims`, the
    bounding section)."""
    if kind in reg and reg[kind].cad:
        from biogripper.compiler.cad.base import MissingTemplate, load_cad

        try:
            cad = load_cad(reg[kind])
        except MissingTemplate:
            cad = None
        if cad is not None and hasattr(cad, "distal_section"):
            w, h = cad.distal_section(p)
            return float(w), float(h)
    return section_mm(p)


def proximal_section_mm(kind: str, p: dict, reg: dict[str, BrickSpec]) -> tuple[float | None, float | None]:
    """(width, height) in mm of the proximal face of a segment of family `kind` as its template
    builds it, from its effective parameters `p` (`segment_params`): the face the root meets
    (2026-10-27, docs/decisions/2026-10-27-root-height-built-section.md). The template's
    `proximal_section(p)` where it has one (dxl_joint: the housing, narrower than the fork,
    as high), else `built_section_mm` (flexure and log_spiral are prisms; fin_ray's base block
    is `base_mm` high; vertebra, rolling_contact and jamming_string keep
    `section_mm`). `finger_context["seg_h"]` reads its height."""
    if kind in reg and reg[kind].cad:
        from biogripper.compiler.cad.base import MissingTemplate, load_cad

        try:
            cad = load_cad(reg[kind])
        except MissingTemplate:
            cad = None
        if cad is not None and hasattr(cad, "proximal_section"):
            w, h = cad.proximal_section(p)
            return float(w), float(h)
    return built_section_mm(kind, p, reg)


ROOT_DEFAULT_H = 20.0     # root height (and palm pocket depth) without a first-segment section


def first_segment_height_mm(f: Finger, reg: dict[str, BrickSpec],
                            sp: list[dict] | None = None) -> float | None:
    """Height in mm of the proximal face of finger `f`'s first segment as built
    (`proximal_section_mm`), None without segments or a section."""
    sp = segment_params(f, reg) if sp is None else sp
    if not sp:
        return None
    return proximal_section_mm(f.segments[0].type, sp[0], reg)[1]

# Section (width, thickness) in mm of the printed TPU strip tendon (`route.tendon: tpu_strip`):
# 6 x 1.5 mm as built in InstaGrasp (cards blk_printed_tpu_flat_belt_finger_tendon and
# blk_flat_printed_tpu_strap_tendon, docs/decisions/2026-10-15-promotions-batch-02.md). The
# route has no strip parameters; the spool's flat drum reads these through `spool_context`.
# Since 2026-10-21 (docs/decisions/2026-10-21-strip-in-round-channel.md) the strip's width
# follows the route's round channel (`strip_section_mm`); 6 mm is its upper bound and the
# spool template's standalone default.
TPU_STRIP_MM = (6.0, 1.5)
STRIP_PLAY_MM = 0.15      # radial play of the strip's corners in the round channel, per side
STRIP_W_STEP_MM = 0.1     # strip widths are cut down to 0.1 mm


def strip_section_mm(channel_mm: float) -> tuple[float, float]:
    """(width, thickness) of the `tpu_strip` tendon that passes a round route channel of
    `channel_mm` (2026-10-21, docs/decisions/2026-10-21-strip-in-round-channel.md): thickness
    TPU_STRIP_MM[1] (1.5 mm, the cards'), width the largest multiple of STRIP_W_STEP_MM whose
    section diagonal leaves STRIP_PLAY_MM to the channel wall each side,
    sqrt((channel - 2 play)^2 - t^2), at most TPU_STRIP_MM[0] (6 mm). The route's strip
    channels, 4 to 5 mm (`rules.ROUTE_CHANNEL_MM`, validator 2), give 3.3 to 4.4 mm; 0.0 when
    the channel cannot pass the thickness."""
    t = TPU_STRIP_MM[1]
    d = float(channel_mm) - 2 * STRIP_PLAY_MM
    w = math.sqrt(max(0.0, d * d - t * t))
    w = math.floor(w / STRIP_W_STEP_MM + 1e-9) * STRIP_W_STEP_MM
    return round(min(TPU_STRIP_MM[0], w), 2), t


def spool_context(route_params: dict) -> dict:
    """What the compiler gives a tendon's `spool` from its route (2026-10-21,
    docs/decisions/2026-10-21-spool-flat-pulley.md): the tendon kind, the pulley it needs
    (`flat` for a `tpu_strip`, else `round`) and, for the strip, its section
    (`strip_w_mm`, `strip_t_mm`: `strip_section_mm` of the route's channel, so the drum takes
    the strip that passes the segments' channels; the cards' 6 mm when the route gives no
    channel). A pulley the design sets explicitly wins (`with_context`); `SpoolCAD.check`
    rejects a pulley that does not suit the tendon."""
    kind = str(route_params.get("tendon") or "nylon_0_7")
    if kind == "tpu_strip":
        ch = route_params.get("channel_mm")
        w, t = strip_section_mm(float(ch)) if ch is not None else TPU_STRIP_MM
        return {"tendon": kind, "pulley": "flat", "strip_w_mm": w, "strip_t_mm": t}
    return {"tendon": kind, "pulley": "round"}


def with_context(b, reg: dict, extra: dict) -> dict:
    """Effective parameters of brick `b` with the compiler's context `extra`; a parameter the
    design sets explicitly wins over the context."""
    p = _eff(b, reg)
    for k, v in extra.items():
        if k not in b.params:
            p[k] = v
    return p


def finger_context(f: Finger, reg: dict[str, BrickSpec]) -> dict:
    """What the compiler reads from finger `f` before it emits anything: the first route's
    effective parameters and `channel_mm`, the segment parameters, the first segment's height
    (the root's height and the palm's pocket depth: the built proximal face,
    `first_segment_height_mm`, since 2026-10-27; ROOT_DEFAULT_H without one) and the root's
    width (`base_w_mm`)."""
    route = f.tendons[0].route if f.tendons else None
    rp = _eff(route, reg) if route is not None else {}
    sp = segment_params(f, reg)
    h0 = first_segment_height_mm(f, reg, sp)
    root_p = _eff(f.root, reg)
    return {"route": rp, "seg": sp, "ch": float(rp.get("channel_mm", 1.5)),
            "seg_h": float(h0) if h0 is not None else ROOT_DEFAULT_H,
            "root_w": float(root_p.get("base_w_mm", 18.0))}


def coupler_tendons(d: Design) -> list:
    """Tendons joined by the design's coupler (`coupler` actuator): one yoke, one spool and one
    servo for all of them (docs/decisions/2026-10-20-palm-fit.md, section 3)."""
    return [t for f in d.fingers for t in f.tendons if t.actuator.type == "coupler"]


def coupler_context(d: Design, reg: dict[str, BrickSpec]) -> dict:
    """What the compiler gives the design's coupler (the validator alike): `inputs`, the coupled
    tendon count; with a `tpu_strip` among them (2026-11-04,
    docs/decisions/2026-11-04-coupler-strip-tendons.md) also `input_tendons`, the kind per input
    in tendon order, and `input_strip_w_mm`, the strip width of each strip input from its
    route's channel (`strip_section_mm`, None for a cord). A cord-only coupler gets `inputs`
    alone, as before, so its yoke is unchanged."""
    coupled = coupler_tendons(d)
    out: dict = {"inputs": len(coupled)}
    kinds, ws = [], []
    for t in coupled:
        rp = _eff(t.route, reg) if t.route.type in reg else dict(t.route.params)
        kind = str(rp.get("tendon") or "nylon_0_7")
        kinds.append(kind)
        if kind == "tpu_strip":
            ch = rp.get("channel_mm")
            ws.append((strip_section_mm(float(ch)) if ch is not None else TPU_STRIP_MM)[0])
        else:
            ws.append(None)
    if "tpu_strip" in kinds:
        out["input_tendons"] = kinds
        out["input_strip_w_mm"] = ws
    return out


def spool_count(d: Design) -> int:
    """Servos in the palm's actuator bay: one per spool tendon, plus one for the coupler."""
    return (sum(1 for f in d.fingers for t in f.tendons if t.actuator.type == "spool")
            + (1 if coupler_tendons(d) else 0))


def hub_context(d: Design, reg: dict[str, BrickSpec]) -> dict:
    """The context the hub template gets from the design, in the compiler and the validator
    alike: the finger count, the number of spool tendons its bay carries and the root
    footprint (the deepest first segment, the widest root, the deepest tendon channel), and
    where the roots differ each root's depth and channel depth (the tendon holes). The
    wrist's tendon points (`wrist_tendon_pts`, from the wrist template) the compiler adds
    itself; no `check()` reads them."""
    ctx = [finger_context(f, reg) for f in d.fingers]
    out = {"finger_count": len(d.fingers), "spool_count": spool_count(d),
           "root_depth_mm": max([c["seg_h"] for c in ctx] or [20.0]),
           "root_width_mm": max([c["root_w"] for c in ctx] or [18.0]),
           "root_channel_depth_mm": 1.2 + max([c["ch"] for c in ctx] or [1.5]) / 2}
    # each root's own depth and channel depth (2026-11-04, cad-engineer: the palm hole goes under
    # the channel of the root as its inserts centre it in the pocket sized for the deepest,
    # docs/decisions/2026-11-04-palm-root-hole-alignment.md); palms whose roots differ only, so
    # palms with equal roots get the context, and the geometry, they had
    depths = [c["seg_h"] for c in ctx]
    chd = [1.2 + c["ch"] / 2 for c in ctx]
    if ctx and (any(h != out["root_depth_mm"] for h in depths)
                or any(c != out["root_channel_depth_mm"] for c in chd)):
        out["root_depths_mm"] = depths
        out["root_channel_depths_mm"] = chd
    holes = [strip_hole_mm(c["route"]) for c in ctx]
    if any(h is not None for h in holes):      # strip designs only: cord hubs as before
        out["root_tendon_hole_mm"] = [h for h in holes]
    return out


def strip_hole_mm(route_params: dict) -> float | None:
    """Palm tendon hole a `tpu_strip` route needs (2026-10-21,
    docs/decisions/2026-10-21-palm-strip-hole.md): the diagonal of the strip the compiler cuts
    for the route's channel (`strip_section_mm`, as the spool gets it) plus STRIP_PLAY_MM each
    side, up to 0.01 mm; None for a cord route (the palm keeps its 3.0 mm hole)."""
    if str(route_params.get("tendon") or "nylon_0_7") != "tpu_strip":
        return None
    ch = route_params.get("channel_mm")
    w, t = strip_section_mm(float(ch)) if ch is not None else TPU_STRIP_MM
    return math.ceil(round((math.hypot(w, t) + 2 * STRIP_PLAY_MM) * 100, 6)) / 100


def brick_contexts(d: Design, reg: dict[str, BrickSpec],
                   antagonists: bool = True) -> dict[int, dict]:
    """Per brick (keyed by `id(brick)`), the effective parameters the compiler builds it with
    where it adds design context: the hub (`hub_context`), the wrist (the hub diameter), each
    root (first segment height, route channel), each segment (`segment_context`), each tip
    (the last segment's distal section, `tip_section_mm`, and the route channel), each tendon's spool (`spool_context`: tendon kind,
    pulley, strip section, since 2026-10-21) and, with `antagonists`, each antagonist (the return
    strip's `length_mm`, `rise_mm` and `yoke_in_mm` from the chain's pin layout,
    `links.antagonist_context`, since 2026-10-20; this imports the CAD templates). The
    validator's `brick_geometry` checks these bricks with the same parameters."""
    out: dict[int, dict] = {}
    hub_d = None
    if d.hub is not None and d.hub.type in reg:
        out[id(d.hub)] = with_context(d.hub, reg, hub_context(d, reg))
        hub_d = float(out[id(d.hub)].get("diameter_mm", 74.0))
    if d.wrist is not None and d.wrist.type in reg:
        out[id(d.wrist)] = with_context(d.wrist, reg, {"hub_diameter_mm": hub_d or 74.0})
    coupled = coupler_tendons(d)
    if coupled and "coupler" in reg:
        cctx = coupler_context(d, reg)
        for t in coupled:
            out[id(t.actuator)] = with_context(t.actuator, reg, cctx)
    for f in d.fingers:
        c = finger_context(f, reg)
        if f.root.type in reg:
            out[id(f.root)] = with_context(f.root, reg, {"seg_height_mm": c["seg_h"],
                                                         "channel_mm": c["ch"]})
        for s, p in zip(f.segments, segment_context(f, reg), strict=True):
            out[id(s)] = p
        w, h = tip_section_mm(f, reg)
        if f.tip.type in reg:
            out[id(f.tip)] = with_context(f.tip, reg, {"width_mm": w, "height_mm": h,
                                                       "channel_mm": c["ch"]})
        for t in f.tendons:   # the spool's pulley follows the route's tendon (2026-10-21)
            if t.actuator.type == "spool" and "spool" in reg:
                rp = _eff(t.route, reg) if t.route.type in reg else dict(t.route.params)
                out[id(t.actuator)] = with_context(t.actuator, reg, spool_context(rp))
        if antagonists and f.antagonist is not None and f.antagonist.type in reg:
            # the strip's length, rise and yoke from the pin layout (`links.antagonist_context`,
            # the compiler's rule; template classes, no part is built)
            from biogripper.compiler.cad.links import antagonist_context

            out[id(f.antagonist)] = with_context(f.antagonist, reg,
                                                 antagonist_context(f, reg, out))
    return out
