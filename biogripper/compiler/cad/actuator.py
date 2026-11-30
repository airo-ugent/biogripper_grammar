"""Actuator bricks: `spool` (tendon spool on a Dynamixel horn), `coupler` (one spool pulling
two or three finger tendons through a floating yoke, the P5 coupler) and `host_jaw` (no part).

Spool frame: the horn axis is Z, the horn side -Z. The horn pattern comes from the servo model
(`kit.servo`, `hardware/servos.yaml`): XL330 and XC330 four M2 on an 8 mm circle, XM430 four
M2.5 on a 16 mm circle, AX-12A four M2 (tapped 4 mm deep) on a 16 mm circle on a 22 mm horn
(2026-11-03, docs/decisions/2026-11-03-vertebra-chain-integrity.md).

`mount: shaft` (2026-11-09, docs/decisions/2026-11-09-spool-shaft-mount-ax12a.md): no horn; the
spool sits on the servo's bare splined output shaft and is held by one centre screw, with the
interface measured on the lab's orange pulley (`kit.servo(...)["shaft_mount"]`, only the AX-12A).
"""

from __future__ import annotations

import math

from build123d import Box, BuildPart, Cylinder, Locations, Mode, Part, Plane, Solid, add

from .base import PIN_D_MM
from .kit import compound, f, servo

BASE_T_MM = 2.0      # horn-side flange
DRUM_H_MM = 8.0      # winding width
TOP_T_MM = 1.5
FLANGE_MM = 2.0      # flange lip over the drum radius
TENDON_HOLE_MM = 1.2
CENTRE_HOLE_MM = 4.5  # clears the horn's centre screw head
CENTRE_HEAD_PLAY_MM = 0.5  # over `horn_centre_head_d_mm` where the servo entry gives one (AX-12A)


def centre_hole_mm(s: dict) -> float:
    """Centre bore: 4.5 mm, or the servo's centre screw head + 0.5 mm where `hardware/servos.yaml`
    gives the head (only the AX-12A, an ESTIMATE until Raman's calliper check; 5.5 mm)."""
    head = s.get("horn_centre_head_d_mm")
    return CENTRE_HOLE_MM if head is None else max(CENTRE_HOLE_MM, float(head) + CENTRE_HEAD_PLAY_MM)


# horn-less shaft mount (2026-11-09, docs/decisions/2026-11-09-spool-shaft-mount-ax12a.md)
MOUNTS = ("horn", "shaft")
SHAFT_HEAD_H_MM = 2.5   # room for the centre screw's head on the floor: an M2.5 socket head
                        # (ISO 4762 k = 2.5 mm; M2 2.0 mm); the lab's screw was not measured
KNOT_ROOM_MM = 0.5      # between the screw head and the tendon hole, where the knot sits


def shaft_mount(s: dict) -> dict:
    """The servo's measured bare-shaft interface (`hardware/servo-mounts.yaml`
    `mounts.<model>.shaft_mount`, merged by `kit.servo`)."""
    m = s.get("shaft_mount")
    if not m:
        raise ValueError("spool: mount shaft needs a measured shaft interface "
                         "(hardware/servo-mounts.yaml mounts.<model>.shaft_mount); only the ax12a has one")
    return m


# flat pulley for the tpu_strip tendon (2026-10-21, docs/decisions/2026-10-21-spool-flat-pulley.md)
PULLEYS = ("round", "flat")
BELT_CLEARANCE_MM = 0.5     # side play of the strip each side between the flanges (default)
ANCHOR_AZ_DEG = 45.0        # anchor pin hole azimuth: midway between two horn screws
ANCHOR_WALL_MM = 0.8        # PLA/PETG wall between the anchor hole and the screw or centre bores
ANCHOR_DEPTH_MAX_MM = 4.0   # radial engagement of the 2 mm anchor dowel in the drum
ANCHOR_DEPTH_MIN_MM = 2.0   # one pin diameter: less does not hold the dowel square
ANCHOR_SINK_MM = 0.2        # dowel end under the strip's outer face


def _anchor_clear_mm(bc: float, d_bore: float) -> float:
    """Smallest radius on the anchor's ray (`ANCHOR_AZ_DEG`) at which a 2 mm pin hole keeps
    `ANCHOR_WALL_MM` to a horn-screw bore of diameter `d_bore` on the bolt circle `bc` (screws
    at 0, 90, 180, 270 degrees)."""
    b = bc / 2
    a = math.radians(ANCHOR_AZ_DEG)
    D = d_bore / 2 + PIN_D_MM / 2 + ANCHOR_WALL_MM
    h = b * math.sin(a)
    return b * math.cos(a) + math.sqrt(D * D - h * h) if D > h else 0.0


