"""Validators (spec section 4.4): every check that runs on the design tree before compile.

1. interfaces on every edge; 2. tendon continuity and servo cable routes; 3. printability
contract per material (minimum wall, allowed material); 4. budgets: printed mass, total mass
with servos, build volume per part, return strip and finger length within the printable bed
(`bed_length_errors`), parts, heat-set inserts; 5. finger length and opening;
6. library membership (status, and the frozen `library-v1` set when given); 7. reachability
on the UR5e on its platform (`reach=True`); 8. payload.

Masses, part boxes, the TCP offset and the opening are estimates from parameters alone (no
CAD): they are coarse on purpose and the DfM critic and the compiler check the real parts.
"""

from __future__ import annotations

import functools
import itertools
import math
import pathlib
from dataclasses import asdict, dataclass, field

from .bricks import (
    BrickSpec,
    check_params,
    passive_wrist_depth_mm,
    with_defaults,
    wrist_kind,
)
from .effective import (
    box_area_mm2,
    brick_contexts,
    coupler_tendons,
    fill_fraction,
    insert_count,
    part_count,
    segment_context,
)
from .schema import Brick, Design, Finger

USABLE = {"available", "printed_ok"}
# Parameters whose absence selects a legacy shape kept only so that old design_ids keep their
# geometry (2026-11-14, docs/decisions/2026-11-14-tip-corner-scraper-catfish-lip.md): a design
# a Qwen worker or the team wrote (`LEGACY_ERROR_AGENTS`, who may leave a key out) must set them;
# any other design without them gets a warning (the samplers always write them; the per-brick
# bench re-scores the old archive with provenance map_elites). (brick, parameter) -> the value
# the search offers.
LEGACY_ABSENT = {("tip_corner_scraper", "form"): "tooth"}
LEGACY_ERROR_AGENTS = {"team", "workers"}
FINGER_MOUNTS = {"rq85_finger", "dg2f_tip"}
PASSIVE_OK = {"fin_ray", "flexure"}
SERVO_SEGMENTS = {"dxl_joint"}
DENSITY = {"tpu95a": 1.21e-3, "petg": 1.27e-3, "pla": 1.24e-3}  # g per mm3
TENDON_MIN_CHANNEL = {"nylon_0_7": 1.0, "tpu_strip": 4.0}  # mm
# a 4 mm round channel passes a 3.3 x 1.5 mm strip (`effective.strip_section_mm`, 2026-10-21)
COUPLER_TENDONS = ("nylon_0_7", "tpu_strip")  # one kind per coupler (2026-11-04, coupler-strip-tendons)
# Segment families whose tendon is their own string through a hole of `string_mm` + 0.3 mm,
# not the route's channel: a tpu_strip cannot thread them, and the jamming the brick models
# needs a thin inextensible string (2026-10-21, docs/decisions/2026-10-21-strip-on-bead-chain.md)
STRIP_FORBIDDEN = {"jamming_string"}

# Servo masses (g); a brick's own `mass_servo_g` wins. spool.yaml carries none yet.
SERVO_MASS_G = {"xl330_m288": 18.0, "xc330_m288": 23.0, "xm430_w350": 82.0, "ax12a": 54.6}
# Servo body width x height (mm) as the section of a dxl_joint segment; placeholder until the
# cad-engineer's template (Task 16) exposes its envelope.
SERVO_BODY_MM = {"xl330_m288": (20.0, 34.0), "xc330_m288": (20.0, 34.0), "xm430_w350": (28.5, 46.5),
                 "ax12a": (32.0, 50.0)}
INSERT_MASS_G = 0.3  # M3 x 4 mm brass heat-set insert; same value as compiler/cad/base.py (2026-10-14)

PRINTED_MASS_MAX_G = 400.0
TOTAL_MASS_MAX_G = 1000.0
UR5E_PAYLOAD_G = 5000.0
HEAVIEST_TARGET_G = 90.0  # I3, 250 mL reagent bottle (spec section 6.1)
MAX_PARTS, MAX_INSERTS = 60, 24
FINGER_LENGTH_MM = (60.0, 180.0)
MIN_OPENING_MM = 95.0  # 90 mm petri dish plus margin, for iso50/rm49 designs
# H2D build volume (mm), single-nozzle envelope of the dual-nozzle machine. Placeholder: Task 13
# replaces it with the value read from the machine profile in hardware/print-profiles/materials.yaml.
BUILD_VOLUME_MM = (300.0, 320.0, 325.0)

# TCP offset estimate (mm along the flange normal), placeholders until the compiler reports them.
MOUNT_DEPTH_MM = {"iso50": 12.0, "rm49": 12.0, "rq85_finger": 150.0, "dg2f_tip": 150.0}
HUB_DEPTH_MM = 20.0


