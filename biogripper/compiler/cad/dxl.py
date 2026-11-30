"""Dynamixel bricks (decision D7, 2026-10-14): `dxl_joint` and `dxl_wrist`.

Both are multi-part bricks: `parts(p)` gives the printed parts that `assemble.py` emits, and
`build(p)` gives them as one compound in the straight (zero) pose for previews and tests. The
servo envelope, horn pattern and connector come from `kit.servo` (`hardware/servos.yaml`,
`cad:` block, with a datasheet fallback); pockets have the 0.3 mm fit clearance until the
Task 18 fit classes exist. PETG or PLA only (`material` enum), never TPU. Geometry choices and
open points: `docs/decisions/2026-10-14-dxl-bricks.md`.

Servo axes: W x H x D as in the e-manual, the horn axis along D, the horn on the +D face near
the top end of H (`horn_from_top_mm`), the two connectors on the bottom end of H.

`dxl_joint` (part frame of `base.py`, x = 0 on the proximal face, chain length `pitch_mm`):
the servo stands in a housing with H along Z (connectors down on the dorsal side, horn near the
flexion face), D along Y, W along X. The joint axis is along Y.
- `horn: axial`: the joint axis is the horn axis. An output fork (two side plates outside the
  housing walls, one bolted to the horn, one on a 2 mm idler pin in a boss on the far wall,
  joined by a distal cross plate with the pin2 face) carries the next brick.
- `horn: offset`: the joint axis is on two 2 mm pins in bosses at the housing's distal end; the
  horn turns a crank whose 2 mm pin drives a coupler link to a pin on the fork (a parallelogram
  two-bar link, so the joint angle equals the servo angle).
- Mechanical stop: a boss on the housing's -Y wall runs in an arc slot in the fork's -Y plate,
  from 0 (straight) to `range_deg` of flexion.
- Cable: a 6 x 3 mm channel along X in the housing floor (dorsal side), with a slot up to the
  servo's connectors and a matching slot in the cross plate (`cable_in`/`cable_out` ports).
- pin2 faces: two 2 mm holes across the width in the 3.6 mm proximal wall and in the 3.6 mm
  cross plate, 2.2 mm from the dorsal face, as a vertebra end.

`dxl_wrist` (frame: +X along the flange normal away from the robot, x = 0 on the mount face):
a base ring with the kit `m3insert` pattern on its proximal face, the servo housing on it, and
an output ring for the hub (kit clearance holes, counterbored on its proximal face).
- `axis: roll`: horn axis along X, horn centred on the ring axis; the output ring bolts to the
  horn; a boss on the housing end runs in an arc slot in the output ring (+-range/2).
- `axis: flex`: horn axis along Y; an output fork (horn plate, idler plate) joins the output
  ring; a boss on the housing's -Y wall runs in an arc slot in the idler plate (+-range/2).
- Cable: through the base ring and the output ring.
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
    FIT_CLEARANCE_MM,
    INSERT_DEPTH_MM,
    INSERT_R,
    M3_CLEAR_MM,
    M3_HEAD_CB_DEPTH_MM,
    M3_HEAD_CB_MM,
    PIN_R,
    compound,
    f,
    hub_pattern,
    servo,
)

C = FIT_CLEARANCE_MM
WALL = 1.6
PROX_WALL = 2 * (PIN_R + 0.8)        # 3.6 mm: holds a 2 mm pin hole with 0.8 mm walls
CABLE = (6.0, 3.0)                    # 3-pin cable channel, width x height (plan Task 12)
FLOOR = CABLE[1] + 2 * 0.8            # 4.6 mm
PLATE_T = 2.5                         # fork side plates, crank, link
CROSS_T = PROX_WALL                   # fork cross plate (pin2 face)
STOP_D = 2.5                          # stop boss diameter
STOP_R = 6.0                          # stop boss radius from the joint axis
STOP_GAP = 0.2                        # slot clearance around the stop boss
SWEEP_CLEAR = 0.7                     # fork cross plate past the housing corner it sweeps
LINK_ARM = 6.0                        # crank and fork lever radius (offset horn)
EAR = 6.0                             # housing extension carrying the offset joint pins
RING_T = 8.0                          # wrist base ring (6 mm insert bores)
OUT_T = 6.0                           # wrist output ring
RING_D = 50.0
WRIST_WALL = 2.4                      # wrist housing wall, holds the 2 mm roll stop boss
CABLE_HOLE = 8.0
ARM_HALF = 4.0                        # wrist fork arm half width where it meets the ring
MATERIALS = ("petg", "pla")


def _material(p: dict) -> None:
    m = str(p.get("material", "petg"))
    if m not in MATERIALS:
        raise ValueError(f"Dynamixel bricks print in {MATERIALS}, not {m!r}")


def _arc_slot(cx: float, cz: float, r: float, w: float, a0: float, a1: float) -> list:
    """Polygon (x, z) of an arc slot of centre radius r and width w from angle a0 to a1 (deg),
    angles from +X toward +Z, with square ends widened to the boss."""
    n = max(8, int(abs(a1 - a0) / 4))
    ro, ri = r + w / 2, r - w / 2
    outer = [(cx + ro * math.cos(math.radians(a0 + (a1 - a0) * k / n)),
              cz + ro * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]
    inner = [(cx + ri * math.cos(math.radians(a0 + (a1 - a0) * k / n)),
              cz + ri * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]
    return outer + inner[::-1]


def _y_plate(x0: float, x1: float, z0: float, z1: float, y0: float, t: float) -> Part:
    """Box between x0..x1, z0..z1 and y0..y0+t (t may be negative)."""
    with BuildPart() as bp, Locations(((x0 + x1) / 2, y0 + t / 2, (z0 + z1) / 2)):
        Box(abs(x1 - x0), abs(t), abs(z1 - z0))
    return bp.part


def _y_disc(x: float, z: float, r: float, y0: float, t: float) -> Part:
    with BuildPart() as bp, Locations((x, y0 + t / 2, z)):
        Cylinder(r, abs(t), rotation=(90, 0, 0))
    return bp.part


def _y_hole(x: float, z: float, d: float, length: float = 200.0, yc: float = 0.0) -> Part:
    """Hole along Y of diameter d, `length` long, centred at y = yc (default: through all)."""
    with BuildPart() as bp, Locations((x, yc, z)):
        Cylinder(d / 2, length, rotation=(90, 0, 0))
    return bp.part


def _y_extrude(pts: list, y0: float, t: float) -> Part:
    with BuildPart() as bp:
        with BuildSketch(Plane.XZ.offset(-y0)):
            Polygon(*pts, align=None)
        extrude(amount=-t)
    return bp.part


class DxlJointCAD:
    def geometry(self, p: dict) -> dict:
        _material(p)
        s = servo(str(p.get("servo", "xl330_m288")))
        W, H, D = s["body_mm"]
        offset = str(p.get("horn", "axial")) == "offset"
        if str(p.get("horn", "axial")) not in ("axial", "offset"):
            raise ValueError(f"dxl_joint.horn={p.get('horn')!r}: axial or offset")
        px, py, pz = W + 2 * C, D + 2 * C, H + C
        X_h = PROX_WALL + px + WALL + (EAR if offset else 0.0)
        Y_h = py + 2 * WALL
        Z_h = FLOOR + pz
        x_s = PROX_WALL + px / 2                       # servo centre in X (horn axis x)
        z_h = FLOOR + H - float(s["horn_from_top_mm"])  # horn axis height
        y_hf = D / 2 + float(s["horn_proud_mm"])       # horn face
        x_j = X_h - EAR / 2 if offset else x_s          # joint axis x
        rng = f(p, "range_deg", 90.0)
        # the fork cross plate must clear the housing's top distal corner while flexing, and
        # its top proximal corner too when the range passes 90 degrees
        r_corner = math.hypot(X_h - x_j, Z_h - z_h)
        if rng > 90:
            r_corner = max(r_corner, math.hypot(x_j, Z_h - z_h))
        need = x_j + r_corner + SWEEP_CLEAR + CROSS_T
        pitch = max(f(p, "pitch_mm", 35.0), need)
        y_in = y_hf + (2 * PLATE_T + 0.6 if offset else 0.0)   # fork plate inner face
        return {"s": s, "W": W, "H": H, "D": D, "px": px, "py": py, "pz": pz, "X_h": X_h, "Y_h": Y_h, "Z_h": Z_h,
                    "x_s": x_s, "z_h": z_h, "y_hf": y_hf, "x_j": x_j, "offset": offset, "need": need,
                    "pitch": pitch, "x_c": pitch - CROSS_T, "y_in": y_in, "y_out": y_in + PLATE_T,
                    "rng": rng}

    # --- parts ------------------------------------------------------------------------
    def housing(self, g: dict) -> Part:
        s = g["s"]
        hw = g["Y_h"] / 2
        with BuildPart() as bp:
            with Locations((g["X_h"] / 2, 0, g["Z_h"] / 2)):
                Box(g["X_h"], g["Y_h"], g["Z_h"])
            with Locations((g["x_s"], 0, FLOOR + g["pz"] / 2 + 0.5)):
                Box(g["px"], g["py"], g["pz"] + 1, mode=Mode.SUBTRACT)
            # horn U-slot in the +Y wall, open to the top so the servo drops in
            ho = float(s["horn_od_mm"]) + 1.0
            with Locations((g["x_s"], hw - WALL / 2, g["z_h"])):
                Cylinder(ho / 2, WALL + 1, rotation=(90, 0, 0), mode=Mode.SUBTRACT)
            with Locations((g["x_s"], hw - WALL / 2, (g["z_h"] + g["Z_h"]) / 2 + 0.5)):
                Box(ho, WALL + 1, g["Z_h"] - g["z_h"] + 1, mode=Mode.SUBTRACT)
            # two case screws through the -Y wall into the servo's back face
            cd = float(s["case_screw_d_mm"]) + 0.2
            zc = FLOOR + 0.3 * g["H"]
            with Locations((g["x_s"] - g["W"] / 4, -hw + WALL / 2, zc),
                           (g["x_s"] + g["W"] / 4, -hw + WALL / 2, zc)):
                Cylinder(cd / 2, WALL + 2, rotation=(90, 0, 0), mode=Mode.SUBTRACT)
            # cable channel in the floor and the slot up to the connectors
            with Locations((g["X_h"] / 2, 0, FLOOR / 2)):
                Box(g["X_h"] + 2, CABLE[0], CABLE[1], mode=Mode.SUBTRACT)
            with Locations((g["x_s"], 0, FLOOR * 0.75)):
                Box(min(8.0, g["px"] - 2), CABLE[0], FLOOR / 2 + 0.2, mode=Mode.SUBTRACT)
            # pin2 face: two holes across the proximal wall, the lower one above the cable
            zp = PIN_R + 1.2
            with Locations((PROX_WALL / 2, 0, FLOOR + PIN_R + 0.8),
                           (PROX_WALL / 2, 0, g["Z_h"] - zp)):
                Cylinder(PIN_R, g["Y_h"] + 2, rotation=(90, 0, 0), mode=Mode.SUBTRACT)
        part = bp.part
        gap = g["y_hf"] - hw                               # wall to fork plate
        # stop boss on the -Y wall, proximal of the joint axis, reaching into the fork slot
        stop_len = gap + PLATE_T / 2 + (2 * PLATE_T + 0.6 if g["offset"] else 0.0)
        part = part + _y_disc(g["x_j"] - STOP_R, g["z_h"], STOP_D / 2, -hw + 0.01,
                              -(stop_len + 0.01))
        if g["offset"]:
            # pivot bosses for the joint pins on both walls (+Y reaches the outer fork plate)
            reach = g["y_hf"] + 2 * PLATE_T + 0.6 - hw
            part = part + _y_disc(g["x_j"], g["z_h"], 2.5, hw - 0.01, reach + 0.01)
            part = part + _y_disc(g["x_j"], g["z_h"], 2.5, -hw + 0.01, -(reach + 0.01))
            part = part - _y_hole(g["x_j"], g["z_h"], 2 * PIN_R)
        else:
            # idler boss on the -Y wall, coaxial with the horn, blind 2 mm pin hole
            part = part + _y_disc(g["x_s"], g["z_h"], 2.5, -hw + 0.01, -(gap + 0.01))
            with BuildPart() as pin, Locations((g["x_s"], -g["y_hf"] + 2.0, g["z_h"])):
                Cylinder(PIN_R, 4.0, rotation=(90, 0, 0))
            part = part - pin.part
        return part

    def fork(self, g: dict) -> Part:
        s = g["s"]
        x_j, z_h, x_c = g["x_j"], g["z_h"], g["x_c"]
        y_in, y_out = g["y_in"], g["y_out"]
        rh = STOP_R + STOP_D / 2 + 2.0
        z0, z1 = 0.0, g["Z_h"]
        plates = []
        for sign in (1, -1):
            yi = sign * y_in
            t = sign * PLATE_T
            pl = _y_disc(x_j, z_h, rh, yi, t)
            pl = pl + _y_plate(x_j, x_c + 0.01, max(z0, z_h - rh), min(z1, z_h + rh), yi, t)
            pl = pl + _y_plate(x_c - 2 * rh / 3, x_c + 0.01, z0, z1, yi, t)
            plates.append(pl)
        cross = _y_plate(x_c, x_c + CROSS_T, z0, z1, -y_out, 2 * y_out)
        part = plates[0] + plates[1] + cross
        # stop slot in the -Y plate: boss at 180 degrees, slot from straight to range_deg
        a = math.degrees(math.asin((STOP_D / 2 + STOP_GAP) / STOP_R))
        slot = _arc_slot(x_j, z_h, STOP_R, STOP_D + 2 * STOP_GAP, 180 - g["rng"] - a, 180 + a)
        part = part - _y_extrude(slot, -y_out - 1, y_out - y_in + 2)
        if g["offset"]:
            part = part - _y_hole(x_j, z_h, 2 * PIN_R)
            # lever pin for the coupler link, LINK_ARM below the joint axis
            part = part - _y_hole(x_j, z_h - LINK_ARM, 2 * PIN_R, PLATE_T + 2,
                                  y_in + PLATE_T / 2)
        else:
            # horn bolt circle and centre-screw access on the +Y plate, idler pin hole on -Y
            bc = float(s["horn_bolt_circle_mm"]) / 2
            hd = float(s["horn_screw_d_mm"]) + 0.4
            yc = y_in + PLATE_T / 2
            for x, z in ((bc, 0), (0, bc), (-bc, 0), (0, -bc)):
                part = part - _y_hole(x_j + x, z_h + z, hd, PLATE_T + 2, yc)
            part = part - _y_hole(x_j, z_h, 3.0, PLATE_T + 2, yc)
            part = part - _y_hole(x_j, z_h, 2 * PIN_R, PLATE_T + 2, -yc)
        # cable slot and pin2 holes in the cross plate
        with BuildPart() as cut:
            with Locations((x_c + CROSS_T / 2, 0, FLOOR / 2)):
                Box(CROSS_T + 2, CABLE[0], CABLE[1])
            zp = PIN_R + 1.2
            with Locations((x_c + CROSS_T / 2, 0, FLOOR + PIN_R + 0.8),
                           (x_c + CROSS_T / 2, 0, z1 - zp)):
                Cylinder(PIN_R, 2 * y_out + 2, rotation=(90, 0, 0))
        return part - cut.part

    def crank(self, g: dict) -> Part:
        s = g["s"]
        r = float(s["horn_od_mm"]) / 2 + 1.0
        y0 = g["y_hf"]
        part = _y_disc(g["x_s"], g["z_h"], r, y0, PLATE_T)
        part = part + _y_plate(g["x_s"] - 2.5, g["x_s"] + 2.5, g["z_h"] - LINK_ARM,
                               g["z_h"], y0, PLATE_T)
        part = part + _y_disc(g["x_s"], g["z_h"] - LINK_ARM, 2.5, y0, PLATE_T)
        bc = float(s["horn_bolt_circle_mm"]) / 2
        hd = float(s["horn_screw_d_mm"]) + 0.4
        for x, z in ((bc, 0), (0, bc), (-bc, 0), (0, -bc)):
            part = part - _y_hole(g["x_s"] + x, g["z_h"] + z, hd)
        part = part - _y_hole(g["x_s"], g["z_h"], 3.0)
        return part - _y_hole(g["x_s"], g["z_h"] - LINK_ARM, 2 * PIN_R)

    def link(self, g: dict) -> Part:
        y0 = g["y_hf"] + PLATE_T + 0.3
        za = g["z_h"] - LINK_ARM
        part = _y_plate(g["x_s"], g["x_j"], za - 2.5, za + 2.5, y0, PLATE_T)
        part = part + _y_disc(g["x_s"], za, 2.5, y0, PLATE_T)
        part = part + _y_disc(g["x_j"], za, 2.5, y0, PLATE_T)
        return part - _y_hole(g["x_s"], za, 2 * PIN_R) - _y_hole(g["x_j"], za, 2 * PIN_R)

    def parts(self, p: dict) -> list[tuple[str, Part]]:
        g = self.geometry(p)
        out = [("housing", self.housing(g)), ("fork", self.fork(g))]
        if g["offset"]:
            out += [("crank", self.crank(g)), ("link", self.link(g))]
        return out

    def part_orientations(self, p: dict) -> dict[str, str]:
        """Housing floor on the bed (+Z up), fork cross plate on the bed (-X up; +X stands it
        on a 7 mm2 edge), crank and link flat (+Y up);
        docs/decisions/2026-10-14-per-part-orientations.md."""
        o = {"housing": "flat", "fork": "distal_down"}
        if str(p.get("horn", "axial")) == "offset":
            o.update(crank="pin_axis_vertical", link="pin_axis_vertical")
        return o

    def build(self, p: dict) -> Part:
        g = self.geometry(p)
        return compound([pt for _, pt in self.parts(p)]).translate((-g["pitch"] / 2, 0,
                                                                     -g["Z_h"] / 2))

    def check(self, p: dict) -> list[str]:
        g = self.geometry(p)
        if f(p, "pitch_mm", 35.0) < g["need"] - 1e-6:
            return [(f"dxl_joint: pitch {f(p, 'pitch_mm', 35.0)} mm below the "
                    f"{g['need']:.1f} mm the {p.get('servo', 'xl330_m288')} housing and fork "
                    f"need ({'offset' if g['offset'] else 'axial'} horn)")]
        return []

    def chain_length(self, p: dict) -> float:
        return self.geometry(p)["pitch"]

    def distal_section(self, p: dict) -> tuple[float, float]:
        """(width, height) in mm of the distal face, the section the tip takes
        (`effective.tip_section_mm`, 2026-10-26): the fork's cross plate (the pin2 face),
        2 x the plate's outer y across, the housing height `Z_h` high."""
        g = self.geometry(p)
        return 2 * g["y_out"], g["Z_h"]

    def proximal_section(self, p: dict) -> tuple[float, float]:
        """(width, height) in mm of the proximal face, the face the root meets
        (`effective.proximal_section_mm`, 2026-10-27): the housing, `Y_h` across and `Z_h`
        high (read-out only; the fork is wider, `distal_section`, and as high)."""
        g = self.geometry(p)
        return g["Y_h"], g["Z_h"]

    def channel_ports(self, p: dict) -> list[dict]:
        g = self.geometry(p)
        z = -(g["Z_h"] - FLOOR / 2)          # chain frame: z = 0 on the flexion face
        return [{"name": "cable_in", "kind": "dxl3", "point": [0.0, 0.0, z],
                 "dir": [1.0, 0.0, 0.0], "size_mm": list(CABLE)},
                {"name": "cable_out", "kind": "dxl3", "point": [g["pitch"], 0.0, z],
                 "dir": [1.0, 0.0, 0.0], "size_mm": list(CABLE)}]