class SpoolCAD:
    """Tendon spool on a Dynamixel horn (horn pattern from `kit.servo`), horn side -Z.

    `pulley` (2026-10-21): `round`, the cord drum (8 mm wide, 2 mm flange lips, a 1.2 mm radial
    hole into the centre bore for the knot); `flat`, a flanged flat drum for the `tpu_strip`
    tendon: drum width strip width + 2 `belt_clearance_mm`, flange lips 2 mm over one full wrap
    of the strip (`FLANGE_MM` + strip thickness), the strip's end pinned on a radial 2 mm dowel
    hole midway between two horn screws, the horn-screw counterbores stopping 0.8 mm above that
    hole (longer screws, the same horn pattern and centre bore). The strip section comes from
    the compiler (`effective.spool_context`); the round drum is unchanged.

    `mount` (2026-11-09): `horn` (default, every servo) as above; `shaft` (round pulley, servos
    with a measured `shaft_mount`, today the AX-12A) replaces the horn screws and the centre bore
    by the bare-shaft interface copied from the lab's orange pulley, from the servo face: a hub
    ring (its outer diameter), the shaft bore and its depth, a floor with a keyhole (the screw
    hole and a slot from the centre to the bore circle, one side, +X), and the screw-head recess
    from the far face down to the floor. The drum, flanges and tendon hole are the round drum's;
    the drum stands on the hub ring, whose height `hub_h` puts the tendon hole
    `SHAFT_HEAD_H_MM` + `KNOT_ROOM_MM` above the floor, so the knot sits over the screw head.
    Holes as measured (as printed), no print offset. Printed far face down
    (`part_orientations`)."""

    def dims(self, p: dict) -> dict:
        s = servo(str(p.get("servo", "xl330_m288")))
        r = f(p, "spool_radius_mm", 10.0)
        mount = str(p.get("mount") or "horn")
        if mount not in MOUNTS:
            raise ValueError(f"spool: mount {mount!r}, one of {MOUNTS}")
        if mount == "shaft":
            return self._shaft_dims(p, s, r)
        bc = float(s["horn_bolt_circle_mm"])
        hole = float(s["horn_screw_d_mm"]) + 0.4
        cb = 2 * float(s["horn_screw_d_mm"]) + 0.4
        centre = centre_hole_mm(s)
        pulley = str(p.get("pulley") or "round")
        if pulley not in PULLEYS:
            raise ValueError(f"spool: pulley {pulley!r}, one of {PULLEYS}")
        if pulley == "round":
            Rb = max(r + FLANGE_MM, bc / 2 + hole / 2 + 1.5)
            return {"r": r, "bc": bc, "hole": hole, "cb": cb, "Rb": Rb, "Rt": r + FLANGE_MM,
                    "H": BASE_T_MM + DRUM_H_MM + TOP_T_MM,
                    "counterbore": bc / 2 + cb / 2 + 0.8 <= r, "pulley": "round",
                    "drum_h": DRUM_H_MM, "r_eff": r, "centre": centre, "mount": "horn",
                    "z_drum": BASE_T_MM + DRUM_H_MM / 2}
        from biogripper.grammar.effective import TPU_STRIP_MM

        sw = f(p, "strip_w_mm", TPU_STRIP_MM[0])
        st = f(p, "strip_t_mm", TPU_STRIP_MM[1])
        c = f(p, "belt_clearance_mm", BELT_CLEARANCE_MM)
        drum = sw + 2 * c
        lip = FLANGE_MM + st
        H = BASE_T_MM + drum + TOP_T_MM
        z_anchor = BASE_T_MM + drum / 2                   # from the horn face
        # the counterbores stop above the anchor hole, so beside it only the screw bore runs
        cb_floor = z_anchor + PIN_D_MM / 2 + ANCHOR_WALL_MM
        t_in = max(_anchor_clear_mm(bc, hole), centre / 2 + ANCHOR_WALL_MM)
        room = min(ANCHOR_DEPTH_MAX_MM, r - t_in)        # radial room for the dowel
        pin_len = math.floor(room + st - ANCHOR_SINK_MM + 1e-9)
        depth = pin_len - st + ANCHOR_SINK_MM             # hole depth below the drum surface
        return {"r": r, "bc": bc, "hole": hole, "cb": cb, "Rt": r + lip,
                "Rb": max(r + lip, bc / 2 + hole / 2 + 1.5), "H": H,
                "counterbore": bc / 2 + cb / 2 + 0.8 <= r, "pulley": "flat",
                "drum_h": drum, "strip_w": sw, "strip_t": st, "clearance": c, "lip": lip,
                "r_eff": r + st / 2, "z_anchor": z_anchor, "cb_floor": cb_floor,
                "anchor_room": room, "anchor_depth": depth, "pin_len": pin_len,
                "screw_grip": cb_floor, "centre": centre, "mount": "horn", "z_drum": z_anchor}

    def _shaft_dims(self, p: dict, s: dict, r: float) -> dict:
        """`mount: shaft`: the round drum on the measured bare-shaft interface. Heights from the
        servo face (the hub ring's face, part -Z)."""
        if str(p.get("pulley") or "round") != "round":
            raise ValueError("spool: mount shaft is drawn for the round pulley only")
        m = shaft_mount(s)
        bore, depth, floor = (float(m[k]) for k in ("bore_d_mm", "bore_depth_mm", "floor_mm"))
        recess, ring = float(m["head_recess_d_mm"]), float(m["hub_ring_od_mm"])
        floor_top = depth + floor
        # the hub ring lifts the drum until the tendon hole clears the screw head on the floor
        hole_low = BASE_T_MM + DRUM_H_MM / 2 - TENDON_HOLE_MM / 2      # over the body's base
        hub_h = max(0.0, round(floor_top + SHAFT_HEAD_H_MM + KNOT_ROOM_MM - hole_low, 3))
        H = hub_h + BASE_T_MM + DRUM_H_MM + TOP_T_MM
        return {"r": r, "bc": None, "hole": None, "cb": None, "Rb": r + FLANGE_MM,
                "Rt": r + FLANGE_MM, "H": H, "counterbore": None, "pulley": "round",
                "drum_h": DRUM_H_MM, "r_eff": r, "centre": recess, "mount": "shaft",
                "z_drum": hub_h + BASE_T_MM + DRUM_H_MM / 2, "hub_h": hub_h, "ring_od": ring,
                "bore_d": bore, "bore_depth": depth, "floor": floor, "floor_top": floor_top,
                "key_hole": float(m["key_hole_d_mm"]), "key_slot": float(m["key_slot_w_mm"]),
                "recess_d": recess, "recess_depth": H - floor_top,
                "head_room": hub_h + hole_low - floor_top,
                "source": str(m.get("source", ""))}

    def part_orientations(self, p: dict) -> dict[str, str]:
        """Horn mount: the horn-side flange on the bed (YAML `printability.orientation`,
        axis_vertical). Shaft mount: the far face on the bed (part -Z up, the `flange_up` up
        vector), so the base flange is not printed over the narrow hub ring and the floor
        bridges the 5.6 mm head recess."""
        return {"": "flange_up"} if self.dims(p)["mount"] == "shaft" else {}

    def build(self, p: dict) -> Part:
        g = self.dims(p)
        if g["mount"] == "shaft":
            return self._shaft(g)
        if g["pulley"] == "flat":
            return self._flat(g)
        H = g["H"]
        z0 = -H / 2
        with BuildPart() as bp:
            with Locations((0, 0, z0 + BASE_T_MM / 2)):
                Cylinder(g["Rb"], BASE_T_MM)
            with Locations((0, 0, z0 + BASE_T_MM + DRUM_H_MM / 2)):
                Cylinder(g["r"], DRUM_H_MM + 0.02)
            with Locations((0, 0, H / 2 - TOP_T_MM / 2)):
                Cylinder(g["Rt"], TOP_T_MM)
            Cylinder(g["centre"] / 2, H + 2, mode=Mode.SUBTRACT)
            b = g["bc"] / 2
            pts = [(b, 0), (0, b), (-b, 0), (0, -b)]
            with Locations(*[(x, y, 0) for x, y in pts]):
                Cylinder(g["hole"] / 2, H + 2, mode=Mode.SUBTRACT)
            if g["counterbore"]:
                depth = H - BASE_T_MM
                with Locations(*[(x, y, H / 2 - depth / 2 + 0.5) for x, y in pts]):
                    Cylinder(g["cb"] / 2, depth + 1, mode=Mode.SUBTRACT)
            # tendon anchor: radial hole through the drum at mid-width, 45 degrees off the
            # screws, into the centre bore where the knot sits
            with Locations((0, 0, z0 + BASE_T_MM + DRUM_H_MM / 2)):
                Cylinder(TENDON_HOLE_MM / 2, 2 * g["Rb"] + 2, rotation=(90, 0, 45),
                         mode=Mode.SUBTRACT)
        return bp.part

    def _shaft(self, g: dict) -> Part:
        """The round drum on the bare-shaft interface (`mount: shaft`), servo face at -H/2:
        hub ring, horn-side flange, drum, top flange; the shaft bore, the keyhole through the
        floor (the hole, and a slot to +X clipped to the bore circle), the head recess from the
        top, the tendon hole across the drum into the recess."""
        H = g["H"]
        z0 = -H / 2
        hub = g["hub_h"]
        with BuildPart() as bp:
            if hub > 0:
                with Locations((0, 0, z0 + hub / 2 + 0.01)):
                    Cylinder(g["ring_od"] / 2, hub + 0.02)
            with Locations((0, 0, z0 + hub + BASE_T_MM / 2)):
                Cylinder(g["Rb"], BASE_T_MM)
            with Locations((0, 0, z0 + hub + BASE_T_MM + DRUM_H_MM / 2)):
                Cylinder(g["r"], DRUM_H_MM + 0.02)
            with Locations((0, 0, H / 2 - TOP_T_MM / 2)):
                Cylinder(g["Rt"], TOP_T_MM)
            # shaft bore from the servo face
            with Locations((0, 0, z0 + (g["bore_depth"] - 1.0) / 2)):
                Cylinder(g["bore_d"] / 2, g["bore_depth"] + 1.0, mode=Mode.SUBTRACT)
            # head recess from the far face down to the floor
            rd = g["recess_depth"]
            with Locations((0, 0, H / 2 - (rd - 1.0) / 2)):
                Cylinder(g["recess_d"] / 2, rd + 1.0, mode=Mode.SUBTRACT)
            # keyhole through the floor: the screw hole and the slot to the bore circle (+X)
            fl = g["floor"]
            zf = z0 + g["bore_depth"] + fl / 2
            with Locations((0, 0, zf)):
                Cylinder(g["key_hole"] / 2, fl + 1.0, mode=Mode.SUBTRACT)
            with BuildPart(mode=Mode.PRIVATE) as slot:
                with Locations((g["bore_d"] / 4, 0, zf - 0.25)):
                    Box(g["bore_d"] / 2, g["key_slot"], fl + 0.5)
                with Locations((0, 0, zf - 0.25)):
                    Cylinder(g["bore_d"] / 2, fl + 0.5, mode=Mode.INTERSECT)
            add(slot.part, mode=Mode.SUBTRACT)
            # tendon anchor: radial hole through the drum at mid-width, into the head recess
            # above the screw head, where the knot sits
            with Locations((0, 0, z0 + g["z_drum"])):
                Cylinder(TENDON_HOLE_MM / 2, 2 * g["Rb"] + 2, rotation=(90, 0, 45),
                         mode=Mode.SUBTRACT)
        return bp.part

    def _flat(self, g: dict) -> Part:
        """The flat drum (`pulley: flat`): horn flange, drum, top flange, centre bore, screw
        bores, counterbores from the top down to `cb_floor`, the radial anchor hole."""
        H = g["H"]
        z0 = -H / 2
        a = math.radians(ANCHOR_AZ_DEG)
        u = (math.cos(a), math.sin(a), 0.0)
        with BuildPart() as bp:
            with Locations((0, 0, z0 + BASE_T_MM / 2)):
                Cylinder(g["Rb"], BASE_T_MM)
            with Locations((0, 0, z0 + BASE_T_MM + g["drum_h"] / 2)):
                Cylinder(g["r"], g["drum_h"] + 0.02)
            with Locations((0, 0, H / 2 - TOP_T_MM / 2)):
                Cylinder(g["Rt"], TOP_T_MM)
            Cylinder(g["centre"] / 2, H + 2, mode=Mode.SUBTRACT)
            b = g["bc"] / 2
            pts = [(b, 0), (0, b), (-b, 0), (0, -b)]
            with Locations(*[(x, y, 0) for x, y in pts]):
                Cylinder(g["hole"] / 2, H + 2, mode=Mode.SUBTRACT)
            if g["counterbore"]:
                depth = H - g["cb_floor"]
                with Locations(*[(x, y, H / 2 - depth / 2 + 0.5) for x, y in pts]):
                    Cylinder(g["cb"] / 2, depth + 1, mode=Mode.SUBTRACT)
            # strip anchor: radial blind hole for the 2 mm dowel through the strip's end, from
            # the drum surface (plus 1 mm outside it) down `anchor_depth`
            if g["anchor_depth"] > 0:
                r0 = g["r"] - g["anchor_depth"]
                L = g["anchor_depth"] + 1.0
                origin = (r0 * u[0], r0 * u[1], z0 + g["z_anchor"])
                add(Solid.make_cylinder(PIN_D_MM / 2, L, Plane(origin=origin, z_dir=u)),
                    mode=Mode.SUBTRACT)
        return bp.part

    def hardware(self, p: dict) -> list[dict]:
        """BOM rows beyond the printed part: none for the round drum on the horn; the one
        centre screw into the shaft for the shaft mount (2026-11-09); the strip's 2 mm anchor
        dowel for the flat drum."""
        g = self.dims(p)
        if g["mount"] == "shaft":
            return [{"part": "spool_centre_screw", "qty": 1,
                     "material": f"{p.get('servo')}_shaft_screw",
                     "note": f"the servo's centre screw through the {g['key_hole']} mm keyhole "
                             f"into the shaft, head on the {g['floor']} mm floor; size not "
                             f"measured (head recess {g['recess_d']} mm)"}]
        if g["pulley"] != "flat":
            return []
        return [{"part": "spool_anchor_pin", "material": f"steel_dowel_2x{g['pin_len']}",
                 "qty": 1}]

    def check(self, p: dict) -> list[str]:
        g = self.dims(p)
        out = []
        if g["mount"] == "shaft":
            if p.get("tendon") == "tpu_strip":
                out.append("spool: round pulley for a tpu_strip tendon; the strip needs pulley "
                           "flat, which the shaft mount does not draw")
            return out
        if not g["counterbore"]:
            out.append(f"spool: radius {g['r']} mm leaves no room for horn screw counterbores; "
                       f"screws run the full {g['H']:.1f} mm")
        kind = p.get("tendon")
        if g["pulley"] == "round" and kind == "tpu_strip":
            out.append("spool: round pulley for a tpu_strip tendon; the strip needs pulley flat")
        if g["pulley"] == "flat":
            if kind is not None and kind != "tpu_strip":
                out.append(f"spool: flat pulley for a {kind} tendon; a cord needs pulley round")
            if g["anchor_depth"] < ANCHOR_DEPTH_MIN_MM:
                out.append(f"spool: flat drum radius {g['r']} mm leaves "
                           f"{max(g['anchor_room'], 0.0):.2f} mm for the strip's anchor pin, "
                           f"under {ANCHOR_DEPTH_MIN_MM} mm")
        return out


