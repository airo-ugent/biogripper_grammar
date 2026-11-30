"""`link_loop` kit part and the chain-joint rules: link loops, pin lengths, return-strip anchors.

Decision `docs/decisions/2026-10-16-chain-joint-links.md`. Part frame of `base.py`.

Why: vertebrae, root and tip each carry their own 2 mm pin holes about 2.2 mm from their own
end faces, so one pin cannot join two neighbours. As in the Nijs P5 (thesis p. 62: "pins
through loops and holes") every hole takes a pin whose ends stand proud of both side faces,
and a flat TPU 95A loop on each side links the pin of part n to the pin of part n + 1 across
the joint. The tendon and the return strip hold the chain in compression; the loops keep it
from coming apart and give the joint its out-of-plane freedom (no full-width hinge).

`LinkLoopCAD` builds one loop: a stadium ring (a tiny flat belt) lying in the XZ plane,
`thickness_mm` along Y (the pin axis, printed flat: orientation `pin_axis_vertical`). Its slot
is `PIN_D_MM + eye_clearance_mm` wide (2.3 mm at the default 0.3 mm, the kit fit clearance
until the Task 18 fit classes) and its slot centres are `centre_mm` apart, the pin spacing
minus the same clearance, so the loop is just taut on nominal pins with the end faces in
contact (TPU holes print about 0.2 mm small, which gives the loop a light preload).
`band_mm` is the ring wall. Bounding box: (`centre_mm` + slot + 2 band) x `thickness_mm` x
(slot + 2 band).

`chain_links(parts)` applies the joint rule to an ordered chain (root, segments, tip), each
with its pin holes in the finger frame (x along the chain, z = 0 on the flexion face) and
its width:

- Joint k links the distal-most pin of part k with the proximal-most pin of part k + 1; two
  loops per joint, one per side. A part with one central pin carries both of its joints' loops
  on that pin.
- Loops sit outside the wider of the two parts: inner face at max(W_k, W_k+1) / 2 +
  `LOOP_GAP_MM`. A second loop on the same pin stacks outside the first (another gap).
- The return strip's end cheeks (`ReturnStripCAD`, yoke ends) sit on the pin ends outside the
  loops of the root pin and of the tip pin, another gap further out.
- Pin length = 2 x (outermost loop or cheek face + `PIN_PROUD_MM`), rounded up to 0.5 mm: on
  the first finger the rule "width + 2 x loop thickness + clearance" with the stacking, the
  neighbour's width and the cheeks folded in.

The return strip spans from the root's pin to the tip's pin (the tendon ends in the tip, so
every joint it flexes, the tip joint included, gets the antagonist). Its hole span is the
length of the strip's contact line between the feet of the two pins, along the lower convex
hull of the dorsal faces (the strip lies taut on the dorsal corners in the straight pose, as
`scripts/assembled_render.py` lays it), so it is just taut at rest and stretches as the
finger curls. `rise_mm` is each pin's height above the hull at its foot.
"""

from __future__ import annotations

import itertools
import math

from build123d import Box, BuildPart, Cylinder, Locations, Mode, Part

from .base import PIN_D_MM
from .kit import FIT_CLEARANCE_MM, compound, f

LOOP_T_MM = 1.2          # loop thickness along the pin: 8 layers at 0.15 mm
LOOP_BAND_MM = 1.0       # ring wall around the slot (min_wall_mm 0.8 for tpu95a)
LOOP_GAP_MM = 0.2        # side face to loop, loop to loop, loop to strip cheek
PIN_PROUD_MM = 0.5       # pin end past the outermost loop or cheek
PIN_STEP_MM = 0.5        # pin lengths are cut to 0.5 mm steps
PIN_STEEL_G_PER_MM = 7.85e-3 * math.pi * (PIN_D_MM / 2) ** 2   # 0.0247 g per mm of 2 mm rod
SHEET_GAP_MM = 3.0       # loops of one finger laid out on one sheet (one STL, one plate)


