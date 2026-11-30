"""`flexure` brick: two blocks joined by a living hinge (compliant-mechanism joint).

Part frame of `base.py`. Pitch along X; `width_mm` across Y; the height (Z) is `height_mm`
when the compiler passes it, else equal to `width_mm`. The two blocks fill the pitch except
for a gap of `hinge_len_mm` in the middle, open on the flexion side (+Z) and bridged on the
extension side by the hinge, `hinge_mm` thick, flush with the dorsal face, as the P5 dorsal
living hinges (`assets/nijs/README.md`). The gap closes at flexion. Each block keeps the tendon
channel at `wall_mm` under the flexion face and, when it is long enough, a 2 mm pin hole across
the width near its outer end (pin2). Printed `hinge_in_plane`: the hinge layer lies in the bed
plane, so its thickness is a stack of layers and its length runs along the extrusion paths.
"""

from __future__ import annotations

from build123d import Box, BuildPart, Cylinder, Locations, Mode, Part

from .kit import PIN_R, f

MIN_BLOCK_MM = 1.0
PIN_EDGE = PIN_R + 0.8         # 0.8 mm wall, the YAML min_wall_mm


class FlexureCAD:
    def dims(self, p: dict) -> dict:
        L = f(p, "pitch_mm", 10.0)
        W = f(p, "width_mm", 16.0)
        hl = min(f(p, "hinge_len_mm", 2.5), L - 2 * MIN_BLOCK_MM)
        return {"L": L, "W": W, "H": f(p, "height_mm", W), "hl": hl, "ht": f(p, "hinge_mm", 0.8),
                    "wall": f(p, "wall_mm", 1.2), "ch": f(p, "channel_mm", 1.5)}

    def build(self, p: dict) -> Part:
        g = self.dims(p)
        L, W, H, hl, ht = g["L"], g["W"], g["H"], g["hl"], g["ht"]
        block = (L - hl) / 2
        with BuildPart() as bp:
            Box(L, W, H)
            with Locations((0, 0, ht / 2 + 0.005)):
                Box(hl, W + 2, H - ht + 0.01, mode=Mode.SUBTRACT)
            if block >= 2 * PIN_EDGE:
                zp = -H / 2 + ht + PIN_EDGE if ht + 2 * PIN_EDGE < H / 2 else -H / 2 + PIN_EDGE
                with Locations((-L / 2 + PIN_EDGE, 0, zp), (L / 2 - PIN_EDGE, 0, zp)):
                    Cylinder(PIN_R, W + 2, rotation=(90, 0, 0), mode=Mode.SUBTRACT)
            with Locations((0, 0, H / 2 - g["wall"] - g["ch"] / 2)):
                Cylinder(g["ch"] / 2, L + 2, rotation=(0, 90, 0), mode=Mode.SUBTRACT)
        return bp.part

    def distal_section(self, p: dict) -> tuple[float, float]:
        """(width, height) in mm of the distal face, the section the tip takes
        (`effective.tip_section_mm`, 2026-10-26): `width_mm` x the height of `dims`."""
        g = self.dims(p)
        return g["W"], g["H"]

    def check(self, p: dict) -> list[str]:
        g = self.dims(p)
        out = []
        if g["hl"] < f(p, "hinge_len_mm", 2.5):
            out.append(f"flexure: hinge shortened to {g['hl']:.1f} mm to keep 1 mm blocks")
        if (g["L"] - g["hl"]) / 2 < 2 * PIN_EDGE:
            out.append("flexure: blocks too short for pin holes")
        if g["H"] / 2 - g["wall"] - g["ch"] <= -g["H"] / 2 + g["ht"]:
            out.append("flexure: channel reaches the hinge")
        return out

    def channel_ports(self, p: dict) -> list[dict]:
        g = self.dims(p)
        z = -(g["wall"] + g["ch"] / 2)
        return [{"name": "tendon_in", "kind": "tendon", "point": [0.0, 0.0, z],
                 "dir": [1.0, 0.0, 0.0], "diameter_mm": g["ch"]},
                {"name": "tendon_out", "kind": "tendon", "point": [g["L"], 0.0, z],
                 "dir": [1.0, 0.0, 0.0], "diameter_mm": g["ch"]}]


__all__ = ["FlexureCAD"]
