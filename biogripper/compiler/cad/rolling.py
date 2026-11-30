"""`rolling_contact` brick: a rolling-contact joint module (CORE joint with crossed bands).

Decision `docs/decisions/2026-10-19-rolling_contact-template.md`; promotion in
`docs/decisions/2026-10-14-promotions-batch-01.md` (human knee cards, Kowalik 2025; Faive Hand).

One brick is one joint module of length `pitch_mm` in the chain: a proximal and a distal rigid
block (PETG) whose facing ends are cams that roll on each other, held together by four crossed
bands (`band_material`) pinned at the blocks' outer corners. The outer ends are flat, with a
2 mm link pin near the dorsal face, so a module abuts a vertebra or another module like a
vertebra end and takes the `link_loop`s of the joint-link rule (`pin_holes`).

Part frame of `base.py`, centred: x along the chain, the contact line at x = 0, z = 0 at
mid-height, +Z the flexion side. Height = `cam_d_mm` (the proximal cam's diameter), width
`width_mm`. Cams: the proximal block ends in a circle of radius R1 = cam_d / 2 centred at
(-R1, 0), the distal block in one of R2 = `cam_ratio` x R1 centred at (+R2, 0); they touch on
the contact line. Rolling without slip moves the contact R1 phi1 = R2 phi2 along both cams with
the relative rotation theta = phi1 + phi2. Each cam is an arc from the extension stop (theta 5
deg) to the flexion stop (`range_deg`), continued by tangent flats: at theta = `range_deg` the
two flexion flats meet face to face (the hard stop), at -5 deg the extension flats.

Bands (CORE crossing): band pair A from the proximal block's dorsal corner around the proximal
cam's extension side, through the contact line, around the distal cam's flexion side to the
distal block's flexion corner; pair B the mirror (proximal flexion corner to distal dorsal
corner). A pair sits outboard, B inboard, a central gap holds the tendon channel. Each band runs
in a groove `band_t_mm / 2` deep along the block outline, so its mid-surface lies on the rolling
surface (no stretch while rolling) and the bare cam surfaces outside the grooves roll on each
other; at the contact line a band fills the two half-depth grooves. Band ends are knuckles
(3.6 mm square, 2 mm hole across the width) seated in corner pockets and held by the corner pins:
the dorsal pins run the full width (they are also the link pins), the flexion pins are blind
from both side faces and stop 1.0 mm short of the tendon channel. Bands print on their edge
(width axis up, `pin_axis_vertical`), so the toolpaths run along the band; the four bands are
one printed sheet (part `bands`).
"""

from __future__ import annotations

import math

from build123d import (
    Box,
    BuildPart,
    BuildSketch,
    Circle,
    Cylinder,
    Kind,
    Location,
    Locations,
    Mode,
    Part,
    Plane,
    Polygon,
    Rectangle,
    extrude,
    mirror,
    offset,
)

from .kit import PIN_R, compound, f

KNUCKLE_MM = 2 * PIN_R + 2 * 0.8   # band end: 2 mm hole with 0.8 mm walls
POCKET_FIT_MM = 0.2                # knuckle pocket over the knuckle
BAND_GAP_MM = 0.8                  # between neighbouring bands across the width (min wall)
SIDE_MIN_MM = 0.8                  # bare cam surface outside the outer bands
CHANNEL_WALL_MM = 1.0              # central gap: tendon channel plus this wall each side
TENDON_WALL_MM = 1.2               # channel under the flexion face (vertebra wall_mm)
EXT_STOP_DEG = 5.0                 # extension stop (MJCF LOWER_DEG)
BAND_MIN_MM = 1.2                  # narrowest band (three 0.4 mm lines)
SHEET_GAP_MM = 2.0
BIG = 200.0


def _plane(y: float = 0.0) -> Plane:
    """Plane.XZ moved to y (its local x is X, local y is Z; extrusion along -Y)."""
    return Plane.XZ.offset(-y)


