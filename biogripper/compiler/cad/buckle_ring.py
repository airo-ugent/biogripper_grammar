"""`wrist_buckle_ring` brick: a TPU 95A ring of chevron beam modules between two PETG disks
(BiFlex, Jeong 2025; stiff until a beam buckles, then compliant, back to stiff on unloading).

Decision `docs/decisions/2026-10-19-wrist_buckle_ring-template.md`; promotion in
`docs/decisions/2026-10-15-promotions-batch-02.md`. Multi-part brick in the passive-wrist frame
of `passive_wrist.py`: +X along the flange normal away from the robot, x = 0 on the mount face;
`build(p)` is the stack centred on the origin, `parts(p)` the printed parts in their assembled
pose. Axial length `passive_wrist_depth_mm(p)` (mount disk, two ring tabs, `height_mm` of
cells, hub disk), the same rule as `wrist_waterbomb`, so the MJCF body and the validator's TCP
offset read it unchanged.

- Disks (PETG, `outer_d_mm`): the mount disk carries the kit inserts from its proximal face, the
  hub disk the kit clearance holes with counterbores from its inner face, continued through its
  boss so the screws go in before the ring is pinned on (as the waterbomb). Each disk has an
  annular boss the ring's tab slides over, 10 mm cable passage.
- Ring (TPU 95A, printed wrist axis vertical): two full tabs, `WB_TAB_MM` high and 2.0 mm thick,
  each pinned to its boss by four radial 2 mm pins between the hub screws; between the tabs
  `modules` chevron walls, separated by 1.0 mm radial slits. Each wall is the revolved V of two
  diagonal beams leaning `tilt_deg` from the wrist axis, apex inward at mid-height, `beam_w_mm`
  wide in every print layer (whole extrusion lines; the beam's normal thickness is
  `beam_w_mm * cos(tilt)`), so every layer is a set of arcs traced by perimeters and the
  overhang equals the tilt (at most 50 deg, the YAML contract).
- The buckling threshold is not a parameter: tilt and beam width set it (cubic in the width).
  `buckle_model(p)` gives the geometry and an Euler-type estimate of the threshold moment and
  the stiff-branch tilt stiffness for the wrist bench; the coupon fits the factor.
"""

from __future__ import annotations

import math

from build123d import Axis, Box, Face, Part, Plane, Solid, Vector, Wire

from biogripper.grammar.bricks import (
    PW_DISK_MM,
    PW_MOUNT_DISK_MM,
    WB_TAB_MM,
    passive_wrist_depth_mm,
)

from .kit import M3_CLEAR_MM, M3_HEAD_CB_DEPTH_MM, PIN_R, f, hub_pattern
from .passive_wrist import (
    BOSS_WALL_MM,
    CB_R,
    DISK_EDGE_MM,
    DISK_ORIENT,
    FIT_MM,
    MIN_WALL_MM,
    PIN_DEPTH_MM,
    WB_CABLE_D_MM,
    _cut,
    _fuse,
    _inserts,
    _PassiveWrist,
    _x_cyl,
)

TAB_T_MM = 2.0              # ring tab wall (radial), the pin runs through it
SLIT_MM = 1.0               # radial slit between neighbouring modules
EMBED_MM = 0.5              # chevron wall ends buried in the tabs
APEX_R_MIN_MM = WB_CABLE_D_MM / 2 + 2.0   # chevron apex stays clear of the cable passage
PINS_PER_END = 4
PIN_ANGLES_DEG = (67.5, 157.5, 247.5, 337.5)   # between the kit screws (22.5 + 90 k)
E_TPU_MPA = 26.0            # hardware/calibration/params.yaml materials.tpu95a (default value)


