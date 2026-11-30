"""`vertebra` brick: one brittle-star ossicle as a separate pinned TPU segment.

Geometry (decision `docs/decisions/2026-10-14-vertebra-template.md`), part frame of `base.py`:

- Body: a pitch x width x height block. Neighbours abut on their end faces below the joint
  axis; the joint axis is the apex of the V notch, a line along Y on the end face.
- Wedge notch: above the apex each end face is cut back by wedge/2 from vertical, so two
  neighbours form a V of `wedge_deg` on the flexion side (+Z) that closes when the joint has
  flexed by `wedge_deg`. The apex (joint axis) height is set by, in order of priority: the
  flanks never meet below the flexion face (at least 1 mm of top land, so the height stays a
  driving dimension); the spine below the apex holds the pin holes; the apex sits at least
  0.5 mm below the tendon channel (flexion moment arm); a top land of `channel_mm + 2 *
  wall_mm` (and 30 % of the pitch). When the first two win over the moment arm, the solid is
  still valid and `check(params)` reports it for the DfM and readiness critics.
- Tendon channel: diameter `channel_mm`, along X at `wall_mm` below the flexion face (the P5
  1.2 mm palmar skin), so channels line up when flexion faces are flush.
- Pin holes: two 2 mm holes across the width on the extension side (-Z), one per end, for the
  pins that carry the return strip and the link loops (P5 distal vertebrae: "pins through loops
  and holes", thesis p. 62). Below a pitch that fits two holes there is one central hole.
  `pin_holes(p)` reports them in the chain frame; the `link_loop` kit part joins the pins of
  neighbours across each joint (2026-10-16, docs/decisions/2026-10-16-chain-joint-links.md).
- Contact land (`joint`): the end faces below the apex touch over a central band of 40 % of the
  width for `round` and `half_round_lock` (out-of-plane freedom, thesis p. 61), 70 % for
  `rectangular` (against torsion, p. 52) and the full width for `full_width` (P4, p. 55). The
  relief outside the band is 0.4 mm deep, so the bounding box stays pitch x width x height.
- Half-round lock (thesis fig. 46C, P5 lock on the notch flanks): a boss on the distal (+X)
  flank and a matching recess on the proximal (-X) flank of the next vertebra (twin bosses
  either side of the tendon channel, or one on the mid-plane below the channel, whichever is
  larger). The boss is a frustum (base radius r, top 0.5 r, 0.6 r proud): OCCT meshes sphere
  poles into non-watertight STL, and the cone flank centres the lock as the notch closes. Boss
  and recess engage when the notch closes, giving lateral and torsional stability in the curled
  pose. The boss sits far enough from the apex to clear the neighbour in the straight pose, so
  it protrudes past the end plane in X only. `joint: half_round_lock` gives both; `lock_out`
  (boss) and `lock_in` (recess) set them separately, which `assemble.py` uses for a lock
  between two segments.
- One-piece chain (`chain: one_piece`, 2026-11-03, docs/decisions/2026-11-03-vertebra-chain-integrity.md):
  `build(p)` still returns the single segment (the brick's bounding box and its bench part);
  `one_piece(...)` builds a run of segments (and a `pad_plain` tip) in the finger frame as one
  TPU part. Neighbours keep a `ONE_PIECE_GAP_MM` print gap on their end faces up to where the
  notch opens wider than the gap, and are joined by two side bridges at the joint axis (the
  lower of the two apices, where their end faces stop touching): `bridge_mm` thick across the
  flexion plane, `HINGE_LEN_MM` free between `HINGE_SLOT_MM` slots cut into both neighbours,
  from the side face in to the contact band. The lock boss keeps the print gap to the next flank
  (`lock_clearance_mm`, compiler context). Printed on its side (`pin_axis_vertical`): the hinge
  axis is the build direction, so the bridge bends along its extrusion lines.
"""

from __future__ import annotations

import math

