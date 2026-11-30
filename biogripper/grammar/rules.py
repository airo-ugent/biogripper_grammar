"""Production rules (spec section 4.3): derivation, mutation and crossover over design trees.

`derive` samples a design top-down from a mount: Mount -> [Wrist] -> Hub -> Root^k -> Chain
-> Tip (k = 2 or 3), or Mount -> Root^2 for a finger set on a host gripper (one per jaw). Only bricks with
status `available` or `printed_ok` are used; segment and wrist bricks are read from the
registry (`family == "segment"`, `family == "wrist"`) at call time, so promoted bricks join
without a code change once their status is usable.

`mutate` and `crossover` are the operators of the MAP-Elites arm (spec section 6.5). Both
return a new design whose `provenance.parent` is the source's `design_id`. They act on
parameters and tree structure only, never on geometry code.

Derived and mutated designs are not guaranteed valid; the validators (Task 9) filter.
"""

from __future__ import annotations

import copy

import numpy as np

from .bricks import BrickSpec, with_defaults
from .schema import Brick, Design, Finger, Lock, Provenance, Tendon
from .validate import STRIP_FORBIDDEN, _geometry_is_warning, bed_length_errors

USABLE = {"available", "printed_ok"}
PASSIVE_ONLY = {"fin_ray", "flexure"}  # may run without a tendon on a finger mount
SERVO_SEGMENTS = {"dxl_joint"}  # D7: the servo is the actuator; no tendon, no antagonist
LOCKABLE = {"vertebra"}
FINGER_MOUNTS = {"rq85_finger", "dg2f_tip"}
MIN_SEGMENTS, MAX_SEGMENTS = 2, 14
SERVO_SEGMENT_COUNT = (2, 4)  # inclusive; a servo finger has few, long joints
TENDON_SEGMENT_COUNT = (4, 11)
LENGTH_TARGET_MM = (65.0, 170.0)  # inside the validator's 60 to 180 mm window


def usable(reg: dict[str, BrickSpec], name: str) -> bool:
    return name in reg and reg[name].status in USABLE


def segment_families(reg: dict[str, BrickSpec]) -> list[str]:
    return sorted(n for n, s in reg.items() if s.family == "segment" and s.status in USABLE)


def wrist_bricks(reg: dict[str, BrickSpec]) -> list[str]:
    """Usable bricks of family `wrist` (a `template` stub is not drawn until it is available)."""
    return sorted(n for n, s in reg.items() if s.family == "wrist" and s.status in USABLE)


def _pick(rng: np.random.Generator, items: list):
    return items[int(rng.integers(len(items)))]


def _is_int_param(spec_default: object, lo: float, hi: float) -> bool:
    if isinstance(spec_default, bool):
        return False
    return isinstance(spec_default, int) and float(lo).is_integer() and float(hi).is_integer()


def sample_params(rng: np.random.Generator, spec: BrickSpec) -> dict:
    out: dict = {}
    for k, ps in spec.params.items():
        if not ps.drawn:   # never drawn, not written either (2026-11-03)
            continue
        if ps.enum is not None:
            out[k] = _pick(rng, list(ps.enum))
        elif ps.min is not None and ps.max is not None:
            v = float(rng.uniform(ps.min, ps.max))
            out[k] = round(v) if _is_int_param(ps.default, ps.min, ps.max) else round(v, 2)
        elif ps.default is not None:
            out[k] = ps.default
    return out


def _pitch_range(spec: BrickSpec) -> tuple[float, float]:
    ps = spec.params.get("pitch_mm")
    if ps is None or ps.min is None or ps.max is None:
        return 4.0, 16.0
    return float(ps.min), float(ps.max)


def _range(spec: BrickSpec, key: str) -> tuple[float, float]:
    ps = spec.params[key]
    return float(ps.min), float(ps.max)


def _pitches(target: float, n: int, ratio: float, lo: float, hi: float) -> list[float]:
    """A geometric pitch sequence (`ratio` per segment) of `n` pitches in [lo, hi] whose sum is
    `target` mm where the bounds allow: the start pitch is solved with the clipping in place
    (2026-10-20; before, clipped proximal pitches shortened the finger below the target)."""
    def seq(a: float) -> list[float]:
        return [float(np.clip(a * ratio**i, lo, hi)) for i in range(n)]

    a_lo, a_hi = 0.0, hi / ratio ** max(n - 1, 0)
    for _ in range(60):
        mid = (a_lo + a_hi) / 2
        a_lo, a_hi = (mid, a_hi) if sum(seq(mid)) < target else (a_lo, mid)
    return [round(x, 2) for x in seq(a_hi)]


# ---------------------------------------------------------------- parameter couplings
# docs/decisions/2026-10-20-parameter-ranges.md: uniform draws from the brick ranges passed the
# validators in 0.1 to 3 % of blind draws, because the templates' own `check()` rejects
# combinations of two or more parameters that no single YAML range can exclude. `derive` draws
# such parameters from the interval the template rule leaves given the others (a derived
# parameter), so the blind arm, the MAP-Elites seeds and the workers' examples are mostly
# buildable. Quantities the templates expose (rolling-contact `need_pitch`, spool horn
# pattern) are read from them, not copied; the closed forms below cite
# the template constant they follow, and `tests/grammar/test_couplings.py` checks every
# coupled draw against the template's `check()`, so the two cannot drift apart unnoticed.

# Segment count per family where the chain length is not `n * pitch` (`chain_length` of the
# template): a fin_ray is a whole ray of `length_mm`, a jamming_string segment `bead_count`
# beads at `pitch_mm`.
SEGMENT_COUNT = {"fin_ray": (1, 2), "jamming_string": (1, 3)}
# route.channel_mm per tendon kind (validator 2 needs 4 mm for a tpu_strip; nylon keeps the
# pre-2026-10-14 range 1 to 3 mm, a 5 mm channel for a 0.7 mm line only costs segment wall)
ROUTE_CHANNEL_MM = {"nylon_0_7": (1.0, 3.0), "tpu_strip": (4.0, 5.0)}
MARGIN_MM = 0.2          # coupled bounds stay this far inside the template's limit
WALL_DEFAULT_MM = 1.2    # flexure and log_spiral have no wall_mm parameter: the template default
# spool parameters `derive` does not draw: the compiler sets the pulley from the route's tendon
# (docs/decisions/2026-10-21-spool-flat-pulley.md)
SPOOL_CONTEXT_PARAMS = ("pulley", "belt_clearance_mm")
# servos `derive` draws for a spool: the enum before the AX-12A (the lab's bench servo, added
# 2026-11-03 for the first finger, docs/decisions/2026-11-03-vertebra-chain-integrity.md), so the
# blind stream and every derived design_id stay as they were
SPOOL_DRAW_SERVOS = ("xl330_m288", "xm430_w350")


def _uniform(rng, lo: float, hi: float) -> float:
    return round(float(rng.uniform(lo, hi)), 2) if hi > lo else round(float(lo), 2)


