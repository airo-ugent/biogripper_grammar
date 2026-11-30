"""Calibration fixtures: the printed parts that hold, load and measure the Task 18 coupons.

Decision `docs/decisions/2026-10-20-calibration-coupons.md`. They are not bricks: no YAML, no
archive, never in a design; `biogripper coupons` puts them on the coupon plates next to the
coupons they measure (`biogripper/compiler/cad/coupons.py`). PLA unless a coupon entry says
otherwise. Kit interfaces as everywhere: M3 heat-set inserts in 4.0 mm bores, 2 mm pins, the
hub pattern of `kit.py` (four M3 on 42 mm) and the root pattern (two M3 10 mm apart).

Frames: each part is centred on the origin of its bounding box; `ORIENT` gives the print
orientation key of `critics.dfm.ORIENT_UP` (every part here prints flat, +Z up).

| Class | What it does | Bounding box (mm) |
|---|---|---|
| `RootClampCAD` | block the Robotiq 2F-85 jaws hold; two M3 insert bores 10 mm apart on its +X face take the finger root's screws; a slot lets the tendon out to the hanging scale | `length_mm` x `width_mm` x `height_mm` |
| `TipHolderCAD` | clevis for a tip of `tip_w_mm` x `tip_h_mm`: 2 mm cross pin through the tip's mech_in hole, a grip shank for the jaws | (`shank_mm` + `fork_mm`) x (`tip_w_mm` + 0.4 + 2 `cheek_mm`) x (`cheek_mm` + 5.4) |
| `ScaleLinkCAD` | flat link from a 2 mm coupon pin (or an M3 screw) to the hanging-scale hook | `length_mm` x `width_mm` x `thickness_mm` |
| `MassHangerCAD` | cup on two bail holes for calibration masses (weighed empty on the 0.1 g scale) | `diameter_mm` x `diameter_mm` x `height_mm` |
| `WristLeverCAD` | disk on the hub pattern of a wrist's hub-side disk with a rigid arm; press dimple and scale hole at `arm_mm` from the axis | (`disk_d_mm` / 2 + `arm_mm` + 8) x `disk_d_mm` x `thickness_mm` |
| `PressPlateCAD` | flat disk on the hub pattern for the axial compression runs | `disk_d_mm` x `disk_d_mm` x `thickness_mm` |
| `PinLeverCAD` | clevis over the outer end of a block (rolling_contact module) with one cross pin through its link-pin hole and a web on its end face; a lever arm (or a short grip tab) | (`cheek_mm` + 3 + `arm_mm` + 6) x (`block_w_mm` + 0.4 + 6) x `block_h_mm` |
| `TensileStripCAD` | straight dog-bone of the return strip section (6 x 3.5 mm) with two M4 eye tabs and gauge notches `gauge_mm` apart | (`gauge_mm` + 2 fillet + 2 `tab_mm`) x `tab_w_mm` x `thickness_mm` |
| `RidgePlateCAD` | the tips bench textured plane: 1 mm square ridges on a 4 mm grid on a 3 mm plate | `length_mm` x `width_mm` x (`base_mm` + `ridge_mm`) |
| `ClearanceBarCAD` | bar with one 2 mm pin hole and one M3 insert bore per fit class (diametral clearance on the nominal 2.0 and 4.0 mm), notches counting the class | `length_mm` x `width_mm` x `thickness_mm` |
"""

from __future__ import annotations

from build123d import Box, BuildPart, Cone, Cylinder, Locations, Mode, Part

from .kit import (
    HUB_M3_CIRCLE_MM,
    INSERT_DEPTH_MM,
    INSERT_R,
    M3_CLEAR_MM,
    PIN_R,
    ROOT_M3_SPACING_MM,
    f,
    hub_pattern,
)

FIT_CLASSES_MM = (0.15, 0.20, 0.25, 0.30)   # plan Task 18 Step 1: pin and insert fits
ORIENT = "flat"


