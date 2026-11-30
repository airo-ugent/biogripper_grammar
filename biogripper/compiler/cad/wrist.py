"""`wrist` brick: a short tendon-driven compliant wrist between mount and hub.

Multi-part brick (`parts(p)`, emitted one by one by `assemble.py`; `build(p)` is the stack as one
compound). Frame: +X along the flange normal away from the robot, x = 0 on the mount face.

- `ring`: mount-side disc, 50 x 8 mm, with the kit `m3insert` pattern (four inserts from its
  proximal face, `kit.py`), an 8 mm cable hole and the wrist tendon holes.
- `segNN`: `segments` segments of `pitch_mm` and a square section s = min(22 mm, 0.4 x the hub
  diameter), so the hub screws (42 mm circle) stay outside the stack and reachable.
  `family: vertebra` gives a double-notched block (30 degree V notches on both faces, so the
  wrist bends both ways), a 5 mm central passage for the finger tendons and cables, and the
  wrist's own antagonistic tendon pair in two channels at +-(s/2 - wall - channel/2) in Z.
- `plate`: hub-side disc of the hub's diameter (the compiler passes `hub_diameter_mm`), 6 mm,
  with kit clearance holes counterbored on its proximal face, the cable hole and the tendon
  holes.
The pair continues through holes in the palm (`PalmCAD`, `wrist_tendon_pts`) to the bay.

Drive (2026-10-21, docs/decisions/2026-10-21-wrist-servo.md): `servo` names the Dynamixel that
pulls the pair (XL330, XC330 or XM430, the `dxl_joint` models; default XL330). From its
envelope (`kit.servo`, `hardware/servos.yaml`, the helper of the Dynamixel bricks): `drive(p)`
gives the drum radius (the smallest spool whose horn-screw counterbores fit, the `SpoolCAD`
rule: 7.0 mm on the XL330 and XC330 horn, 11.5 mm on the XM430), the mount pocket (envelope
plus `FIT_CLEARANCE_MM`), the bay around it and the moment the drive holds at the pair's arm;
`drum_params(p)` the `spool` parameters the compiler emits the drum with (`wrist_drum`);
`bay(p)` the bay with its pocket, horn slot, case screws and cable exit. The bay is not emitted:
where it bolts (between mount and ring, or in the palm) is the servo placement of Task 26.
`parts(p)` and every part of the stack are independent of the servo.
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

from .actuator import SpoolCAD
from .kit import (
    FIT_CLEARANCE_MM,
    INSERT_DEPTH_MM,
    INSERT_R,
    M3_CLEAR_MM,
    M3_HEAD_CB_DEPTH_MM,
    M3_HEAD_CB_MM,
    compound,
    f,
    hub_pattern,
    servo,
)
from .kit import WALL_MM as BAY_WALL_MM

RING_D_MM = 50.0
RING_T_MM = 8.0
PLATE_T_MM = 6.0
SECTION_MAX_MM = 22.0
WEDGE_DEG = 30.0
CENTRAL_MM = 5.0
CABLE_HOLE_MM = 8.0
WALL_MM = 1.2
# drive (2026-10-21, docs/decisions/2026-10-21-wrist-servo.md)
WRIST_SERVOS = ("xl330_m288", "xc330_m288", "xm430_w350")   # the dxl_joint models
DRUM_CB_WALL_MM = 0.8        # SpoolCAD: wall from a horn-screw counterbore to the drum surface
BAY_CABLE_MM = (6.0, 3.0)    # 3-pin cable exit under the connectors (dxl.CABLE)


def drum_radius_mm(model: str) -> float:
    """Smallest drum radius on `model`'s horn that keeps the horn-screw counterbores inside the
    drum (`SpoolCAD.dims`: bolt circle / 2 + counterbore / 2 + 0.8 mm), up to 0.1 mm."""
    s = servo(model)
    r = (float(s["horn_bolt_circle_mm"]) / 2 + (2 * float(s["horn_screw_d_mm"]) + 0.4) / 2
         + DRUM_CB_WALL_MM)
    return math.ceil(round(r, 6) * 10) / 10


class WristCAD:
    def geometry(self, p: dict) -> dict:
        fam = str(p.get("family", "vertebra"))
        if fam != "vertebra":
            raise ValueError(f"wrist.family={fam!r}: vertebra")
        hub_d = f(p, "hub_diameter_mm", 74.0)
        s = min(SECTION_MAX_MM, 0.4 * hub_d)
        ch = f(p, "channel_mm", 1.5)
        n = int(p.get("segments", 2))
        pitch = f(p, "pitch_mm", 10.0)
        pts = [(0.0, s / 2 - WALL_MM - ch / 2), (0.0, -(s / 2 - WALL_MM - ch / 2))]
        return {"fam": fam, "hub_d": hub_d, "s": s, "ch": ch, "n": n, "pitch": pitch, "tendon_pts": pts,
                    "L": RING_T_MM + n * pitch + PLATE_T_MM}

    def tendon_points(self, p: dict) -> list[tuple[float, float]]:
        """(y, z) of the wrist tendon pair in the wrist frame."""
        return self.geometry(p)["tendon_pts"]

    # --- drive (2026-10-21) --------------------------------------------------------------
    @staticmethod
    def servo_model(p: dict) -> str:
        model = str(p.get("servo") or "xl330_m288")
        if model not in WRIST_SERVOS:
            raise ValueError(f"wrist.servo={model!r}: one of {WRIST_SERVOS}")
        return model

    def drive(self, p: dict) -> dict:
        """The tendon pair's drive from the servo envelope: drum radius, mount pocket and bay
        (W x D x H, the servo standing H up, horn axis along D, as `DxlJointCAD.housing`),
        the stall torque at the supply voltage (`CalibParams.servo`), the pull limit (stall
        torque / drum radius) and the moment it holds at the pair's arm (largest |z| of
        `tendon_points`)."""
        from biogripper.compiler.mjcf.calibration import CalibParams

        model = self.servo_model(p)
        s = servo(model)
        W, H, D = s["body_mm"]
        c = FIT_CLEARANCE_MM
        r = drum_radius_mm(model)
        tq = CalibParams.load().servo(model).stall_torque_nm
        arm = max(abs(z) for _, z in self.tendon_points(p))
        pull = tq / (r / 1000)
        pocket = [W + 2 * c, D + 2 * c, H + c]
        return {"servo": model, "body_mm": [W, H, D], "drum_radius_mm": r,
                "stall_torque_nm": tq, "pull_n": pull, "arm_mm": arm,
                "moment_nm": pull * arm / 1000, "pocket_mm": pocket,
                "bay_mm": [pocket[0] + 2 * BAY_WALL_MM, pocket[1] + 2 * BAY_WALL_MM,
                           pocket[2] + BAY_WALL_MM],
                "mass_g": float(s["mass_g"])}

    def drum_params(self, p: dict) -> dict:
        """`spool` parameters of the drum on the drive servo's horn: a round drum (both
        tendons of the pair knotted through its diametral anchor hole, wound in opposite
        senses) at `drum_radius_mm`."""
        model = self.servo_model(p)
        return {"servo": model, "spool_radius_mm": drum_radius_mm(model), "pulley": "round"}

    def drum(self, p: dict) -> Part:
        return SpoolCAD().build(self.drum_params(p))

    def bay(self, p: dict) -> Part:
        """The drive servo's bay (not emitted, see the module docstring): a box of `bay_mm`
        (X = W, Y = D, Z = H), floor on z = 0, centred in X and Y; the mount pocket open at the
        top; a U-slot for the horn in the +Y wall; two case screws through the -Y wall; the
        cable exit through the floor under the connectors (bottom end of H)."""
        g = self.drive(p)
        s = servo(g["servo"])
        W, H, _ = g["body_mm"]
        px, py, pz = g["pocket_mm"]
        X, Y, Z = g["bay_mm"]
        w = BAY_WALL_MM
        z_h = w + H - float(s["horn_from_top_mm"])       # horn axis
        ho = float(s["horn_od_mm"]) + 1.0
        with BuildPart() as bp:
            with Locations((0, 0, Z / 2)):
                Box(X, Y, Z)
            with Locations((0, 0, w + pz / 2 + 0.5)):
                Box(px, py, pz + 1, mode=Mode.SUBTRACT)
            with Locations((0, Y / 2 - w / 2, z_h)):
                Cylinder(ho / 2, w + 1, rotation=(90, 0, 0), mode=Mode.SUBTRACT)
            with Locations((0, Y / 2 - w / 2, (z_h + Z) / 2 + 0.5)):
                Box(ho, w + 1, Z - z_h + 1, mode=Mode.SUBTRACT)
            cd = float(s["case_screw_d_mm"]) + 0.2
            zc = w + 0.3 * H
            with Locations((-W / 4, -Y / 2 + w / 2, zc), (W / 4, -Y / 2 + w / 2, zc)):
                Cylinder(cd / 2, w + 2, rotation=(90, 0, 0), mode=Mode.SUBTRACT)
            with Locations((0, 0, w / 2)):
                Box(min(BAY_CABLE_MM[0] + 2, px - 2), BAY_CABLE_MM[1], w + 0.02, mode=Mode.SUBTRACT)
        return bp.part

    def _holes(self, g: dict, x0: float, t: float) -> Part:
        with BuildPart() as bp:
            with Locations((x0 + t / 2, 0, 0)):
                Cylinder(CABLE_HOLE_MM / 2, t + 2, rotation=(0, 90, 0))
            with Locations(*[(x0 + t / 2, y, z) for y, z in g["tendon_pts"]]):
                Cylinder(g["ch"] / 2 + 0.25, t + 2, rotation=(0, 90, 0))
        return bp.part

    def ring(self, g: dict) -> Part:
        with BuildPart() as bp:
            with Locations((RING_T_MM / 2, 0, 0)):
                Cylinder(RING_D_MM / 2, RING_T_MM, rotation=(0, 90, 0))
            with Locations(*[(INSERT_DEPTH_MM / 2 - 0.01, y, z) for y, z in hub_pattern()]):
                Cylinder(INSERT_R, INSERT_DEPTH_MM + 0.02, rotation=(0, 90, 0),
                         mode=Mode.SUBTRACT)
        return bp.part - self._holes(g, 0.0, RING_T_MM)

    def plate(self, g: dict, p: dict) -> Part:
        x0 = RING_T_MM + g["n"] * g["pitch"]
        d = max(g["hub_d"], RING_D_MM)
        with BuildPart() as bp:
            with Locations((x0 + PLATE_T_MM / 2, 0, 0)):
                Cylinder(d / 2, PLATE_T_MM, rotation=(0, 90, 0))
            with Locations(*[(x0 + PLATE_T_MM / 2, y, z) for y, z in hub_pattern()]):
                Cylinder(M3_CLEAR_MM / 2, PLATE_T_MM + 2, rotation=(0, 90, 0),
                         mode=Mode.SUBTRACT)
            with Locations(*[(x0 + M3_HEAD_CB_DEPTH_MM / 2 - 0.01, y, z)
                             for y, z in hub_pattern()]):
                Cylinder(M3_HEAD_CB_MM / 2, M3_HEAD_CB_DEPTH_MM + 0.02, rotation=(0, 90, 0),
                         mode=Mode.SUBTRACT)
        return bp.part - self._holes(g, x0, PLATE_T_MM)

    def segment(self, g: dict, p: dict) -> Part:
        s, L, ch = g["s"], g["pitch"], g["ch"]
        t = math.tan(math.radians(WEDGE_DEG / 2))
        land = ch + 2 * WALL_MM + 0.3 * L
        za = max(s / 2 - max(0.0, (L - land) / 2) / t, CENTRAL_MM / 2 + WALL_MM)
        top = s / 2 + 1.0
        with BuildPart() as bp:
            Box(L, s, s)
            for sz in (1, -1):
                for sx in (1, -1):
                    xa = sx * L / 2
                    pts = [(xa, sz * za), (xa - sx * (top - za) * t, sz * top),
                           (xa + sx, sz * top), (xa + sx, sz * za)]
                    with BuildSketch(Plane.XZ):
                        Polygon(*pts, align=None)
                    extrude(amount=s, both=True, mode=Mode.SUBTRACT)
            Cylinder(CENTRAL_MM / 2, L + 2, rotation=(0, 90, 0), mode=Mode.SUBTRACT)
            with Locations(*[(0, y, z) for y, z in g["tendon_pts"]]):
                Cylinder(ch / 2, L + 2, rotation=(0, 90, 0), mode=Mode.SUBTRACT)
        return bp.part

    def parts(self, p: dict) -> list[tuple[str, Part]]:
        g = self.geometry(p)
        seg = self.segment(g, p)
        out = [("ring", self.ring(g))]
        for j in range(g["n"]):
            # segment j centred on its pitch interval
            x = RING_T_MM + (j + 0.5) * g["pitch"]
            out.append((f"seg{j:02d}", seg.translate((x, 0, 0))))
        out.append(("plate", self.plate(g, p)))
        return out

    def part_orientations(self, p: dict) -> dict[str, str]:
        """Print orientation per part (docs/decisions/2026-10-14-per-part-orientations.md):
        ring and plate mount face on the bed (+X up); vertebra segments on their side
        (+Y up, 0.027 against 0.138 at +X at the defaults)."""
        n = int(p.get("segments", 2))
        seg = "pin_axis_vertical"
        return {"ring": "wrist_axis_vertical", "plate": "wrist_axis_vertical",
                **{f"seg{j:02d}": seg for j in range(n)}}

    def build(self, p: dict) -> Part:
        g = self.geometry(p)
        return compound([pt for _, pt in self.parts(p)]).translate((-g["L"] / 2, 0, 0))

    def check(self, p: dict) -> list[str]:
        self.geometry(p)   # raises on an unknown family
        if str(p.get("servo") or "xl330_m288") not in WRIST_SERVOS:
            return [f"wrist: servo {p.get('servo')!r} is not one of {', '.join(WRIST_SERVOS)}"]
        return []

    def channel_ports(self, p: dict) -> list[dict]:
        g = self.geometry(p)
        return [{"name": f"wrist_tendon_{k}", "kind": "tendon", "point": [0.0, y, z],
                 "dir": [1.0, 0.0, 0.0], "diameter_mm": g["ch"], "length_mm": g["L"]}
                for k, (y, z) in enumerate(g["tendon_pts"])] + [
                {"name": "cable", "kind": "dxl3", "point": [0.0, 0.0, 0.0],
                 "dir": [1.0, 0.0, 0.0], "diameter_mm": CENTRAL_MM, "length_mm": g["L"]}]


__all__ = ["WRIST_SERVOS", "WristCAD", "drum_radius_mm"]
