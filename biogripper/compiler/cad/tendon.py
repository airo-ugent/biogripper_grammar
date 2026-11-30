"""Tendon bricks: `route` (channel liner, BOM only) and `return_strip` (antagonist).

Part frame of `base.py`. The return strip lies along X on the dorsal side of the finger, its
yoke ends on the pins of the root and of the tip (2026-10-16,
docs/decisions/2026-10-16-chain-joint-links.md).
"""

from __future__ import annotations

from build123d import Box, BuildPart, Cylinder, Locations, Mode, Part

from .kit import f

STRIP_W_MM = 6.0
STRIP_HOLE_MM = 1.8          # 2 mm pins pressed through: the TPU grips them (plan Task 12)
STRIP_HOLE_WALL_MM = 0.8
STRIP_END_MM = 3.0           # hole centre to the strip end
STRIP_CHEEK_T_MM = 1.2       # yoke cheek thickness across the width (three 0.4 mm perimeters)
STRIP_RISE_MM = 2.2          # pin centre above the dorsal face (vertebra, root and tip pin edge)
LINER_LEN_MM = 5.0
LINER_WALL_MM = 0.8


class RouteCAD:
    """A short channel liner (`channel_mm` bore, 0.8 mm wall, 5 mm long). The compiler does not
    emit it: tendon channels are cut into the segments; it exists for the BOM and coupons."""

    def build(self, p: dict) -> Part:
        ch = f(p, "channel_mm", 1.5)
        od = ch + 2 * LINER_WALL_MM
        with BuildPart() as bp:
            Cylinder(od / 2, LINER_LEN_MM, rotation=(0, 90, 0))
            Cylinder(ch / 2, LINER_LEN_MM + 2, rotation=(0, 90, 0), mode=Mode.SUBTRACT)
        return bp.part


class ReturnStripCAD:
    """Strip `length_mm` x 6 mm x `thickness_mm` along X; its +Z face (the contact face) lies
    on the dorsal faces of the finger. Each end is a yoke: a crossbar `yoke_in_mm` + 2 x 1.2 mm
    wide and 6 mm long, with two 1.2 mm cheeks rising `rise_mm` + 1.7 mm above the contact face
    on either side of the part. A 1.8 mm hole across both cheeks, `rise_mm` above the contact
    face and 3 mm from the strip end, takes the pin ends of the anchor part outside its link
    loops (the TPU grips the 2 mm pin, plan Task 12); hole walls 0.8 mm (2.1 mm to the end, 0.8
    mm to the cheek top). `rise_mm` and `yoke_in_mm` are a number or a [proximal, distal] pair.

    The compiler sets them from the chain (`links.chain_links`, decision
    docs/decisions/2026-10-16-chain-joint-links.md): `length_mm` = the hole span along the
    dorsal hull between the root's pin and the tip's pin + 2 x 3 mm, `rise_mm` the pins'
    height above the hull, `yoke_in_mm` the pin ends' free stretch outside the loops. Defaults
    fit a default vertebra (18 mm wide, pin 2.2 mm inside the dorsal face). Printed flat, back
    (-Z) on the bed, cheeks up. Until 2026-10-16 the holes ran across the 6 mm strip at
    mid-thickness and `length_mm` was the chain length, so they missed the pins."""

    def ends(self, p: dict) -> tuple[list[float], list[float]]:
        def pair(key: str, default: float) -> list[float]:
            v = p.get(key, default)
            v = [v, v] if not isinstance(v, (list, tuple)) else list(v)
            return [float(default if x is None else x) for x in v[:2]]

        default_yoke = 18.0 + 2 * (0.2 + 1.2 + 0.2)   # default vertebra + one loop per side
        return pair("rise_mm", STRIP_RISE_MM), pair("yoke_in_mm", default_yoke)

    def dims(self, p: dict) -> tuple[float, float, float]:
        """(length, thickness, height including the cheeks)."""
        L = f(p, "length_mm", 80.0)
        t = f(p, "thickness_mm", 3.5)
        rise, _ = self.ends(p)
        return L, t, t + max(rise) + STRIP_HOLE_MM / 2 + STRIP_HOLE_WALL_MM

    def contact_z(self, p: dict) -> float:
        """z of the contact face in the part frame (the face that lies on the finger)."""
        return f(p, "thickness_mm", 3.5) / 2

    def hole_x(self, p: dict) -> list[float]:
        L = f(p, "length_mm", 80.0)
        return [-L / 2 + STRIP_END_MM, L / 2 - STRIP_END_MM]

    def build(self, p: dict) -> Part:
        L, t, _ = self.dims(p)
        rise, yoke = self.ends(p)
        c = STRIP_CHEEK_T_MM
        with BuildPart() as bp:
            Box(L, STRIP_W_MM, t)
            for x, r, yi in zip(self.hole_x(p), rise, yoke, strict=True):
                h = r + STRIP_HOLE_MM / 2 + STRIP_HOLE_WALL_MM      # cheek over the contact face
                with Locations((x, 0, 0)):
                    Box(2 * STRIP_END_MM, yi + 2 * c, t)
                for sy in (1, -1):
                    with Locations((x, sy * (yi + c) / 2, h / 2)):
                        Box(2 * STRIP_END_MM, c, t + h)
                with Locations((x, 0, t / 2 + r)):
                    Cylinder(STRIP_HOLE_MM / 2, yi + 2 * c + 2, rotation=(90, 0, 0),
                             mode=Mode.SUBTRACT)
        return bp.part

    def check(self, p: dict) -> list[str]:
        rise, yoke = self.ends(p)
        out = []
        if min(rise) < STRIP_HOLE_MM / 2 + 0.1:
            out.append(f"return_strip: hole {min(rise):.2f} mm above the contact face cuts "
                       f"into the crossbar")
        if min(yoke) < STRIP_W_MM:
            out.append("return_strip: yoke narrower than the strip")
        return out


__all__ = ["ReturnStripCAD", "RouteCAD"]