class RootClampCAD:
    """Block for the gripper jaws; +X face takes the finger root (two M3 inserts on the root
    pattern at the face centre); a 3 mm slot from the face centre toward +Z lets the tendon
    out of the root's channel to the hanging scale."""

    def build(self, p: dict) -> Part:
        L, W, H = f(p, "length_mm", 30.0), f(p, "width_mm", 40.0), f(p, "height_mm", 34.0)
        s = ROOT_M3_SPACING_MM / 2
        with BuildPart() as bp:
            Box(L, W, H)
            with Locations((L / 2 - INSERT_DEPTH_MM / 2, -s, 0), (L / 2 - INSERT_DEPTH_MM / 2, s, 0)):
                Cylinder(INSERT_R, INSERT_DEPTH_MM, rotation=(0, 90, 0), mode=Mode.SUBTRACT)
            # tendon slot along X, y = 0, z from 2 mm to 16 mm over the face centre
            with Locations((0, 0, 9.0)):
                Box(L + 2, 3.0, 14.0, mode=Mode.SUBTRACT)
        return bp.part


class TipHolderCAD:
    """Clevis: the tip's proximal end slides between two cheeks (`tip_w_mm` + 2 x 0.2 mm) onto
    the fork floor; a 2 mm pin runs through the cheeks and the tip's mech_in hole (2.2 mm from
    the tip's proximal and dorsal faces, `tips.PIN_EDGE`). The fork floor is the dorsal side
    (-Z), so the tip sits as on the bench: contact face +Z, free to pitch about the pin until
    its proximal face meets the fork end. The shank (-X) is what the jaws hold."""

    CLEAR = 0.2

    def build(self, p: dict) -> Part:
        tw = f(p, "tip_w_mm", 16.0)   # any tip height: the cheeks only reach past the pin
        cheek, fork, shank = f(p, "cheek_mm", 3.0), f(p, "fork_mm", 8.0), f(p, "shank_mm", 22.0)
        pin_edge = PIN_R + 1.2
        W = tw + 2 * self.CLEAR + 2 * cheek
        H = cheek + 2 * pin_edge + 1.0   # floor plus cheeks just past the pin: the pad face stays free
        L = shank + fork
        x_fork = L / 2 - fork            # fork end face (the tip's proximal face rests here)
        with BuildPart() as bp:
            Box(L, W, H)
            # the slot: open toward +X and toward +Z (the contact side), floor at the tip's dorsal face
            with Locations((x_fork + fork / 2 + 0.5, 0, cheek)):
                Box(fork + 1, tw + 2 * self.CLEAR, H, mode=Mode.SUBTRACT)
            z_floor = -H / 2 + cheek
            with Locations((x_fork + pin_edge, 0, z_floor + pin_edge)):
                Cylinder(PIN_R, W + 2, rotation=(90, 0, 0), mode=Mode.SUBTRACT)
        return bp.part


class ScaleLinkCAD:
    """Flat link: `hole_mm` (2 mm pin or 3.4 mm M3) at one end, a 6 mm eye for the scale hook at
    the other."""

    def build(self, p: dict) -> Part:
        L, W, t = f(p, "length_mm", 40.0), f(p, "width_mm", 12.0), f(p, "thickness_mm", 4.0)
        d = f(p, "hole_mm", 2.0)
        with BuildPart() as bp:
            Box(L, W, t)
            with Locations((-L / 2 + W / 2, 0, 0)):
                Cylinder(d / 2, t + 2, mode=Mode.SUBTRACT)
            with Locations((L / 2 - W / 2, 0, 0)):
                Cylinder(3.0, t + 2, mode=Mode.SUBTRACT)
        return bp.part