@dataclass
class ValidationReport:
    ok: bool
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    mass_estimate_g: float = 0.0  # printed mass
    mass_total_g: float = 0.0  # printed + servos + inserts
    part_count: int = 0
    insert_count: int = 0
    tcp_offset_mm: float = 0.0
    opening_mm: float | None = None

    def to_dict(self) -> dict:
        return asdict(self)


# ---------------------------------------------------------------- geometry estimates


def segment_section_mm(kind: str, p: dict) -> tuple[float, float]:
    """(width, height) of a segment's cross-section from its parameters alone."""
    if kind == "vertebra":
        return float(p.get("width_mm", 18.0)), float(p.get("height_mm", 20.0))
    if kind == "flexure":
        return float(p.get("width_mm", 16.0)), float(p.get("width_mm", 16.0))
    if kind == "fin_ray":
        return float(p.get("base_mm", 25.0)), float(p.get("base_mm", 25.0))
    if kind == "jamming_string":
        return float(p.get("bead_mm", 8.0)), float(p.get("bead_mm", 8.0))
    if kind == "log_spiral":
        return float(p.get("start_mm", 18.0)), float(p.get("start_mm", 18.0))
    if kind == "dxl_joint":
        return SERVO_BODY_MM.get(str(p.get("servo", "xl330_m288")), (20.0, 34.0))
    w = float(p.get("width_mm", p.get("side_mm", 15.0)))
    return w, float(p.get("height_mm", w))


def finger_params(f: Finger, reg: dict[str, BrickSpec]) -> list[dict]:
    return [with_defaults(s, reg[s.type]) if s.type in reg else dict(s.params) for s in f.segments]


def finger_length_mm(f: Finger, reg: dict[str, BrickSpec]) -> float:
    """The chain's length as the compiler lays it out: each segment's effective length
    (`chain_lengths_mm`: a jamming_string segment is `bead_count * pitch_mm`, a fin_ray its
    `length_mm`), not the sum of `pitch_mm` (fixed 2026-10-20, an eight-bead segment counted
    9 mm instead of 72; docs/decisions/2026-10-20-parameter-ranges.md)."""
    return float(sum(chain_lengths_mm(f, reg)))


def _tip_length_mm(tip: Brick, reg) -> float:
    return float(with_defaults(tip, reg[tip.type]).get("length_mm", 10.0)) if tip.type in reg else 10.0


def _wrist_depth_mm(w: Brick, reg) -> float:
    p = with_defaults(w, reg[w.type]) if w.type in reg else dict(w.params)
    kind = wrist_kind(reg[w.type]) if w.type in reg else "tendon"
    if kind == "servo":
        return SERVO_BODY_MM.get(str(p.get("servo", "xl330_m288")), (20.0, 34.0))[1] + 10.0
    if kind == "passive":   # end disks included (`passive_wrist_depth_mm`)
        return passive_wrist_depth_mm(p)
    return float(p.get("segments", 2)) * float(p.get("pitch_mm", 10.0)) + 10.0


def tcp_offset_mm(d: Design, reg: dict[str, BrickSpec]) -> float:
    """Flange to fingertip along the flange normal (longest finger), estimate."""
    off = MOUNT_DEPTH_MM.get(d.mount.type, 12.0)
    if d.wrist is not None:
        off += _wrist_depth_mm(d.wrist, reg)
    if d.hub is not None:
        off += HUB_DEPTH_MM
    best = 0.0
    for f in d.fingers:
        root = with_defaults(f.root, reg["finger_root"]) if "finger_root" in reg else {}
        best = max(best, float(root.get("base_h_mm", 20.0)) + finger_length_mm(f, reg) + _tip_length_mm(f.tip, reg))
    return round(off + best, 1)


def opening_mm(d: Design, reg: dict[str, BrickSpec]) -> float | None:
    """Fingertip opening estimate for a hub design: spacing plus 0.6 of each finger's reach."""
    if d.hub is None:
        return None
    hp = with_defaults(d.hub, reg["palm"])
    return float(hp.get("spacing_mm", 40.0)) + 2 * 0.6 * min(finger_length_mm(f, reg) for f in d.fingers)


def _fill(p: dict, explicit: dict | None = None, volume_mm3: float | None = None,
          area_mm2: float | None = None) -> float:
    """Solid fraction the part prints at (`effective.fill_fraction`, shell from the area)."""
    return fill_fraction(str(p.get("material", "tpu95a")), explicit, volume_mm3=volume_mm3,
                         area_mm2=area_mm2)


def _density(p: dict, default: str = "tpu95a") -> float:
    return DENSITY.get(str(p.get("material", default)), DENSITY[default])


def segment_mass_g(kind: str, p: dict, explicit: dict | None = None) -> float:
    """Grams of a segment from its effective parameters `p`: its box (pitch x section) with
    the box's surface area for the shell; `explicit` (`Brick.params`) decides the infill
    (`_fill`)."""
    w, h = segment_section_mm(kind, p)
    pitch = float(p.get("pitch_mm", 8.0))
    vol = pitch * w * h
    if kind in SERVO_SEGMENTS:  # printed housing around the servo
        return vol * 0.15 * _density(p, "petg")
    return vol * _fill(p, explicit, vol, box_area_mm2(pitch, w, h)) * _density(p)