def _dims(p: dict) -> dict:
    eye = PIN_D_MM + f(p, "eye_clearance_mm", FIT_CLEARANCE_MM)
    band = f(p, "band_mm", LOOP_BAND_MM)
    c = f(p, "centre_mm", 4.1)
    return {"c": c, "eye": eye, "band": band, "t": f(p, "thickness_mm", LOOP_T_MM),
            "L": c + eye + 2 * band, "H": eye + 2 * band}


class LinkLoopCAD:
    def dims(self, p: dict) -> dict:
        return _dims(p)

    def build(self, p: dict) -> Part:
        g = _dims(p)
        r_out, r_in = g["H"] / 2, g["eye"] / 2
        with BuildPart() as bp:
            # stadium ring: box plus two end cylinders, minus the slot (box plus two cylinders)
            Box(g["c"], g["t"], g["H"])
            with Locations((-g["c"] / 2, 0, 0), (g["c"] / 2, 0, 0)):
                Cylinder(r_out, g["t"], rotation=(90, 0, 0))
            Box(g["c"], g["t"] + 2, g["eye"], mode=Mode.SUBTRACT)
            with Locations((-g["c"] / 2, 0, 0), (g["c"] / 2, 0, 0)):
                Cylinder(r_in, g["t"] + 2, rotation=(90, 0, 0), mode=Mode.SUBTRACT)
        return bp.part

    def sheet(self, centres: list[float], p: dict | None = None) -> Part:
        """All loops of one finger as disjoint solids on one sheet (rows along X, stacked in Z,
        which is the bed's Y once the part is laid `pin_axis_vertical`)."""
        base = dict(p or {})
        loops = [self.build({**base, "centre_mm": c}) for c in centres]
        dims = [_dims({**base, "centre_mm": c}) for c in centres]
        cols = max(1, math.ceil(math.sqrt(len(loops) * 2)))   # about twice as wide as deep
        row_h = max(d["H"] for d in dims) + SHEET_GAP_MM
        placed, x, k = [], 0.0, 0
        for i, (lp, d) in enumerate(zip(loops, dims, strict=True)):
            if i and i % cols == 0:
                x, k = 0.0, k + 1
            placed.append(lp.translate((x + d["L"] / 2, 0, -k * row_h)))
            x += d["L"] + SHEET_GAP_MM
        return compound(placed)

    def check(self, p: dict) -> list[str]:
        g = _dims(p)
        out = []
        if g["c"] < g["eye"] + 0.2:
            out.append(f"link_loop: slot centres {g['c']:.2f} mm apart leave no straight band")
        return out


def _ceil_step(x: float, step: float = PIN_STEP_MM) -> float:
    return round(math.ceil(x / step - 1e-9) * step, 2)


def lower_hull(points: list[tuple[float, float]]) -> list[tuple[float, float]]:
    """Lower convex hull (smallest z) of (x, z) points, sorted by x (monotone chain)."""
    pts = sorted(set(points))
    hull: list[tuple[float, float]] = []
    for p in pts:
        while len(hull) >= 2:
            (x1, z1), (x2, z2) = hull[-2], hull[-1]
            if (x2 - x1) * (p[1] - z1) - (z2 - z1) * (p[0] - x1) <= 0:
                hull.pop()
            else:
                break
        hull.append(p)
    return hull


def _hull_z(hull: list[tuple[float, float]], x: float) -> float:
    for (x1, z1), (x2, z2) in itertools.pairwise(hull):
        if x1 - 1e-9 <= x <= x2 + 1e-9:
            return z1 + (z2 - z1) * (x - x1) / (x2 - x1) if x2 > x1 else min(z1, z2)
    return hull[0][1] if x < hull[0][0] else hull[-1][1]


def _hull_length(hull: list[tuple[float, float]], xa: float, xb: float) -> float:
    pts = [(xa, _hull_z(hull, xa))] + [p for p in hull if xa < p[0] < xb] + \
          [(xb, _hull_z(hull, xb))]
    return sum(math.dist(a, b) for a, b in itertools.pairwise(pts))


