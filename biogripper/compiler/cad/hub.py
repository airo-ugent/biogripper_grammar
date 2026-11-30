"""Hub bricks: `palm` (brittle-star central disc) and `finger_root`.

Palm frame: fingers on +Z, mount on -Z, disc centred on the Z axis. Root frame: the part frame
of `base.py` (+X distal along the finger, +Z flexion side, which faces the palm centre).

Fastening (decision `docs/decisions/2026-10-14-task-12-templates.md`): the mount (or wrist)
screws into four M3 inserts on the palm's underside (kit hub pattern, `kit.py`); each finger
root sits in a 1 mm locating pocket on the palm's top and is held by two M3 screws that run the
length of the root, from counterbores in its distal face, into two inserts in the palm. Every
screw is reachable from outside with the gripper assembled, so a finger comes off without
taking the palm off the robot.
"""

from __future__ import annotations

import math

from build123d import (
    Box,
    BuildPart,
    BuildSketch,
    Cylinder,
    Locations,
    Mode,
    Part,
    Plane,
    Polygon,
    extrude,
)

from .kit import (
    INSERT_DEPTH_MM,
    INSERT_R,
    M3_CLEAR_MM,
    PIN_R,
    ROOT_M3_SPACING_MM,
    f,
    hub_pattern,
)

ROOT_SCREW_SPACING_MM = ROOT_M3_SPACING_MM   # along the root width (palm tangential)
ROOT_CB_D_MM = 6.0               # DIN 7984 low-head M3 counterbore
ROOT_CB_DEPTH_MM = 2.5
ROOT_MIN_W_MM = ROOT_SCREW_SPACING_MM + ROOT_CB_D_MM + 2 * 0.8   # 17.6
ROOT_MIN_H_MM = 12.0
POCKET_DEPTH_MM = 1.0
PLATE_T_MM = 14.0                # two 6 mm insert bores from either face, 2 mm between
PLATE_T_BAY_MM = 8.0             # with the bay the mount inserts sit in the bay drum
BAY = (30.0, 24.0, 20.0)         # XL330 actuator bay (plan Task 12)
BAY_DRUM_D_MM = 50.0
BAY_DRUM_H_MM = BAY[2] + 0.3 + 2.0
TENDON_HOLE_MM = 3.0             # cord routes; a strip route widens it (tendon_hole_mm)
HOLE_WALL_MIN_MM = 0.8           # PLA/PETG wall from a widened tendon hole to its neighbours
PIN_EDGE = PIN_R + 1.2


def finger_radius(n: int, spacing: float) -> float:
    """Root centre radius for `n` fingers `spacing` mm apart (chord between neighbours)."""
    return spacing / 2 if n <= 2 else spacing / (2 * math.sin(math.pi / n))


LAYOUTS = ("radial", "anisodactyl", "zygodactyl")
# four-finger bird-foot layouts (2026-10-21, docs/decisions/2026-10-21-palm-layout.md; Senthil
# 2024): finger angles about the palm axis, forward = +Y (the first radial finger's direction).
# Anisodactyl: three forward 45 degrees apart and one rear, 135 degrees from the outer forward
# ones. Zygodactyl: two forward and two rear, equidistant (90 degrees) as the source built it,
# which is the radial four turned 45 degrees: two fingers on each side of the X axis.
LAYOUT_ANGLES = {"anisodactyl": [45.0, 90.0, 135.0, 270.0],
                 "zygodactyl": [45.0, 135.0, 225.0, 315.0]}


def finger_angles(n: int, layout: str = "radial") -> list[float]:
    """Finger angles (deg about the palm axis) of `n` roots: evenly from +Y for `radial`, the
    table above for the four-finger bird layouts."""
    if layout == "radial":
        return [90.0 + 360.0 * k / n for k in range(n)]
    if layout not in LAYOUT_ANGLES:
        raise ValueError(f"palm.layout={layout!r}: must be one of {LAYOUTS}")
    if n != 4:
        raise ValueError(f"palm.layout={layout!r} needs finger_count 4, got {n}")
    return list(LAYOUT_ANGLES[layout])


ROOT_GAP_MM = 1.0   # between two root footprints (0.5 mm each side of the bisector)