def _servo_mass(spec: BrickSpec | None, servo: str) -> float:
    table = (getattr(spec, "mass_servo_g", None) or {}) if spec is not None else {}
    return float(table.get(servo, SERVO_MASS_G.get(servo, 0.0)))


def _fits_build_volume(box: tuple[float, float, float]) -> bool:
    return all(a <= b for a, b in zip(sorted(box), sorted(BUILD_VOLUME_MM), strict=True))


# ---------------------------------------------------------------- bed length (validator 4)

MATERIALS_YAML = pathlib.Path(__file__).resolve().parents[2] / "hardware/print-profiles/materials.yaml"


@functools.cache
def bed_area_mm(material: str) -> tuple[float, float]:
    """(x, y) printable area in mm of the nozzle `material` prints on: the slicer's own
    `bed_limits` (`machine.nozzle_area_mm` in hardware/print-profiles/materials.yaml)."""
    from biogripper.compiler.slice.slice_sh import bed_limits

    return bed_limits(material, MATERIALS_YAML)[0]


def bed_diagonal_mm(material: str) -> float:
    return math.hypot(*bed_area_mm(material))


def chain_lengths_mm(f: Finger, reg: dict[str, BrickSpec]) -> list[float]:
    """Each segment's length along the finger as the compiler lays it out
    (`assemble.compile_design`): the template's `chain_length(p)` on the effective parameters
    when it has one (fin_ray: `length_mm`, jamming_string: `bead_count * pitch_mm`, dxl_joint:
    the servo housing's pitch), else `pitch_mm`."""
    out = []
    for s, p in zip(f.segments, segment_context(f, reg), strict=True):
        cad = _template(reg[s.type]) if s.type in reg else None
        length = float(p.get("pitch_mm", 0.0))
        if cad is not None and hasattr(cad, "chain_length"):
            try:
                length = float(cad.chain_length(p))
            except (ValueError, KeyError, TypeError):  # bad parameters, reported by check_params
                pass
        out.append(length)
    return out


def finger_extent_mm(f: Finger, reg: dict[str, BrickSpec]) -> tuple[float, float]:
    """(chain, total) in mm: the chain is the return strip's length (the compiler passes it as
    the strip's `length_mm`); the total adds the root block (`base_h_mm`) and the tip."""
    chain = sum(chain_lengths_mm(f, reg))
    root = with_defaults(f.root, reg[f.root.type]) if f.root.type in reg else dict(f.root.params)
    return chain, float(root.get("base_h_mm", 20.0)) + chain + _tip_length_mm(f.tip, reg)


def bed_length_errors(i: int, f: Finger, reg: dict[str, BrickSpec],
                      strip_mm: float | None = None) -> list[str]:
    """Validator 4, bed length (2026-10-14, after `2026-10-14-slice-oversize-parts.md`): the
    return strip must fit its nozzle's area at some turn (the slicer's `fits_area` with the
    6 mm strip width), and the finger's total length must stay within the bed diagonal of the
    nozzles its segments print on. `strip_mm`: the strip's compiled length (hole span plus the
    ends, `links.antagonist_context`) when known, else the chain length."""
    from biogripper.compiler.cad.tendon import STRIP_W_MM
    from biogripper.critics.dfm import fits_area

    out = []
    chain, total = finger_extent_mm(f, reg)
    if f.antagonist is not None and f.antagonist.type == "return_strip" and "return_strip" in reg:
        mat = str(with_defaults(f.antagonist, reg["return_strip"]).get("material", "tpu95a"))
        area = bed_area_mm(mat)
        length = chain if strip_mm is None else float(strip_mm)
        if not fits_area(length, STRIP_W_MM, area):
            out.append(f"finger {i}: return strip {length:.0f} x {STRIP_W_MM:g} mm does not fit the "
                       f"{area[0]:g} x {area[1]:g} mm {mat} nozzle area, not even on the diagonal")
    mats = {str(p.get("material", "tpu95a")) for p in finger_params(f, reg)} or {"tpu95a"}
    diag = min(bed_diagonal_mm(m) for m in mats)
    if total > diag:
        out.append(f"finger {i}: compiled length {total:.0f} mm (root, chain {chain:.0f} mm, tip) "
                   f"above the {diag:.0f} mm bed diagonal")
    return out


# ---------------------------------------------------------------- the validator