from build123d import (
    Align,
    Box,
    BuildPart,
    BuildSketch,
    Cone,
    Cylinder,
    Locations,
    Mode,
    Part,
    Plane,
    Polygon,
    extrude,
)

from .base import PIN_D_MM

LOCK_CLEARANCE_MM = 0.3  # gap between boss and neighbour in the straight pose
LOCK_FIT_MM = 0.2  # recess over boss, radial and in depth (until the fit classes of Task 18)
BOSS_H = 0.6  # boss height over its base radius
BOSS_SINK = 0.3  # boss base sunk this fraction of r into the body (clean union)
RELIEF_MM = 0.4
ARM_MIN_MM = 0.5  # apex at least this far below the channel's lower edge
PIN_WALL_MIN_MM = 0.8  # printability floor (min_wall_mm in the vertebra YAML)
LAND_MIN_MM = 1.0  # top land left between the two half-notches at the shortest pitches
BAND = {"round": 0.4, "half_round_lock": 0.4, "rectangular": 0.7, "full_width": 1.0}
# one-piece chain (2026-11-03): print gap between neighbours, bridge free length, the slots
# above and below the bridge, the bridges' inner edge outside the contact band, the narrowest
# bridge, and the bridges' overlap into the parts for a clean union
ONE_PIECE_GAP_MM = 0.5
HINGE_LEN_MM = 2.0
HINGE_SLOT_MM = 0.6
BRIDGE_BAND_GAP_MM = 0.3
BRIDGE_W_MIN_MM = 1.2
BRIDGE_OVERLAP_MM = 0.4
BRIDGE_MM = 0.8          # the YAML minimum, when a caller passes none
CHAINS = ("loops", "one_piece")


def _f(p: dict, key: str, default: float) -> float:
    v = p.get(key, default)
    return float(default if v is None else v)