def root_footprints(n: int, spacing: float, rd: float, rw: float,
                    yaw: float = 0.0, layout: str = "radial") -> list[list[tuple[float, float]]]:
    """Corners of the `n` root footprints on the palm top: `rd` radial x `rw` tangential,
    centred at finger_radius(n, spacing) and turned by the finger angle plus `yaw` about their
    own centre, as `PalmCAD.build` cuts the pockets (without the 0.3 mm pocket clearance)."""
    rc = finger_radius(n, spacing)
    out = []
    for a in finger_angles(n, layout):
        th, ya = math.radians(a), math.radians(a + yaw)
        cx, cy = rc * math.cos(th), rc * math.sin(th)
        ur, vt = (math.cos(ya), math.sin(ya)), (-math.sin(ya), math.cos(ya))
        out.append([(cx + i * rd / 2 * ur[0] + j * rw / 2 * vt[0],
                     cy + i * rd / 2 * ur[1] + j * rw / 2 * vt[1])
                    for i, j in ((1, 1), (-1, 1), (-1, -1), (1, -1))])
    return out


def _seg_dist(p, a, b) -> float:
    ax, ay = b[0] - a[0], b[1] - a[1]
    t = max(0.0, min(1.0, ((p[0] - a[0]) * ax + (p[1] - a[1]) * ay) / (ax * ax + ay * ay)))
    return math.hypot(p[0] - a[0] - t * ax, p[1] - a[1] - t * ay)


def _overlap(A, B) -> bool:
    """Separating-axis test for two convex polygons (touching counts as overlapping)."""
    for P in (A, B):
        for k in range(len(P)):
            ex, ey = P[(k + 1) % len(P)][0] - P[k][0], P[(k + 1) % len(P)][1] - P[k][1]
            nx, ny = -ey, ex
            pa = [nx * x + ny * y for x, y in A]
            pb = [nx * x + ny * y for x, y in B]
            if max(pa) < min(pb) or max(pb) < min(pa):
                return False
    return True


def polygon_gap(A, B) -> float:
    """Shortest distance between two convex polygons, 0 where they overlap."""
    if _overlap(A, B):
        return 0.0
    return min(min(_seg_dist(p, Q[k], Q[(k + 1) % len(Q)]) for p in P for k in range(len(Q)))
               for P, Q in ((A, B), (B, A)))


def root_gap(n: int, spacing: float, rd: float, rw: float, yaw: float = 0.0,
             layout: str = "radial") -> float:
    """Smallest gap between any two root footprints (radial and tangential, with the yaw)."""
    fp = root_footprints(n, spacing, rd, rw, yaw, layout)
    return min((polygon_gap(fp[i], fp[j]) for i in range(n) for j in range(i + 1, n)),
               default=math.inf)


def root_reach(n: int, spacing: float, rd: float, rw: float, yaw: float = 0.0,
               layout: str = "radial") -> float:
    """Distance from the palm axis to the farthest corner of the `n` root footprints (the
    footprints of the overlap test, `root_footprints`). `PalmCAD.check` holds it to the disc
    radius since 2026-10-21; before, the triangle bound finger_radius + hypot(rd, rw) / 2,
    which it never exceeds (docs/decisions/2026-10-21-palm-deep-roots.md)."""
    return max(math.hypot(x, y) for f in root_footprints(n, spacing, rd, rw, yaw, layout)
               for x, y in f)


def min_spacing(n: int, rd: float, rw: float, yaw: float = 0.0, gap: float = ROOT_GAP_MM,
                layout: str = "radial") -> float:
    """Smallest `spacing_mm` keeping every two root footprints `gap` apart. The gap is convex
    and non-decreasing in the spacing (the footprints move apart along fixed directions), so a
    bisection finds it; 0.01 mm resolution, rounded up. At yaw 0 two fingers face each other
    radially (rd + gap); for three the inner corners meet on the bisector at 60 degrees,
    sqrt(3) (rd / 2 + (rw / 2 cos 60 + gap / 2) / sin 60), 27.33 mm for 20 x 18 mm roots."""
    if n < 2:
        return 0.0
    lo, hi = 0.0, math.hypot(rd, rw) + gap + 1.0   # centres one chord apart: separated
    if layout != "radial":
        # the closest neighbours of a bird layout sit 2 rc sin(da / 2) apart, under the spacing
        # (45 degrees anisodactyl: 0.54 of it), so the separated bound scales up (2026-10-21)
        a = sorted(finger_angles(n, layout))
        da = min([b - c for b, c in zip(a[1:], a[:-1], strict=True)] + [360.0 - a[-1] + a[0]])
        chord = 2 * finger_radius(n, 1.0) * math.sin(math.radians(da) / 2)
        hi /= min(1.0, chord)
    while hi - lo > 0.005:
        mid = (lo + hi) / 2
        if root_gap(n, mid, rd, rw, yaw, layout) >= gap:
            hi = mid
        else:
            lo = mid
    return math.ceil(hi * 100) / 100