def validate(d: Design, reg: dict[str, BrickSpec], reach: bool = False, library: set[str] | None = None,
             poses: dict | None = None, platform_height_m: float | None = None,
             library_tag: str = "library-v1", geometry: bool = True) -> ValidationReport:
    r = ValidationReport(ok=True)
    E = r.errors

    # 6. library membership and status, for every brick in the tree
    seen: set[str] = set()
    # bricks are checked with the parameters the compiler builds them with (the palm with the
    # real finger count, root footprint and spool count; roots, segments, tips, wrist)
    ctx = brick_contexts(d, reg, antagonists=geometry)
    for where, b in _bricks(d):
        if b.type not in reg:
            E.append(f"{where}: unknown brick {b.type}")
            continue
        if b.type not in seen:
            seen.add(b.type)
            st = reg[b.type].status
            if st not in USABLE:
                E.append(f"{where}: {b.type} has status {st}")
            if library is not None and b.type not in library:
                E.append(f"{b.type} not in frozen library {library_tag}")
            E.extend(f"{where}: {e}" for e in orientation_errors(reg[b.type]))
        perrs = check_params(b, reg[b.type])
        E.extend(f"{where}: {e}" for e in perrs)
        for (bt, key), want in LEGACY_ABSENT.items():
            if b.type == bt and key not in b.params:
                msg = (f"{where}: {bt} without {key}: builds the legacy shape of the designs before "
                       f"2026-11-14, which the library no longer offers; set {key}: {want}")
                (E if d.provenance.agent in LEGACY_ERROR_AGENTS else r.warnings).append(msg)
        if geometry and not perrs:  # brick_geometry: the template's own feasibility check
            for e in brick_geometry(b, reg[b.type], ctx.get(id(b))):
                (r.warnings if _geometry_is_warning(e) else E).append(f"{where}: brick_geometry: {e}")
    if any(e.startswith(("mount: unknown", "hub: unknown")) for e in E):
        r.ok = False
        return r

    # 1. interfaces: mount -> [wrist] -> hub | root -> segments -> tip
    mount = reg.get(d.mount.type)
    if mount is not None and mount.family != "mount":
        E.append(f"mount: {d.mount.type} is not a mount brick")
    if d.mount.type in FINGER_MOUNTS:
        if d.hub is not None:
            E.append("finger mount cannot carry a hub")
        if d.wrist is not None:
            E.append("finger mount cannot carry a wrist")
    elif d.hub is None:
        E.append(f"mount {d.mount.type} needs a hub")
    # finger_count: a finger set on a host gripper puts one finger on each jaw (exactly 2); a
    # complete gripper has 2 or 3 fingers, and the palm's finger_count agrees with the list
    n_f = len(d.fingers)
    if d.mount.type in FINGER_MOUNTS and n_f != 2:
        E.append(f"finger_count: finger mount {d.mount.type} carries {n_f} fingers, needs 2 (one per host jaw)")
    elif d.mount.type not in FINGER_MOUNTS and n_f not in (2, 3):
        E.append(f"finger_count: complete gripper with {n_f} fingers, needs 2 or 3")
    if d.hub is not None and d.hub.type in reg:
        if reg[d.hub.type].family != "hub":
            E.append(f"hub: {d.hub.type} is not a hub brick")
        elif int(with_defaults(d.hub, reg[d.hub.type])["finger_count"]) != n_f:
            E.append(f"finger_count: palm finger_count differs from the {n_f} fingers listed")
    if d.wrist is not None and d.wrist.type in reg and reg[d.wrist.type].family != "wrist":
        E.append(f"wrist: {d.wrist.type} is not a wrist brick")
    chain = [("mount", d.mount)]
    if d.wrist is not None:
        chain.append(("wrist", d.wrist))
    chain.append(("hub", d.hub) if d.hub is not None else ("root", d.fingers[0].root))
    for (na, a), (nb, b) in itertools.pairwise(chain):
        if a.type in reg and b.type in reg:
            out, inn = reg[a.type].ports.get("mech_out"), reg[b.type].ports.get("mech_in")
            if out != inn:
                E.append(f"{na} {a.type} port {out} does not fit {nb} {b.type} port {inn}")
    # 2. servo cable of the wrist: straight to the mount harness
    if (d.wrist is not None and d.wrist.type in reg and wrist_kind(reg[d.wrist.type]) == "servo"
            and not reg[d.wrist.type].ports.get("cable_in")):
        E.append(f"wrist {d.wrist.type}: servo without cable_in port")

    printed = 0.0
    servo = 0.0
    # the compiler's rule (`effective`): spools carry no inserts, root inserts sit in the palm
    parts = part_count(d, reg)
    inserts = insert_count(d, reg)
    printed += 15.0 if d.mount.type not in FINGER_MOUNTS else 5.0 * len(d.fingers)
    if d.hub is not None:
        hp = with_defaults(d.hub, reg["palm"])
        dia = float(hp.get("diameter_mm", 74.0))
        printed += math.pi * (dia / 2) ** 2 * 8.0 * 0.45 * _density(hp, "pla")
        if not _fits_build_volume((dia, dia, HUB_DEPTH_MM)):
            E.append(f"hub: {dia:.0f} mm part outside the H2D build volume")
    if d.wrist is not None and d.wrist.type in reg:
        wp = with_defaults(d.wrist, reg[d.wrist.type])
        kind = wrist_kind(reg[d.wrist.type])
        if kind == "servo":
            servo += _servo_mass(reg[d.wrist.type], str(wp.get("servo", "xl330_m288")))
            printed += 15.0
        elif kind == "passive":  # two end disks and the compliant core, 63 mm flange footprint
            dia = float(wp.get("outer_d_mm", 63.0))
            printed += (math.pi * (dia / 2) ** 2 * passive_wrist_depth_mm(wp) * 0.15
                        * DENSITY.get(str(wp.get("material", "petg")), DENSITY["petg"]))
        else:
            n = int(wp.get("segments", 2))
            printed += n * float(wp.get("pitch_mm", 10.0)) * 30.0 * 30.0 * 0.45 * DENSITY["petg"]
            # the drive of the pair (2026-10-21, docs/decisions/2026-10-21-wrist-servo.md): its
            # servo and the drum on the horn (a round spool: flanges radius + 2 mm, 11.5 mm high)
            from biogripper.compiler.cad.wrist import drum_radius_mm

            model = str(wp.get("servo", "xl330_m288"))
            servo += _servo_mass(reg[d.wrist.type], model)
            printed += math.pi * (drum_radius_mm(model) + 2.0) ** 2 * 11.5 * 0.45 * DENSITY["pla"]

    for i, f in enumerate(d.fingers):
        sp = ctx.get(id(f.antagonist)) if f.antagonist is not None else None
        fp = _finger(i, f, d, reg, E, r.warnings, strip_mm=(sp or {}).get("length_mm"))
        printed += fp["printed"]
        servo += fp["servo"]
    # one coupler per design: one servo and one spool for every coupled tendon (the compiler
    # emits the first tendon's coupler; 2026-10-20-palm-fit.md)
    coupled = coupler_tendons(d)
    if coupled and "coupler" in reg:
        cp = with_defaults(coupled[0].actuator, reg["coupler"])
        servo += _servo_mass(reg["coupler"], str(cp.get("servo", "xl330_m288")))
        printed += 6.0
        if len(coupled) < 2:
            E.append("coupler: joins one tendon; use a spool")
        elif int(cp.get("inputs", len(coupled))) != len(coupled):
            E.append(f"coupler: inputs {cp.get('inputs')} but {len(coupled)} coupled tendons")
        if any(t.actuator.params != coupled[0].actuator.params for t in coupled[1:]):
            E.append("coupler: the coupled tendons name different coupler parameters")
        # one tendon kind per coupler (2026-11-04, docs/decisions/2026-11-04-coupler-strip-
        # tendons.md): nylon_0_7 cords or tpu_strip strips; the floating yoke gives every input
        # the same pull, so a strip beside a cord stretches 5.6 to 7.5 times as far and its
        # difference eats the yoke's tilt travel (equalise_mm) before the fingers close
        if "route" in reg:
            kinds = [str(with_defaults(t.route, reg["route"]).get("tendon", "nylon_0_7"))
                     for t in coupled]
            if any(k not in COUPLER_TENDONS for k in kinds):
                E.append(f"coupler: takes {' or '.join(COUPLER_TENDONS)} tendons, got "
                         f"{sorted(set(kinds) - set(COUPLER_TENDONS))}")
            elif len(set(kinds)) > 1:
                E.append("coupler: mixes tpu_strip and nylon_0_7 tendons; one kind per coupler "
                         "(a strip stretches 5.6 to 7.5 times as far as the cord at the yoke's "
                         "equal pull, past its tilt travel)")

    # 5. opening
    op = opening_mm(d, reg)
    r.opening_mm = None if op is None else round(op, 1)
    if op is not None and d.mount.type in {"iso50", "rm49"} and op < MIN_OPENING_MM:
        E.append(f"opening estimate {op:.0f} mm below {MIN_OPENING_MM:.0f} mm")

    # 4. budgets; 8. payload
    total = printed + servo + inserts * INSERT_MASS_G
    r.mass_estimate_g, r.mass_total_g = round(printed, 1), round(total, 1)
    r.part_count, r.insert_count = parts, inserts
    if printed > PRINTED_MASS_MAX_G:
        E.append(f"printed mass estimate {printed:.0f} g above {PRINTED_MASS_MAX_G:.0f} g")
    if total > TOTAL_MASS_MAX_G:
        E.append(f"total mass estimate {total:.0f} g above {TOTAL_MASS_MAX_G:.0f} g")
    if total + HEAVIEST_TARGET_G > UR5E_PAYLOAD_G:
        E.append(f"payload: total mass {total:.0f} g plus target {HEAVIEST_TARGET_G:.0f} g above the UR5e's {UR5E_PAYLOAD_G:.0f} g")
    if parts > MAX_PARTS:
        E.append(f"part count {parts} above {MAX_PARTS}")
    if inserts > MAX_INSERTS:
        E.append(f"insert count {inserts} above {MAX_INSERTS}")

    # 7. reachability
    r.tcp_offset_mm = tcp_offset_mm(d, reg)
    if reach:
        E.extend(reach_errors(r.tcp_offset_mm, poses, platform_height_m))

    r.ok = not E
    return r


