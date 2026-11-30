"""`jamming_string` brick: beads on a string that jam when the string is pulled.

One bead per part, `bead_count` parts per segment (`parts()`; `assemble.py` emits each). A bead
is a sphere of `bead_mm` with its poles on the string axis (X), cut flat at both ends to a
length of min(0.85 x bead, pitch) (the flat seats where neighbours bear when the string is
pulled tight), with a through channel of `string_mm` + 0.3 mm. The flats and the channel
remove the sphere poles, so the STL is watertight. The segment is `bead_count * pitch_mm`
long in the chain.

`collar: tpu` (2026-10-20, docs/decisions/2026-10-20-batch-03-merge-variants.md; Westermann 2025,
blk_tension_jammed_compliant_tpu_knuckle): a TPU 95A washer on the string between each pair of
beads (parts `cNN`), as wide as the bead flat and `COLLAR_SLACK_MM` thinner than the gap between
the flats, so the jammed beads bear on compliant collars and keep some elastic give. Separate
parts (soft and hard parts are not fused); the beads keep the brick's `material` (PLA or PETG
beads with TPU collars is the source's build). Where the gap or the flat cannot hold a printable
washer, `check()` says "reduced to fit" and no collar is built.
"""

from __future__ import annotations

import math

from build123d import Box, BuildPart, Cylinder, Mode, Part, Sphere

from .kit import compound, f

STRING_CLEARANCE_MM = 0.3
COLLAR_SLACK_MM = 0.2          # collar thinner than the gap between bead flats at rest
COLLAR_MIN_T_MM = 0.8          # four 0.2 mm layers
COLLAR_MIN_WALL_MM = 0.8       # ring wall (two lines)
COLLAR_HOLE_CLEARANCE_MM = 0.4


class JammingStringCAD:
    def dims(self, p: dict) -> dict:
        d = f(p, "bead_mm", 8.0)
        pitch = f(p, "pitch_mm", 9.0)
        lx = min(0.85 * d, pitch)
        hole = f(p, "string_mm", 0.7) + STRING_CLEARANCE_MM
        g = {"d": d, "pitch": pitch, "n": int(f(p, "bead_count", 8)), "lx": lx, "hole": hole}
        want = str(p.get("collar") or "none")
        if want not in ("none", "tpu"):
            raise ValueError(f"jamming_string.collar={want!r}: must be none or tpu")
        flat_d = 2 * math.sqrt(max(0.0, (d / 2) ** 2 - (lx / 2) ** 2))
        c_t = pitch - lx - COLLAR_SLACK_MM
        c_id = hole + COLLAR_HOLE_CLEARANCE_MM
        fits = c_t >= COLLAR_MIN_T_MM and (flat_d - c_id) / 2 >= COLLAR_MIN_WALL_MM
        g.update(collar=want == "tpu" and fits, collar_wanted=want == "tpu", collar_t=c_t,
                 collar_od=flat_d, collar_id=c_id)
        return g

    def chain_length(self, p: dict) -> float:
        g = self.dims(p)
        return g["n"] * g["pitch"]

    def bead(self, p: dict) -> Part:
        g = self.dims(p)
        with BuildPart() as bp:
            Sphere(g["d"] / 2, rotation=(0, 90, 0))
            Box(g["lx"], g["d"] + 2, g["d"] + 2, mode=Mode.INTERSECT)
            Cylinder(g["hole"] / 2, g["d"] + 2, rotation=(0, 90, 0), mode=Mode.SUBTRACT)
        return bp.part

    def collar(self, p: dict) -> Part:
        g = self.dims(p)
        with BuildPart() as bp:
            Cylinder(g["collar_od"] / 2, g["collar_t"], rotation=(0, 90, 0))
            Cylinder(g["collar_id"] / 2, g["collar_t"] + 2, rotation=(0, 90, 0), mode=Mode.SUBTRACT)
        return bp.part

    def check(self, p: dict) -> list[str]:
        g = self.dims(p)
        if g["collar_wanted"] and not g["collar"]:
            return [(f"jamming_string: no room for a TPU collar (gap {g['pitch'] - g['lx']:.1f} mm, "
                     f"flat {g['collar_od']:.1f} mm); reduced to fit, built none")]
        return []

    def parts(self, p: dict) -> list[tuple[str, Part]]:
        g = self.dims(p)
        b = self.bead(p)
        out = [(f"b{k:02d}", b) for k in range(g["n"])]
        if g["collar"]:
            c = self.collar(p)
            out += [(f"c{k:02d}", c) for k in range(g["n"] - 1)]
        return out

    def part_materials(self, p: dict) -> dict[str, str]:
        """Collars are TPU 95A; the beads take the brick's `material` (the compiler default)."""
        g = self.dims(p)
        return {f"c{k:02d}": "tpu95a" for k in range(g["n"] - 1)} if g["collar"] else {}

    def part_orientations(self, p: dict) -> dict[str, str]:
        g = self.dims(p)
        out = {f"b{k:02d}": "pin_axis_vertical" for k in range(g["n"])}
        if g["collar"]:   # washers flat on the bed, the string axis (X) up
            out.update({f"c{k:02d}": "proximal_down" for k in range(g["n"] - 1)})
        return out

    def build(self, p: dict) -> Part:
        """The beads (and collars) strung at `pitch_mm`, as one compound (preview and tests)."""
        g = self.dims(p)
        b = self.bead(p)
        x0 = -(g["n"] - 1) * g["pitch"] / 2
        pieces = [b.translate((x0 + k * g["pitch"], 0, 0)) for k in range(g["n"])]
        if g["collar"]:
            c = self.collar(p)
            pieces += [c.translate((x0 + (k + 0.5) * g["pitch"], 0, 0)) for k in range(g["n"] - 1)]
        return compound(pieces)

    def channel_ports(self, p: dict) -> list[dict]:
        g = self.dims(p)
        z = -g["d"] / 2
        return [{"name": "tendon_in", "kind": "tendon", "point": [0.0, 0.0, z],
                 "dir": [1.0, 0.0, 0.0], "diameter_mm": g["hole"]},
                {"name": "tendon_out", "kind": "tendon", "point": [self.chain_length(p), 0.0, z],
                 "dir": [1.0, 0.0, 0.0], "diameter_mm": g["hole"]}]


__all__ = ["JammingStringCAD"]