def chain_links(parts: list[dict], strip: bool = True, loop: dict | None = None,
                cheek_t_mm: float | None = None) -> dict:
    """Joints, pins and return-strip anchors of one finger chain.

    `parts`: ordered root, segments, tip, each {"part", "x0", "x1", "W", "H", "pins": [[x, z]]}
    in the finger frame (x0, x1 the part's extent along x; flexion faces at z = 0, dorsal face
    at z = -H). A part without pins (a segment family without pin2 holes in this rule) breaks
    the chain there: its joints are listed with `linked: false`.
    """
    from .tendon import STRIP_CHEEK_T_MM

    lp = dict(loop or {})
    t = f(lp, "thickness_mm", LOOP_T_MM)
    eye_cl = f(lp, "eye_clearance_mm", FIT_CLEARANCE_MM)
    cheek_t = STRIP_CHEEK_T_MM if cheek_t_mm is None else cheek_t_mm
    pins: list[dict] = []
    index: dict[tuple[int, int], int] = {}
    for a, prt in enumerate(parts):
        for b, (x, z) in enumerate(prt.get("pins") or []):
            index[(a, b)] = len(pins)
            pins.append({"part": prt["part"], "x_mm": round(float(x), 3),
                         "z_mm": round(float(z), 3), "part_width_mm": float(prt["W"]),
                         "outer_mm": float(prt["W"]) / 2, "loops_per_side": 0,
                         "strip_cheek": False, "planes": []})

    def free(P: dict, y: float, w: float) -> bool:
        return all(y + w + LOOP_GAP_MM <= a or y >= b + LOOP_GAP_MM for a, b in P["planes"])

    def plane(Ps: list[dict], base: float, w: float) -> float:
        """Lowest plane at or outside `base` that is free on every pin of `Ps` (a part with
        one central pin carries its two joints' loops in alternating inner and outer planes,
        so the stack never grows along a run of single-pin segments)."""
        cands = sorted({base, *[b + LOOP_GAP_MM for P in Ps for _, b in P["planes"]]})
        y = next(c for c in cands if c >= base and all(free(P, c, w) for P in Ps))
        for P in Ps:
            P["planes"].append((y, y + w))
            P["outer_mm"] = max(P["outer_mm"], y + w)
        return y

    joints = []
    for a in range(len(parts) - 1):
        pa, pb = parts[a], parts[a + 1]
        j = {"joint": a, "proximal": pa["part"], "distal": pb["part"]}
        # one-piece chain (2026-11-03, `effective.joint_kinds`): no loops inside the part, and
        # none at its joint to the root (the return strip and the tendon hold that one)
        if pa.get("piece") and pa.get("piece") == pb.get("piece"):
            joints.append({**j, "linked": False, "bridged": True, "piece": pa["piece"],
                           "reason": f"inside the one-piece part {pa['piece']}: TPU bridges"})
            continue
        if a == 0 and pb.get("piece"):
            joints.append({**j, "linked": False, "bridged": False, "piece": pb["piece"],
                           "reason": f"root joint of the one-piece part {pb['piece']}: held by the "
                                     "return strip's yoke on the root pin and the tendon"})
            continue
        if not pa.get("pins") or not pb.get("pins"):
            joints.append({**j, "linked": False,
                           "reason": "no pin2 hole data for "
                                     + ", ".join(p["part"] for p in (pa, pb) if not p.get("pins"))})
            continue
        ia = index[(a, max(range(len(pa["pins"])), key=lambda b: pa["pins"][b][0]))]
        ib = index[(a + 1, min(range(len(pb["pins"])), key=lambda b: pb["pins"][b][0]))]
        A, B = pins[ia], pins[ib]
        s = math.hypot(B["x_mm"] - A["x_mm"], B["z_mm"] - A["z_mm"])
        # loops outside the wider of the two parts
        y_in = plane([A, B], max(pa["W"], pb["W"]) / 2 + LOOP_GAP_MM, t)
        for P in (A, B):
            P["loops_per_side"] += 1
        c = round(s - eye_cl, 1)
        jj = {**j, "linked": True, "pins": [ia, ib], "pin_spacing_mm": round(s, 3),
              "loop_centre_mm": c, "loop_inner_y_mm": round(y_in, 2), "loops": 2}
        # the joint axis is the notch apex (vertebra.py): the pins below it move apart as the
        # joint flexes; spacing when the notch is closed (both half-wedges, or one at a root or
        # tip without a notch)
        apex = [q["apex_z"] for q in (pa, pb) if "apex_z" in q]
        if apex:
            close = math.radians(sum(q.get("half_wedge_deg", 0.0) for q in (pa, pb)))
            ax, az = float(pb["x0"]), max(apex)
            bx, bz = B["x_mm"] - ax, B["z_mm"] - az
            nx = bx * math.cos(close) - bz * math.sin(close) + ax
            nz = bx * math.sin(close) + bz * math.cos(close) + az
            s1 = math.hypot(nx - A["x_mm"], nz - A["z_mm"])
            jj.update(axis_xz_mm=[round(ax, 3), round(az, 3)],
                      closure_deg=round(math.degrees(close), 2),
                      pin_spacing_closed_mm=round(s1, 3),
                      loop_stretch_closed_mm=round(s1 - s, 3))
        joints.append(jj)
    out = {"joints": joints, "pins": pins, "loop_thickness_mm": t}
    if strip and parts[0].get("pins") and parts[-1].get("pins") and len(parts) > 1:
        # root: its distal-most pin; tip: its proximal-most pin
        r0, tn = parts[0]["pins"], parts[-1]["pins"]
        ends = [index[(0, max(range(len(r0)), key=lambda b: r0[b][0]))],
                index[(len(parts) - 1, min(range(len(tn)), key=lambda b: tn[b][0]))]]
        xa, xb = pins[ends[0]]["x_mm"], pins[ends[1]]["x_mm"]
        # the strip's contact line: taut over the dorsal corners between the two anchor pins,
        # lying on the anchor parts' dorsal faces at the pins
        corners = [(xa, -float(parts[0]["H"])), (xb, -float(parts[-1]["H"]))]
        for prt in parts:
            for x in (float(prt["x0"]), float(prt["x1"])):
                if xa < x < xb:
                    corners.append((x, -float(prt["H"])))
        hull = lower_hull(corners)
        yoke, rise = [], []
        for i in ends:
            P = pins[i]
            # cheeks outside the loops on the anchor pin (which already clear the neighbour)
            y_in = plane([P], P["outer_mm"] + LOOP_GAP_MM, cheek_t)
            P["strip_cheek"] = True
            yoke.append(round(2 * y_in, 2))
            rise.append(round(P["z_mm"] - _hull_z(hull, P["x_mm"]), 3))
        span = _hull_length(hull, xa, xb)
        out["return_strip"] = {"pins": ends, "anchors": [pins[i]["part"] for i in ends],
                               "hole_span_mm": round(span, 2), "rise_mm": rise,
                               "yoke_in_mm": yoke,
                               "contact_line": [[round(x, 3), round(z, 3)] for x, z in hull]}
    for P in pins:
        P["length_mm"] = _ceil_step(2 * (P["outer_mm"] + PIN_PROUD_MM))
        P["outer_mm"] = round(P["outer_mm"], 3)
        P["planes"] = [[round(a, 3), round(b, 3)] for a, b in P["planes"]]
    return out