_TEMPLATES: dict[str, object | None] = {}
_GEOMETRY_CACHE: dict[tuple, tuple[str, ...]] = {}


def _template(spec: BrickSpec):
    """The template instance of a brick, None when it has none (missing templates skipped)."""
    if spec.name not in _TEMPLATES:
        from biogripper.compiler.cad.base import (  # build123d import, lazy
            MissingTemplate,
            load_cad,
        )

        try:
            _TEMPLATES[spec.name] = load_cad(spec)
        except MissingTemplate:
            _TEMPLATES[spec.name] = None
    return _TEMPLATES[spec.name]


def orientation_errors(spec: BrickSpec) -> list[str]:
    """Validator `print_orientation` (2026-10-14): the brick's `printability.orientation` must
    be a key of the DfM critic's `ORIENT_UP`, so the slicer and the DfM critic never lay a part
    on a face nobody chose. Template `part_orientations` are checked by the compiler's DfM row."""
    from biogripper.critics.dfm import ORIENT_UP  # trimesh import, lazy

    key = (spec.printability or {}).get("orientation")
    if key is None or str(key) in ORIENT_UP:
        return []
    return [f"print_orientation: {spec.name} declares unknown orientation {key!r}"]


def _checker(spec: BrickSpec):
    """The template instance if its class has `check`, else None."""
    cad = _template(spec)
    return cad if callable(getattr(cad, "check", None)) else None