# coupler yoke (docs/decisions/2026-10-20-palm-fit.md, section 3)
YOKE_RIM_MM = 2.0          # material beyond a knot counterbore
KNOT_CB_MM = 1.2           # knot counterbore diameter over the tendon hole
YOKE_TILT_DEG = 30.0       # tilt at which the yoke stops equalising (it then pulls rigidly)
TENDON_D_MM = 0.7          # nylon_0_7: the cord inputs and the output to the spool
YOKE_GAP_MM = 0.8          # wall between two knot counterbores

# strip inputs (2026-11-04, docs/decisions/2026-11-04-coupler-strip-tendons.md): the strip's end
# is a widened tab with a 1.8 mm hole; it passes a tangential slot through the yoke from the palm
# side and is pinned below the -Z face by a radial 2 mm dowel lying in a groove across the slot
STRIP_TAB_WALL_MM = 1.2    # strip beside the dowel hole (three 0.4 mm lines)
STRIP_TAB_HOLE_MM = 1.8    # the TPU grips the pressed 2 mm dowel (as the return strip's holes)
STRIP_TAB_END_MM = 3.0     # hole centre to the strip's end (return strip STRIP_END_MM)
STRIP_TAB_LEAD_MM = 2.0    # the tab runs this far past the yoke's +Z face before it narrows
STRIP_SLOT_PLAY_MM = 0.2   # per side, the tab through the yoke slot
DOWEL_SEAT_MM = 1.0        # groove depth: the dowel's centre on the -Z face
DOWEL_SEAT_PLAY_MM = 0.1   # groove width over the dowel
DOWEL_BEAR_MM = 2.0        # dowel bearing on the groove floor each side of the slot
INPUT_TENDONS = ("nylon_0_7", "tpu_strip")