class DxlWristCAD:
    def geometry(self, p: dict) -> dict:
        _material(p)
        s = servo(str(p.get("servo", "xl330_m288")))
        W, H, D = s["body_mm"]
        axis = str(p.get("axis", "flex"))
        if axis not in ("flex", "roll"):
            raise ValueError(f"dxl_wrist.axis={axis!r}: flex or roll")
        hft, proud = float(s["horn_from_top_mm"]), float(s["horn_proud_mm"])
        g = {"s": s, "W": W, "H": H, "D": D, "axis": axis, "hft": hft, "proud": proud,
                 "rng": f(p, "range_deg", 90.0), "ring_d": RING_D}
        if axis == "roll":
            # servo D along X, horn centred on the ring axis; H along Z with the top at +Z
            below = H - hft                             # servo extent below the horn axis
            g["ring_d"] = max(RING_D, 2 * (below + C + WRIST_WALL + CABLE_HOLE / 2 + 2.0))
            g["x_hf"] = RING_T + C + D + proud          # horn face = output ring face
            g["L"] = g["x_hf"] + OUT_T
        else:
            # servo H along X (connectors on the base ring), D along Y, W along Z
            x_a = RING_T + C + H - hft
            x_end = RING_T + C + H + C + WRIST_WALL
            zt = W / 2 + C + WRIST_WALL
            r_corner = math.hypot(x_end - x_a, zt)
            g.update(x_a=x_a, x_end=x_end, x_r=x_a + r_corner + SWEEP_CLEAR,
                     y_hf=D / 2 + proud)
            g["L"] = g["x_r"] + OUT_T
        return g

    def _base_ring(self, g: dict) -> Part:
        d = g["ring_d"]
        with BuildPart() as bp:
            with Locations((RING_T / 2, 0, 0)):
                Cylinder(d / 2, RING_T, rotation=(0, 90, 0))
            with Locations(*[(INSERT_DEPTH_MM / 2 - 0.01, y, z) for y, z in hub_pattern()]):
                Cylinder(INSERT_R, INSERT_DEPTH_MM + 0.02, rotation=(0, 90, 0),
                         mode=Mode.SUBTRACT)
        return bp.part

    def _out_ring(self, g: dict, x0: float) -> Part:
        d = g["ring_d"]
        with BuildPart() as bp:
            with Locations((x0 + OUT_T / 2, 0, 0)):
                Cylinder(d / 2, OUT_T, rotation=(0, 90, 0))
            with Locations(*[(x0 + OUT_T / 2, y, z) for y, z in hub_pattern()]):
                Cylinder(M3_CLEAR_MM / 2, OUT_T + 2, rotation=(0, 90, 0), mode=Mode.SUBTRACT)
            with Locations(*[(x0 + M3_HEAD_CB_DEPTH_MM / 2 - 0.01, y, z)
                             for y, z in hub_pattern()]):
                Cylinder(M3_HEAD_CB_MM / 2, M3_HEAD_CB_DEPTH_MM + 0.02, rotation=(0, 90, 0),
                         mode=Mode.SUBTRACT)
        return bp.part

    def _roll(self, g: dict) -> list[tuple[str, Part]]:
        s, W, H, D, hft = g["s"], g["W"], g["H"], g["D"], g["hft"]
        wy = W / 2 + C + WRIST_WALL
        ztop, zbot = hft + C + WRIST_WALL, hft - H - C - WRIST_WALL
        x1 = RING_T + C + D - 2.0                       # housing ends 2 mm before the horn face
        base = self._base_ring(g)
        with BuildPart() as hb:
            with Locations(((RING_T - 0.01 + x1) / 2, 0, (ztop + zbot) / 2)):
                Box(x1 - RING_T + 0.01, 2 * wy, ztop - zbot)
            with Locations(((RING_T + x1) / 2 + 1, 0, hft - H / 2)):
                Box(x1 - RING_T + 2.02, W + 2 * C, H + 2 * C, mode=Mode.SUBTRACT)
            # case screws through the +-Y walls
            cd = float(s["case_screw_d_mm"]) + 0.2
            with Locations((RING_T + C + D / 2, 0, hft - 0.7 * H)):
                Cylinder(cd / 2, 2 * wy + 2, rotation=(90, 0, 0), mode=Mode.SUBTRACT)
        stop_y, stop_z = 0.0, ztop - WRIST_WALL / 2
        stop_len = g["x_hf"] - x1 + OUT_T / 2 - 0.3     # 0.3 mm short of the slot floor
        with BuildPart() as sb, Locations((x1 - 0.01 + (stop_len + 0.01) / 2, stop_y, stop_z)):
            Cylinder(1.0, stop_len + 0.01, rotation=(0, 90, 0))
        housing = base + hb.part + sb.part
        zc = zbot - CABLE_HOLE / 2 - 1.0                 # cable hole below the housing
        with BuildPart() as ch, Locations((g["L"] / 2, 0, zc)):
            Cylinder(CABLE_HOLE / 2, 2 * g["L"], rotation=(0, 90, 0))
        housing = housing - ch.part
        out = self._out_ring(g, g["x_hf"])
        bc = float(s["horn_bolt_circle_mm"]) / 2
        hd = float(s["horn_screw_d_mm"]) + 0.4
        with BuildPart() as cut, Locations(*[(g["x_hf"] + OUT_T / 2, y, z)
                         for y, z in ((bc, 0), (0, bc), (-bc, 0), (0, -bc), (0, 0))]):
            Cylinder(hd / 2, OUT_T + 2, rotation=(0, 90, 0))
        out = out - cut.part - ch.part
        # roll stop: arc slot in the output ring around the boss, +-range/2
        r = math.hypot(stop_y, stop_z)
        a = math.degrees(math.asin(min(1.0, (1.0 + STOP_GAP) / r)))
        half = g["rng"] / 2 + a
        pts = _arc_slot(0.0, 0.0, r, 2.0 + 2 * STOP_GAP, 90 - half, 90 + half)
        with BuildPart() as sl:
            with BuildSketch(Plane.YZ.offset(g["x_hf"] - 1)):
                Polygon(*pts, align=None)
            extrude(amount=OUT_T / 2 + 1)
        out = out - sl.part
        return [("housing", housing), ("output", out)]

    def _flex(self, g: dict) -> list[tuple[str, Part]]:
        s, W, H, D = g["s"], g["W"], g["H"], g["D"]
        hy = D / 2 + C + WRIST_WALL
        zb = -(W / 2 + C + WRIST_WALL)
        base = self._base_ring(g)
        with BuildPart() as hb:
            with Locations(((RING_T - 0.01 + g["x_end"]) / 2, 0, (zb + W / 2 + C) / 2)):
                Box(g["x_end"] - RING_T + 0.01, 2 * hy, W / 2 + C - zb)
            with Locations((RING_T + C + H / 2, 0, 1.0)):
                Box(H + 2 * C, D + 2 * C, W + 2 * C + 2.0, mode=Mode.SUBTRACT)
            ho = float(s["horn_od_mm"]) + 1.0
            with Locations((g["x_a"], hy - WRIST_WALL / 2, 0)):
                Cylinder(ho / 2, WRIST_WALL + 1, rotation=(90, 0, 0), mode=Mode.SUBTRACT)
            with Locations((g["x_a"], hy - WRIST_WALL / 2, W / 2)):
                Box(ho, WRIST_WALL + 1, W + 1, mode=Mode.SUBTRACT)
            cd = float(s["case_screw_d_mm"]) + 0.2
            with Locations((RING_T + C + 0.3 * H, -hy + WRIST_WALL / 2, 0)):
                Cylinder(cd / 2, WRIST_WALL + 2, rotation=(90, 0, 0), mode=Mode.SUBTRACT)
        gap = g["y_hf"] - hy
        housing = base + hb.part
        housing = housing + _y_disc(g["x_a"], 0.0, 2.5, -hy + 0.01, -(gap + 0.01))
        housing = housing + _y_disc(g["x_a"] - STOP_R, 0.0, STOP_D / 2, -hy + 0.01,
                                    -(gap + PLATE_T / 2 + 0.01))
        with BuildPart() as pin, Locations((g["x_a"], -g["y_hf"] + 2.0, 0)):
            Cylinder(PIN_R, 4.0, rotation=(90, 0, 0))
        with BuildPart() as ch, Locations((g["L"] / 2, 0, 0)):
            Cylinder(CABLE_HOLE / 2, 2 * g["L"], rotation=(0, 90, 0))
        housing = housing - pin.part - ch.part
        # output fork and ring
        rh = STOP_R + STOP_D / 2 + 2.0
        out = self._out_ring(g, g["x_r"])
        for sign in (1, -1):
            y0 = sign * g["y_hf"]
            t = sign * PLATE_T
            out = out + _y_disc(g["x_a"], 0.0, rh, y0, t)
            # the arm narrows to +-ARM_HALF so it meets the ring between the hub screws
            out = out + _y_plate(g["x_a"], g["x_a"] + rh, -rh, rh, y0, t)
            out = out + _y_plate(g["x_a"], g["x_r"] + 0.01, -ARM_HALF, ARM_HALF, y0, t)
        bc = float(s["horn_bolt_circle_mm"]) / 2
        hd = float(s["horn_screw_d_mm"]) + 0.4
        yc = g["y_hf"] + PLATE_T / 2
        for x, z in ((bc, 0), (0, bc), (-bc, 0), (0, -bc)):
            out = out - _y_hole(g["x_a"] + x, z, hd, PLATE_T + 2, yc)
        out = out - _y_hole(g["x_a"], 0.0, 3.0, PLATE_T + 2, yc)
        out = out - _y_hole(g["x_a"], 0.0, 2 * PIN_R, PLATE_T + 2, -yc) - ch.part
        a = math.degrees(math.asin((STOP_D / 2 + STOP_GAP) / STOP_R))
        half = g["rng"] / 2 + a
        slot = _arc_slot(g["x_a"], 0.0, STOP_R, STOP_D + 2 * STOP_GAP, 180 - half, 180 + half)
        out = out - _y_extrude(slot, -g["y_hf"] - PLATE_T - 1, PLATE_T + 2)
        return [("housing", housing), ("output", out)]

    def parts(self, p: dict) -> list[tuple[str, Part]]:
        g = self.geometry(p)
        return self._roll(g) if g["axis"] == "roll" else self._flex(g)

    def part_orientations(self, p: dict) -> dict[str, str]:
        """Housing base ring on the bed (+X up), output ring on the bed (-X up), both axes;
        docs/decisions/2026-10-14-per-part-orientations.md."""
        return {"housing": "wrist_axis_vertical", "output": "wrist_axis_reversed"}

    def build(self, p: dict) -> Part:
        g = self.geometry(p)
        return compound([pt for _, pt in self.parts(p)]).translate((-g["L"] / 2, 0, 0))

    def check(self, p: dict) -> list[str]:
        g = self.geometry(p)
        out = []
        if g["axis"] == "flex":
            y0, y1 = g["y_hf"], g["y_hf"] + PLATE_T
            for y, z in hub_pattern():
                r = M3_HEAD_CB_MM / 2
                if abs(y) + r > y0 and abs(y) - r < y1 and abs(z) - r < ARM_HALF:
                    out.append("dxl_wrist: a hub screw counterbore meets the fork arm")
                    break
        return out

    def channel_ports(self, p: dict) -> list[dict]:
        g = self.geometry(p)
        return [{"name": "cable_in", "kind": "dxl3", "point": [0.0, 0.0, 0.0],
                 "dir": [1.0, 0.0, 0.0], "diameter_mm": CABLE_HOLE},
                {"name": "cable_out", "kind": "dxl3", "point": [g["L"], 0.0, 0.0],
                 "dir": [1.0, 0.0, 0.0], "diameter_mm": CABLE_HOLE}]


__all__ = ["DxlJointCAD", "DxlWristCAD"]