# Template check messages that are manufacturability caveats, not failures (decision
# 2026-10-14: the DfM critic and the calibration coupons settle them).
# "reduced to fit": a template built fewer or narrower features than asked (spines, rows, bands,
# the buckle ring tilt) and the brick still works (2026-10-19 template entries).
# "raised to", "pad grown to": the template built the root taller than a first segment under
# 12 mm (M3 screws) or a pocket pad larger than its last segment (taxel pocket); the part works.
# These two only show since the roots and tips are checked with the compiler's context
# (2026-10-20, docs/decisions/2026-10-20-parameter-ranges.md).
# "hinge moved distally": tip_nail_scoop moved its one-way hinge distally by the missing relief
# room; the hinge works (2026-10-20, docs/decisions/2026-10-20-nail-scoop-hinge-shift.md).
GEOMETRY_WARNINGS = ("pin wall reduced", "reduced to fit", "finger_root: raised to",
                     "pad grown to", "hinge moved distally")
# The palm has one XL330 bay; `PalmCAD.check` flags two or three spool tendons on it. Every
# palm design with spools has one per finger, and coupling them (P5 coupler) or a servo hub is
# open (Task 26, Remko). Until that decision this stays a warning; True makes it fail
# `validate` and `compile` alike.
SPOOL_BAY_IS_ERROR = False
SPOOL_BAY_MSG = "XL330 bay for"


def _geometry_is_warning(msg: str) -> bool:
    if SPOOL_BAY_MSG in msg:
        return not SPOOL_BAY_IS_ERROR
    return any(w in msg for w in GEOMETRY_WARNINGS)


def brick_geometry(b: Brick, spec: BrickSpec, params: dict | None = None) -> list[str]:
    """Validator `brick_geometry` (2026-10-14): parameters that build a solid but do not work
    (for example a vertebra whose tendon channel has no flexion moment arm) fail the design.
    Calls `check(params)` of the brick's template class when it has one; `params` are the
    compiler's effective parameters (`effective.brick_contexts`: a segment's taper, lock
    flags, channel), `with_defaults(...)` where none are given."""
    if not spec.cad:
        return []
    p = dict(params) if params is not None else with_defaults(b, spec)
    key = (spec.name, tuple(sorted((k, repr(v)) for k, v in p.items())))
    if key not in _GEOMETRY_CACHE:
        cad = _checker(spec)
        if cad is None:
            _GEOMETRY_CACHE[key] = ()
        else:
            try:
                _GEOMETRY_CACHE[key] = tuple(cad.check(p))
            except (ValueError, KeyError, TypeError, ZeroDivisionError) as e:  # cannot derive its geometry
                _GEOMETRY_CACHE[key] = (f"{spec.name}: template check raised {type(e).__name__}: {e}",)
    return list(_GEOMETRY_CACHE[key])