# --- the chain without building it: one rule for the compiler and the validator ------------

def link_part(cad, p: dict, name: str, span: tuple[float, float | None] | None) -> dict:
    """A chain part for `chain_links`: its pin holes moved into the finger frame. `span` is the
    part's (x0, x1) along the chain; None for the root (x = 0 on its distal face), (x0, None)
    for the tip (x0 its proximal face). Reads only the template's analytic `pin_holes`."""
    if cad is None or not hasattr(cad, "pin_holes"):
        x0, x1 = span if span is not None else (0.0, 0.0)
        return {"part": name, "x0": x0, "x1": x1 if x1 is not None else x0, "W": 0.0, "H": 0.0,
                "pins": []}
    h = cad.pin_holes(p)
    if span is None:
        x0, x1, dx = -h["L"], 0.0, 0.0
    else:
        x0 = span[0]
        x1 = span[1] if span[1] is not None else x0 + h["L"]
        dx = x0
    return {"part": name, "x0": x0, "x1": x1, "W": h["W"], "H": h["H"],
            "pins": [[x + dx, z] for x, z in h["pins"]],
            **{k: h[k] for k in ("apex_z", "half_wedge_deg") if k in h}}


def segment_length(cad, p: dict) -> float:
    """A segment's length along the chain: the template's `chain_length`, else `pitch_mm`."""
    if cad is not None and hasattr(cad, "chain_length"):
        return float(cad.chain_length(p))
    return float(p.get("pitch_mm", 0.0))