def _vertebra_floors(wedge: float, wall: float, ch: float) -> tuple[float, float]:
    """(pitch, height) floors of a vertebra (`VertebraCAD.geometry`): the flexion moment arm
    `z_ch - z_apex >= ch / 2 + ARM_MIN_MM` holds when the notch's 1 mm top land leaves the apex
    low enough, pitch >= 2 tan(wedge / 2) (wall + ch + ARM_MIN_MM) + 1, and when the spine
    under the apex holds the pin holes at the 0.8 mm pin-wall floor,
    height >= wall + ch + ARM_MIN_MM + 2 (pin_r + PIN_WALL_MIN_MM)."""
    from biogripper.compiler.cad.vertebra import ARM_MIN_MM, PIN_D_MM, PIN_WALL_MIN_MM

    t = float(np.tan(np.radians(wedge / 2)))
    pitch = 2 * t * (wall + ch + ARM_MIN_MM) + 1.0 + MARGIN_MM
    height = wall + ch + ARM_MIN_MM + 2 * (PIN_D_MM / 2 + PIN_WALL_MIN_MM) + MARGIN_MM
    return pitch, height


def _couple_section(rng, reg, fam: str, p: dict, n: int, ch: float, locked: bool) -> tuple[float, int]:
    """Redraw the coupled section parameters of chain parameter set `p` (in place) for a chain
    of `n` segments with tendon channel `ch`; returns (pitch floor, n)."""
    spec = reg[fam]
    floor = 0.0
    if fam == "vertebra":
        floor, h_min = _vertebra_floors(float(p["wedge_deg"]), float(p["wall_mm"]), ch)
        p["height_mm"] = _uniform(rng, max(h_min, _range(spec, "height_mm")[0]), _range(spec, "height_mm")[1])
        if locked:
            # half-round lock (`VertebraCAD._lock`): twin bosses of 0.8 mm beside the channel
            # need width >= 4 wall + ch + 4 x 0.8 mm
            w_lo, w_hi = _range(spec, "width_mm")
            p["width_mm"] = _uniform(rng, max(w_lo, 4 * float(p["wall_mm"]) + ch + 3.2 + MARGIN_MM), w_hi)
    elif fam == "log_spiral":
        # a round-joint vertebra of 60 degrees whose section is start_mm * ratio ** index
        # (`LogSpiralCAD`): the distal section keeps the vertebra height floor and 6 mm
        from biogripper.compiler.cad.log_spiral import MIN_SECTION_MM

        floor, h_min = _vertebra_floors(60.0, WALL_DEFAULT_MM, ch)
        s_min = max(h_min, MIN_SECTION_MM)
        s_lo, s_hi = _range(spec, "start_mm")
        r_lo, r_hi = _range(spec, "ratio")
        while n > MIN_SEGMENTS and s_min / r_hi ** (n - 1) > s_hi:   # too many segments for any ratio
            n -= 1
        r_need = (s_min / s_hi) ** (1 / max(n - 1, 1))
        p["ratio"] = round(float(rng.uniform(min(r_hi, max(r_lo, r_need + 1e-3)), r_hi)), 3)
        p["start_mm"] = _uniform(rng, min(s_hi, max(s_lo, s_min / float(p["ratio"]) ** (n - 1) + MARGIN_MM)), s_hi)
    elif fam == "flexure":
        # pin holes (`FlexureCAD`): each block (pitch - hinge_len) / 2 >= 2 PIN_EDGE, so the
        # pitch floor is 4 PIN_EDGE + hinge_len_mm; the hinge length is drawn after the pitches
        # (`_couple_chain`). The channel clears the hinge: width >= wall + ch + hinge_mm.
        from biogripper.compiler.cad.flexure import PIN_EDGE

        floor = 4 * PIN_EDGE + _range(spec, "hinge_len_mm")[0] + MARGIN_MM
        w_lo, w_hi = _range(spec, "width_mm")
        p["width_mm"] = _uniform(rng, max(w_lo, WALL_DEFAULT_MM + ch + float(p["hinge_mm"]) + MARGIN_MM), w_hi)
    elif fam == "rolling_contact":
        # bands (`RollingContactCAD.geometry`): four bands of BAND_MIN_MM beside the channel gap
        # need width >= 2 (2 BAND_MIN_MM + BAND_GAP_MM + SIDE_MIN_MM + ch / 2 + CHANNEL_WALL_MM);
        # the cam flats clear the band pockets from the template's own `need_pitch`
        from biogripper.compiler.cad.rolling import (
            BAND_GAP_MM,
            BAND_MIN_MM,
            CHANNEL_WALL_MM,
            SIDE_MIN_MM,
            RollingContactCAD,
        )

        w_lo, w_hi = _range(spec, "width_mm")
        w_min = 2 * (2 * BAND_MIN_MM + BAND_GAP_MM + SIDE_MIN_MM + ch / 2 + CHANNEL_WALL_MM)
        p["width_mm"] = _uniform(rng, max(w_lo, w_min + MARGIN_MM), w_hi)
        floor = RollingContactCAD().geometry({**p, "channel_mm": ch})["need_pitch"] + MARGIN_MM
    return floor, n


def _couple_chain(rng, reg, fam: str, segs: list[Brick], ch: float) -> None:
    """Per-chain couplings that need the pitches: the flexure hinge length from the shortest
    pitch."""
    if not segs:
        return
    spec = reg[fam]
    if fam == "flexure":
        from biogripper.compiler.cad.flexure import PIN_EDGE

        lo, hi = _range(spec, "hinge_len_mm")
        p_min = min(float(s.params["pitch_mm"]) for s in segs)
        hl = _uniform(rng, lo, max(lo, min(hi, p_min - 4 * PIN_EDGE - MARGIN_MM)))
        for s in segs:
            s.params["hinge_len_mm"] = hl