class VertebraCAD:
    def geometry(self, p: dict) -> dict:
        """Derived dimensions in the part frame (centred body); shared by build and ports."""
        L, H, W = float(p["pitch_mm"]), float(p["height_mm"]), float(p["width_mm"])
        wedge = _f(p, "wedge_deg", 60.0)
        wall = _f(p, "wall_mm", 1.2)
        ch = _f(p, "channel_mm", 1.5)
        joint = str(p.get("joint", "round"))
        if joint not in BAND:
            raise ValueError(f"vertebra.joint={joint!r}: must be one of {sorted(BAND)}")
        t = math.tan(math.radians(wedge / 2))
        pin_r = (PIN_D_MM + _f(p, "pin_clearance_mm", 0.0)) / 2
        z_ch_nominal = H / 2 - wall - ch / 2
        # apex target: keep a top land over the channel, but never above the channel (the
        # tendon needs a flexion moment arm of at least ARM_MIN_MM below its lower edge)
        land = min(L, max(ch + 2 * wall, 0.3 * L))
        depth = (L - land) / 2 / t
        z_apex = min(H / 2 - depth, z_ch_nominal - ch / 2 - ARM_MIN_MM)
        # spine below the apex holds the pin holes; the pin wall drops to PIN_WALL_MIN_MM
        # before the apex is raised over its target
        pin_wall = max(wall, 1.0)
        if -H / 2 + 2 * (pin_r + pin_wall) > z_apex:
            pin_wall = max(PIN_WALL_MIN_MM, (z_apex + H / 2) / 2 - pin_r)
        pin_edge = pin_r + pin_wall  # hole centre to the nearest outer face
        pin_z = -H / 2 + pin_edge
        # the flanks never meet below the flexion face (height_mm is a driving dimension):
        # at least LAND_MIN_MM of top land stays
        z_apex_land = H / 2 - max(0.0, L / 2 - min(LAND_MIN_MM, 0.2 * L) / 2) / t
        z_apex = min(max(z_apex, pin_z + pin_edge, z_apex_land), H / 2 - 0.1)
        pin_x = L / 2 - pin_edge
        pins_x = [-pin_x, pin_x] if pin_x >= pin_edge else [0.0]
        # the two flanks meet below the flexion face when the notch is wider than the pitch;
        # the channel then drops under the ridge to keep a roof of wall_mm
        z_ridge = min(H / 2, z_apex + (L / 2) / t)
        z_ch = min(z_ch_nominal, z_ridge - wall - ch / 2)
        flank_len = (z_ridge - z_apex) / math.cos(math.radians(wedge / 2))
        return {"L": L, "H": H, "W": W, "wedge": wedge, "t": t, "wall": wall, "ch": ch, "joint": joint,
                    "pin_r": pin_r, "pin_z": pin_z, "pins_x": pins_x, "pin_wall": pin_wall,
                    "z_apex": z_apex, "z_ridge": z_ridge, "z_ch": z_ch, "flank_len": flank_len,
                    "moment_arm_mm": z_ch - z_apex}

    def _lock(self, g: dict, p: dict) -> tuple[float, list[tuple[float, float, float]]] | None:
        """Boss base radius and centres on the +X flank, or None if no boss of 0.8 mm fits.

        Two candidates, the larger boss wins: twin bosses either side of the tendon channel
        (y = +-y_d, any height on the flank), or one boss on the mid-plane between the apex
        and the channel. Either way the channel never cuts a boss.
        """
        half = math.radians(g["wedge"] / 2)
        k = 1 / math.sin(2 * half)  # flank distance from the apex per mm of straight-pose gap
        want = _f(p, "lock_r_mm", 0.2 * min(g["W"], g["H"]))
        side_room = g["W"] / 2 - g["wall"]  # boss edge stays wall_mm inside the side face
        # twin bosses: radius limited by the flank length and by the room beside the channel
        clear = _f(p, "lock_clearance_mm", LOCK_CLEARANCE_MM)   # one-piece: the print gap
        r_flank = (g["flank_len"] - clear * k) / (k + 1)
        r_twin = min(want, r_flank, (side_room - g["ch"] / 2 - g["wall"]) / 2)
        # single boss: must end before the channel crosses the flank
        s_ch = (g["z_ch"] - g["ch"] / 2 - g["wall"] / 2 - g["z_apex"]) / math.cos(half)
        r_single = min(want, (s_ch - clear * k) / (k + 1), side_room)
        r = max(r_twin, r_single)
        if r < 0.8:
            return None
        s = (r + _f(p, "lock_clearance_mm", LOCK_CLEARANCE_MM)) * k
        cx = g["L"] / 2 - s * math.sin(half)
        cz = g["z_apex"] + s * math.cos(half)
        if r_twin >= r_single:
            y_d = g["ch"] / 2 + g["wall"] + r
            return r, [(cx, y_d, cz), (cx, -y_d, cz)]
        return r, [(cx, 0.0, cz)]

    def build(self, p: dict) -> Part:
        g = self.geometry(p)
        L, H, W, t = g["L"], g["H"], g["W"], g["t"]
        lock_out = bool(p.get("lock_out", g["joint"] == "half_round_lock"))
        lock_in = bool(p.get("lock_in", g["joint"] == "half_round_lock"))
        lock = self._lock(g, p) if (lock_out or lock_in) else None
        top = H / 2 + 1.0
        with BuildPart() as bp:
            Box(L, W, H)
            # wedge notch: cut each end above the apex back by wedge/2
            for sx in (1, -1):
                xa = sx * L / 2
                pts = [(xa, g["z_apex"]), (xa - sx * (top - g["z_apex"]) * t, top),
                       (xa + sx * 1.0, top), (xa + sx * 1.0, g["z_apex"])]
                with BuildSketch(Plane.XZ):
                    Polygon(*pts, align=None)
                extrude(amount=W, both=True, mode=Mode.SUBTRACT)
            # contact land: relieve the end faces outside the central band, below the apex
            band = BAND[g["joint"]] * W
            if band < W:
                side = (W - band) / 2
                zh = g["z_apex"] + H / 2
                for sx in (1, -1):
                    for sy in (1, -1):
                        with Locations((sx * (L / 2 - RELIEF_MM / 2), sy * (band / 2 + side / 2),
                                        -H / 2 + zh / 2)):
                            Box(RELIEF_MM + 0.01, side + 0.01, zh + 0.01, mode=Mode.SUBTRACT)
            if lock is not None:
                r, centres = lock
                # Boss: a frustum on the flank normal (base radius r, top 0.5 r, BOSS_H * r
                # proud), its base sunk BOSS_SINK * r into the body; recess: the same frustum
                # plus LOCK_FIT_MM, opening on the other flank. A frustum rather than a sphere
                # because OCCT tessellates sphere poles into non-watertight STL; its cone flank
                # also centres the lock as the notch closes (the 45 degree chamfer of fig. 46C).
                h = g["wedge"] / 2
                nx, nz = math.cos(math.radians(h)), math.sin(math.radians(h))
                sink, proud = BOSS_SINK * r, BOSS_H * r
                base = (Align.CENTER, Align.CENTER, Align.MIN)
                if lock_out:
                    # one boss per boolean: two bosses fused first form a two-solid result
                    # whose solid order OCCT draws from a pointer-keyed map, so the face
                    # order and the STL bytes changed run to run
                    # (docs/decisions/2026-10-21-stl-export-determinism.md)
                    for cx, cy, cz in centres:
                        with BuildPart() as boss:
                            with Locations((cx - sink * nx, cy, cz - sink * nz)):
                                Cone(r, 0.5 * r, sink + proud, rotation=(0, 90 - h, 0),
                                     align=base)
                            Box(L + 4 * r, W, H, mode=Mode.INTERSECT)
                        bp.part = bp.part + boss.part
                if lock_in:
                    f = LOCK_FIT_MM
                    with Locations(*[(-cx - sink * nx, cy, cz + sink * nz)
                                     for cx, cy, cz in centres]):
                        Cone(r + f, 0.5 * r + f, sink + proud + f, rotation=(0, 90 + h, 0),
                             align=base, mode=Mode.SUBTRACT)
            # pin holes across the width on the extension side
            with Locations(*[(x, 0, g["pin_z"]) for x in g["pins_x"]]):
                Cylinder(g["pin_r"], W + 2, rotation=(90, 0, 0), mode=Mode.SUBTRACT)
            # tendon channel, cut last so the lock never blocks it
            with Locations((0, 0, g["z_ch"])):
                Cylinder(g["ch"] / 2, L + 4 * max(g["W"], g["H"]), rotation=(0, 90, 0),
                         mode=Mode.SUBTRACT)
        return bp.part

    def check(self, p: dict) -> list[str]:
        """Geometric feasibility warnings for parameters that build but do not work as a joint.

        The DfM and readiness critics read these; the template still returns a valid solid.
        """
        g = self.geometry(p)
        out = []
        if g["moment_arm_mm"] < g["ch"] / 2 + ARM_MIN_MM - 1e-6:
            out.append(
                f"vertebra: tendon channel {g['moment_arm_mm']:.2f} mm above the joint axis, "
                f"needs {g['ch'] / 2 + ARM_MIN_MM:.2f} (pitch too short for the wedge, or "
                f"height too low for wall and channel)"
            )
        if g["pin_wall"] < max(g["wall"], 1.0) - 1e-6:
            out.append(f"vertebra: pin wall reduced to {g['pin_wall']:.2f} mm")
        lock = self._lock(g, p)
        # the same flags as `build`: explicit lock_out / lock_in (the compiler's lock context)
        # win over the `joint` default
        hr = g["joint"] == "half_round_lock"
        wants_lock = bool(p.get("lock_out", hr)) or bool(p.get("lock_in", hr))
        if wants_lock and lock is None:
            out.append("vertebra: no room for the half-round lock boss on the flank")
        chain = str(p.get("chain") or "loops")
        if chain not in CHAINS:
            out.append(f"vertebra: chain {chain!r}, one of {CHAINS}")
        elif chain == "one_piece" and str(p.get("material") or "tpu95a") != "tpu95a":
            out.append(f"vertebra: chain one_piece needs tpu95a bridges, not {p.get('material')}")
        return out

    def pin_holes(self, p: dict) -> dict:
        """Pin hole centres [x, z] in the chain frame, and the part's section, for the joint
        links (`links.chain_links`, docs/decisions/2026-10-16-chain-joint-links.md)."""
        g = self.geometry(p)
        return {"pins": [[g["L"] / 2 + x, g["pin_z"] - g["H"] / 2] for x in g["pins_x"]],
                "L": g["L"], "W": g["W"], "H": g["H"],
                "apex_z": g["z_apex"] - g["H"] / 2, "half_wedge_deg": g["wedge"] / 2}

    def channel_ports(self, p: dict) -> list[dict]:
        """Tendon channel entry and exit in the chain frame (see `base.py`)."""
        g = self.geometry(p)
        z = g["z_ch"] - g["H"] / 2
        return [
            {"name": "tendon_in", "kind": "tendon", "point": [0.0, 0.0, z],
             "dir": [1.0, 0.0, 0.0], "diameter_mm": g["ch"]},
            {"name": "tendon_out", "kind": "tendon", "point": [g["L"], 0.0, z],
             "dir": [1.0, 0.0, 0.0], "diameter_mm": g["ch"]},
        ]