def antagonist_params(links: dict, chain_mm: float) -> dict:
    """The context the compiler gives the finger's antagonist: for a return strip anchored on
    the root's and the tip's pins, `length_mm` = hole span + 2 x `STRIP_END_MM`, `rise_mm` and
    `yoke_in_mm` per end; with no pin at one end (or another antagonist) the chain length."""
    from .tendon import STRIP_END_MM

    rs = links.get("return_strip")
    if rs is None:   # no pin at one end: the strip keeps the chain length (glued)
        return {"length_mm": chain_mm}
    return {"length_mm": round(rs["hole_span_mm"] + 2 * STRIP_END_MM, 2),
            "rise_mm": rs["rise_mm"], "yoke_in_mm": rs["yoke_in_mm"]}


def _template_or_none(spec):
    from .base import MissingTemplate, load_cad

    try:
        return load_cad(spec)
    except (MissingTemplate, NotImplementedError):
        return None


def antagonist_context(f, reg: dict, ctx: dict[int, dict]) -> dict:
    """`antagonist_params` for finger `f` without building a part: the chain (root, segments,
    tip) laid out from the effective parameters in `ctx` (`grammar.effective.brick_contexts`,
    the parameters the compiler emits them with), through `link_part`, `segment_length` and
    `chain_links` as `assemble.compile_design` does. The validator checks the strip with it."""
    from biogripper.grammar.bricks import with_defaults

    def params(b) -> dict:
        return ctx[id(b)] if id(b) in ctx else with_defaults(b, reg[b.type])

    def cad_of(b):
        return _template_or_none(reg[b.type]) if b.type in reg else None

    chain = [link_part(cad_of(f.root), params(f.root), "root", None)]
    x0 = 0.0
    for j, s in enumerate(f.segments):
        cad, p = cad_of(s), params(s)
        length = segment_length(cad, p)
        chain.append(link_part(cad, p, f"seg{j:02d}", (x0, x0 + length)))
        x0 += length
    chain.append(link_part(cad_of(f.tip), params(f.tip), "tip", (x0, None)))
    mark_pieces(chain, f, reg)
    strip = f.antagonist is not None and f.antagonist.type == "return_strip"
    return antagonist_params(chain_links(chain, strip=strip), x0)


def mark_pieces(chain: list[dict], f, reg: dict) -> list[dict]:
    """Set `piece` on the chain parts (root, segments, tip) built into a one-piece part
    (`effective.one_piece_runs`, 2026-11-03), as `assemble.compile_design` does."""
    from biogripper.grammar.effective import one_piece_runs

    for r in one_piece_runs(f, reg):
        for j in r["segments"]:
            chain[j + 1]["piece"] = r["name"]
        if r["tip"]:
            chain[-1]["piece"] = r["name"]
    return chain


__all__ = ["LOOP_T_MM", "LinkLoopCAD", "antagonist_context", "antagonist_params", "chain_links",
           "link_part", "lower_hull", "mark_pieces", "segment_length"]