class PalmCAD:
    """Disc of `diameter_mm` with `finger_count` root pockets at `spacing_mm`, yawed by
    `angle_deg` about the palm axis; four M3 insert bores on the mount side; with
    `spool_count` > 0 an actuator bay 30 x 24 x 20 mm (one XL330) in a 50 mm drum underneath.

    `layout` (2026-10-21, docs/decisions/2026-10-21-palm-layout.md): `radial` spaces the roots
    evenly (as before); `anisodactyl` and `zygodactyl` place four roots at the angles of
    `LAYOUT_ANGLES`, on the radius of four radial roots (`finger_radius(4, spacing_mm)`, so
    `spacing_mm` stays the chord of the radial four); they need `finger_count` 4 (`check()`)."""

    @staticmethod
    def layout(p: dict) -> str:
        lay = str(p.get("layout") or "radial")
        if lay not in LAYOUTS:
            raise ValueError(f"palm.layout={lay!r}: must be one of {LAYOUTS}")
        return lay

    def angles(self, p: dict) -> list[float]:
        """Finger angles of the pockets; a bird layout with a finger count other than 4 falls
        back to radial for the geometry and `check()` reports it."""
        g = self.dims(p)
        return finger_angles(g["n"], g["layout"] if g["n"] == 4 else "radial")

    def dims(self, p: dict) -> dict:
        n = int(p.get("finger_count", 3))
        bay = int(p.get("spool_count", 0) or 0) > 0
        T = PLATE_T_BAY_MM if bay else PLATE_T_MM
        return {"n": n, "layout": self.layout(p), "D": f(p, "diameter_mm", 74.0), "T": T, "bay": bay,
                    "Z": T + (BAY_DRUM_H_MM if bay else 0.0),
                    "rc": finger_radius(n, f(p, "spacing_mm", 40.0)),
                    "rd": max(f(p, "root_depth_mm", 20.0), ROOT_MIN_H_MM),
                    "rw": max(f(p, "root_width_mm", 18.0), ROOT_MIN_W_MM),
                    "yaw": f(p, "angle_deg", 0.0),
                    "ch_depth": f(p, "root_channel_depth_mm", 1.95)}

    def build(self, p: dict) -> Part:
        g = self.dims(p)
        D, T = g["D"], g["T"]
        with BuildPart() as bp:
            Cylinder(D / 2, T)
            if g["bay"]:
                zb = -T / 2 - BAY_DRUM_H_MM / 2 + 0.01
                with Locations((0, 0, zb)):
                    Cylinder(BAY_DRUM_D_MM / 2, BAY_DRUM_H_MM + 0.02)
                bx, by, bz = BAY[0] + 0.6, BAY[1] + 0.6, BAY[2] + 0.3
                bottom = -T / 2 - BAY_DRUM_H_MM
                with Locations((0, 0, bottom + bz / 2 - 0.01)):
                    Box(bx, by, bz + 0.02, mode=Mode.SUBTRACT)
                # cable exit through the drum wall at the bottom, +X side
                with Locations((BAY_DRUM_D_MM / 2 - 2, 0, bottom + 2.5 - 0.01)):
                    Box(8.0, 8.0, 5.0 + 0.02, mode=Mode.SUBTRACT)
                insert_z = bottom
            else:
                insert_z = -T / 2
            # mount-side inserts (kit hub pattern)
            with Locations(*[(x, y, insert_z + INSERT_DEPTH_MM / 2 - 0.01)
                             for x, y in hub_pattern()]):
                Cylinder(INSERT_R, INSERT_DEPTH_MM + 0.02, mode=Mode.SUBTRACT)
            # root pockets, root inserts and tendon holes
            holes = self.tendon_holes(p)
            for i, a in enumerate(self.angles(p)):
                th = math.radians(a)
                u = (math.cos(th), math.sin(th))
                yaw = math.radians(a + g["yaw"])
                vt = (-math.sin(yaw), math.cos(yaw))         # pocket tangential axis (root Y)
                c = (g["rc"] * u[0], g["rc"] * u[1])
                with Locations((c[0], c[1], T / 2 - POCKET_DEPTH_MM / 2 + 0.005)):
                    Box(g["rd"] + 0.6, g["rw"] + 0.6, POCKET_DEPTH_MM + 0.01,
                        rotation=(0, 0, a + g["yaw"]), mode=Mode.SUBTRACT)
                s = ROOT_SCREW_SPACING_MM / 2
                pts = [(c[0] + k * s * vt[0], c[1] + k * s * vt[1]) for k in (-1, 1)]
                ztop = T / 2 - POCKET_DEPTH_MM
                with Locations(*[(x, y, ztop - INSERT_DEPTH_MM / 2 + 0.01) for x, y in pts]):
                    Cylinder(INSERT_R, INSERT_DEPTH_MM + 0.02, mode=Mode.SUBTRACT)
                # the root's flexion face faces the palm centre: its channel lies inward
                (hx, hy), hd = holes[i]
                with Locations((hx, hy, 0)):
                    Cylinder(hd / 2, T + 2, mode=Mode.SUBTRACT)
            off = p.get("wrist_tendon_offset_mm")
            if off:
                with Locations((float(off), 0, 0), (-float(off), 0, 0)):
                    Cylinder(TENDON_HOLE_MM / 2, T + 2, mode=Mode.SUBTRACT)
        return bp.part

    def tendon_hole_mm(self, p: dict, i: int) -> float:
        """Diameter of the tendon hole under root `i` (2026-10-21,
        docs/decisions/2026-10-21-palm-strip-hole.md): `TENDON_HOLE_MM` (3.0 mm) for a cord
        route, for a `tpu_strip` route the strip's diagonal plus 2 x `STRIP_PLAY_MM`, up to
        0.01 mm (4.48 mm at a 4.5 mm channel). The compiler passes the per-root sizes as
        `root_tendon_hole_mm` (`effective.hub_context`, strip designs only)."""
        holes = p.get("root_tendon_hole_mm") or []
        return float(holes[i]) if i < len(holes) and holes[i] else TENDON_HOLE_MM

    def root_seat(self, p: dict, i: int) -> tuple[float, float]:
        """(depth, channel depth) of root `i` as it sits in its pocket (2026-11-04,
        docs/decisions/2026-11-04-palm-root-hole-alignment.md): `root_depths_mm[i]` (12 mm
        floor, as `FingerRootCAD` builds it) and `root_channel_depths_mm[i]` where the compiler
        passes them (`effective.hub_context`, palms whose roots differ only), else the pocket's
        `root_depth_mm` and `root_channel_depth_mm` (the deepest root, as before)."""
        g = self.dims(p)
        ds = p.get("root_depths_mm") or []
        cs = p.get("root_channel_depths_mm") or []
        rd = max(float(ds[i]), ROOT_MIN_H_MM) if i < len(ds) and ds[i] is not None else g["rd"]
        cd = float(cs[i]) if i < len(cs) and cs[i] is not None else g["ch_depth"]
        return rd, cd

    def tendon_holes(self, p: dict) -> list[tuple[tuple[float, float], float]]:
        """((x, y), diameter) of the tendon hole under each root: inward of the pocket centre
        by the root's own depth / 2 - its channel depth along the pocket's radial axis, under
        the channel of the root the two inserts hold centred in the pocket (`root_seat`; the
        pocket's depth for every root until 2026-11-04, which put a shallower root's channel
        (rd - H) / 2 off its hole, docs/decisions/2026-11-04-palm-root-hole-alignment.md)."""
        g = self.dims(p)
        out = []
        for i, a in enumerate(self.angles(p)):
            th, yaw = math.radians(a), math.radians(a + g["yaw"])
            rd_i, cd_i = self.root_seat(p, i)
            r_ch = rd_i / 2 - cd_i
            out.append(((g["rc"] * math.cos(th) - r_ch * math.cos(yaw),
                         g["rc"] * math.sin(th) - r_ch * math.sin(yaw)), self.tendon_hole_mm(p, i)))
        return out

    def tendon_hole_walls(self, p: dict) -> list[tuple[str, float]]:
        """Wall (mm) from each widened (strip) tendon hole to its neighbouring features: the
        root's two insert bores, the mount-side insert bores where they share the plate with it
        (no bay; with the bay they sit in the drum's floor, 14 mm or more below) and the wrist
        tendon holes; cord holes are not listed (unchanged geometry)."""
        g = self.dims(p)
        s = ROOT_SCREW_SPACING_MM / 2
        out = []
        for i, ((hx, hy), hd) in enumerate(self.tendon_holes(p)):
            if hd == TENDON_HOLE_MM:
                continue
            a = self.angles(p)[i]
            th, yaw = math.radians(a), math.radians(a + g["yaw"])
            c = (g["rc"] * math.cos(th), g["rc"] * math.sin(th))
            vt = (-math.sin(yaw), math.cos(yaw))
            feats = [(f"root insert {k:+d}", (c[0] + k * s * vt[0], c[1] + k * s * vt[1]), 2 * INSERT_R)
                     for k in (-1, 1)]
            if not g["bay"]:   # with the bay the mount inserts sit in the drum's floor, below the hole
                feats += [("mount insert", xy, 2 * INSERT_R) for xy in hub_pattern()]
            off = p.get("wrist_tendon_offset_mm")
            if off:
                feats += [("wrist tendon hole", (sg * float(off), 0.0), TENDON_HOLE_MM) for sg in (1, -1)]
            for name, (x, y), d in feats:
                out.append((f"f{i} tendon hole to {name}", math.hypot(hx - x, hy - y) - hd / 2 - d / 2))
        return out

    def part_orientations(self, p: dict) -> dict[str, str]:
        """One part (suffix ""): mount side on the bed without the bay (0.004); with the bay
        the finger side on the bed, drum up (0.066 against 0.182 at the defaults;
        docs/decisions/2026-10-14-per-part-orientations.md)."""
        return {"": "flange_up" if self.dims(p)["bay"] else "flange_down"}

    def check(self, p: dict) -> list[str]:
        g = self.dims(p)
        out = []
        lay = g["layout"] if g["n"] == 4 else "radial"
        if g["layout"] != "radial" and g["n"] != 4:
            out.append(f"palm: layout {g['layout']} needs finger_count 4, got {g['n']}")
        # the farthest root-footprint corner (2026-10-21; the triangle bound before,
        # docs/decisions/2026-10-21-palm-deep-roots.md)
        reach = root_reach(g["n"], f(p, "spacing_mm", 40.0), g["rd"], g["rw"], g["yaw"], lay)
        if reach > g["D"] / 2 + 1e-9:
            out.append(f"palm: root pockets reach r = {reach:.1f} mm, past the "
                       f"{g['D']:.0f} mm disc")
        if g["n"] > 1:
            s = f(p, "spacing_mm", 40.0)
            gap = root_gap(g["n"], s, g["rd"], g["rw"], g["yaw"], lay)
            if gap < ROOT_GAP_MM - 1e-6:
                need = min_spacing(g["n"], g["rd"], g["rw"], g["yaw"], layout=lay)
                out.append(f"palm: neighbouring root pockets overlap; raise spacing_mm "
                           f"(gap {gap:.1f} mm of {ROOT_GAP_MM:.0f}; {g['rd']:.1f} x "
                           f"{g['rw']:.1f} mm roots at {g['yaw']:.0f} deg need spacing >= "
                           f"{need:.2f} mm)")
        for name, wall in self.tendon_hole_walls(p):
            if wall < HOLE_WALL_MIN_MM - 1e-6:
                out.append(f"palm: {name} wall {wall:.2f} mm under {HOLE_WALL_MIN_MM} mm "
                           f"(strip tendon hole)")
                break
        spools = int(p.get("spool_count", 0) or 0)
        if spools > 1:
            out.append(f"palm: one XL330 bay for {spools} spool tendons; couple the tendons "
                       f"(P5 nylon coupler) or move the servos to a servo hub (Task 26)")
        return out


