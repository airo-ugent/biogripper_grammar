"""`log_spiral` brick: a SpiRobs-style segment whose section scales by `ratio` per index.

The segment is a `vertebra` (round joint, 60 degree wedge unless given) of `pitch_mm` whose
height and width are `start_mm * ratio ** index`; the compiler passes `index`, the position of
the segment among the finger's `log_spiral` segments (0 for the first). The pitch stays the
designer's (decision 2026-10-14, taper rule: pitch from the segment list, section from the
ratio). Below 6 mm the section is held at 6 mm (the vertebra minimum, pin hole and channel) and
`check()` says so.
"""

from __future__ import annotations

from build123d import Part

from .kit import f
from .vertebra import VertebraCAD

MIN_SECTION_MM = 6.0


def _raw(p: dict) -> float:
    return f(p, "start_mm", 18.0) * f(p, "ratio", 0.88) ** int(p.get("index", 0) or 0)


class LogSpiralCAD:
    def section(self, p: dict) -> float:
        return max(_raw(p), MIN_SECTION_MM)

    def distal_section(self, p: dict) -> tuple[float, float]:
        """(width, height) in mm of the distal face, the section the tip takes
        (`effective.tip_section_mm`, 2026-10-26): the built section, held at
        MIN_SECTION_MM."""
        s = self.section(p)
        return s, s

    def _vp(self, p: dict) -> dict:
        s = self.section(p)
        return {"pitch_mm": f(p, "pitch_mm", 9.0), "height_mm": s, "width_mm": s,
                "wedge_deg": f(p, "wedge_deg", 60.0), "joint": "round",
                "wall_mm": f(p, "wall_mm", 1.2), "channel_mm": f(p, "channel_mm", 1.5)}

    def build(self, p: dict) -> Part:
        return VertebraCAD().build(self._vp(p))

    def check(self, p: dict) -> list[str]:
        out = ["log_spiral: " + w.removeprefix("vertebra: ")
               for w in VertebraCAD().check(self._vp(p))]
        if _raw(p) < MIN_SECTION_MM:
            out.append(f"log_spiral: section {_raw(p):.1f} mm below the {MIN_SECTION_MM} mm "
                       f"minimum (fewer segments or a ratio nearer 1)")
        return out

    def channel_ports(self, p: dict) -> list[dict]:
        return VertebraCAD().channel_ports(self._vp(p))


__all__ = ["LogSpiralCAD"]