class MassHangerCAD:
    """Open cup with two 3 mm bail holes under the rim for a wire bail."""

    def build(self, p: dict) -> Part:
        D, H, wall = f(p, "diameter_mm", 40.0), f(p, "height_mm", 30.0), f(p, "wall_mm", 2.0)
        with BuildPart() as bp:
            Cylinder(D / 2, H)
            with Locations((0, 0, wall / 2 + 0.01)):
                Cylinder(D / 2 - wall, H - wall, mode=Mode.SUBTRACT)
            with Locations((0, 0, H / 2 - 4.0)):
                Cylinder(1.5, D + 2, rotation=(90, 0, 0), mode=Mode.SUBTRACT)
        return bp.part


def _hub_holes(t: float, circle: float = HUB_M3_CIRCLE_MM) -> None:
    with Locations(*[(x, y, 0) for x, y in hub_pattern(circle)]):
        Cylinder(M3_CLEAR_MM / 2, t + 2, mode=Mode.SUBTRACT)


class WristLeverCAD:
    """Disk on the hub pattern (four M3 clearance holes on 42 mm, the wrist's hub-side disk
    carries the inserts) with a central 10 mm cable hole and an arm along +X; at `arm_mm` from
    the disk axis a 90-degree conical press dimple (the UR's probe) and a 4 mm hole for the
    scale. Disk axis at x = -(arm_mm + 8 - disk_d_mm / 2) / 2 of the bounding box centre."""

    def build(self, p: dict) -> Part:
        D, arm, t = f(p, "disk_d_mm", 52.0), f(p, "arm_mm", 100.0), f(p, "thickness_mm", 8.0)
        aw = f(p, "arm_w_mm", 14.0)
        L = D / 2 + arm + 8.0
        cx = -L / 2 + D / 2           # disk axis in the box frame
        with BuildPart() as bp:
            with Locations((cx, 0, 0)):
                Cylinder(D / 2, t)
            with Locations(((cx + L / 2) / 2, 0, 0)):
                Box(L / 2 - cx, aw, t)
            with Locations((cx, 0, 0)):
                Cylinder(5.0, t + 2, mode=Mode.SUBTRACT)
            with BuildPart(mode=Mode.SUBTRACT), Locations(*[(cx + x, y, 0) for x, y in hub_pattern()]):
                Cylinder(M3_CLEAR_MM / 2, t + 2)
            with Locations((cx + arm, 0, t / 2 - 0.74)):
                Cone(0.5, 2.0, 1.5, mode=Mode.SUBTRACT)   # truncated: a point tip leaves a non-watertight mesh
            with Locations((cx + arm + 4.0, 0, 0)):
                Cylinder(2.0, t + 2, mode=Mode.SUBTRACT)
        return bp.part


class PressPlateCAD:
    def build(self, p: dict) -> Part:
        D, t = f(p, "disk_d_mm", 60.0), f(p, "thickness_mm", 6.0)
        with BuildPart() as bp:
            Cylinder(D / 2, t)
            Cylinder(5.0, t + 2, mode=Mode.SUBTRACT)
            _hub_holes(t)
        return bp.part