class WristBuckleRingCAD(_PassiveWrist):
    name = "wrist_buckle_ring"

    def geometry(self, p: dict) -> dict:
        mat = str(p.get("material", "tpu95a"))
        if mat != "tpu95a":
            raise ValueError(f"wrist_buckle_ring.material={mat!r}: tpu95a (the disks are PETG)")
        n = int(p.get("modules", 12))
        tilt = f(p, "tilt_deg", 25.0)
        bw = f(p, "beam_w_mm", 1.2)
        H = f(p, "height_mm", 23.0)
        D = f(p, "outer_d_mm", 60.0)
        R = D / 2
        e, t0, t1 = WB_TAB_MM, PW_MOUNT_DISK_MM, PW_DISK_MM
        r_t = R - DISK_EDGE_MM - TAB_T_MM / 2            # tab mid-surface radius
        r_boss = r_t - TAB_T_MM / 2 - FIT_MM               # boss outer radius
        msgs: list[str] = []
        a = H / 2 * math.tan(math.radians(tilt))           # apex inward offset
        a_max = r_t - bw / 2 - APEX_R_MIN_MM
        tilt_b = tilt
        if a > a_max:
            a = max(a_max, 0.5)
            tilt_b = math.degrees(math.atan(a / (H / 2)))
            msgs.append(f"{self.name}: tilt_deg {tilt:.0f} at height_mm {H:.0f} puts the apex "
                        f"inside r {APEX_R_MIN_MM:.0f} mm on a {D:.0f} mm ring; reduced to fit, built "
                        f"{tilt_b:.1f} deg")
        r_apex = r_t - a - bw / 2
        chord_apex = 2 * math.pi * r_apex / n - SLIT_MM
        if chord_apex < 2 * bw:
            msgs.append(f"{self.name}: {n} modules leave {chord_apex:.1f} mm per module at the "
                        f"apex")
        xb = t0 + e
        return {"n": n, "tilt": tilt, "tilt_built": tilt_b, "bw": bw, "H": H, "D": D, "R": R,
                "e": e, "t0": t0, "t1": t1, "r_t": r_t, "r_boss": r_boss, "a": a,
                "r_apex": r_apex, "xb": xb, "xt": xb + H, "depth": passive_wrist_depth_mm(p),
                "messages": msgs}

    # ------------------------------------------------------------------ ring

    def _chevron(self, g: dict) -> Solid:
        """The corrugated wall revolved 360 deg about the wrist axis (X); slits cut later."""
        bw, a, r_t = g["bw"], g["a"], g["r_t"]
        x0, xm, x1 = g["xb"] - EMBED_MM, g["xb"] + g["H"] / 2, g["xt"] + EMBED_MM
        # the wall continues straight into the tabs over EMBED_MM
        pts = [(x0, r_t + bw / 2), (g["xb"], r_t + bw / 2), (xm, r_t - a + bw / 2),
               (g["xt"], r_t + bw / 2), (x1, r_t + bw / 2), (x1, r_t - bw / 2),
               (g["xt"], r_t - bw / 2), (xm, r_t - a - bw / 2), (g["xb"], r_t - bw / 2),
               (x0, r_t - bw / 2)]
        face = Face(Wire.make_polygon([Vector(x, r, 0) for x, r in pts], close=True))
        return Solid.revolve(face, 360, Axis.X)

    def _slits(self, g: dict) -> list[Solid]:
        out = []
        L = g["H"] - 0.02
        for k in range(g["n"]):
            ang = 360.0 * (k + 0.5) / g["n"]
            box = Box(L, g["R"] + 2, SLIT_MM).solids()[0]
            box = box.translate((g["xb"] + g["H"] / 2, (g["R"] + 2) / 2, 0))
            out.append(box.rotate(Axis.X, ang))
        return out

    def _tab(self, g: dict, x0: float) -> Solid:
        r_t = g["r_t"]
        return _x_cyl(r_t + TAB_T_MM / 2, x0, x0 + g["e"]).cut(
            _x_cyl(r_t - TAB_T_MM / 2, x0 - 1, x0 + g["e"] + 1))

    def _pin_holes(self, g: dict, x: float) -> list[Solid]:
        out = []
        r0 = g["r_boss"] - PIN_DEPTH_MM - 0.3     # through the boss wall (no coincident faces)
        length = g["R"] + 1 - r0
        for ang in PIN_ANGLES_DEG:
            ph = math.radians(ang)
            d = (0.0, math.cos(ph), math.sin(ph))
            start = (x, r0 * d[1], r0 * d[2])
            out.append(Solid.make_cylinder(PIN_R, length, Plane(origin=start, z_dir=d)))
        return out

    def ring(self, g: dict) -> Part:
        wall = _cut(self._chevron(g), self._slits(g))
        tabs = [self._tab(g, g["t0"]), self._tab(g, g["xt"])]
        part = _fuse([*tabs, *wall.solids()])
        holes = self._pin_holes(g, g["t0"] + g["e"] / 2) + self._pin_holes(g, g["xt"] + g["e"] / 2)
        return _cut(part, holes)

    # ------------------------------------------------------------------ disks

    def _boss(self, g: dict, x0: float, x1: float) -> Solid:
        boss = _x_cyl(g["r_boss"], x0, x1)
        inner = g["r_boss"] - BOSS_WALL_MM
        if inner > WB_CABLE_D_MM / 2 + MIN_WALL_MM:
            boss = boss.cut(_x_cyl(inner, x0 - 1, x1 + 1))
        return boss

    def disks(self, g: dict) -> tuple[Part, Part]:
        R, t0, t1, e, H = g["R"], g["t0"], g["t1"], g["e"], g["H"]
        boss_h = e - 0.5
        mount = _x_cyl(R, 0.0, t0).fuse(self._boss(g, t0 - 0.01, t0 + boss_h))
        tools = _inserts(0.0, hub_pattern()) + [_x_cyl(WB_CABLE_D_MM / 2, -1, t0 + e + 1)]
        tools += self._pin_holes(g, t0 + e / 2)
        mount = _cut(mount.clean(), tools)
        xh = t0 + 2 * e + H                               # hub disk inner face
        hub = _x_cyl(R, xh, xh + t1).fuse(self._boss(g, xh - boss_h, xh + 0.01))
        tools = [_x_cyl(WB_CABLE_D_MM / 2, xh - e - 1, xh + t1 + 1)]
        tools += self._pin_holes(g, g["xt"] + e / 2)
        for y, z in hub_pattern():
            tools.append(_x_cyl(M3_CLEAR_MM / 2, xh - 1, xh + t1 + 1, y, z))
            tools.append(_x_cyl(CB_R, xh - e - 1, xh + M3_HEAD_CB_DEPTH_MM, y, z))
        hub = _cut(hub.clean(), tools)
        return mount, hub

    # ------------------------------------------------------------------ protocol

    def parts(self, p: dict) -> list[tuple[str, Part]]:
        g = self.geometry(p)
        mount, hub = self.disks(g)
        return [("disk0", mount), ("ring", self.ring(g)), ("disk1", hub)]

    def part_orientations(self, p: dict) -> dict[str, str]:
        return {"disk0": DISK_ORIENT, "ring": DISK_ORIENT, "disk1": "wrist_axis_reversed"}

    def part_materials(self, p: dict) -> dict[str, str]:
        return {"disk0": "petg", "ring": "tpu95a", "disk1": "petg"}

    def check(self, p: dict) -> list[str]:
        return list(self.geometry(p)["messages"])

    def hardware(self, p: dict) -> list[dict]:
        length = math.ceil(TAB_T_MM + FIT_MM + PIN_DEPTH_MM)
        return [{"part": "wrist_pin", "material": f"steel_dowel_2x{length}",
                 "qty": 2 * PINS_PER_END}]

    def channel_ports(self, p: dict) -> list[dict]:
        g = self.geometry(p)
        return [{"name": "cable", "kind": "dxl3", "point": [0.0, 0.0, 0.0],
                 "dir": [1.0, 0.0, 0.0], "diameter_mm": WB_CABLE_D_MM, "length_mm": g["depth"]}]

    def buckle_model(self, p: dict, modulus_mpa: float = E_TPU_MPA, factor: float = 1.0) -> dict:
        """Estimates for the wrist bench (not measured; the coupon fits `factor`).

        A module is a chevron of two beams of length l = (H / 2) / cos(tilt), normal thickness
        tn = beam_w cos(tilt) and width b (the module's chord at the tab radius), clamped in
        the tabs. Stiff branch: each half bends as a guided cantilever (12 E I / l^3, its share
        of the axial shortening sin^2 tilt) in series with the beams' axial stiffness
        E b tn cos^2(tilt) / (2 l); tilt stiffness k = k_module r_t^2 n / 2. Threshold: the most
        loaded module (force 2 M / (r_t n)) reaches the Euler load of the chevron as a column of
        length 2 l clamped at both ends, pi^2 E I cos(tilt) / l^2, so M_th = F_th r_t n / 2.
        The compliant branch after the switch is the bench's to fit (the source's ratio)."""
        g = self.geometry(p)
        t = math.radians(g["tilt_built"])
        n, r_t = g["n"], g["r_t"]
        l_beam = g["H"] / 2 / math.cos(t)
        tn = g["bw"] * math.cos(t)
        b = 2 * math.pi * r_t / n - SLIT_MM
        E = modulus_mpa
        inertia = b * tn ** 3 / 12
        k_bend = 12 * E * inertia / l_beam ** 3 / (2 * max(math.sin(t) ** 2, 1e-6))
        k_ax = E * b * tn * math.cos(t) ** 2 / (2 * l_beam)
        k_mod = 1 / (1 / k_bend + 1 / k_ax)
        f_th = factor * math.pi ** 2 * E * inertia * math.cos(t) / l_beam ** 2
        m_th = f_th * r_t * n / 2
        k_tilt = factor * k_mod * r_t ** 2 * n / 2
        return {"beam_len_mm": l_beam, "beam_t_mm": tn, "module_w_mm": b, "k_module_n_mm": k_mod,
                "k_tilt_nmm_rad": k_tilt, "threshold_nmm": m_th,
                "threshold_deg": math.degrees(m_th / k_tilt), "modulus_mpa": E,
                "factor": factor}


__all__ = ["WristBuckleRingCAD"]