class FingerRootCAD:
    """Finger root: block `base_h_mm` long (X) x `base_w_mm` wide x the first segment's height.

    The distal face is cut back by `angle_deg` about Y (positive tilts the finger toward its
    flexion side), keeping the full length on the dorsal edge so the bounding box stays
    `base_h_mm`. It carries the pin2 hole and the tendon channel of a vertebra end, and two M3
    clearance holes along X, 10 mm apart across the width, counterbored for low-head screws in
    the distal face. Width at least 17.6 mm and height at least 12 mm for those screws.
    """

    def dims(self, p: dict) -> dict:
        return {"L": f(p, "base_h_mm", 20.0),
                    "W": max(f(p, "base_w_mm", 18.0), ROOT_MIN_W_MM),
                    "H": max(f(p, "seg_height_mm", 20.0), ROOT_MIN_H_MM),
                    "a": f(p, "angle_deg", 0.0), "wall": f(p, "wall_mm", 1.2),
                    "ch": f(p, "channel_mm", 1.5)}

    def build(self, p: dict) -> Part:
        g = self.dims(p)
        L, W, H, wall, ch = g["L"], g["W"], g["H"], g["wall"], g["ch"]
        t = math.tan(math.radians(abs(g["a"])))
        sgn = 1 if g["a"] >= 0 else -1

        def x_face(z: float) -> float:   # distal face x at height z
            return L / 2 - t * (H / 2 + sgn * z)

        with BuildPart() as bp:
            Box(L, W, H)
            if t > 1e-6:
                # cut back from the dorsal edge (a > 0) or the flexion edge (a < 0)
                z0, z1 = -sgn * H / 2, sgn * H / 2
                pts = [(x_face(z0), z0), (x_face(z1), z1), (L, z1 + sgn * 1), (L, z0 - sgn * 1)]
                with BuildSketch(Plane.XZ):
                    Polygon(*pts, align=None)
                extrude(amount=W, both=True, mode=Mode.SUBTRACT)
            s = ROOT_SCREW_SPACING_MM / 2
            with Locations((0, -s, 0), (0, s, 0)):
                Cylinder(M3_CLEAR_MM / 2, L + 2, rotation=(0, 90, 0), mode=Mode.SUBTRACT)
            xf = x_face(0.0)
            with Locations((xf - ROOT_CB_DEPTH_MM / 2 + L / 4, -s, 0),
                           (xf - ROOT_CB_DEPTH_MM / 2 + L / 4, s, 0)):
                Cylinder(ROOT_CB_D_MM / 2, ROOT_CB_DEPTH_MM + L / 2, rotation=(0, 90, 0),
                         mode=Mode.SUBTRACT)
            zp = -H / 2 + PIN_EDGE
            with Locations((x_face(zp) - PIN_EDGE, 0, zp)):
                Cylinder(PIN_R, W + 2, rotation=(90, 0, 0), mode=Mode.SUBTRACT)
            with Locations((0, 0, H / 2 - wall - ch / 2)):
                Cylinder(ch / 2, L + 2, rotation=(0, 90, 0), mode=Mode.SUBTRACT)
        return bp.part

    def pin_holes(self, p: dict) -> dict:
        """The pin hole in the chain frame of the root (x = 0 on the distal face's dorsal edge,
        x = -L proximal, z = 0 on the flexion face), for the joint links (2026-10-16,
        docs/decisions/2026-10-16-chain-joint-links.md)."""
        g = self.dims(p)
        L, H = g["L"], g["H"]
        t = math.tan(math.radians(abs(g["a"])))
        sgn = 1 if g["a"] >= 0 else -1
        zp = -H / 2 + PIN_EDGE
        x = L / 2 - t * (H / 2 + sgn * zp) - PIN_EDGE
        return {"pins": [[x - L / 2, zp - H / 2]], "L": L, "W": g["W"], "H": H}

    def channel_ports(self, p: dict) -> list[dict]:
        g = self.dims(p)
        z = -(g["wall"] + g["ch"] / 2)
        return [{"name": "tendon_in", "kind": "tendon", "point": [-g["L"], 0.0, z],
                 "dir": [1.0, 0.0, 0.0], "diameter_mm": g["ch"]},
                {"name": "tendon_out", "kind": "tendon", "point": [0.0, 0.0, z],
                 "dir": [1.0, 0.0, 0.0], "diameter_mm": g["ch"]}]

    def check(self, p: dict) -> list[str]:
        out = []
        if f(p, "base_w_mm", 18.0) < ROOT_MIN_W_MM:
            out.append(f"finger_root: widened to {ROOT_MIN_W_MM} mm for the two M3 screws")
        if f(p, "seg_height_mm", 20.0) < ROOT_MIN_H_MM:
            out.append(f"finger_root: raised to {ROOT_MIN_H_MM} mm for the M3 screws")
        return out


__all__ = ["LAYOUTS", "LAYOUT_ANGLES", "FingerRootCAD", "PalmCAD", "finger_angles",
           "finger_radius", "min_spacing", "root_footprints", "root_gap", "root_reach"]