def strip_tab_mm(w: float, t: float = 1.5, yoke_t: float = 4.0) -> dict:
    """The strip's yoke end for a strip `w` x `t` mm on a yoke `yoke_t` thick: tab width
    max(w, hole + 2 walls), hole 1.8 mm `STRIP_TAB_END_MM` from the end, tab length from the end
    through the yoke to `STRIP_TAB_LEAD_MM` over its +Z face, then a 45 degree taper to w."""
    w_tab = max(float(w), STRIP_TAB_HOLE_MM + 2 * STRIP_TAB_WALL_MM)
    L_tab = STRIP_TAB_END_MM + float(yoke_t) + STRIP_TAB_LEAD_MM
    return {"w": float(w), "t": float(t), "w_tab": round(w_tab, 3), "L_tab": round(L_tab, 3),
            "taper": round((w_tab - float(w)) / 2, 3), "hole": STRIP_TAB_HOLE_MM,
            "hole_from_end": STRIP_TAB_END_MM}


def strip_tab(w: float, t: float = 1.5, yoke_t: float = 4.0, length: float = 20.0) -> Part:
    """Solid of the strip's last `length` mm at the yoke end (`strip_tab_mm`), for the render and
    the coupon drawing: x from the end (0) toward the finger, y the width, z the thickness."""
    g = strip_tab_mm(w, t, yoke_t)
    from build123d import BuildSketch, Polygon, extrude

    x1 = g["L_tab"]
    x2 = x1 + g["taper"]
    L = max(length, x2 + 1.0)
    hw, hb = g["w_tab"] / 2, g["w"] / 2
    pts = [(0, -hw), (x1, -hw), (x2, -hb), (L, -hb), (L, hb), (x2, hb), (x1, hw), (0, hw)]
    with BuildPart() as bp:
        with BuildSketch():
            Polygon(*pts, align=None)
        extrude(amount=t / 2, both=True)
        with Locations((g["hole_from_end"], 0, 0)):
            Cylinder(g["hole"] / 2, t + 2, mode=Mode.SUBTRACT)
    return bp.part