class PinLeverCAD:
    """Clevis over the outer end of a `block_w_mm` x `block_h_mm` block: two 3 mm cheeks
    (`cheek_mm` long) either side, a 3 mm web on the block's end face, one 2 mm cross pin
    through the block's link-pin hole at `pin_x_mm` from the end face and `pin_z_mm` above the
    block's dorsal face (-Z). Pressing the arm toward +Z turns the block about the joint (the
    web bears on the end face); the other direction lifts the web, so one lever measures
    flexion only. Arm (8 mm square) along +X, press dimple at `arm_mm` from the pin."""

    def build(self, p: dict) -> Part:
        bw, bh = f(p, "block_w_mm", 18.0), f(p, "block_h_mm", 16.0)
        cl, arm = f(p, "cheek_mm", 8.0), f(p, "arm_mm", 50.0)
        px, pz = f(p, "pin_x_mm", 1.8), f(p, "pin_z_mm", 2.4)
        gap, ct, web = bw + 0.4, 3.0, 3.0
        W = gap + 2 * ct
        x_end = -arm / 2                                 # web inner face (the block's end face)
        L = cl + web + arm + 6.0
        x0 = x_end - cl                                  # cheeks start
        cx = x0 + L / 2
        with BuildPart() as bp:
            with Locations((x0 + (cl + web) / 2, 0, 0)):
                Box(cl + web, W, bh)
            with Locations((x_end + web + (arm + 6.0 - web) / 2 + web / 2, 0, 0)):
                Box(arm + 6.0, 8.0, 8.0)
            with Locations((x0 + cl / 2 - 0.5, 0, 0)):
                Box(cl + 1.0, gap, bh + 2, mode=Mode.SUBTRACT)
            with Locations((x_end - px, 0, -bh / 2 + pz)):
                Cylinder(PIN_R, W + 2, rotation=(90, 0, 0), mode=Mode.SUBTRACT)
            with Locations((x_end - px + arm, 0, 3.26)):
                Cone(0.5, 2.0, 1.5, mode=Mode.SUBTRACT)   # truncated: a point tip leaves a non-watertight mesh
        part = bp.part
        return part.translate((-cx, 0, 0))


class TensileStripCAD:
    """Dog-bone of the return-strip section: gauge `width_mm` x `thickness_mm` over
    `gauge_mm` between two 0.5 mm side notches, widening over 10 mm to `tab_w_mm` tabs of
    `tab_mm` with a 4.4 mm eye (M4 bolt or the scale hook)."""

    def build(self, p: dict) -> Part:
        w, t = f(p, "width_mm", 6.0), f(p, "thickness_mm", 3.5)
        g, tab, tw = f(p, "gauge_mm", 60.0), f(p, "tab_mm", 18.0), f(p, "tab_w_mm", 16.0)
        tr = 10.0
        L = g + 2 * tr + 2 * tab
        with BuildPart() as bp:
            Box(g + 2 * tr, w, t)
            for s in (-1, 1):
                with Locations((s * (L / 2 - tab / 2), 0, 0)):
                    Box(tab, tw, t)
                # transition: two steps (no fillet tool needed, keeps the gauge section clean)
                with Locations((s * (g / 2 + tr * 0.75), 0, 0)):
                    Box(tr / 2, (w + tw) / 2, t)
                with Locations((s * (L / 2 - tab / 2), 0, 0)):
                    Cylinder(2.2, t + 2, mode=Mode.SUBTRACT)
                with Locations((s * g / 2, w / 2, 0), (s * g / 2, -w / 2, 0)):
                    Box(0.6, 1.0, t + 2, mode=Mode.SUBTRACT)
        return bp.part


class ClearanceBarCAD:
    """One 2 mm pin hole (2.0 + c) and one insert bore (4.0 + c - 0.15, so the first class is
    the nominal 4.0 mm kit bore) per fit class c in `FIT_CLASSES_MM`, 10 mm apart along X;
    class k has k notches on the +Y edge. The pin holes run through; the insert bores are
    `INSERT_DEPTH_MM` deep from +Z."""

    def build(self, p: dict) -> Part:
        n = len(FIT_CLASSES_MM)
        L, W, t = 10.0 * n + 6.0, f(p, "width_mm", 22.0), f(p, "thickness_mm", 8.0)
        with BuildPart() as bp:
            Box(L, W, t)
            for k, c in enumerate(FIT_CLASSES_MM):
                x = -L / 2 + 8.0 + 10.0 * k
                with Locations((x, -W / 4 - 1.0, 0)):
                    Cylinder((2.0 + c) / 2, t + 2, mode=Mode.SUBTRACT)
                with Locations((x, W / 4 - 1.0, t / 2 - INSERT_DEPTH_MM / 2)):
                    Cylinder((4.0 + c - 0.15) / 2, INSERT_DEPTH_MM + 0.01, mode=Mode.SUBTRACT)
                for j in range(k + 1):
                    with Locations((x - 1.5 * k / 2 + 1.5 * j, W / 2, 0)):
                        Box(0.8, 1.6, t + 2, mode=Mode.SUBTRACT)
        return bp.part


