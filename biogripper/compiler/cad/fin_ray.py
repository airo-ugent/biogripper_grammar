"""`fin_ray` brick: a Fin Ray finger as one solid (fish fin ray, lepidotrichia).

Part frame of `base.py`. The contact wall is the flexion face (+Z), straight along X; the back
wall converges from the base (z = -base/2) to a 2 mm tip at x = length. `rib_count` ribs of
`rib_mm` stand at 90 degrees to the contact wall (along Z), evenly spaced between the base
block and the point where the inner gap closes. The base block (4.4 mm) carries two 2 mm pin
holes across the width (pin2); a tendon passes free inside the ray (no channel). Width is `width_mm` (template
default 18 mm, the vertebra default; the YAML has no width parameter). `pitch_mm` is not a
dimension of the solid: the whole ray is one segment of `length_mm` in the chain.
"""

from __future__ import annotations

import math

from build123d import (
    BuildPart,
    BuildSketch,
    Cylinder,
    Locations,
    Mode,
    Part,
    Plane,
    Polygon,
    Rectangle,
    extrude,
)

from .kit import PIN_R, f

TIP_MM = 2.0
BASE_BLOCK_MM = 2 * (PIN_R + 1.2)


class FinRayCAD:
    def dims(self, p: dict) -> dict:
        return {"L": f(p, "length_mm", 80.0), "B": f(p, "base_mm", 25.0),
                    "W": f(p, "width_mm", 18.0), "w": f(p, "wall_mm", 1.2),
                    "n": int(f(p, "rib_count", 8)), "rib": f(p, "rib_mm", 1.2),
                    "ch": f(p, "channel_mm", 1.5)}

    def distal_section(self, p: dict) -> tuple[float, float]:
        """(width, height) in mm the tip takes (`effective.tip_section_mm`, 2026-10-26). The
        ray's distal end is a TIP_MM edge with no pin block, not a section a tip can be pinned
        to; the tip takes the ray's bounding section, `width_mm` x `base_mm`
        (docs/decisions/2026-10-26-tip-height-on-flexures.md)."""
        g = self.dims(p)
        return g["W"], g["B"]

    def chain_length(self, p: dict) -> float:
        return self.dims(p)["L"]

    def build(self, p: dict) -> Part:
        g = self.dims(p)
        L, B, W, w = g["L"], g["B"], g["W"], g["w"]
        m = (B - TIP_MM) / L                       # back-wall slope
        k = math.sqrt(1 + m * m)
        top_in = B / 2 - w

        def back_in(x: float) -> float:            # inner face of the back wall
            return -B / 2 + m * x + w * k

        x_close = (top_in - (-B / 2 + w * k)) / m   # inner faces meet
        bt = BASE_BLOCK_MM
        x0 = -L / 2
        outer = [(x0, -B / 2), (x0 + L, B / 2 - TIP_MM), (x0 + L, B / 2), (x0, B / 2)]
        inner = [(x0 + bt, back_in(bt)), (x0 + x_close, top_in), (x0 + bt, top_in)]
        # ribs between the base block and 85 % of the closing point
        xs_end = 0.85 * x_close
        n = max(1, g["n"])
        step = (xs_end - bt) / (n + 1)
        with BuildPart() as bp:
            with BuildSketch(Plane.XZ):
                Polygon(*outer, align=None)
                Polygon(*inner, align=None, mode=Mode.SUBTRACT)
                for i in range(1, n + 1):
                    xr = bt + i * step
                    zb = back_in(xr) - 0.2
                    with Locations((x0 + xr, (zb + top_in + 0.2) / 2)):
                        Rectangle(g["rib"], top_in + 0.2 - zb)
            extrude(amount=W / 2, both=True)
            with Locations((x0 + bt / 2, 0, -B / 4), (x0 + bt / 2, 0, B / 4 - 1.0)):
                Cylinder(PIN_R, W + 2, rotation=(90, 0, 0), mode=Mode.SUBTRACT)
        return bp.part

    def check(self, p: dict) -> list[str]:
        g = self.dims(p)
        m = (g["B"] - TIP_MM) / g["L"]
        x_close = (g["B"] - g["w"] - g["w"] * math.sqrt(1 + m * m)) / m
        if x_close < BASE_BLOCK_MM + g["n"] * (g["rib"] + 0.8):
            return ["fin_ray: ribs do not fit between the base block and the closing point"]
        return []


__all__ = ["FinRayCAD"]