class CouplerCAD:
    """One servo, one spool, a floating yoke joining `inputs` finger tendons into one (the
    Nijs P5 coupler, PETG, there knotted and glued rigid; here free to tilt, so it shares the
    pull equally until the finger tendons differ by `equalise_mm`, then pulls them rigidly).

    Yoke frame: Z toward the palm. The finger tendons come down through holes on a circle of
    `pitch_radius_mm` at the palm's finger angles (90 + 360 k / n degrees), knotted in
    counterbores on the -Z face; the output tendon leaves the centre hole downward to the spool,
    knotted in a counterbore on the +Z face. Three inputs: a disc; two: a bar. Parts: `yoke`
    and `spool` (the `spool` template with this brick's `spool_radius_mm` and `servo`). The
    servo sits in the palm's one XL330 bay (BOM, one per design).

    Strip inputs (2026-11-04, docs/decisions/2026-11-04-coupler-strip-tendons.md): the compiler
    gives `input_tendons` (the kind per input, `INPUT_TENDONS`) and `input_strip_w_mm` (the strip
    width per input, `effective.strip_section_mm` of its route; None for a cord). A strip input
    is a tangential slot through the yoke for the strip's end tab (`strip_tab_mm`) and a radial
    groove on the -Z face that seats the 2 mm dowel through the tab's hole (`hardware`); the
    yoke grows to keep `YOKE_RIM_MM` round them. The output stays the 0.7 mm cord to the round
    spool. Without strip inputs the yoke is the cord yoke, unchanged."""

    def kinds(self, p: dict) -> list[str]:
        n = int(p.get("inputs", 3))
        k = p.get("input_tendons")
        if k is None:
            return ["nylon_0_7"] * n
        k = [str(x) for x in (k if isinstance(k, (list, tuple)) else [k] * n)]
        if len(k) != n or any(x not in INPUT_TENDONS for x in k):
            raise ValueError(f"coupler: input_tendons {k!r}: {n} of {INPUT_TENDONS}")
        return k

    def dims(self, p: dict) -> dict:
        n = int(p.get("inputs", 3))
        R = f(p, "pitch_radius_mm", 6.0)
        t = f(p, "thickness_mm", 4.0)
        h = f(p, "hole_mm", 1.2)
        cb = h + KNOT_CB_MM
        kinds = self.kinds(p)
        if "tpu_strip" not in kinds:
            r_out = R + cb / 2 + YOKE_RIM_MM
            width = 2 * r_out if n >= 3 else cb + 2 * YOKE_RIM_MM
            return {"n": n, "R": R, "t": t, "hole": h, "cb": cb, "cb_depth": t / 2,
                    "L": 2 * r_out, "W": width, "r_out": r_out,
                    "angles": [90.0 + 360.0 * k / n for k in range(n)]}
        from biogripper.grammar.effective import TPU_STRIP_MM

        ws = p.get("input_strip_w_mm")
        ws = list(ws) if isinstance(ws, (list, tuple)) else [ws] * n
        st = f(p, "strip_t_mm", TPU_STRIP_MM[1])
        inputs = []
        for kind, w in zip(kinds, ws, strict=True):
            if kind != "tpu_strip":
                inputs.append({"kind": kind, "reach": cb / 2, "hr": cb / 2, "hv": cb / 2})
                continue
            tab = strip_tab_mm(TPU_STRIP_MM[0] if w is None else float(w), st, t)
            slot_v = tab["w_tab"] + 2 * STRIP_SLOT_PLAY_MM          # tangential
            slot_r = st + 2 * STRIP_SLOT_PLAY_MM                    # radial
            pin_len = math.ceil(slot_r + 2 * DOWEL_BEAR_MM - 1e-9)
            groove_r = pin_len + 2 * STRIP_SLOT_PLAY_MM             # radial
            groove_v = PIN_D_MM + DOWEL_SEAT_PLAY_MM                # tangential
            hr, hv = max(slot_r, groove_r) / 2, max(slot_v, groove_v) / 2
            reach = max(math.hypot(slot_r / 2, slot_v / 2), math.hypot(groove_r / 2, groove_v / 2))
            inputs.append({"kind": kind, "tab": tab, "slot": (slot_r, slot_v),
                           "groove": (groove_r, groove_v), "pin_len": pin_len,
                           "reach": reach, "hr": hr, "hv": hv})
        if n >= 3:
            r_out = max(math.hypot(R + q["hr"], q["hv"]) for q in inputs) + YOKE_RIM_MM
            width = 2 * r_out
        else:
            width = 2 * (max(q["reach"] for q in inputs) + YOKE_RIM_MM)
            r_out = R + width / 2
        return {"n": n, "R": R, "t": t, "hole": h, "cb": cb, "cb_depth": t / 2,
                "L": 2 * r_out, "W": width, "r_out": r_out,
                "angles": [90.0 + 360.0 * k / n for k in range(n)],
                "kinds": kinds, "inputs": inputs, "strip_t": st,
                "groove_depth": DOWEL_SEAT_MM}

    def equalise_mm(self, p: dict) -> float:
        """Largest difference between two finger tendons the yoke absorbs by tilting
        (`YOKE_TILT_DEG`): two inputs 2 R sin(tilt), three 1.5 R sin(tilt) (one hole against the
        midpoint of the other two)."""
        g = self.dims(p)
        k = 2.0 if g["n"] <= 2 else 1.5
        return k * g["R"] * math.sin(math.radians(YOKE_TILT_DEG))

    def pull_n(self, p: dict) -> float:
        """Stall pull per finger tendon (N): the servo's stall torque at its supply voltage
        (`CalibParams.servo`, hardware/servos.yaml) over the spool radius, shared equally by
        the inputs while the yoke floats."""
        from biogripper.compiler.mjcf.calibration import CalibParams

        tq = CalibParams.load().servo(str(p.get("servo", "xl330_m288"))).stall_torque_nm
        return tq / (f(p, "spool_radius_mm", 10.0) / 1000) / self.dims(p)["n"]

    def yoke(self, p: dict) -> Part:
        g = self.dims(p)
        if "inputs" in g:
            return self._strip_yoke(g)
        t = g["t"]
        pts = [(g["R"] * math.cos(math.radians(a)), g["R"] * math.sin(math.radians(a)))
               for a in g["angles"]]
        with BuildPart() as bp:
            if g["n"] >= 3:
                Cylinder(g["r_out"], t)
            else:   # a bar along the finger axis (Y), round ends
                Box(g["W"], 2 * g["R"], t)
                with Locations(*[(x, y, 0) for x, y in pts]):
                    Cylinder(g["W"] / 2, t)
            with Locations(*[(x, y, 0) for x, y in pts], (0, 0, 0)):
                Cylinder(g["hole"] / 2, t + 2, mode=Mode.SUBTRACT)
            with Locations(*[(x, y, -t / 2 + g["cb_depth"] / 2 - 0.01) for x, y in pts]):
                Cylinder(g["cb"] / 2, g["cb_depth"] + 0.02, mode=Mode.SUBTRACT)
            with Locations((0, 0, t / 2 - g["cb_depth"] / 2 + 0.01)):
                Cylinder(g["cb"] / 2, g["cb_depth"] + 0.02, mode=Mode.SUBTRACT)
        return bp.part

    def _strip_yoke(self, g: dict) -> Part:
        """The yoke with strip inputs: per strip input a slot through the yoke (radial
        `slot[0]`, tangential `slot[1]`) and a groove on the -Z face (radial `groove[0]`,
        tangential `groove[1]`, `groove_depth` deep) for the dowel; cord inputs keep their hole
        and knot counterbore; the centre hole and its +Z knot counterbore as the cord yoke."""
        t = g["t"]
        pts = [(g["R"] * math.cos(math.radians(a)), g["R"] * math.sin(math.radians(a)))
               for a in g["angles"]]
        with BuildPart() as bp:
            if g["n"] >= 3:
                Cylinder(g["r_out"], t)
            else:
                Box(g["W"], 2 * g["R"], t)
                with Locations(*[(x, y, 0) for x, y in pts]):
                    Cylinder(g["W"] / 2, t)
            for (x, y), a, q in zip(pts, g["angles"], g["inputs"], strict=True):
                if q["kind"] != "tpu_strip":
                    with Locations((x, y, 0)):
                        Cylinder(g["hole"] / 2, t + 2, mode=Mode.SUBTRACT)
                    with Locations((x, y, -t / 2 + g["cb_depth"] / 2 - 0.01)):
                        Cylinder(g["cb"] / 2, g["cb_depth"] + 0.02, mode=Mode.SUBTRACT)
                    continue
                sr, sv = q["slot"]
                gr, gv = q["groove"]
                with Locations((x, y, 0)):
                    Box(sr, sv, t + 2, rotation=(0, 0, a), mode=Mode.SUBTRACT)
                with Locations((x, y, -t / 2 + g["groove_depth"] / 2 - 0.01)):
                    Box(gr, gv, g["groove_depth"] + 0.02, rotation=(0, 0, a), mode=Mode.SUBTRACT)
            with Locations((0, 0, 0)):
                Cylinder(g["hole"] / 2, t + 2, mode=Mode.SUBTRACT)
            with Locations((0, 0, t / 2 - g["cb_depth"] / 2 + 0.01)):
                Cylinder(g["cb"] / 2, g["cb_depth"] + 0.02, mode=Mode.SUBTRACT)
        return bp.part

    def hardware(self, p: dict) -> list[dict]:
        """BOM rows beyond the printed parts: one 2 mm dowel per strip input (none for a cord
        yoke, so cord BOMs are unchanged)."""
        g = self.dims(p)
        rows = []
        for k, q in enumerate(g.get("inputs", [])):
            if q["kind"] == "tpu_strip":
                rows.append({"part": f"coupler_strip_pin{k}",
                             "material": f"steel_dowel_2x{q['pin_len']}", "qty": 1})
        return rows

    def min_pitch_radius_mm(self, p: dict, step: float = 0.1) -> float | None:
        """Smallest `pitch_radius_mm` on a `step` grid in the YAML range (4 to 10 mm) at which
        the yoke passes `check` with everything else in `p` as given; None if none does. A
        derive coupling uses it as the floor for strip yokes."""
        k = 0
        while True:
            R = round(4.0 + k * step, 6)
            if R > 10.0 + 1e-9:
                return None
            if not [m for m in self.check({**p, "pitch_radius_mm": R}) if "spool" not in m]:
                return R
            k += 1

    def strip_ends(self, p: dict) -> list[dict | None]:
        """Per input, the strip's yoke end (`strip_tab_mm`) and its dowel; None for a cord."""
        g = self.dims(p)
        out: list[dict | None] = []
        for q in g.get("inputs", [{"kind": "nylon_0_7"}] * g["n"]):
            out.append(None if q["kind"] != "tpu_strip" else
                       {**q["tab"], "dowel_mm": [PIN_D_MM, q["pin_len"]],
                        "slot_mm": [round(v, 3) for v in q["slot"]]})
        return out

    def parts(self, p: dict) -> list[tuple[str, Part]]:
        return [("yoke", self.yoke(p)), ("spool", SpoolCAD().build(p))]

    def build(self, p: dict) -> Part:
        g = self.dims(p)
        sp = SpoolCAD().dims(p)
        dx = g["L"] / 2 + 3.0 + sp["Rb"]
        return compound([self.yoke(p), SpoolCAD().build(p).translate((dx, 0, 0))])

    def part_orientations(self, p: dict) -> dict[str, str]:
        return {"yoke": "flat", "spool": "axis_vertical"}

    def channel_ports(self, p: dict) -> list[dict]:
        """Yoke frame: `tendon_in_<k>` at the +Z face of hole k (dir -Z, pulled toward the
        spool), `tendon_out` at the centre of the -Z face (dir -Z). A strip input's port is its
        slot (`shape: slot`, `slot_mm` [radial, tangential], `diameter_mm` the narrow side)."""
        g = self.dims(p)
        out = []
        for k, a in enumerate(g["angles"]):
            x, y = g["R"] * math.cos(math.radians(a)), g["R"] * math.sin(math.radians(a))
            port = {"name": f"tendon_in_{k}", "kind": "tendon", "point": [x, y, g["t"] / 2],
                    "dir": [0.0, 0.0, -1.0], "diameter_mm": g["hole"]}
            q = g["inputs"][k] if "inputs" in g else None
            if q is not None and q["kind"] == "tpu_strip":
                port.update(diameter_mm=round(q["slot"][0], 3), shape="slot",
                            slot_mm=[round(q["slot"][0], 3), round(q["slot"][1], 3)],
                            tendon="tpu_strip")
            out.append(port)
        out.append({"name": "tendon_out", "kind": "tendon", "point": [0.0, 0.0, -g["t"] / 2],
                    "dir": [0.0, 0.0, -1.0], "diameter_mm": g["hole"]})
        return out

    def footprints(self, p: dict) -> list[list[tuple[float, float]]]:
        """Per input, the convex outline (yoke XY) a cord's knot counterbore (as a square of its
        diameter) or a strip's slot and groove (their bounding rectangle) take."""
        g = self.dims(p)
        out = []
        for k, a in enumerate(g["angles"]):
            th = math.radians(a)
            u, v = (math.cos(th), math.sin(th)), (-math.sin(th), math.cos(th))
            q = g["inputs"][k] if "inputs" in g else {"hr": g["cb"] / 2, "hv": g["cb"] / 2}
            cx, cy = g["R"] * u[0], g["R"] * u[1]
            out.append([(cx + sr * q["hr"] * u[0] + sv * q["hv"] * v[0],
                         cy + sr * q["hr"] * u[1] + sv * q["hv"] * v[1])
                        for sr, sv in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
        return out

    def check(self, p: dict) -> list[str]:
        g = self.dims(p)
        out = []
        if g["hole"] < TENDON_D_MM + 0.3:
            out.append(f"coupler: tendon hole {g['hole']} mm under {TENDON_D_MM + 0.3:.1f} mm "
                       f"for the 0.7 mm nylon tendon")
        if "inputs" not in g:
            if g["R"] < g["cb"] + YOKE_GAP_MM:
                out.append(f"coupler: knot counterbores overlap the centre one; pitch_radius_mm "
                           f">= {g['cb'] + YOKE_GAP_MM:.1f} mm")
            if g["n"] >= 3:
                chord = 2 * g["R"] * math.sin(math.pi / g["n"])
                if chord < g["cb"] + YOKE_GAP_MM:
                    out.append("coupler: neighbouring knot counterbores overlap")
        else:
            out += self._strip_check(p, g)
        out += [m.replace("spool:", "coupler spool:") for m in SpoolCAD().check(p)]
        return out

    def _strip_check(self, p: dict, g: dict) -> list[str]:
        """Strip inputs: the slot and the groove keep `YOKE_GAP_MM` to the centre hole and its
        knot counterbore (the slot runs through the yoke), the footprints of neighbouring
        inputs `YOKE_GAP_MM` apart, the groove under the yoke's thickness with 1.2 mm left, and
        a strip width for every strip input."""
        from .hub import polygon_gap

        out = []
        ws = p.get("input_strip_w_mm")
        ws = list(ws) if isinstance(ws, (list, tuple)) else [ws] * g["n"]
        for k, (q, w) in enumerate(zip(g["inputs"], ws, strict=True)):
            if q["kind"] != "tpu_strip":
                if g["R"] < g["cb"] + YOKE_GAP_MM:
                    out.append(f"coupler: input {k} knot counterbore overlaps the centre one; "
                               f"pitch_radius_mm >= {g['cb'] + YOKE_GAP_MM:.1f} mm")
                continue
            if w is None:
                out.append(f"coupler: strip input {k} without a strip width "
                           f"(input_strip_w_mm; the compiler sets it from the route)")
            inner_slot = g["R"] - q["slot"][0] / 2
            inner_groove = g["R"] - q["groove"][0] / 2
            need = max(q["slot"][0] / 2 + g["cb"] / 2, q["groove"][0] / 2 + g["hole"] / 2) + YOKE_GAP_MM
            if inner_slot < g["cb"] / 2 + YOKE_GAP_MM or inner_groove < g["hole"] / 2 + YOKE_GAP_MM:
                out.append(f"coupler: strip input {k} slot or dowel groove reaches the centre hole; "
                           f"pitch_radius_mm >= {need:.1f} mm")
        if g["t"] < g["groove_depth"] + 1.2:
            out.append(f"coupler: thickness_mm {g['t']} under the dowel groove "
                       f"{g['groove_depth']} mm + 1.2 mm")
        fp = self.footprints(p)
        for a in range(g["n"]):
            for b in range(a + 1, g["n"]):
                gap = polygon_gap(fp[a], fp[b])
                if gap < YOKE_GAP_MM - 1e-9:
                    out.append(f"coupler: inputs {a} and {b} {gap:.2f} mm apart, under "
                               f"{YOKE_GAP_MM} mm; raise pitch_radius_mm")
        return out


class HostJawCAD:
    """No printed part: the carrying gripper's jaw drives the tendon. A 2 mm marker cube so
    the template test passes; the compiler never emits it."""

    def build(self, p: dict) -> Part:
        with BuildPart() as bp:
            Box(2, 2, 2)
        return bp.part


__all__ = ["CouplerCAD", "HostJawCAD", "SpoolCAD", "strip_tab", "strip_tab_mm"]
