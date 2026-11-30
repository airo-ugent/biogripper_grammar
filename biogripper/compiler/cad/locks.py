"""Lock bricks: `intervertebral` (half-round boss and recess) and `ratchet`.

`IntervertebralCAD` returns the lock feature on its own, for coupons and the template test: a
boss frustum (base radius r = `boss_r_mm`, top 0.5 r, 0.6 r proud, the shape `VertebraCAD`
puts on its flank) on a disc of radius r and `chamfer_mm` thickness. In a design the lock is
not a part: `assemble.py` passes `lock_out`/`lock_in` and `lock_r_mm` to the two segments it
joins and `VertebraCAD` cuts boss and recess (`engage_deg` is read by the MJCF builder).

`RatchetCAD` returns two solids: a toothed strip (`teeth` saw teeth of `pitch_mm`, 4 mm wide,
1.5 mm back plus 0.5 x pitch teeth with a 0.8 mm crest land, 2026-10-20) and a pawl block (strip
slot with 0.3 mm clearance and one pawl tooth on the slot roof, the complement of the gap
between two teeth). The block sits in the root's tendon channel; the tendon pulls the
strip through it; the teeth let it run proximally and hold it distally (avian digital tendon
lock). `assemble.py` emits both as `f<i>_ratchet_strip` and `f<i>_ratchet_pawl`.

`release: cable_pawl` (2026-10-20, docs/decisions/2026-10-20-batch-03-merge-variants.md;
blk_resettable_perching_tendon_lock_ratchet): two 0.6 mm slits through the slot roof free a
tongue that carries the pawl tooth, rooted 1.5 mm behind the proximal face and free at the
distal face; a 2.6 x 2.0 mm eyelet boss on its free end takes a release cable (BOM) that lifts
the tongue and the tooth off the strip, so the lock opens on command. `release: none` is the
pre-2026-10-20 pawl.
"""

from __future__ import annotations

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

from .kit import compound, f

STRIP_W_MM = 4.0
STRIP_BACK_MM = 1.5
PAWL_WALL_MM = 1.2
PAWL_LEN_MM = 8.0
SLOT_CLEARANCE_MM = 0.3
GAP_MM = 2.0                   # strip and block side by side in the returned compound
BASE = (Align.CENTER, Align.CENTER, Align.MIN)
RELEASES = ("none", "cable_pawl")
TONGUE_ROOT_MM = 1.5           # cable_pawl: tongue root behind the proximal face
SLIT_MM = 0.6                  # slits either side of the tongue (inside the strip slot)
EYELET_X_MM = 2.6              # eyelet boss on the tongue free end (0.8 mm walls beside the hole)
EYELET_H_MM = 2.0
EYELET_HOLE_Z_MM = 0.3         # hole centre above the roof top: 1.2 mm over it, 1.0 mm under it
EYELET_HOLE_MM = 1.0           # across the width, for a 0.7 mm cable
# 2026-10-20 (docs/decisions/2026-10-20-parameter-ranges.md): each strip tooth keeps a flat crest
# this wide behind its vertical face (the printability floor, min_wall_mm 0.8 in every
# material); a sharp crest measured 0.28 mm in the DfM critic at the default 2 mm pitch
TIP_LAND_MM = 0.8


class IntervertebralCAD:
    def build(self, p: dict) -> Part:
        r = f(p, "boss_r_mm", 5.0)
        t = f(p, "chamfer_mm", 1.0)
        with BuildPart() as bp:
            Cylinder(r, t, align=BASE)
            with Locations((0, 0, t - 0.01)):
                Cone(r, 0.5 * r, 0.6 * r + 0.01, align=BASE)
        return bp.part