def _bricks(d: Design):
    yield "mount", d.mount
    if d.hub is not None:
        yield "hub", d.hub
    if d.wrist is not None:
        yield "wrist", d.wrist
    for i, f in enumerate(d.fingers):
        yield f"finger {i} root", f.root
        yield f"finger {i} taper", f.taper
        for k, s in enumerate(f.segments):
            yield f"finger {i} segment {k}", s
        for lk in f.locks:
            yield f"finger {i} lock", lk
        yield f"finger {i} tip", f.tip
        for t in f.tendons:
            yield f"finger {i} tendon actuator", t.actuator
            yield f"finger {i} tendon route", t.route
        if f.antagonist is not None:
            yield f"finger {i} antagonist", f.antagonist


def _finger(i: int, f: Finger, d: Design, reg, E: list[str], W: list[str],
            strip_mm: float | None = None) -> dict:
    out = {"printed": 0.0, "servo": 0.0}
    root = reg.get(f.root.type)
    if root is not None and root.family != "root":
        E.append(f"finger {i}: root {f.root.type} is not a root brick")
    # 1. interfaces along the chain
    prev_name, prev_out = f.root.type, root.ports.get("mech_out") if root else None
    for k, s in enumerate(f.segments):
        spec = reg.get(s.type)
        if spec is None:
            continue
        if spec.family != "segment":
            E.append(f"finger {i}: {s.type} is not a segment brick")
            continue
        if spec.ports.get("mech_in") != prev_out:
            E.append(f"finger {i}: segment {k} {s.type} port {spec.ports.get('mech_in')} does not fit {prev_name} port {prev_out}")
        prev_name, prev_out = s.type, spec.ports.get("mech_out")
    tip = reg.get(f.tip.type)
    if tip is not None:
        if tip.family != "tip":
            E.append(f"finger {i}: tip {f.tip.type} is not a tip brick")
        elif tip.ports.get("mech_in") != prev_out:
            E.append(f"finger {i}: tip {f.tip.type} port {tip.ports.get('mech_in')} does not fit {prev_name} port {prev_out}")
    for lk in f.locks:
        if lk.type in reg and reg[lk.type].family != "lock":
            E.append(f"finger {i}: {lk.type} is not a lock brick")
        if not (0 <= lk.after < len(f.segments) - 1):
            E.append(f"finger {i}: lock after segment {lk.after} out of range")

    # 3. printability, 4. per-part budgets
    ps = [with_defaults(s, reg[s.type]) if s.type in reg else dict(s.params) for s in f.segments]
    fams = [s.type for s in f.segments]
    for k, (s, p) in enumerate(zip(f.segments, ps, strict=True)):
        spec = reg.get(s.type)
        if spec is None or spec.family != "segment":
            continue
        mats = spec.printability.get("min_wall_mm", {})
        mat = p.get("material")
        if mat is not None and mats and mat not in mats:
            E.append(f"finger {i}: segment {k} {s.type} material {mat} has no printability contract")
        mw = mats.get(mat) if mat is not None else None
        if mw is not None and "wall_mm" in p and float(p["wall_mm"]) < mw:
            E.append(f"finger {i}: segment {k} {s.type}.wall_mm={p['wall_mm']} below {mw} for {mat}")
        out["printed"] += segment_mass_g(s.type, p, s.params)
        w, h = segment_section_mm(s.type, p)
        box = (float(p.get("length_mm", p.get("pitch_mm", 8.0))) if s.type == "fin_ray" else float(p.get("pitch_mm", 8.0)), w, h)
        if not _fits_build_volume(box):
            E.append(f"finger {i}: segment {k} {s.type} part {box} mm outside the H2D build volume")
        if s.type in SERVO_SEGMENTS:
            out["servo"] += _servo_mass(spec, str(p.get("servo", "xl330_m288")))
    if len(set(fams)) > 1:
        W.append(f"finger {i}: mixed segment families {sorted(set(fams))}")
    rp = with_defaults(f.root, reg["finger_root"]) if "finger_root" in reg else {}
    out["printed"] += float(rp.get("base_h_mm", 20.0)) * float(rp.get("base_w_mm", 18.0)) * 12.0 * 0.45 * _density(rp, "petg")
    out["printed"] += _tip_length_mm(f.tip, reg) * 15.0 * 6.0 * 0.6 * DENSITY["tpu95a"]
    length = finger_length_mm(f, reg)
    if f.antagonist is not None and f.antagonist.type in reg:
        if reg[f.antagonist.type].family != "antagonist":
            E.append(f"finger {i}: {f.antagonist.type} is not an antagonist brick")
        ap = with_defaults(f.antagonist, reg[f.antagonist.type])
        out["printed"] += float(ap.get("thickness_mm", 3.5)) * 10.0 * length * _density(ap)

    # 2. tendons and servo cables
    servo_idx = [k for k, t in enumerate(fams) if t in SERVO_SEGMENTS]
    for k in servo_idx:
        cin = reg[fams[k]].ports.get("cable_in") if fams[k] in reg else None
        if k == 0:
            continue  # the root carries the harness back to the mount
        prev = fams[k - 1]
        pout = reg[prev].ports.get("cable_out") if prev in reg else None
        if pout is None:
            E.append(f"finger {i}: segment {k} {fams[k]} cable_in {cin} meets segment {k - 1} {prev} without cable_out; the servo cable has no route to the mount")
        elif pout != cin:
            E.append(f"finger {i}: segment {k - 1} {prev} cable_out {pout} does not fit segment {k} {fams[k]} cable_in {cin}")
    if len(f.tendons) > 1:
        E.append(f"finger {i}: {len(f.tendons)} tendons, the grammar allows one tendon with one actuator per finger")
    for t in f.tendons:
        if t.actuator.type not in {"spool", "host_jaw", "coupler"}:
            E.append(f"finger {i}: tendon actuator {t.actuator.type} unknown")
        if t.actuator.type == "coupler" and d.hub is None:
            E.append(f"finger {i}: tendon actuator coupler needs a palm")
        if t.actuator.type == "host_jaw" and d.mount.type not in FINGER_MOUNTS:
            E.append(f"finger {i}: tendon actuator host_jaw needs a finger mount")
        if t.route.type != "route":
            E.append(f"finger {i}: tendon route {t.route.type} is not a route brick")
        if not (0 <= t.anchor_segment < len(f.segments)):
            E.append(f"finger {i}: tendon anchor {t.anchor_segment} out of range")
        if servo_idx and t.anchor_segment <= max(servo_idx):
            E.append(f"finger {i}: tendon anchored at segment {t.anchor_segment}, must be distal of the last dxl_joint ({max(servo_idx)})")
        if "route" in reg:
            rp2 = with_defaults(t.route, reg["route"])
            need = TENDON_MIN_CHANNEL.get(str(rp2.get("tendon", "nylon_0_7")), 1.0)
            if float(rp2.get("channel_mm", 1.5)) < need:
                E.append(f"finger {i}: tendon channel {rp2.get('channel_mm')} mm too small for {rp2.get('tendon')} (needs {need} mm)")
            bad = sorted(set(fams) & STRIP_FORBIDDEN)
            if rp2.get("tendon") == "tpu_strip" and bad:
                E.append(f"finger {i}: tendon tpu_strip cannot run through {', '.join(bad)} "
                         f"(the beads thread their own string of string_mm, a hole of string_mm "
                         f"+ 0.3 mm, and jam on a thin inextensible string); use route.tendon "
                         f"nylon_0_7")
        if t.actuator.type == "spool" and "spool" in reg:
            sp = with_defaults(t.actuator, reg["spool"])
            out["servo"] += _servo_mass(reg["spool"], str(sp.get("servo", "xl330_m288")))
            out["printed"] += 5.0
    if f.tendons and f.antagonist is None and not servo_idx:
        W.append(f"finger {i}: tendon without antagonist")
    if not f.tendons:
        all_servo = bool(fams) and set(fams) <= SERVO_SEGMENTS
        passive_ok = set(fams) <= PASSIVE_OK and d.mount.type in FINGER_MOUNTS
        if not (all_servo or passive_ok):
            E.append(f"finger {i}: passive finger (no tendon) allowed only for fin_ray or flexure on a finger mount, or an all-dxl_joint finger")

    # 5. length
    lo, hi = FINGER_LENGTH_MM
    if not (lo <= length <= hi):
        E.append(f"finger {i}: length {length:.0f} mm outside {lo:.0f} to {hi:.0f} mm")
    # 4. return strip and finger within the printable bed
    E.extend(bed_length_errors(i, f, reg, strip_mm))
    return out