class RidgePlateCAD:
    """The tips bench's textured plane (experiments/bricks/bench.yaml groups.tips: square ridges
    `ridge_mm` wide and high on a `pitch_mm` grid across and along the drag) on a
    `length_mm` x `width_mm` x `base_mm` plate; the drag runs along X."""

    def build(self, p: dict) -> Part:
        L, W, b = f(p, "length_mm", 120.0), f(p, "width_mm", 60.0), f(p, "base_mm", 3.0)
        r, pitch = f(p, "ridge_mm", 1.0), f(p, "pitch_mm", 4.0)
        nx, ny = int((L - r) // pitch) + 1, int((W - r) // pitch) + 1
        x0, y0 = -(nx - 1) * pitch / 2, -(ny - 1) * pitch / 2
        with BuildPart() as bp:
            with Locations((0, 0, -r / 2)):
                Box(L, W, b)
            with Locations(*[(x0 + i * pitch, 0, b / 2) for i in range(nx)]):
                Box(r, W, r)
            with Locations(*[(0, y0 + j * pitch, b / 2) for j in range(ny)]):
                Box(L, r, r)
        return bp.part


FIXTURES = {"root_clamp": RootClampCAD, "tip_holder": TipHolderCAD, "scale_link": ScaleLinkCAD,
            "mass_hanger": MassHangerCAD, "wrist_lever": WristLeverCAD,
            "press_plate": PressPlateCAD, "pin_lever": PinLeverCAD,
            "tensile_strip": TensileStripCAD, "clearance_bar": ClearanceBarCAD,
            "ridge_plate": RidgePlateCAD}


def expected_bbox(kind: str, p: dict) -> tuple[float, float, float]:
    """The bounding box each fixture promises (the table above), for the tests."""
    g = lambda k, d: f(p, k, d)
    if kind == "root_clamp":
        return g("length_mm", 30.0), g("width_mm", 40.0), g("height_mm", 34.0)
    if kind == "tip_holder":
        c = g("cheek_mm", 3.0)
        return (g("shank_mm", 22.0) + g("fork_mm", 8.0), g("tip_w_mm", 16.0) + 0.4 + 2 * c,
                c + 2 * (PIN_R + 1.2) + 1.0)
    if kind == "scale_link":
        return g("length_mm", 40.0), g("width_mm", 12.0), g("thickness_mm", 4.0)
    if kind == "mass_hanger":
        D = g("diameter_mm", 40.0)
        return D, D, g("height_mm", 30.0)
    if kind == "wrist_lever":
        D = g("disk_d_mm", 52.0)
        return D / 2 + g("arm_mm", 100.0) + 8.0, D, g("thickness_mm", 8.0)
    if kind == "press_plate":
        D = g("disk_d_mm", 60.0)
        return D, D, g("thickness_mm", 6.0)
    if kind == "pin_lever":
        return (g("cheek_mm", 8.0) + 3.0 + g("arm_mm", 50.0) + 6.0, g("block_w_mm", 18.0) + 6.4,
                g("block_h_mm", 16.0))
    if kind == "tensile_strip":
        return (g("gauge_mm", 60.0) + 20.0 + 2 * g("tab_mm", 18.0), g("tab_w_mm", 16.0),
                g("thickness_mm", 3.5))
    if kind == "ridge_plate":
        return g("length_mm", 120.0), g("width_mm", 60.0), g("base_mm", 3.0) + g("ridge_mm", 1.0)
    if kind == "clearance_bar":
        return 10.0 * len(FIT_CLASSES_MM) + 6.0, g("width_mm", 22.0), g("thickness_mm", 8.0)
    raise KeyError(kind)