class RatchetCAD:
    def dims(self, p: dict) -> dict:
        pitch = f(p, "pitch_mm", 2.0)
        n = int(f(p, "teeth", 12))
        th = 0.5 * pitch
        land = min(TIP_LAND_MM, 0.5 * pitch)
        return {"pitch": pitch, "n": n, "th": th, "land": land, "Ls": n * pitch, "Zs": STRIP_BACK_MM + th,
                    "Yb": STRIP_W_MM + 2 * (SLOT_CLEARANCE_MM + PAWL_WALL_MM),
                    "Zb": STRIP_BACK_MM + th + 2 * (SLOT_CLEARANCE_MM + PAWL_WALL_MM)}

    def strip(self, p: dict) -> Part:
        g = self.dims(p)
        pts = [(0.0, 0.0), (g["Ls"], 0.0)]
        for k in range(g["n"], 0, -1):     # saw teeth: vertical face distal, ramp proximal
            x = k * g["pitch"]             # crest land TIP_LAND_MM wide behind the vertical face
            pts += [(x, STRIP_BACK_MM + g["th"]), (x - g["land"], STRIP_BACK_MM + g["th"]),
                    (x - g["pitch"], STRIP_BACK_MM)]
        with BuildPart() as bp:
            with BuildSketch(Plane.XZ):
                Polygon(*pts, align=None)
            extrude(amount=STRIP_W_MM / 2, both=True)
        return bp.part

    @staticmethod
    def release(p: dict) -> str:
        r = str(p.get("release") or "none")
        if r not in RELEASES:
            raise ValueError(f"ratchet.release={r!r}: must be one of {RELEASES}")
        return r

    def pawl(self, p: dict) -> Part:
        g = self.dims(p)
        c = SLOT_CLEARANCE_MM
        sy, sz = STRIP_W_MM + 2 * c, STRIP_BACK_MM + g["th"] + 2 * c
        with BuildPart() as bp:
            Box(PAWL_LEN_MM, g["Yb"], g["Zb"])
            Box(PAWL_LEN_MM + 2, sy, sz, mode=Mode.SUBTRACT)
            # pawl tooth hanging from the slot roof, engaging the strip teeth: the complement of
            # the gap between two strip teeth (pitch less the crest land at the top)
            with BuildSketch(Plane.XZ):
                z_roof = sz / 2 + 0.01
                Polygon((g["pitch"] / 2 - (g["pitch"] - g["land"]), z_roof), (g["pitch"] / 2, z_roof),
                        (g["pitch"] / 2, z_roof - g["th"]), align=None)
            extrude(amount=sy / 2 + 0.01, both=True)
            if self.release(p) == "cable_pawl":
                # the roof between two slits becomes a tongue rooted near the proximal end and
                # free at the distal face; a cable through the eyelet boss lifts it, and the
                # tooth with it, off the strip (Broers and Armanini 2024)
                x0, x1 = -PAWL_LEN_MM / 2 + TONGUE_ROOT_MM, PAWL_LEN_MM / 2 + 1.0
                roof_z = (sz / 2 + g["Zb"] / 2) / 2
                for sgn in (1, -1):
                    with Locations(((x0 + x1) / 2, sgn * (sy / 2 - SLIT_MM / 2), roof_z)):
                        Box(x1 - x0, SLIT_MM, g["Zb"] / 2 - sz / 2 + 0.2, mode=Mode.SUBTRACT)
                ex = PAWL_LEN_MM / 2 - EYELET_X_MM / 2
                with Locations((ex, 0, g["Zb"] / 2 + EYELET_H_MM / 2 - 0.01)):
                    Box(EYELET_X_MM, sy - 2 * SLIT_MM, EYELET_H_MM + 0.02)
                with Locations((ex, 0, g["Zb"] / 2 + EYELET_HOLE_Z_MM)):
                    Cylinder(EYELET_HOLE_MM / 2, sy, rotation=(90, 0, 0), mode=Mode.SUBTRACT)
        return bp.part

    def hardware(self, p: dict) -> list[dict]:
        """`release: cable_pawl`: the release cable (BOM); none otherwise."""
        if self.release(p) != "cable_pawl":
            return []
        return [{"part": "ratchet_release_cable", "material": "nylon_0_7", "qty": 1,
                 "length_mm": 300.0}]

    def check(self, p: dict) -> list[str]:
        self.release(p)
        return []

    def parts(self, p: dict) -> list[tuple[str, Part]]:
        return [("strip", self.strip(p)), ("pawl", self.pawl(p))]

    def build(self, p: dict) -> Part:
        g = self.dims(p)
        span = g["Ls"] + GAP_MM + PAWL_LEN_MM
        strip = self.strip(p).translate((-span / 2, 0, -g["Zs"] / 2))
        pawl = self.pawl(p).translate((span / 2 - PAWL_LEN_MM / 2, 0, 0))
        return compound([strip, pawl])


__all__ = ["IntervertebralCAD", "RatchetCAD"]