def _opening_top(za: float, hwa: float, zb: float | None, hwb: float, gap: float) -> float:
    """Lowest z (chain frame) above which the notch between two neighbours is at least `gap`
    wide: side a cut back by (z - za) tan(hwa), side b (None: a flat tip face) by
    (z - zb) tan(hwb)."""
    def opening(z: float) -> float:
        o = max(0.0, z - za) * math.tan(math.radians(hwa))
        if zb is not None:
            o += max(0.0, z - zb) * math.tan(math.radians(hwb))
        return o
    lo = max(za, zb if zb is not None else za)
    hi = lo + 50.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if opening(mid) < gap else (lo, mid)
    return hi


def one_piece_joints(segs: list[dict], tip: dict | None = None,
                     bridge_mm: float | None = None) -> list[dict]:
    """The bridges of a one-piece run, finger frame, without building anything.

    `segs`: [{"p": effective vertebra parameters, "x0": proximal plane}] in order; `tip`:
    {"x0", "W", "H"} of a tip that joins the run, or None. Per joint: the plane `x_mm`, the axis
    height `axis_z_mm` (the lower apex), the gap cut's top `gap_top_z_mm`, the bridges' band
    `y_mm` [inner, outer] (mirrored), width, thickness, free length, the closure angle and the
    bending strain of the bridge's outer fibre at closure, t theta / (2 l)."""
    v = VertebraCAD()
    t = float(bridge_mm if bridge_mm is not None else
              _f(segs[0]["p"], "bridge_mm", BRIDGE_MM) if segs else BRIDGE_MM)
    geo = [v.geometry(s["p"]) for s in segs]
    sides = [{"x0": float(s["x0"]), "W": g["W"], "H": g["H"], "apex": g["z_apex"] - g["H"] / 2,
              "hw": g["wedge"] / 2, "band": BAND[g["joint"]] * g["W"] / 2} for s, g in zip(segs, geo, strict=True)]
    if tip is not None:
        sides.append({"x0": float(tip["x0"]), "W": float(tip["W"]), "H": float(tip["H"]),
                      "apex": None, "hw": 0.0, "band": 0.0})
    out = []
    for k in range(len(sides) - 1):
        a, b = sides[k], sides[k + 1]
        z_axis = a["apex"] if b["apex"] is None else min(a["apex"], b["apex"])
        top = _opening_top(a["apex"], a["hw"], b["apex"], b["hw"], ONE_PIECE_GAP_MM)
        y_out = min(a["W"], b["W"]) / 2
        w = max(BRIDGE_W_MIN_MM, y_out - max(a["band"], b["band"]) - BRIDGE_BAND_GAP_MM)
        w = min(w, y_out)
        close = a["hw"] + b["hw"]
        out.append({"joint_in_run": k, "x_mm": round(b["x0"], 4), "axis_z_mm": round(z_axis, 4),
                    "gap_mm": ONE_PIECE_GAP_MM, "gap_top_z_mm": round(top, 4),
                    "y_mm": [round(y_out - w, 4), round(y_out, 4)], "width_mm": round(w, 4),
                    "count": 2, "thickness_mm": t, "free_length_mm": HINGE_LEN_MM,
                    "slot_mm": HINGE_SLOT_MM, "closure_deg": round(close, 3),
                    "strain_at_closure": round(t * math.radians(close) / (2 * HINGE_LEN_MM), 4)})
    return out