def _segments(rng, reg, fam: str, ch: float = 1.5, locked: bool = False,
              budget: int | None = None) -> tuple[list[Brick], float]:
    """One chain of family `fam`: a shared parameter set, `n` segments whose pitches follow the
    taper and sum to a target length in LENGTH_TARGET_MM. `ch` is the route's channel and
    `locked` whether intervertebral locks follow (both couple sections); `budget` caps the
    printed parts of the chain (validator 4, MAX_PARTS shared over the fingers)."""
    from .effective import parts_of

    spec = reg[fam]
    n_lo, n_hi = SEGMENT_COUNT.get(fam, SERVO_SEGMENT_COUNT if fam in SERVO_SEGMENTS else TENDON_SEGMENT_COUNT)
    n = int(rng.integers(n_lo, n_hi + 1))
    ratio = 1.0 if fam in SERVO_SEGMENTS else float(rng.uniform(0.82, 0.97))
    shared = sample_params(rng, spec)  # one parameter set per chain, pitch follows the taper
    target = float(rng.uniform(*LENGTH_TARGET_MM))
    floor, n_sec = _couple_section(rng, reg, fam, shared, n, ch, locked)
    lo, hi = _pitch_range(spec)
    lo = min(max(lo, floor), hi)
    unit = 1.0
    if fam == "fin_ray":   # the ray's length_mm is its chain length (2026-10-20)
        l_lo, l_hi = _range(spec, "length_mm")
        shared["length_mm"] = round(float(np.clip(target / n, l_lo, l_hi)), 2)
    elif fam == "jamming_string":
        # bead_count beads per segment at pitch_mm: a count that reaches the target within the
        # pitch range and the part budget (TPU collars add one part between beads; dropped when
        # the budget has no room for them)
        b_lo, b_hi = _range(spec, "bead_count")
        cap = budget if budget is not None else 10**6
        target = min(target, 0.98 * min(cap, int(b_hi) * n_hi) * hi)   # what the budget can reach
        found = False
        for collar in ([shared.get("collar", "none")] + (["none"] if shared.get("collar") == "tpu" else [])):
            per = 2 if collar == "tpu" else 1
            for m in [n, *[k for k in range(n_lo, n_hi + 1) if k != n]]:
                c_lo = max(int(b_lo), int(np.ceil(target / (m * hi))))
                c_hi = min(int(b_hi), int(np.floor(target / (m * lo))), (cap + m * (per - 1)) // (m * per))
                if c_lo <= c_hi:
                    n, shared["bead_count"], shared["collar"] = m, int(rng.integers(c_lo, c_hi + 1)), collar
                    found = True
                    break
            if found:
                break
        unit = float(shared["bead_count"])
    else:
        # a segment count the pitch range can stretch to the target, within the part budget
        # (log_spiral: no more segments than its section coupling allowed)
        w_lo = max(n_lo, int(np.ceil(target / hi - 1e-9)))
        w_hi = min(n_hi, int(np.floor(target / lo + 1e-9)))
        if budget is not None:
            w_hi = min(w_hi, max(1, budget // max(1, parts_of(fam, shared))))
        if fam == "log_spiral":
            w_hi = min(w_hi, n_sec)
        if w_lo <= w_hi and not (w_lo <= n <= w_hi):
            n = int(rng.integers(w_lo, w_hi + 1))
        elif w_lo > w_hi:
            n = max(min(n_lo, MIN_SEGMENTS), w_hi)
    segs = [Brick(type=fam, params={**shared, "pitch_mm": p}) for p in _pitches(target / unit, n, ratio, lo, hi)]
    _couple_chain(rng, reg, fam, segs, ch)
    return segs, ratio


def _locks(rng, reg, n_segments: int) -> list[Lock]:
    return [
        Lock(type="intervertebral", after=i, params=sample_params(rng, reg["intervertebral"]))
        for i in range(max(1, n_segments // 2))
        if i < n_segments - 1
    ]


def _tip(rng, reg) -> Brick:
    tips = sorted(n for n, s in reg.items() if s.family == "tip" and s.status in USABLE)
    name = _pick(rng, tips)
    return Brick(type=name, params=sample_params(rng, reg[name]))


def _tip_section(f: Finger, reg) -> tuple[float, float]:
    """(width, height) the compiler gives the tip: the last segment's distal section
    (`effective.tip_section_mm`, since 2026-10-26), 16 x 10 mm without one."""
    from .effective import tip_section_mm

    return tip_section_mm(f, reg)


def _couple_tip(rng, reg, f: Finger) -> None:
    """Tip parameters coupled to the finger's last section (2026-10-20,
    docs/decisions/2026-10-20-tip-template-fixes.md). `tip_nail_scoop` (`nail_geometry.py`):
    the pad length clause, protrusion_mm <= length_mm - PIN_ZONE - MIN_TANG; the height clause,
    pad_mm <= height - nail - MIN_SKIN; with yield_deg > 0 the hinge's pad length, stop and
    relief clauses, read from the template: yield_deg is redrawn from the whole degrees it
    builds with the other parameters and the section, 0 (a rigid nail) when none does.
    `tip_bistable` and `pad_miura`: `_couple_bistable`, `_couple_miura` (2026-10-21)."""
    if f.tip.type == "tip_bistable":
        _couple_bistable(rng, reg, f)
        return
    if f.tip.type == "pad_miura":
        _couple_miura(rng, reg, f)
        return
    if f.tip.type == "tip_corner_scraper":
        _couple_corner_scraper(rng, reg, f)
        return
    if f.tip.type != "tip_nail_scoop":
        return
    from biogripper.compiler.cad.nail_geometry import (
        MIN_SKIN,
        MIN_TANG,
        NAIL_BACK,
        PIN_ZONE,
        nail_scoop_geometry,
    )

    spec, p = reg["tip_nail_scoop"], f.tip.params
    w, h = _tip_section(f, reg)
    q = with_defaults(f.tip, spec)
    lo, hi = _range(spec, "protrusion_mm")
    top = float(q["length_mm"]) - PIN_ZONE - MIN_TANG - MARGIN_MM
    if float(q["protrusion_mm"]) > top:
        p["protrusion_mm"] = _uniform(rng, lo, max(lo, min(hi, top)))
    lo, hi = _range(spec, "pad_mm")
    top = h - float(q["edge_mm"]) - NAIL_BACK - MIN_SKIN - MARGIN_MM
    if float(q["pad_mm"]) > top:
        p["pad_mm"] = _uniform(rng, lo, max(lo, min(hi, top)))
    y = int(with_defaults(f.tip, spec).get("yield_deg", 0))
    if y <= 0:
        return
    base = {**with_defaults(f.tip, spec), "width_mm": w, "height_mm": h}

    def builds(deg: int) -> bool:
        g = nail_scoop_geometry({**base, "yield_deg": deg})
        # the hinge-shift note is a warning, not a failing clause (2026-10-20 hinge shift)
        return g["hinge"] is not None and not [m for m in g["messages"]
                                               if not _geometry_is_warning(m)]

    if not builds(y):
        y_lo, y_hi = _range(spec, "yield_deg")
        ok = [k for k in range(max(1, int(y_lo)), int(y_hi) + 1) if builds(k)]
        p["yield_deg"] = int(ok[int(rng.integers(len(ok)))]) if ok else 0


def _couple_bistable(rng, reg, f: Finger) -> None:
    """`tip_bistable` with a frame (2026-10-21, docs/decisions/2026-10-21-tip_bistable-frame.md):
    the leaf tabs need a slot of at least BISTABLE_TAB_MIN_MM in the end blocks, which a low
    section or a thick leaf does not leave (`TipBistableCAD.check`); snap_n is redrawn from the
    whole newtons that leave it, `frame: none` when none does. No draw without a frame."""
    spec, p = reg["tip_bistable"], f.tip.params
    q = with_defaults(f.tip, spec)
    if str(q.get("frame") or "none") == "none":
        return
    from biogripper.compiler.cad.tips import TipBistableCAD

    w, h = _tip_section(f, reg)
    cad = TipBistableCAD()

    def builds(s: int) -> bool:
        return not [m for m in cad.check({**q, "snap_n": s, "width_mm": w, "height_mm": h})
                    if not _geometry_is_warning(m)]

    if builds(int(q["snap_n"])):
        return
    lo, hi = _range(spec, "snap_n")
    ok = [k for k in range(int(lo), int(hi) + 1) if builds(k)]
    if ok:
        p["snap_n"] = int(ok[int(rng.integers(len(ok)))])
    else:
        p["frame"] = "none"


def _couple_corner_scraper(rng, reg, f: Finger) -> None:
    """`tip_corner_scraper` (2026-10-26, docs/decisions/2026-10-26-tip-corner-scraper.md): the
    body behind the lip must stay `CORNER_MIN_GAP_MM` off both corner walls with the edge seated
    (`TipCornerScraperCAD.check`), which a short tip on a tall section or a wide, thick lip on a
    low one does not. Redrawn where broken, in this order: length_mm from the lengths (0.5 mm
    steps) that clear; else wedge_deg from the whole degrees that clear at that length; else
    lip_mm at its minimum (the validator reports what is left). First (2026-11-17,
    docs/decisions/2026-11-17-scraper-lip-prebend.md): `form: tooth_prebent` drawn with a
    material outside `PREBEND_MATERIALS` (PETG, whose neck never reaches its stop) becomes
    `form: tooth`."""
    from biogripper.compiler.cad.tips import PREBEND_MATERIALS, TipCornerScraperCAD

    spec, p = reg["tip_corner_scraper"], f.tip.params
    if (p.get("form") == "tooth_prebent"
            and str(with_defaults(f.tip, spec).get("material")) not in PREBEND_MATERIALS):
        p["form"] = "tooth"
    _, h = _tip_section(f, reg)
    cad = TipCornerScraperCAD()

    def builds(**over) -> bool:
        q = {**with_defaults(f.tip, spec), **over, "height_mm": h}
        return not [m for m in cad.check(q) if not _geometry_is_warning(m)]

    if builds():
        return
    lo, hi = _range(spec, "length_mm")
    ok = [lo + 0.5 * k for k in range(int((hi - lo) / 0.5) + 1) if builds(length_mm=lo + 0.5 * k)]
    if ok:
        p["length_mm"] = _uniform(rng, min(ok[0] + MARGIN_MM, hi), hi)
        return
    p["length_mm"] = hi
    w_lo, w_hi = _range(spec, "wedge_deg")
    ok = [k for k in range(int(w_lo), int(w_hi) + 1) if builds(length_mm=hi, wedge_deg=k)]
    if ok:
        p["wedge_deg"] = int(ok[int(rng.integers(len(ok)))])
        return
    p["lip_mm"] = _range(spec, "lip_mm")[0]


def _couple_miura(rng, reg, f: Finger) -> None:
    """`pad_miura` (2026-10-21, docs/decisions/2026-10-21-pad_miura-template.md), clauses of
    `PadMiuraCAD.check` on the finger's last section, redrawn only where broken: (1) the stack
    relief + panel_t + hinge_t leaves MIURA_PED_MIN_MM of pedestal in the height; (2) the
    zigzag amplitude panel_mm cos acute_deg leaves every panel end and key in the width without
    growing the pad (rejection draws of the pair; where none fits, as on sections under about
    10 mm, the narrowest zigzag and the template's "pad grown to" warning); (3) length_mm gives 2 to 4 rows of
    panel_mm sin acute_deg behind the mount block."""
    from biogripper.compiler.cad.tips import (
        MIURA_MOUNT_MM,
        MIURA_PED_MIN_MM,
        MIURA_ROWS_MAX,
        MIURA_ROWS_MIN,
        PadMiuraCAD,
    )

    spec, p = reg["pad_miura"], f.tip.params
    w, h = _tip_section(f, reg)
    cad = PadMiuraCAD()

    def hard(**over) -> list[str]:
        q = {**with_defaults(f.tip, spec), **over, "width_mm": w, "height_mm": h}
        return [m for m in cad.check(q) if not _geometry_is_warning(m)
                or "pad grown to" in m]          # prefer a face that fits the finger's width

    q = with_defaults(f.tip, spec)
    budget = h - MIURA_PED_MIN_MM - MARGIN_MM
    keys = ("hinge_t_mm", "panel_t_mm", "relief_mm")
    if sum(float(q[k]) for k in keys) > budget:
        los = {k: _range(spec, k)[0] for k in keys}
        used = 0.0
        for n, k in enumerate(keys):
            lo, hi = _range(spec, k)
            rest = sum(los[x] for x in keys[n + 1:])
            p[k] = _uniform(rng, lo, max(lo, min(hi, budget - used - rest)))
            used += float(p[k])
    if hard(length_mm=_range(spec, "length_mm")[1]):          # 50 mm: rows always fit
        a_lo, a_hi = _range(spec, "panel_mm")
        g_lo, g_hi = _range(spec, "acute_deg")
        for _ in range(60):
            a, gm = _uniform(rng, a_lo, a_hi), round(float(rng.uniform(g_lo, g_hi)))
            if not hard(length_mm=_range(spec, "length_mm")[1], panel_mm=a, acute_deg=gm):
                p["panel_mm"], p["acute_deg"] = a, gm
                break
        else:
            # no pair fits the width: the narrowest zigzag, and the template grows the pad to it
            p["panel_mm"], p["acute_deg"] = a_lo, int(g_hi)
    q = with_defaults(f.tip, spec)
    pitch = float(q["panel_mm"]) * float(np.sin(np.radians(float(q["acute_deg"]))))
    zero = MIURA_MOUNT_MM + float(q["hinge_mm"]) / 2
    lo = zero + MIURA_ROWS_MIN * pitch + MARGIN_MM
    hi = zero + (MIURA_ROWS_MAX + 1) * pitch - MARGIN_MM
    l_lo, l_hi = _range(spec, "length_mm")
    if not lo <= float(q["length_mm"]) <= hi and max(l_lo, lo) <= min(l_hi, hi):
        p["length_mm"] = _uniform(rng, max(l_lo, lo), min(l_hi, hi))


def _strip_yokes(f: Finger, reg) -> list[float]:
    """The return strip's yoke widths (root end, tip end) as the compiler lays them out
    (`links.antagonist_context`, the validator's numbers); [] without a pinned strip."""
    if f.antagonist is None or f.antagonist.type != "return_strip" or not f.segments:
        return []
    from .effective import brick_contexts

    # the finger alone, as `brick_contexts` lays out each finger of a design (no hub needed)
    d = Design.model_construct(mount=Brick(type="rq85_finger"), hub=None, wrist=None,
                               fingers=[f], provenance=Provenance(agent="blind"))
    ctx = brick_contexts(d, reg).get(id(f.antagonist), {})
    return [float(y) for y in ctx.get("yoke_in_mm") or []]


def _couple_strip(f: Finger, reg) -> None:
    """The return strip's yoke keeps the strip's width (`ReturnStripCAD.check`: yoke_in_mm >=
    STRIP_W_MM, 6 mm; 2026-10-21, docs/decisions/2026-10-21-strip-yoke-coupling.md). The yoke
    is the anchor part's width plus a `LOOP_GAP_MM` each side (and the loops, where the joint
    is linked). The one chain whose anchor can be narrower is `jamming_string`: the tip takes
    the bead's section and a bead chain has no pin holes, so the tip pin carries no loops and
    the tip-end yoke is bead_mm + 0.4 mm. Where the yoke is under the strip, bead_mm (drawn
    uniform in [lo, hi]) is mapped from [lo, floor) onto [floor, hi] by the affine map, floor =
    STRIP_W_MM - 2 LOOP_GAP_MM + MARGIN_MM: the bead stays uniform over the buildable part of
    its range, no random number is drawn, and a finger whose yoke already fits is untouched.
    Called after the tip couplings, so their draws see the section they always saw."""
    if not f.segments or f.segments[0].type != "jamming_string":
        return
    from biogripper.compiler.cad.links import LOOP_GAP_MM
    from biogripper.compiler.cad.tendon import STRIP_W_MM

    y = _strip_yokes(f, reg)
    if not y or min(y) >= STRIP_W_MM:
        return
    lo, hi = _range(reg["jamming_string"], "bead_mm")
    floor = min(hi, STRIP_W_MM - 2 * LOOP_GAP_MM + MARGIN_MM)
    for s in f.segments:
        b = float(with_defaults(s, reg["jamming_string"])["bead_mm"])
        if b < floor:
            s.params["bead_mm"] = round(floor + (b - lo) / max(floor - lo, 1e-9) * (hi - floor), 2)


def _route(rng, reg) -> Brick:
    """A route whose channel fits its tendon (ROUTE_CHANNEL_MM, 2026-10-20)."""
    spec = reg["route"]
    p = sample_params(rng, spec)
    c_lo, c_hi = ROUTE_CHANNEL_MM.get(str(p.get("tendon", "nylon_0_7")), _range(spec, "channel_mm"))
    lo, hi = _range(spec, "channel_mm")
    p["channel_mm"] = _uniform(rng, max(lo, c_lo), min(hi, c_hi))
    return Brick(type="route", params=p)


def _couple_route(f: Finger, reg) -> None:
    """A chain that threads its own string (`validate.STRIP_FORBIDDEN`, `jamming_string`) takes
    no `tpu_strip` (2026-10-21, docs/decisions/2026-10-21-strip-on-bead-chain.md): such a route
    becomes a `nylon_0_7` route, its channel mapped by the affine map from the strip's range
    onto the nylon range of ROUTE_CHANNEL_MM. No random number is drawn, so the stream after it
    is unchanged; the nylon channel stays uniform over its range (the nylon draws plus the
    mapped strip draws); a finger of any other family, or with a nylon route, is untouched.
    Called in `_finger` as soon as the route is drawn, and after the operators that give a
    finger a new route or a new family (`tendon`, `swap_family`)."""
    if not f.segments or f.segments[0].type not in STRIP_FORBIDDEN:
        return
    for t in f.tendons:
        _route_without_strip(t.route, reg)


def _route_without_strip(route: Brick, reg) -> None:
    """`route` in place: a tpu_strip becomes nylon_0_7, channel_mm mapped from the strip's
    range onto the nylon range (`_couple_route`)."""
    if with_defaults(route, reg["route"]).get("tendon") != "tpu_strip":
        return
    lo, hi = _range(reg["route"], "channel_mm")
    s_lo, s_hi = ROUTE_CHANNEL_MM["tpu_strip"]
    n_lo, n_hi = max(lo, ROUTE_CHANNEL_MM["nylon_0_7"][0]), min(hi, ROUTE_CHANNEL_MM["nylon_0_7"][1])
    c = float(np.clip(float(with_defaults(route, reg["route"])["channel_mm"]), s_lo, s_hi))
    route.params["tendon"] = "nylon_0_7"
    route.params["channel_mm"] = round(n_lo + (c - s_lo) / max(s_hi - s_lo, 1e-9) * (n_hi - n_lo), 2)


def _spool(rng, reg) -> Brick:
    """A spool whose drum leaves room for the horn screw counterbores of its servo
    (`SpoolCAD.dims`: horn bolt circle / 2 + counterbore / 2 + 0.8 mm <= spool_radius_mm)."""
    from biogripper.compiler.cad.kit import servo

    spec = reg["spool"]
    # the pulley follows the route's tendon in the compiler (`effective.spool_context`) and its
    # clearance stays at the default: neither is drawn, so the stream and the design JSON of a
    # derived spool are as before the flat pulley (2026-10-21)
    params = {k: v for k, v in spec.params.items() if k not in SPOOL_CONTEXT_PARAMS}
    if "servo" in params and params["servo"].enum:
        params["servo"] = params["servo"].model_copy(update={
            "enum": [v for v in params["servo"].enum if v in SPOOL_DRAW_SERVOS]})
    p = sample_params(rng, spec.model_copy(update={"params": params}))
    s = servo(str(p.get("servo", "xl330_m288")))
    r_min = float(s["horn_bolt_circle_mm"]) / 2 + (2 * float(s["horn_screw_d_mm"]) + 0.4) / 2 + 0.8
    lo, hi = _range(spec, "spool_radius_mm")
    p["spool_radius_mm"] = _uniform(rng, max(lo, r_min + MARGIN_MM), hi)
    return Brick(type="spool", params=p)


def _tendon(rng, reg, mount: str, anchor: int, route: Brick | None = None) -> Tendon:
    if mount in FINGER_MOUNTS and usable(reg, "host_jaw") and rng.random() < 0.5:
        act = Brick(type="host_jaw")
    else:
        act = _spool(rng, reg)
    return Tendon(actuator=act, anchor_segment=anchor, route=route if route is not None else _route(rng, reg))


def _fit_bed(f: Finger, reg) -> Finger:
    """Drop distal segments (down to MIN_SEGMENTS, or the family's own minimum count) while the
    finger or its return strip breaks the validator's printable-bed bound
    (`validate.bed_length_errors`); locks and tendon anchors follow, as in `drop_seg`. Consumes
    no random draws."""
    fam = f.segments[0].type if f.segments else ""
    keep = min(MIN_SEGMENTS, SEGMENT_COUNT.get(fam, (MIN_SEGMENTS,))[0])
    while len(f.segments) > keep and bed_length_errors(0, f, reg):
        f.segments.pop()
    f.locks = [lk for lk in f.locks if lk.after < len(f.segments) - 1]
    for t in f.tendons:
        t.anchor_segment = min(t.anchor_segment, len(f.segments) - 1)
    return f


def _finger(rng, reg, mount: str, budget: int | None = None) -> Finger:
    fam = _pick(rng, segment_families(reg))
    passive = fam in PASSIVE_ONLY and mount in FINGER_MOUNTS and rng.random() < 0.5
    # the route comes first: its channel couples the segment sections (2026-10-20)
    route = None if passive or fam in SERVO_SEGMENTS else _route(rng, reg)
    if route is not None and fam in STRIP_FORBIDDEN:   # no tpu_strip on a bead chain, no draw
        _route_without_strip(route, reg)
    ch = float(route.params["channel_mm"]) if route is not None else 1.5
    locked = fam in LOCKABLE and usable(reg, "intervertebral") and rng.random() < 0.6
    segs, ratio = _segments(rng, reg, fam, ch=ch, locked=locked, budget=budget)
    n = len(segs)
    locks = _locks(rng, reg, n) if locked else []
    tendons = [] if route is None else [_tendon(rng, reg, mount, n - 1, route)]
    antagonist = Brick(type="return_strip", params=sample_params(rng, reg["return_strip"])) if tendons else None
    taper = {"kind": "log_spiral", "ratio": round(ratio, 3)} if ratio < 1 else {"kind": "sequence", "ratio": 1.0}
    f = _fit_bed(Finger(
        root=Brick(type="finger_root", params=sample_params(rng, reg["finger_root"])),
        taper=Brick(type="taper", params=taper),
        segments=segs,
        locks=locks,
        tip=_tip(rng, reg),
        tendons=tendons,
        antagonist=antagonist,
    ), reg)
    _couple_tip(rng, reg, f)       # after _fit_bed: the last section is the one that stays
    _couple_strip(f, reg)          # after the tip draws (2026-10-21): no draw, no stream change
    return f


def _couple_palm(rng, reg, hub: Brick, fingers: list[Finger], mount: str) -> None:
    """Palm diameter and finger spacing from the roots they carry (`PalmCAD.check`): the root
    pockets stay inside the disc, finger_radius(n, spacing) + hypot(root depth, root width) / 2
    <= diameter / 2, with the roots the compiler passes (first segment height, at least the
    template defaults 20 x 18 mm the validator checks with); and on iso50 or rm49 the opening
    estimate (`validate.opening_mm`, spacing + 1.2 x shortest finger) reaches MIN_OPENING_MM;
    the spacing floor keeps neighbouring root footprints apart (`hub.min_spacing`). Roots that
    fit the largest disc at no yaw are narrowed (`_narrow_roots`, 2026-10-21)."""
    from biogripper.compiler.cad.hub import ROOT_MIN_H_MM, ROOT_MIN_W_MM, min_spacing

    from .effective import first_segment_height_mm
    from .validate import MIN_OPENING_MM, finger_length_mm

    spec = reg["palm"]
    n = len(fingers)
    k = 0.5 if n <= 2 else 1 / (2 * float(np.sin(np.pi / n)))      # finger_radius / spacing
    # the built proximal face of the first segment, as the compiler's root (2026-10-27)
    depth = max([20.0] + [float(first_segment_height_mm(f, reg) or 20.0) for f in fingers if f.segments])
    width = max([18.0] + [float(with_defaults(f.root, reg["finger_root"]).get("base_w_mm", 18.0)) for f in fingers])
    hyp = float(np.hypot(depth, width))
    s_lo, s_hi = _range(spec, "spacing_mm")
    d_lo, d_hi = _range(spec, "diameter_mm")
    if mount in {"iso50", "rm49"}:
        s_lo = max(s_lo, MIN_OPENING_MM - 1.2 * min(finger_length_mm(f, reg) for f in fingers) + 0.5)
    # neighbouring root footprints keep ROOT_GAP_MM apart (`PalmCAD.check`, `hub.min_spacing`:
    # radial and tangential, with the yaw), before the diameter is drawn; where the drawn yaw
    # leaves no spacing that the 90 mm disc holds, the yaw is redrawn from the whole degrees
    # that do (docs/decisions/2026-10-20-palm-fit.md)
    rd, rw = max(depth, ROOT_MIN_H_MM), max(width, ROOT_MIN_W_MM)

    def floor(yaw: float) -> float:
        return max(s_lo, min_spacing(n, rd, rw, yaw) + MARGIN_MM)

    def fits(yaw: float) -> bool:
        return floor(yaw) <= s_hi and 2 * k * floor(yaw) + hyp + 2 * MARGIN_MM <= d_hi

    yaw = float(hub.params.get("angle_deg", 0.0))
    if not fits(yaw):
        a_lo, a_hi = _range(spec, "angle_deg")
        ok = [a for a in range(int(np.ceil(a_lo)), int(a_hi) + 1) if fits(float(a))]
        if ok:
            yaw = float(ok[int(rng.integers(len(ok)))])
            hub.params["angle_deg"] = int(yaw)
        elif _narrow_roots(reg, hub, fingers, n, k, rd, rw, yaw, s_lo, s_hi, d_hi):
            return
    s_lo = min(floor(yaw), s_hi)
    dia = _uniform(rng, min(d_hi, max(d_lo, 2 * k * s_lo + hyp + 2 * MARGIN_MM)), d_hi)
    hub.params["diameter_mm"] = dia
    hub.params["spacing_mm"] = _uniform(rng, s_lo, max(s_lo, min(s_hi, (dia - hyp) / (2 * k) - MARGIN_MM)))


def _narrow_roots(reg, hub: Brick, fingers: list[Finger], n: int, k: float, rd: float, rw: float,
                  yaw: float, s_lo: float, s_hi: float, d_hi: float) -> bool:
    """The deep-root case of `_couple_palm` (docs/decisions/2026-10-21-palm-deep-roots.md): no
    yaw fits the drawn roots on the largest disc (three fingers with 36.7 to 40 mm deep first
    segments and 21 to 25 mm wide roots, 27 of 2,000 blind draws at seed 1001). Unless the
    roots pass the template's own test anyway (`hub.root_reach` at the floor spacing on the
    largest disc, what the degenerate draws give), the finger roots are narrowed: `base_w_mm` of
    every root wider than w_fit becomes w_fit, the widest root width (0.01 mm, not under the
    YAML minimum) whose floor spacing fits the largest disc by the coupling's rule, at the drawn
    yaw or else the nearest whole degree that admits the narrowest root. The palm then takes
    the largest disc and the floor spacing, the values the draws gave before (`_uniform` draws
    nothing on an empty interval), so no random number is consumed and only these designs
    change. The root depth (the first segment's height) is never touched. False when nothing
    was changed (the caller draws as before)."""
    from biogripper.compiler.cad.hub import ROOT_MIN_W_MM, min_spacing, root_reach

    def floor(y: float, w: float) -> float:
        return float(np.ceil(max(s_lo, min_spacing(n, rd, w, y) + MARGIN_MM) * 100 - 1e-6) / 100)

    def fits(y: float, w: float) -> bool:
        s = floor(y, w)
        return s <= s_hi and 2 * k * s + float(np.hypot(rd, w)) + 2 * MARGIN_MM <= d_hi

    s0 = floor(yaw, rw)
    if s0 <= s_hi and root_reach(n, s0, rd, rw, yaw) <= d_hi / 2:
        return False                       # the template holds them: drawn as before
    w_lo = max(ROOT_MIN_W_MM, _range(reg["finger_root"], "base_w_mm")[0])
    a_lo, a_hi = _range(reg["palm"], "angle_deg")
    yaws = [yaw] + sorted((float(a) for a in range(int(np.ceil(a_lo)), int(a_hi) + 1) if a != yaw),
                          key=lambda a: (abs(a - yaw), a))
    for y in yaws:
        if not fits(y, w_lo):
            continue
        lo, hi = w_lo, rw
        while hi - lo > 0.005:
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if fits(y, mid) else (lo, mid)
        w_fit = float(np.floor(lo * 100 + 1e-6) / 100)
        for f in fingers:
            if float(with_defaults(f.root, reg["finger_root"]).get("base_w_mm", 18.0)) > w_fit:
                f.root.params["base_w_mm"] = w_fit
        if y != yaw:
            hub.params["angle_deg"] = int(y)
        hub.params["diameter_mm"] = round(float(d_hi), 2)
        hub.params["spacing_mm"] = floor(y, max(w_fit, ROOT_MIN_W_MM))
        return True
    return False


def _wrist(rng, reg, name: str) -> Brick:
    """A wrist drawn from its brick ranges."""
    spec = reg[name]
    p = sample_params(rng, spec)
    if name == "wrist_buckle_ring":
        _couple_buckle_modules(reg, p)
    return Brick(type=name, params=p)


def _couple_buckle_modules(reg, p: dict) -> None:
    """A `wrist_buckle_ring` whose modules leave less than two beam widths at the apex
    (`WristBuckleRingCAD.check`, 7 of 4,000 uniform draws: 11 or 12 modules, large tilt on a
    small ring) keeps the most modules, down to the YAML minimum, that pass; no random draw
    (2026-10-21, docs/decisions/2026-10-21-wrist-servo.md: the servo draw shifted the stream onto
    such a draw in `tests/grammar/test_couplings.py`)."""
    from biogripper.compiler.cad.buckle_ring import WristBuckleRingCAD

    cad = WristBuckleRingCAD()
    lo = int(_range(reg["wrist_buckle_ring"], "modules")[0])

    def bad(q: dict) -> bool:
        return any("per module at the apex" in m for m in cad.check(q))

    while bad(p) and int(p["modules"]) > lo:
        p["modules"] = int(p["modules"]) - 1


# Printed parts per finger besides the chain and the tip, each a one-part brick: root, return
# strip, spool and loop sheet (`effective.finger_part_count`; reserved whether or not the finger
# carries them)
FINGER_OVERHEAD = ("finger_root", "return_strip", "spool", "link_loop")
# Parts held for the tip while the chain is drawn, before the tip is: the reservation the
# budget has always made (two, a pad and nail of tip_nail_scoop, a framed tip_bistable), kept
# so that the chain draws, and the random stream, stay as they were. A design whose tips take
# more (pad_miura, 1 + 2 rows) is fitted to the cap after every draw (`_fit_parts`); with a
# known tip (mutation, `swap_family`) the reservation is max(TIP_RESERVE, its parts).
TIP_RESERVE = 2


def _max_parts(name: str, spec: BrickSpec) -> int:
    """Most printed parts brick `name` emits over its parameter space (`effective.parts_of`):
    every enum combination, ranged parameters at their maxima."""
    import itertools as it

    from .effective import parts_of

    base = {k: ps.max if ps.max is not None else ps.default for k, ps in spec.params.items()}
    enums = [(k, list(ps.enum)) for k, ps in spec.params.items() if ps.enum is not None]
    combos = it.product(*[v for _, v in enums]) if enums else [()]
    return max(parts_of(name, {**base, **dict(zip([k for k, _ in enums], c, strict=True))})
               for c in combos)


def _wrist_reserve(reg: dict[str, BrickSpec] | None) -> int:
    """Parts held for a wrist `derive` may draw after the fingers: the most any usable wrist
    brick emits (`_max_parts`; `wrist` at three segments 5, `wrist_buckle_ring` 3), 5 when no
    registry is given (the figure the budget used before 2026-10-21)."""
    if reg is None:
        return 5
    return max([_max_parts(n, reg[n]) for n in wrist_bricks(reg)] or [0])


def _finger_allowance(k: int, hub: bool, reg: dict[str, BrickSpec] | None = None) -> int:
    """Printed parts each of `k` fingers may take, its share of the spec's part cap (spec
    section 6.4 item 5, at most 60 parts per design: validator 4, `MAX_PARTS`): the mount, and
    with a palm the palm and the largest wrist (`_wrist_reserve`), off the top, the rest split
    evenly."""
    from .validate import MAX_PARTS

    top = 1 + ((1 + _wrist_reserve(reg)) if hub else 0)
    return int((MAX_PARTS - top) // k)


def _part_budget(k: int, hub: bool, reg: dict[str, BrickSpec] | None = None,
                 tip_parts: int | None = None) -> int:
    """Printed parts one finger's chain may take (validator 4, MAX_PARTS for the design): the
    finger's allowance (`_finger_allowance`) less the per-finger overhead (root, return strip,
    spool, loop sheet: 4) and the tip, `TIP_RESERVE` while the tip is not drawn, else
    max(TIP_RESERVE, `tip_parts`). Before 2026-10-21 the tip was always 2."""
    tip = TIP_RESERVE if tip_parts is None else max(TIP_RESERVE, int(tip_parts))
    return _finger_allowance(k, hub, reg) - len(FINGER_OVERHEAD) - tip


SPEC_FINGER_COUNTS = (2, 3)   # spec section 4.3: Hub -> Root^k, k in {2, 3}


def _spec_palm(spec: BrickSpec) -> BrickSpec:
    """The palm as the spec's grammar draws it: finger_count 2 or 3 and no `layout` (radial,
    its default). The four-finger bird layouts (2026-10-21, docs/decisions/2026-10-21-palm-layout.md)
    are in the template and the YAML but outside k in {2, 3}; drawing from this view keeps the
    random stream and the design JSON of every derived palm as they were before them."""
    ps = dict(spec.params)
    ps.pop("layout", None)
    fc = ps.get("finger_count")
    if fc is not None and fc.enum is not None:
        ps["finger_count"] = fc.model_copy(update={"enum": [v for v in fc.enum if v in SPEC_FINGER_COUNTS]})
    return spec.model_copy(update={"params": ps})


def _miura_drop_row(f: Finger, reg) -> bool:
    """Shorten finger `f`'s `pad_miura` tip by one row (`length_mm` less one row pitch, so the
    drawn offset inside the row stays), if it has more than MIURA_ROWS_MIN rows and the length
    stays in range. True when a row went."""
    from biogripper.compiler.cad.tips import MIURA_ROWS_MIN, miura_rows

    spec = reg["pad_miura"]
    q = with_defaults(f.tip, spec)
    g = miura_rows(q)
    if g["rows"] <= MIURA_ROWS_MIN:
        return False
    L = float(q["length_mm"]) - (g["fit"] - g["rows"] + 1) * g["pitch"]
    if L < _range(spec, "length_mm")[0]:
        return False
    f.tip.params["length_mm"] = round(L, 2)
    return True


def _fit_parts(d: Design, reg: dict[str, BrickSpec]) -> Design:
    """Hold design `d` to the spec's part cap (spec section 6.4 item 5, `validate.MAX_PARTS`)
    counted with every tip's own part count (`effective.part_count`, 2026-10-21,
    docs/decisions/2026-10-21-part-budget-per-tip.md). The chains were drawn against
    `TIP_RESERVE` parts per tip, before the tips; a design whose tips take more (pad_miura,
    1 + 2 rows) is fitted here, after every draw: first `pad_miura` rows go, one at a time
    from the tip with the most (`_miura_drop_row`), then distal segments, one at a time from the
    finger with the most parts, down to the family's minimum (as `_fit_bed`; locks and anchors
    follow). Consumes no random draws and leaves a design under the cap untouched, so only
    draws that broke the cap change."""
    from .effective import finger_part_count, part_count
    from .validate import MAX_PARTS

    over = part_count(d, reg) - MAX_PARTS
    if over <= 0:
        return d
    from biogripper.compiler.cad.tips import miura_rows

    while over > 0:
        miura = sorted((f for f in d.fingers if f.tip.type == "pad_miura"),
                       key=lambda f: -miura_rows(with_defaults(f.tip, reg["pad_miura"]))["rows"])
        if not any(_miura_drop_row(f, reg) for f in miura):   # the first that can, most rows
            break
        over = part_count(d, reg) - MAX_PARTS

    def keep(f: Finger) -> int:
        fam = f.segments[0].type if f.segments else ""
        return min(MIN_SEGMENTS, SEGMENT_COUNT.get(fam, (MIN_SEGMENTS,))[0])

    while over > 0:
        cands = [f for f in d.fingers if len(f.segments) > keep(f)]
        if not cands:
            break
        f = max(cands, key=lambda f: finger_part_count(f, reg))
        f.segments.pop()
        f.locks = [lk for lk in f.locks if lk.after < len(f.segments) - 1]
        for t in f.tendons:
            t.anchor_segment = min(t.anchor_segment, len(f.segments) - 1)
        over = part_count(d, reg) - MAX_PARTS
    return d


def derive(rng: np.random.Generator, reg: dict[str, BrickSpec], mount: str, provenance: Provenance,
           finger_count: int | None = None) -> Design:
    """Sample one design tree from `mount` (spec section 4.3). A finger mount carries one
    finger per host jaw (2); a palm carries `finger_count` fingers (2 or 3, else sampled).
    Coupled parameters are drawn from what the template rules leave (2026-10-20 couplings)."""
    if mount in FINGER_MOUNTS:
        hub, k = None, 2
    else:
        hub = Brick(type="palm", params=sample_params(rng, _spec_palm(reg["palm"])))
        if finger_count is not None:
            hub.params["finger_count"] = int(finger_count)
        k = int(hub.params["finger_count"])
    fingers = [_finger(rng, reg, mount, _part_budget(k, hub is not None, reg)) for _ in range(k)]
    if hub is not None:
        _couple_palm(rng, reg, hub, fingers, mount)
    wrist = None
    wrists = wrist_bricks(reg)
    if hub is not None and wrists and rng.random() < 0.5:  # b1 has a wrist axis (D5)
        wrist = _wrist(rng, reg, _pick(rng, wrists))
    # the tips' own part counts against the cap, after every draw (2026-10-21)
    return _fit_parts(Design(mount=Brick(type=mount), hub=hub, wrist=wrist, fingers=fingers,
                             provenance=provenance), reg)


MUTATIONS = ("param", "add_seg", "drop_seg", "swap_family", "toggle_lock", "retip", "wrist", "tendon")


def _mutate_param(rng, reg, f: Finger) -> None:
    fam = f.segments[0].type
    spec = reg[fam]
    keys = [k for k, ps in spec.params.items()
            if ps.drawn and ps.min is not None and ps.max is not None and k != "pitch_mm"]
    if not keys or rng.random() < 0.3:  # pitch of one segment
        s = _pick(rng, f.segments)
        lo, hi = _pitch_range(reg[s.type])
        s.params["pitch_mm"] = round(float(np.clip(rng.normal(float(s.params.get("pitch_mm", lo)), 0.15 * (hi - lo)), lo, hi)), 2)
        return
    k = _pick(rng, keys)
    ps = spec.params[k]
    cur = float(f.segments[0].params.get(k, ps.default if ps.default is not None else ps.min))
    v = float(np.clip(rng.normal(cur, 0.15 * (ps.max - ps.min)), ps.min, ps.max))
    v = round(v) if _is_int_param(ps.default, ps.min, ps.max) else round(v, 2)
    for s in f.segments:  # the chain shares its section parameters
        if s.type == fam:
            s.params[k] = v


def _swap_family(rng, reg, f: Finger, mount: str, budget: int | None = None) -> None:
    fams = [x for x in segment_families(reg) if x != f.segments[0].type]
    if not fams:
        return
    new = _pick(rng, fams)
    ch = float(with_defaults(f.tendons[0].route, reg["route"]).get("channel_mm", 1.5)) if f.tendons else 1.5
    segs, ratio = _segments(rng, reg, new, ch=ch, locked=bool(f.locks) and new in LOCKABLE, budget=budget)
    f.segments = segs
    f.locks = _locks(rng, reg, len(segs)) if new in LOCKABLE and f.locks and usable(reg, "intervertebral") else []
    f.taper = Brick(type="taper", params={"kind": "log_spiral", "ratio": round(ratio, 3)} if ratio < 1 else {"kind": "sequence", "ratio": 1.0})
    if new in SERVO_SEGMENTS:
        f.tendons, f.antagonist = [], None
    elif not f.tendons and not (new in PASSIVE_ONLY and mount in FINGER_MOUNTS):
        f.tendons = [_tendon(rng, reg, mount, len(segs) - 1)]
        f.antagonist = Brick(type="return_strip", params=sample_params(rng, reg["return_strip"]))
    for t in f.tendons:
        t.anchor_segment = len(f.segments) - 1
    _fit_bed(f, reg)


def _apply(op: str, m: Design, rng, reg) -> None:
    f = _pick(rng, m.fingers)
    mount = m.mount.type
    if op == "param":
        _mutate_param(rng, reg, f)
        _couple_strip(f, reg)
    elif op == "add_seg" and len(f.segments) < MAX_SEGMENTS:
        f.segments.append(copy.deepcopy(f.segments[-1]))
        for t in f.tendons:
            if t.anchor_segment == len(f.segments) - 2:
                t.anchor_segment += 1
    elif op == "drop_seg" and len(f.segments) > MIN_SEGMENTS:
        f.segments.pop()
        f.locks = [lk for lk in f.locks if lk.after < len(f.segments) - 1]
        for t in f.tendons:
            t.anchor_segment = min(t.anchor_segment, len(f.segments) - 1)
    elif op == "swap_family":
        from .effective import _eff, parts_of

        _swap_family(rng, reg, f, mount, _part_budget(len(m.fingers), m.hub is not None, reg,
                                                      parts_of(f.tip.type, _eff(f.tip, reg))))
        _couple_route(f, reg)
        _couple_strip(f, reg)
    elif op == "toggle_lock":
        if f.locks:
            f.locks = []
        elif f.segments[0].type in LOCKABLE and usable(reg, "intervertebral"):
            f.locks = _locks(rng, reg, len(f.segments))
    elif op == "retip":
        f.tip = _tip(rng, reg)
        _couple_tip(rng, reg, f)
        _couple_strip(f, reg)
        _fit_parts(m, reg)
    elif op == "wrist" and m.hub is not None:
        wrists = wrist_bricks(reg)
        if m.wrist is not None and (not wrists or rng.random() < 0.5):
            m.wrist = None
        elif wrists:
            m.wrist = _wrist(rng, reg, _pick(rng, wrists))
    elif op == "tendon" and f.tendons:
        t = f.tendons[0]
        if rng.random() < 0.5:
            t.route = _route(rng, reg)
            _couple_route(f, reg)
        else:
            t.actuator = _tendon(rng, reg, mount, t.anchor_segment).actuator


def mutate(d: Design, rng: np.random.Generator, reg: dict[str, BrickSpec], max_tries: int = 50) -> Design:
    """One structural or parameter edit; retries until the design_id changes."""
    for _ in range(max_tries):
        m = copy.deepcopy(d)
        _apply(str(rng.choice(MUTATIONS)), m, rng, reg)
        if m.design_id != d.design_id:
            break
    else:  # pragma: no cover - every op on a finger with params changes something within 50 tries
        raise RuntimeError(f"mutate: no change to {d.design_id} after {max_tries} tries")
    m.provenance = Provenance(agent=d.provenance.agent, worker=d.provenance.worker, round=d.provenance.round + 1, parent=d.design_id)
    return m


def crossover(a: Design, b: Design, rng: np.random.Generator) -> Design:
    """Replace one finger of `a` by a copy of one finger of `b`; the parent is `a`."""
    c = copy.deepcopy(a)
    i, j = int(rng.integers(len(c.fingers))), int(rng.integers(len(b.fingers)))
    c.fingers[i] = copy.deepcopy(b.fingers[j])
    if c.mount.type not in FINGER_MOUNTS:  # host_jaw needs a finger mount; fall back to a spool
        for t in c.fingers[i].tendons:
            if t.actuator.type == "host_jaw":
                t.actuator = Brick(type="spool", params={})
    c.provenance = Provenance(agent=a.provenance.agent, worker=a.provenance.worker, round=a.provenance.round + 1, parent=a.design_id)
    return c