# ---------------------------------------------------------------- reachability (validator 7)

# Placeholder until Task 20 fills the five approach poses of every pair: one over-the-top
# approach at the far edge of the workspace, TCP 0.70 m out and 0.43 m above the platform top,
# tool pointing down. On the UR5e it is reachable for TCP offsets up to about 200 mm.
PLACEHOLDER_POSES = {"fixed": [((0.70, 0.0, 0.75 + 0.43), (0.0, 0.0, -1.0))]}


def reach_errors(tcp_offset: float, poses: dict | None = None, platform_height_m: float | None = None) -> list[str]:
    """`poses` maps a pair id to a list of `(pos, approach)` tuples in the world frame (m)."""
    from biogripper.sim.ik import DEFAULT_PLATFORM_HEIGHT_M, Pose, reachable

    h = DEFAULT_PLATFORM_HEIGHT_M if platform_height_m is None else platform_height_m
    errs = []
    for pair, plist in (poses or PLACEHOLDER_POSES).items():
        flags = reachable(tcp_offset, [Pose(tuple(p), tuple(a)) for p, a in plist], platform_height_m=h)
        errs += [f"reach: pair {pair} pose {k} has no IK solution on the UR5e at platform height {h} m"
                 for k, ok in enumerate(flags) if not ok]
    return errs