class RollingContactCAD:
    def geometry(self, p: dict) -> dict:
        L = f(p, "pitch_mm", 18.0)
        D = f(p, "cam_d_mm", 16.0)
        ratio = f(p, "cam_ratio", 1.0)
        rng = f(p, "range_deg", 60.0)
        t = f(p, "band_t_mm", 1.2)
        bw = f(p, "band_w_mm", 10.0)
        W = f(p, "width_mm", 18.0)
        ch = f(p, "channel_mm", 1.5)
        mat = str(p.get("band_material") or "tpu95a")
        if mat not in ("tpu95a", "petg"):
            raise ValueError(f"rolling_contact.band_material={mat!r}: tpu95a or petg")
        H, R1 = D, D / 2
        R2 = ratio * R1
        share1, share2 = R2 / (R1 + R2), R1 / (R1 + R2)
        cams = []
        for R, share, Lb in ((R1, share1, L / 2), (R2, share2, L / 2)):
            fs = math.radians(rng * share)
            fe = math.radians(EXT_STOP_DEG * share)
            # flexion flat from P(fs) up to z = H/2, extension flat from P(-fe) down to -H/2
            s_top = (H / 2 - R * math.sin(fs)) / math.cos(fs)
            x_top = -R + R * math.cos(fs) - s_top * math.sin(fs)
            s_bot = (H / 2 - R * math.sin(fe)) / math.cos(fe)
            x_bot = -R + R * math.cos(fe) - s_bot * math.sin(fe)
            cams.append({"R": R, "fs": fs, "fe": fe, "Lb": Lb, "s_top": s_top, "x_top": x_top,
                         "s_bot": s_bot, "x_bot": x_bot})
        msgs: list[str] = []
        K, c = KNUCKLE_MM, POCKET_FIT_MM
        # bands across the width: B inboard of the central gap, A outboard
        gap = ch / 2 + CHANNEL_WALL_MM
        wb_max = (W / 2 - SIDE_MIN_MM - BAND_GAP_MM - gap) / 2
        wb = min(bw / 4, wb_max)
        if wb < bw / 4 - 1e-9:
            msgs.append(f"rolling_contact: bands of {bw:.1f} mm in total do not fit a "
                        f"{W:.1f} mm width; reduced to fit, built {4 * max(wb, BAND_MIN_MM):.1f} mm")
        if wb < BAND_MIN_MM:
            msgs.append(f"rolling_contact: width {W:.1f} mm leaves {wb:.2f} mm per band, under "
                        f"{BAND_MIN_MM} mm")
            wb = BAND_MIN_MM
        yB = (gap, gap + wb)
        yA = (gap + wb + BAND_GAP_MM, gap + 2 * wb + BAND_GAP_MM)
        need = 0.0
        for k, cam in enumerate(cams):
            room = cam["Lb"] - (K + c + SIDE_MIN_MM)     # pocket inner edge, local x = -room
            short = max(-cam["x_top"], -cam["x_bot"]) - room
            need = max(need, 2 * (max(-cam["x_top"], -cam["x_bot"]) + K + c + SIDE_MIN_MM))
            if short > 1e-6:
                msgs.append(f"rolling_contact: the {('proximal', 'distal')[k]} cam's flats reach "
                            f"the band pockets; pitch_mm >= {need:.1f} at this cam_d_mm and "
                            f"range_deg")
        z_ch = H / 2 - TENDON_WALL_MM - ch / 2
        # band paths along the bare outline between the knuckles (mid-surface)
        def arc(R, a):
            return R * a
        pc, dc = cams
        lenA = ((pc["Lb"] - K) + pc["x_bot"] + pc["s_bot"] + arc(pc["R"], pc["fe"])
                + arc(dc["R"], dc["fs"]) + dc["s_top"] + (dc["Lb"] - K) + dc["x_top"])
        lenB = ((pc["Lb"] - K) + pc["x_top"] + pc["s_top"] + arc(pc["R"], pc["fs"])
                + arc(dc["R"], dc["fe"]) + dc["s_bot"] + (dc["Lb"] - K) + dc["x_bot"])
        return {"L": L, "H": H, "W": W, "R1": R1, "R2": R2, "range": rng, "t": t, "ch": ch,
                "z_ch": z_ch, "cams": cams, "wb": wb, "yA": yA, "yB": yB, "gap": gap,
                "band_len": {"A": max(lenA, 1.0), "B": max(lenB, 1.0)}, "material": mat,
                "need_pitch": need, "messages": msgs}

    # ---------------------------------------------------------------- blocks

    def _profile(self, g: dict, cam: dict):
        """Block outline in local (x, z), block on x in [-Lb, 0], cam centre (-R, 0)."""
        H, R, fs, fe, Lb = g["H"], cam["R"], cam["fs"], cam["fe"], cam["Lb"]
        cx = -R

        def halfplane(a: float, down: bool) -> list[tuple[float, float]]:
            px, pz = cx + R * math.cos(a), R * math.sin(a)
            nx, nz = math.cos(a), math.sin(a)                   # outward normal
            dx, dz = -nz, nx                                      # along the tangent
            return [(px + BIG * dx, pz + BIG * dz), (px - BIG * dx, pz - BIG * dz),
                    (px - BIG * dx - BIG * nx, pz - BIG * dz - BIG * nz),
                    (px + BIG * dx - BIG * nx, pz + BIG * dz - BIG * nz)]

        sector = [(cx, 0.0)] + [(cx + BIG * math.cos(a), BIG * math.sin(a))
                                for a in [-fe + (fs + fe) * k / 24 for k in range(25)]]
        with BuildSketch() as sk:
            with Locations((-Lb / 2, 0)):
                Rectangle(Lb, H)
            Polygon(*halfplane(fs, False), align=None, mode=Mode.INTERSECT)
            Polygon(*halfplane(-fe, True), align=None, mode=Mode.INTERSECT)
        with BuildSketch() as cut:
            Polygon(*sector, align=None)
            with Locations((cx, 0)):
                Circle(R, mode=Mode.SUBTRACT)
        return sk.sketch - cut.sketch

    def _block(self, g: dict, k: int) -> Part:
        """Block k (0 proximal, 1 distal) built as the proximal one; the distal is mirrored."""
        cam = g["cams"][k]
        H, W, t, Lb = g["H"], g["W"], g["t"], cam["Lb"]
        K, c = KNUCKLE_MM, POCKET_FIT_MM
        face = self._profile(g, cam)
        body = extrude(Plane.XZ * face, amount=W / 2, both=True)
        # grooves: the outline (outer end face excepted) sunk t/2 over every band range
        inner = offset(face, amount=-t / 2, kind=Kind.INTERSECTION)
        with BuildSketch() as keep_end, Locations((-Lb + t / 4, 0)):
            Rectangle(t / 2 + 0.002, H - t)   # the end face only: corners grooved through
        shell = (face - inner) - keep_end.sketch
        ranges = [g["yA"], g["yB"]]
        for y0, y1 in ranges:
            for sy in (1, -1):
                yc = sy * (y0 + y1) / 2
                body = body - extrude(_plane(yc) * shell, amount=(y1 - y0) / 2, both=True)
        # knuckle pockets at the outer corners: the dorsal corner takes the band anchored on the
        # dorsal side of this block, the flexion corner the other (proximal: A dorsal, B
        # flexion; distal mirrored: B dorsal, A flexion)
        dorsal, flexion = (g["yA"], g["yB"]) if k == 0 else (g["yB"], g["yA"])
        px = -Lb + (K + c) / 2 - 0.005
        pz = H / 2 - (t / 2 + K + c) / 2 + 0.005
        for (y0, y1), zs in ((dorsal, -1), (flexion, 1)):
            for sy in (1, -1):
                with BuildPart() as pk, Locations((px, sy * (y0 + y1) / 2, zs * pz)):
                    Box(K + c + 0.01, y1 - y0, t / 2 + K + c + 0.01)
                body = body - pk.part
        # corner pins: dorsal full width (link pin), flexion blind from the sides
        pin_x = -Lb + K / 2
        pin_z = H / 2 - t / 2 - K / 2
        with BuildPart() as holes:
            with Locations((pin_x, 0, -pin_z)):
                Cylinder(PIN_R, W + 2, rotation=(90, 0, 0))
            depth = W / 2 - g["gap"]
            for sy in (1, -1):
                with Locations((pin_x, sy * (W / 2 - depth / 2 + 0.5), pin_z)):
                    Cylinder(PIN_R, depth + 1.0, rotation=(90, 0, 0))
            # tendon channel through the block
            with Locations((-Lb / 2, 0, g["z_ch"])):
                Cylinder(g["ch"] / 2, Lb + 2 * BIG / 10, rotation=(0, 90, 0))
        body = body - holes.part
        if k == 1:
            body = mirror(body, about=Plane.YZ)
        return body

    def blocks(self, p: dict) -> tuple[Part, Part]:
        g = self.geometry(p)
        return self._block(g, 0), self._block(g, 1)

    # ---------------------------------------------------------------- bands

    def band(self, g: dict, length: float) -> Part:
        """One band in its print pose: strip along X (mid-surface z = 0, thickness t), knuckle
        up at x = 0, knuckle down at the far end, width along Y."""
        t, K, wb = g["t"], KNUCKLE_MM, g["wb"]
        Ltot = length + 2 * K
        with BuildPart() as bp:
            with Locations((Ltot / 2, 0, 0)):
                Box(Ltot, wb, t)
            with Locations((K / 2, 0, t / 2 + K / 2 - 0.005)):
                Box(K, wb, K + 0.01)
            with Locations((Ltot - K / 2, 0, -t / 2 - K / 2 + 0.005)):
                Box(K, wb, K + 0.01)
            with Locations((K / 2, 0, t / 2 + K / 2), (Ltot - K / 2, 0, -t / 2 - K / 2)):
                Cylinder(PIN_R, wb + 2, rotation=(90, 0, 0), mode=Mode.SUBTRACT)
        return bp.part

    def bands(self, p: dict) -> Part:
        g = self.geometry(p)
        row = g["t"] + 2 * KNUCKLE_MM + SHEET_GAP_MM
        strips = []
        for i, key in enumerate(("A", "A", "B", "B")):
            strips.append(self.band(g, g["band_len"][key]).moved(Location((0, 0, -i * row))))
        return compound(strips)

    # ---------------------------------------------------------------- protocol

    def parts(self, p: dict) -> list[tuple[str, Part]]:
        prox, dist = self.blocks(p)
        return [("prox", prox), ("dist", dist), ("bands", self.bands(p))]

    def part_materials(self, p: dict) -> dict[str, str]:
        return {"prox": "petg", "dist": "petg", "bands": self.geometry(p)["material"]}

    def part_orientations(self, p: dict) -> dict[str, str]:
        # cam profiles (XZ) on the bed, pins vertical; bands on their edge, toolpaths along them
        return {"prox": "pin_axis_vertical", "dist": "pin_axis_vertical",
                "bands": "pin_axis_vertical"}

    def build(self, p: dict) -> Part:
        """The two blocks in their rest pose (bounding box pitch x width x cam_d); the bands
        are print-pose parts in `parts()`."""
        prox, dist = self.blocks(p)
        return compound([prox, dist])

    def check(self, p: dict) -> list[str]:
        return list(self.geometry(p)["messages"])

    def hardware(self, p: dict) -> list[dict]:
        """The two flexion-corner pin pairs (blind, from each side face) besides the two link
        pins the joint-link rule sizes."""
        g = self.geometry(p)
        length = math.floor((g["W"] / 2 - g["gap"]) * 2) / 2
        return [{"part": "rolling_band_pin", "material": f"steel_pin_2x{length:g}", "qty": 4,
                 "length_mm": length}]

    def pin_holes(self, p: dict) -> dict:
        """The two link pins (dorsal corners) in the chain frame (x = 0 on the proximal face,
        z = 0 on the flexion face), for `links.chain_links`."""
        g = self.geometry(p)
        z = -g["H"] + g["t"] / 2 + KNUCKLE_MM / 2
        return {"pins": [[KNUCKLE_MM / 2, z], [g["L"] - KNUCKLE_MM / 2, z]],
                "L": g["L"], "W": g["W"], "H": g["H"]}

    def channel_ports(self, p: dict) -> list[dict]:
        g = self.geometry(p)
        z = g["z_ch"] - g["H"] / 2
        return [{"name": "tendon_in", "kind": "tendon", "point": [0.0, 0.0, z],
                 "dir": [1.0, 0.0, 0.0], "diameter_mm": g["ch"]},
                {"name": "tendon_out", "kind": "tendon", "point": [g["L"], 0.0, z],
                 "dir": [1.0, 0.0, 0.0], "diameter_mm": g["ch"]}]

    def joint_model(self, p: dict) -> dict:
        """Kinematics for the MJCF builder (chain frame, mm and degrees): the exact rolling
        joint is two hinges about Y at the cam centres, q2 = (R1 / R2) q1 (an equality), total
        flexion theta = q1 + q2 in [-EXT_STOP_DEG, range_deg]; the single-hinge approximation
        puts the hinge on the contact line at mid-module and reports its worst offset."""
        g = self.geometry(p)
        R1, R2, L, H = g["R1"], g["R2"], g["L"], g["H"]
        th = math.radians(g["range"])
        a = th * R2 / (R1 + R2)                       # line of centres turns by a about c1
        true = (-R1 + (R1 + R2) * math.cos(a), (R1 + R2) * math.sin(a))
        approx = (R2 * math.cos(th), R2 * math.sin(th))
        err = math.hypot(true[0] - approx[0], true[1] - approx[1])
        zc = -H / 2
        return {"contact": [L / 2, zc], "c1": [L / 2 - R1, zc], "c2": [L / 2 + R2, zc],
                "R1": R1, "R2": R2, "coupling": R1 / R2, "range_deg": g["range"],
                "ext_deg": EXT_STOP_DEG, "single_hinge_error_mm": err}


__all__ = ["RollingContactCAD"]
