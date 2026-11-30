"""Mount bricks: `iso50`, `rm49`, `rq85_finger`, `dg2f_tip`.

Part frame: the robot (or host gripper) side is -Z, the gripper side +Z, centred on the origin.
Each mount carries the robot pattern of its interface note in `hardware/interfaces/` and, on
the gripper side, a kit pattern of `kit.py`: `iso50` and `rm49` the hub pattern as clearance
holes counterbored from the robot face (the screws go into the inserts of the palm or wrist
before the mount goes on the robot); `rq85_finger` the root pattern as two insert bores (one
finger per 2F-85 jaw, no palm).
"""

from __future__ import annotations

import math

from build123d import Box, BuildPart, Cylinder, Locations, Mode, Part

from .kit import (
    INSERT_DEPTH_MM,
    INSERT_R,
    M3_CLEAR_MM,
    M3_HEAD_CB_DEPTH_MM,
    M3_HEAD_CB_MM,
    ROOT_M3_SPACING_MM,
    hub_pattern,
)


def _cbore_holes(pts: list[tuple[float, float]], t: float) -> None:
    """M3 clearance holes through a plate of thickness t centred at z = 0, counterbored from -Z."""
    with Locations(*[(x, y, 0) for x, y in pts]):
        Cylinder(M3_CLEAR_MM / 2, t + 2, mode=Mode.SUBTRACT)
    with Locations(*[(x, y, -t / 2 + M3_HEAD_CB_DEPTH_MM / 2 - 0.01) for x, y in pts]):
        Cylinder(M3_HEAD_CB_MM / 2, M3_HEAD_CB_DEPTH_MM + 0.02, mode=Mode.SUBTRACT)


def _circle(n: int, d: float, start_deg: float) -> list[tuple[float, float]]:
    return [(d / 2 * math.cos(math.radians(start_deg + 360 * k / n)),
             d / 2 * math.sin(math.radians(start_deg + 360 * k / n))) for k in range(n)]


class Iso50CAD:
    """ISO 9409-1-50-4-M6 adapter (UR5e, FANUC CRX): plate 63 x 8 mm, four 6.6 mm holes on a
    50 mm circle at 45 degrees, a 6 mm dowel hole at 25 mm radius (0 degrees), a 31.5 mm
    centring boss 2 mm high on the robot side, a 10 mm cable hole in the centre."""

    D, T, BOSS_D, BOSS_H = 63.0, 8.0, 31.5, 2.0

    def build(self, p: dict) -> Part:
        D, T = self.D, self.T
        with BuildPart() as bp:
            Cylinder(D / 2, T)
            with Locations((0, 0, -T / 2 - self.BOSS_H / 2 + 0.01)):
                Cylinder(self.BOSS_D / 2, self.BOSS_H + 0.02)
            with Locations(*[(x, y, 0) for x, y in _circle(4, 50.0, 45.0)]):
                Cylinder(6.6 / 2, T + 2 * self.BOSS_H + 2, mode=Mode.SUBTRACT)
            with Locations((25.0, 0, 0)):
                Cylinder(6.0 / 2, T + 2, mode=Mode.SUBTRACT)
            Cylinder(5.0, T + 2 * self.BOSS_H + 2, mode=Mode.SUBTRACT)
            _cbore_holes(hub_pattern(), T)
        return bp.part.translate((0, 0, self.BOSS_H / 2))


class Rm49CAD:
    """RealMan flange adapter: plate 63 x 8 mm, six 4.5 mm (M4 clearance) holes on a 49 mm
    circle starting at 37.5 degrees (clocked 15 degrees off the kit pattern, which would
    otherwise cut into two M4 holes), a 10 mm cable hole, the kit pattern on the gripper side."""

    D, T = 63.0, 8.0

    def build(self, p: dict) -> Part:
        with BuildPart() as bp:
            Cylinder(self.D / 2, self.T)
            with Locations(*[(x, y, 0) for x, y in _circle(6, 49.0, 37.5)]):
                Cylinder(4.5 / 2, self.T + 2, mode=Mode.SUBTRACT)
            Cylinder(5.0, self.T + 2, mode=Mode.SUBTRACT)
            _cbore_holes(hub_pattern(), self.T)
        return bp.part


# Robotiq 2F-85 finger pad pattern: NOT MEASURED. Plan Task 12 placeholder, flagged in
# hardware/interfaces/rq85_finger.md; replace from the measurement entry.
RQ85_HOLE_D_MM = 3.4
RQ85_HOLE_SPACING_MM = 10.0
RQ85_MEASURED = False


class Rq85FingerCAD:
    """Replacement pad for one Robotiq 2F-85 finger: block 24 x 24 x 8 mm, two 3.4 mm holes
    10 mm apart along X for the 2F-85 finger (placeholder until measured, `RQ85_MEASURED`), and
    the kit root pattern on the gripper side: two M3 insert bores 10 mm apart along Y, 6 mm
    deep, for the screws that run through a finger root."""

    X, Y, T = 24.0, 24.0, 8.0

    def build(self, p: dict) -> Part:
        s = RQ85_HOLE_SPACING_MM / 2
        r = ROOT_M3_SPACING_MM / 2
        with BuildPart() as bp:
            Box(self.X, self.Y, self.T)
            with Locations((-s, 0, 0), (s, 0, 0)):
                Cylinder(RQ85_HOLE_D_MM / 2, self.T + 2, mode=Mode.SUBTRACT)
            with Locations((0, -r, self.T / 2 - INSERT_DEPTH_MM / 2 + 0.01),
                           (0, r, self.T / 2 - INSERT_DEPTH_MM / 2 + 0.01)):
                Cylinder(INSERT_R, INSERT_DEPTH_MM + 0.02, mode=Mode.SUBTRACT)
        return bp.part


class Dg2fTipCAD:
    def build(self, p: dict) -> Part:
        raise NotImplementedError("pending Tesollo drawing")


__all__ = ["Dg2fTipCAD", "Iso50CAD", "Rm49CAD", "Rq85FingerCAD"]