def bridge_stiffness_nmm_per_rad(j: dict, modulus_mpa: float) -> float:
    """Bending stiffness the two bridges of a joint add about its axis, N mm per rad:
    2 E (w t^3 / 12) / l (Euler-Bernoulli, small rotation, both ends clamped in the parts)."""
    t, w, l = float(j["thickness_mm"]), float(j["width_mm"]), float(j["free_length_mm"])
    return 2 * modulus_mpa * w * t ** 3 / 12 / l


def one_piece(segs: list[dict], tip: dict | None = None, bridge_mm: float | None = None) -> Part:
    """One TPU part, finger frame (x along the chain, z = 0 on the flexion face): the segments
    of a one-piece run (`segs`: [{"p", "x0"}]) and a tip that joins it (`tip`: {"part" in its
    part frame, "x0", "L", "W", "H"}), cut apart by the print gap and joined by the bridges of
    `one_piece_joints`."""
    from build123d import Pos

    v = VertebraCAD()
    joints = one_piece_joints(segs, tip, bridge_mm)
    solids = []
    for s in segs:
        g = v.geometry(s["p"])
        solids.append(v.build(s["p"]).moved(Pos(float(s["x0"]) + g["L"] / 2, 0, -g["H"] / 2)))
    if tip is not None:
        solids.append(tip["part"].moved(Pos(float(tip["x0"]) + float(tip["L"]) / 2, 0,
                                            -float(tip["H"]) / 2)))
    W = max(max(sol.bounding_box().size.Y for sol in solids), 1.0) + 4.0
    zlo = min(sol.bounding_box().min.Z for sol in solids) - 1.0
    bridges = []
    for k, j in enumerate(joints):
        x, za, t = j["x_mm"], j["axis_z_mm"], j["thickness_mm"]
        g2, l2 = j["gap_mm"] / 2, j["free_length_mm"] / 2
        yi, yo = j["y_mm"]
        cuts = [Box(2 * g2, W, j["gap_top_z_mm"] - zlo, align=(Align.CENTER, Align.CENTER, Align.MIN))
                .moved(Pos(x, 0, zlo))]
        h = t + 2 * j["slot_mm"]
        for sy in (1, -1):
            yc = sy * (yi + (W / 2 - yi) / 2)
            cuts.append(Box(2 * l2, W / 2 - yi, h).moved(Pos(x, yc, za - t / 2)))
        for c in cuts:   # only the two neighbours reach the joint (pitch >= 3 mm)
            solids[k] = solids[k] - c
            solids[k + 1] = solids[k + 1] - c
        for sy in (1, -1):
            yc = sy * (yi + yo) / 2
            bridges.append(Box(2 * (l2 + BRIDGE_OVERLAP_MM), yo - yi, t).moved(Pos(x, yc, za - t / 2)))
    part = solids[0]
    for sol in [*solids[1:], *bridges]:
        part = part + sol
    return part


__all__ = ["BRIDGE_MM", "CHAINS", "HINGE_LEN_MM", "ONE_PIECE_GAP_MM", "VertebraCAD",
           "bridge_stiffness_nmm_per_rad", "one_piece", "one_piece_joints"]
