"""Tip bricks: `pad_plain`, `pad_scales`, `pad_pocket`, `pad_bristle`, `pad_microspine`,
`pad_tread`, `pad_miura`, `tip_bistable`, `tip_nail_scoop`, `tip_corner_scraper`.

Part frame of `base.py`: +X distal, +Z the flexion (contact) side, centred on the origin. Every
tip abuts the last segment with its flat proximal face (-X) and takes the last segment's
distal section as `width_mm` and `height_mm`, which `assemble.py` passes in
(`effective.tip_section_mm`, every segment family since 2026-10-26); on their own they default
to 16 x 10 mm. The pin2 interface is one 2 mm hole across the width on the extension side
(-Z), 2.2 mm from the proximal face and the dorsal face, like a vertebra end; the tendon channel
of the chain continues as a blind hole of `channel_mm` at `wall_mm` under the contact face, half
the pad deep. `pad_plain` alone (2026-11-11, `docs/decisions/2026-11-11-tip-through-channel.md`):
with `tendon_exit: through` (set explicitly; the default `blind` keeps every existing design's
geometry, so a design_id keeps fixing its parts) the channel runs through to the distal face and
ends in a counterbore seat for the tendon's bead or stop knot (`seat_mm` wide, `seat_depth_mm`
deep from the distal plane), so the bead sits below the surface.
Geometry choices: `docs/decisions/2026-10-14-task-12-templates.md`;
`tip_nail_scoop`: `docs/decisions/2026-10-14-tip-nail-scoop-template.md` (dimensions in
`nail_geometry.py`, shared with the MJCF builder); `tip_corner_scraper`:
`docs/decisions/2026-10-26-tip-corner-scraper.md` (the solid wedge, every design without `form`)
and `docs/decisions/2026-11-14-tip-corner-scraper-catfish-lip.md` (`form: tooth`, the lip on a
one-way neck), `docs/decisions/2026-11-17-scraper-lip-prebend.md` (`form: tooth_prebent`, the
same lip drawn with its crown pre-bent so that the pressed pose on the stop is the wedge outline).
"""

from __future__ import annotations

import itertools
import math

from build123d import (
    Axis,
    Box,
    BuildPart,
    BuildSketch,
    Circle,
    Compound,
    Cylinder,
    Face,
    Location,
    Locations,
    Mode,
    Part,
    Plane,
    Polygon,
    Rectangle,
    Wire,
    add,
    extrude,
    fillet,
)

from .kit import PIN_R, compound, f
from .nail_geometry import nail_profile, nail_scoop_geometry

PIN_EDGE = PIN_R + 1.2          # pin hole centre to the proximal and dorsal faces
POCKET = (12.0, 12.0, 4.0)       # Hall taxel pocket (pad_pocket enums)
POCKET_CABLE_D = 2.5
POCKET_MIN_W = POCKET[1] + 2 * 1.2
POCKET_MIN_H = 10.0             # 4 mm pocket + 2.5 mm cable + pin hole and walls below
# pad_plain through channel and bead seat (2026-11-11, docs/decisions/2026-11-11-tip-through-channel.md)
TENDON_EXITS = ("blind", "through")
SEAT_MM = 3.0                   # counterbore over the channel mouth: a 2 to 3 mm melted bead
SEAT_DEPTH_MM = 2.5             # from the distal plane: the bead sits below the surface
SEAT_WALL_MM = 0.8              # pad_plain printability min_wall_mm: over, under, beside the seat
SEAT_SHOULDER_MM = 0.3          # the seat's radial step over the channel, where the bead bears


def _dims(p: dict) -> tuple[float, float, float]:
    return f(p, "length_mm", 18.0), f(p, "width_mm", 16.0), f(p, "height_mm", 10.0)


def tendon_exit(L: float, W: float, H: float, p: dict) -> dict | None:
    """The through channel's exit and bead seat of a `pad_plain` tip in its part frame, or None
    for `tendon_exit: blind` (the default). The seat is a counterbore of `seat_mm` (at least the channel plus
    a SEAT_SHOULDER_MM step each side) on the channel's axis, `seat_depth_mm` deep from the
    distal plane x = L/2. It keeps SEAT_WALL_MM to the contact face: where the channel's roof
    (`wall_mm`) leaves less, the seat moves dorsally (`shift_mm`); it still holds the whole
    channel mouth while `wall_mm` >= SEAT_WALL_MM. Diameter and depth are reduced to fit the
    section (SEAT_WALL_MM to the dorsal and side faces) and to stop SEAT_WALL_MM short of the
    pin hole; `check()` reports a reduction."""
    if str(p.get("tendon_exit") or "blind") != "through":
        return None
    wall, ch = f(p, "wall_mm", 1.2), f(p, "channel_mm", 1.5)
    want_d, want_depth = f(p, "seat_mm", SEAT_MM), f(p, "seat_depth_mm", SEAT_DEPTH_MM)
    z_ch = H / 2 - wall - ch / 2
    d = max(want_d, ch + 2 * SEAT_SHOULDER_MM)
    d = min(d, W - 2 * SEAT_WALL_MM, H - 2 * SEAT_WALL_MM)
    z = min(z_ch, H / 2 - SEAT_WALL_MM - d / 2)
    z = max(z, -H / 2 + SEAT_WALL_MM + d / 2)
    pin_x = -L / 2 + PIN_EDGE + PIN_R            # distal edge of the pin hole
    depth = max(0.0, min(want_depth, L / 2 - pin_x - SEAT_WALL_MM))
    seat = d >= ch + 2 * SEAT_SHOULDER_MM - 1e-9 and depth > 0.0
    return {"z_ch": z_ch, "channel_mm": ch, "seat": seat,
            "seat_mm": d if seat else 0.0, "seat_depth_mm": depth if seat else 0.0,
            "seat_z": z if seat else z_ch, "shift_mm": (z_ch - z) if seat else 0.0,
            "want_seat_mm": want_d, "want_depth_mm": want_depth,
            "roof_mm": H / 2 - (z + d / 2) if seat else wall,
            "x_floor": L / 2 - (depth if seat else 0.0)}


def _pad_body(L: float, W: float, H: float, p: dict, round_top: bool = True,
              channel_depth: float | None = None, exit_: dict | None = None) -> Part:
    """Rounded pad: box with the distal edges filleted, proximal pin hole, blind channel
    (`channel_depth` from the proximal face, half the pad by default), or with `exit_`
    (`tendon_exit`) the channel through to the distal face and the bead seat."""
    wall, ch = f(p, "wall_mm", 1.2), f(p, "channel_mm", 1.5)
    r = max(0.0, min(0.3 * min(W, H), 0.4 * L, 3.0))
    with BuildPart() as bp:
        Box(L, W, H)
        if r > 0.2:
            edges = bp.edges().group_by(Axis.X)[-1]
            if not round_top:  # keep the contact face edge sharp (scales, bristles)
                edges = edges.filter_by(lambda e: e.center().Z < H / 2 - 1e-6)
            fillet(edges, radius=r)
        with Locations((-L / 2 + PIN_EDGE, 0, -H / 2 + PIN_EDGE)):
            Cylinder(PIN_R, W + 2, rotation=(90, 0, 0), mode=Mode.SUBTRACT)
        depth = L / 2 if channel_depth is None else channel_depth
        if exit_ is not None:
            depth = L + 0.5          # through: 0.5 mm past each face
        with Locations((-L / 2 + depth / 2 - 0.5, 0, H / 2 - wall - ch / 2)):
            Cylinder(ch / 2, depth + 1, rotation=(0, 90, 0), mode=Mode.SUBTRACT)
        if exit_ is not None and exit_["seat"]:
            run = exit_["seat_depth_mm"] + 1.0     # 1 mm past the distal plane
            with Locations((exit_["x_floor"] + run / 2, 0, exit_["seat_z"])):
                Cylinder(exit_["seat_mm"] / 2, run, rotation=(0, 90, 0), mode=Mode.SUBTRACT)
    return bp.part


def _ports(L: float, H: float, p: dict, blind: float | None = None) -> list[dict]:
    wall, ch = f(p, "wall_mm", 1.2), f(p, "channel_mm", 1.5)
    return [{"name": "tendon_in", "kind": "tendon", "point": [0.0, 0.0, -(wall + ch / 2)],
             "dir": [1.0, 0.0, 0.0], "diameter_mm": ch,
             "blind_mm": L / 2 if blind is None else blind}]


SKIN_TAPE_MM = 0.5            # pad_plain skin: tape: a bought friction tape over the face


class PadPlainCAD:
    """Plain pad. Since 2026-10-20 (docs/decisions/2026-10-20-pad_plain-split.md) `pad_plain`
    carries the slicer-side variants: `infill_pct` (the infill under the face; the lattice and
    graded-infill cards) goes to the part's mass, the MJCF and the slicer, not to the geometry;
    `skin: tape` adds a friction tape over the contact face to the BOM (`hardware()`), the
    geometry unchanged. The printed cores (lamella, auxetic rib, buckling post) are `pad_core`.

    Since 2026-11-11 (docs/decisions/2026-11-11-tip-through-channel.md) the tendon channel runs
    through the pad and ends in a bead seat on the distal face when a design sets `tendon_exit:
    through` (default `blind`, the old geometry; `seat_mm`, `seat_depth_mm`; module function
    `tendon_exit`). Only `pad_plain` itself: the subclasses
    keep their blind channel unless they set `through_exit = True`.
    """

    through_exit = True

    def __init_subclass__(cls, **kw):
        super().__init_subclass__(**kw)
        cls.through_exit = bool(cls.__dict__.get("through_exit", False))

    def exit_geometry(self, p: dict) -> dict | None:
        """`tendon_exit(...)` for this tip with its section, None for a blind channel."""
        if not self.through_exit:
            return None
        L, W, H = _dims(p)
        return tendon_exit(L, W, H, p)

    def build(self, p: dict) -> Part:
        L, W, H = _dims(p)
        return _pad_body(L, W, H, p, exit_=self.exit_geometry(p))

    def check(self, p: dict) -> list[str]:
        """Warnings only ("reduced to fit"): the seat shrinks to the section rather than fail a
        design, so no design valid before 2026-11-11 is rejected by the through channel."""
        e = self.exit_geometry(p)
        out = []
        ex = str(p.get("tendon_exit") or "blind")
        if ex not in TENDON_EXITS:
            out.append(f"pad_plain: tendon_exit {ex!r}, one of {TENDON_EXITS}")
        if e is None:
            return out
        if not e["seat"]:
            out.append(f"pad_plain: bead seat reduced to fit: none (section too small for a "
                       f"{e['channel_mm'] + 2 * SEAT_SHOULDER_MM:.1f} mm seat); the channel exits flush")
        else:
            if e["seat_mm"] < e["want_seat_mm"] - 1e-6:
                out.append(f"pad_plain: bead seat reduced to fit: {e['seat_mm']:.2f} mm wide "
                           f"(asked {e['want_seat_mm']:.2f})")
            if e["seat_depth_mm"] < e["want_depth_mm"] - 1e-6:
                out.append(f"pad_plain: bead seat depth reduced to fit: {e['seat_depth_mm']:.2f} mm "
                           f"(asked {e['want_depth_mm']:.2f}; pin hole)")
        return out

    def hardware(self, p: dict) -> list[dict]:
        """`skin: tape`: one friction tape strip over the contact face (BOM); none otherwise."""
        if str(p.get("skin") or "none") != "tape":
            return []
        L, W, _ = _dims(p)
        return [{"part": "skin_tape", "material": f"friction_tape_{SKIN_TAPE_MM}",
                 "qty": 1, "length_mm": round(L, 1), "width_mm": round(W, 1)}]

    def pin_holes(self, p: dict) -> dict:
        """The mech_in pin hole in the chain frame of the tip (x = 0 on its proximal face, z = 0
        on the contact face), for the joint links (docs/decisions/2026-10-16-chain-joint-links.md)."""
        L, W, H = self.dims(p) if hasattr(self, "dims") else _dims(p)
        return {"pins": [[PIN_EDGE, -H + PIN_EDGE]], "L": L, "W": W, "H": H}

    def channel_ports(self, p: dict) -> list[dict]:
        """`tendon_in` on the proximal face; with the through channel no `blind_mm`, and a
        `tendon_exit` port on the distal face carrying the seat (chain frame: x = 0 on the
        proximal face, z = 0 on the contact face)."""
        L, _, H = _dims(p)
        ports = _ports(L, H, p)
        e = self.exit_geometry(p)
        if e is None:
            return ports
        ports[0].pop("blind_mm", None)
        ports[0]["exit"] = "through"
        ports.append({"name": "tendon_exit", "kind": "tendon_anchor",
                      "point": [L, 0.0, e["z_ch"] - H / 2], "dir": [1.0, 0.0, 0.0],
                      "diameter_mm": e["channel_mm"], "seat_mm": round(e["seat_mm"], 4),
                      "seat_depth_mm": round(e["seat_depth_mm"], 4),
                      "seat_centre": [L, 0.0, round(e["seat_z"] - H / 2, 4)]})
        return ports


class PadScalesCAD(PadPlainCAD):
    """Overlapping scales: a sawtooth across the width cut into the contact face.

    Each scale rises over `scale_pitch_mm` along +X to a 0.4 x pitch step that faces distal, so
    the pad slides distally and grips proximally (snake ventral scales, anisotropic friction).
    The tooth crests stay on the contact plane, so the bounding box is the pad's.
    """

    def build(self, p: dict) -> Part:
        L, W, H = _dims(p)
        pitch = f(p, "scale_pitch_mm", 2.0)
        depth = min(0.4 * pitch, 0.25 * H)
        part = _pad_body(L, W, H, p, round_top=False)
        x0, x1 = -L / 2 + 2 * PIN_EDGE, L / 2 - 1.0
        n = int((x1 - x0) // pitch)
        if n < 1:
            return part
        with BuildPart() as cut:
            with BuildSketch(Plane.XZ):
                for k in range(n):
                    xa = x0 + k * pitch
                    # rising ramp from (xa, top - depth) to (xa + pitch, top), then the step down
                    Polygon((xa, H / 2 - depth), (xa + pitch, H / 2 + 0.01),
                            (xa + pitch, H / 2 + 1), (xa, H / 2 + 1), align=None)
            extrude(amount=W, both=True)
        # the ramp leaves the material under it: cut the wedge above the ramp
        return part - cut.part


class PadPocketCAD(PadPlainCAD):
    """A 12 x 12 x 4 mm taxel pocket in the contact face and a 2.5 mm cable channel to the
    proximal face (`mech_in`). The pad is at least 14.4 mm wide and 10 mm high so the pocket
    keeps 1.2 mm side walls and the cable channel clears the pin hole; `check()` says when."""

    @staticmethod
    def dims(p: dict) -> tuple[float, float, float]:
        L, W, H = _dims(p)
        return L, max(W, POCKET_MIN_W), max(H, POCKET_MIN_H)

    def build(self, p: dict) -> Part:
        L, W, H = self.dims(p)
        px, py, pz = (f(p, "pocket_x_mm", POCKET[0]), f(p, "pocket_y_mm", POCKET[1]),
                      f(p, "pocket_z_mm", POCKET[2]))
        part = _pad_body(L, W, H, p, round_top=False)
        cx = L / 2 - 1.5 - px / 2   # pocket against the distal end, 1.5 mm end wall
        with BuildPart() as cut:
            with Locations((cx, 0, H / 2 - pz / 2 + 0.005)):
                Box(px, py, pz + 0.01)
            zc = H / 2 - pz              # cable channel centre on the pocket floor
            run = cx - px / 2 + L / 2 + 0.5
            with Locations((-L / 2 + run / 2 - 0.5, W / 4, zc)):
                Cylinder(POCKET_CABLE_D / 2, run + 1, rotation=(0, 90, 0))
        return part - cut.part

    def check(self, p: dict) -> list[str]:
        L, W, H = _dims(p)
        out = []
        if W < POCKET_MIN_W or H < POCKET_MIN_H:
            out.append(f"pad_pocket: pad grown to {max(W, POCKET_MIN_W):.1f} x "
                       f"{max(H, POCKET_MIN_H):.1f} mm to hold the taxel pocket")
        # the pocket floor (4 mm under the contact face) stays above the pin hole (dorsal side)
        # at the 10 mm minimum height, so the length only needs the pocket and two end walls
        if L < POCKET[0] + 3.0:
            out.append(f"pad_pocket: length {L} mm below the {POCKET[0] + 3.0} mm the pocket "
                       f"needs")
        return out

    def channel_ports(self, p: dict) -> list[dict]:
        L, W, H = self.dims(p)
        ports = _ports(L, H, p)
        ports.append({"name": "cable_out", "kind": "taxel", "point": [0.0, W / 4, -POCKET[2]],
                      "dir": [-1.0, 0.0, 0.0], "diameter_mm": POCKET_CABLE_D})
        return ports


class PadBristleCAD(PadPlainCAD):
    """Pad base with a grid of cylindrical bristles on the contact face, printed bristles up.

    Base thickness max(height - bristle_h, 4 mm) so the pin hole keeps 0.8 mm walls; the
    bristles cover the face inside a 1 mm margin, from the second pin-edge distance on (the pin
    and channel region stays bare). Bounding box: length x width x (base + bristle_h).

    `rake_deg` (2026-10-21, docs/decisions/2026-10-21-pad_bristle-rake.md): the bristles lean
    with their tips toward the proximal end (-X) by `rake_deg` from the face normal (earthworm
    setae: a distal stroke glides, the proximal return stroke digs in). Each bristle is the
    `bristle_d_mm` circle swept along the lean, so every print layer (bristles up) is the same
    circle shifted by `layer x tan(rake)` and the tips stay flat at `bristle_h_mm`; the overhang
    is `rake_deg` from vertical, under the brick's 50 degrees. The roots move distally by
    `bristle_h_mm x tan(rake)` so the tips stay over the pad; where no row fits, the rake is
    reduced to fit (`check()`). `rake_deg` 0 builds the upright cylinders of before.
    """

    @staticmethod
    def dims(p: dict) -> tuple[float, float, float, float]:
        L, W, H = _dims(p)
        bh = f(p, "bristle_h_mm", 5.0)
        base = max(H - bh, 4.0)
        return L, W, base, bh

    @staticmethod
    def rake(p: dict) -> tuple[float, float]:
        """(asked rake, built rake) in degrees: the built rake keeps one row of tips over the
        pad inside the 0.5 mm end margins."""
        L, _, _ = _dims(p)
        bh, d = f(p, "bristle_h_mm", 5.0), f(p, "bristle_d_mm", 0.8)
        want = f(p, "rake_deg", 0.0)
        room = max(0.0, L - 1.0 - d)
        top = math.degrees(math.atan2(room, bh))
        return want, min(want, top)

    def build(self, p: dict) -> Part:
        L, W, base, bh = self.dims(p)
        d, pitch = f(p, "bristle_d_mm", 0.8), f(p, "bristle_pitch_mm", 2.0)
        pitch = max(pitch, d + 0.2)   # bristles never fuse into a wall
        body = _pad_body(L, W, base, {**p, "channel_mm": min(f(p, "channel_mm", 1.5), base - 2.4)},
                         round_top=False)
        _, rk = self.rake(p)
        off = bh * math.tan(math.radians(rk))        # tip behind the root along -X
        nx = max(1, int(max(0.0, L - 1.0 - d - off) // pitch) + 1) if rk > 0 else \
            max(1, int((L - 1.0 - d) // pitch) + 1)
        ny = max(1, int((W - 2.0 - d) // pitch) + 1)
        x0 = L / 2 - 0.5 - d / 2 - (nx - 1) * pitch
        y0 = -(ny - 1) * pitch / 2
        if rk <= 0:
            pts = [(x0 + i * pitch, y0 + j * pitch, base / 2 + bh / 2 - 0.05)
                   for i in range(nx) for j in range(ny)]
            with BuildPart() as br, Locations(*pts):
                Cylinder(d / 2, bh + 0.1)
        else:
            # the circle 0.05 mm into the base, swept along the lean, so the bristle crosses the
            # base top at its root position and its tip lies bh tan(rake) proximal of it
            z0, h = base / 2 - 0.05, bh + 0.05
            tn = math.tan(math.radians(rk))
            lean = (-tn, 0.0, 1.0)
            with BuildPart() as br:
                with BuildSketch(Plane.XY.offset(z0)), Locations(
                        *[(x0 + i * pitch + 0.05 * tn, y0 + j * pitch)
                          for i in range(nx) for j in range(ny)]):
                    Circle(d / 2)
                extrude(amount=h * math.hypot(*lean), dir=lean)
        part = body + br.part
        # centre the bounding box in Z like every other template
        return part.translate((0, 0, -bh / 2))

    def pin_holes(self, p: dict) -> dict:
        """As `PadPlainCAD.pin_holes`, the section being base plus bristles (bristle tips at
        z = 0)."""
        L, W, base, bh = self.dims(p)
        return {"pins": [[PIN_EDGE, -(base + bh) + PIN_EDGE]], "L": L, "W": W, "H": base + bh}

    def check(self, p: dict) -> list[str]:
        d, pitch = f(p, "bristle_d_mm", 0.8), f(p, "bristle_pitch_mm", 2.0)
        out = []
        if pitch < d + 0.2:
            out.append(f"pad_bristle: pitch {pitch} raised to {d + 0.2:.1f} mm (bristles touch)")
        want, rk = self.rake(p)
        c2 = math.cos(math.radians(rk)) ** 2      # a leaning bristle: longer, thinner across the lean
        if f(p, "bristle_h_mm", 5.0) / (d * c2) > 8:
            out.append("pad_bristle: bristle slenderness over 8, check at the Task 18 coupon")
        if rk < want - 1e-6:
            out.append(f"pad_bristle: rake_deg {want:g} reduced to fit, built {rk:.1f} (one row "
                       f"of tips over a {f(p, 'length_mm', 18.0):g} mm pad)")
        return out

    def channel_ports(self, p: dict) -> list[dict]:
        L, _, base, _bh = self.dims(p)
        return _ports(L, base, p)


SPINE_LAND_MM = 0.8           # TPU spine tip land along X (YAML min_feature_mm)
SPINE_ROOT_MM = 2.0           # TPU spine root along X before the overhang rule widens it
SPINE_GAP_MM = 0.4            # one line between neighbouring spines (rows and across)
SPINE_END_MM = 1.0            # distal row's root back from the distal face
SPINE_SIDE_MM = 1.0           # outer spines' faces in from the side faces
SPINE_OVERHANG_DEG = 45.0     # throat face from vertical, printed spines up
WIRE_D_MM = 0.8               # steel_insert: spring-steel wire
WIRE_PILOT_MM = 1.0           # printed pilot (TPU holes print about 0.2 mm small: press fit)
WIRE_PROUD_MM = 1.0           # wire beyond the TPU post tip (protrusion_mm is the wire tip)
WIRE_POST_MM = 3.0            # post section (Y) and least tip land (X) around the pilot
WIRE_DEPTH_MM = 2.0           # pilot into the pad body below the contact face


class PadMicrospineCAD(PadPlainCAD):
    """Microspine pad (caterpillar and cockroach leg spines, squirrel claw; Ervin 2025).

    A TPU 95A pad (`pad_plain` body, contact face edges kept sharp) with `rows` rows of
    `spines_per_row` spines across the width, rows `pitch_mm` apart along X, the distal row's
    root `SPINE_END_MM` from the distal face. Each spine is a blade `hinge_mm` thick across Y
    standing `protrusion_mm` over the contact face, its axis (root centre to tip centre) leaning
    `rake_deg` from the face normal toward the proximal end, so a cloth pulled distally out of
    the grip runs into the throats. The blade's own root is the individually compliant hinge of
    the source's carriers (a separate hinged carrier would need a slot printed over air).

    Printability (orientation `spines_up`, contact face up): the throat face (under the lean)
    stays at most `SPINE_OVERHANG_DEG` from vertical; above that rake the root widens along X
    (base b = max(SPINE_ROOT_MM, land + 2 h (tan rake - 1))) so the axis keeps `rake_deg` while
    the throat prints without support. The back face faces up. Spines that would fuse (across:
    spacing under `hinge_mm` + 0.4 mm; rows: fewer than 0.4 mm between neighbouring roots) or
    run off the proximal end are dropped or fused and `check()` says so.

    `hook: steel_insert`: the blade becomes a `WIRE_POST_MM` post with a 1.0 mm pilot along
    its axis, 2 mm into the body (0.8 mm over the tendon channel); a 0.8 mm spring-steel wire
    is pressed in after printing and stands `WIRE_PROUD_MM` beyond the post, so `protrusion_mm`
    is the wire tip (BOM `hardware()`). Hard hooks stay separate parts (kit rule); there is no
    printed second-material hook.

    Part frame of `base.py`, bounding box centred: length x width x (height + spine height),
    with the pad body flush with the last segment (the compiler passes its width and height) and
    the spines above the chain's flexion plane. Decision
    `docs/decisions/2026-10-19-pad_microspine-template.md`.
    """

    HOOKS = ("tpu95a", "steel_insert")

    def geometry(self, p: dict) -> dict:
        L, W, H = _dims(p)
        hook = str(p.get("hook") or "tpu95a")
        if hook not in self.HOOKS:
            raise ValueError(f"pad_microspine.hook={hook!r}: must be one of {self.HOOKS}")
        steel = hook == "steel_insert"
        h = f(p, "protrusion_mm", 3.0)
        r = math.radians(f(p, "rake_deg", 45.0))
        t = f(p, "hinge_mm", 1.2)
        land, root = SPINE_LAND_MM, SPINE_ROOT_MM
        hp = h                                  # printed spine height
        if steel:
            # 0.8 mm of TPU around the pilot measured normal to the leaning faces
            lean_o = min(r, math.radians(SPINE_OVERHANG_DEG))
            land = max(WIRE_POST_MM, 2 * (WIRE_PILOT_MM / 2 + 0.8) / math.cos(lean_o) + 0.1)
            t, root = max(t, WIRE_POST_MM), land
            hp = max(0.5, h - WIRE_PROUD_MM)
        tan_o = math.tan(math.radians(SPINE_OVERHANG_DEG))
        b = max(root, land + 2 * hp * (math.tan(r) - tan_o))
        tan_th = math.tan(r) - (b - land) / (2 * hp)   # throat lean, <= the overhang limit
        lean = hp * tan_th                               # throat foot to tip land, along -X
        msgs: list[str] = []
        # across the width
        n_want = int(p.get("spines_per_row", 5))
        room = W - 2 * SPINE_SIDE_MM - t
        n_fit = max(1, int(room // (t + SPINE_GAP_MM)) + 1) if room > 0 else 1
        n = min(n_want, n_fit)
        if n < n_want:
            msgs.append(f"pad_microspine: {n_want} spines of {t:.1f} mm do not fit across "
                        f"{W:.1f} mm; reduced to fit, built {n}")
        ys = [0.0] if n == 1 else [-room / 2 + k * room / (n - 1) for k in range(n)]
        # rows along X, distal row first
        rows_want = int(p.get("rows", 2))
        pitch = f(p, "pitch_mm", 5.0)
        xb0 = L / 2 - SPINE_END_MM
        rows = []
        for k in range(rows_want):
            xb = xb0 - k * pitch
            xa = xb - b
            if xa - lean < -L / 2 + 0.5:
                msgs.append(f"pad_microspine: row {k + 1} of {rows_want} runs off the proximal "
                            f"end of a {L:.0f} mm pad; reduced to fit, built {len(rows)}")
                break
            rows.append((xa, xb))
        if len(rows) > 1 and pitch < b + SPINE_GAP_MM:
            msgs.append(f"pad_microspine: rows {pitch:.1f} mm apart fuse (roots {b:.1f} mm), reduced to fit as merged blades; "
                        f"pitch_mm >= {b + SPINE_GAP_MM:.1f}")
        if hook == "steel_insert" and h - WIRE_PROUD_MM < 0.5:
            msgs.append(f"pad_microspine: steel post {hp:.1f} mm high (protrusion_mm "
                        f"{h:.1f} - {WIRE_PROUD_MM} mm of wire)")
        return {"L": L, "W": W, "H": H, "h": h, "hp": hp, "rake": r, "t": t, "land": land,
                "b": b, "throat_deg": math.degrees(math.atan(tan_th)), "lean": lean, "ys": ys,
                "rows": rows, "steel": steel, "messages": msgs}

    def _spine(self, g: dict, xa: float, xb: float) -> Part:
        H, hp, land, lean = g["H"], g["hp"], g["land"], g["lean"]
        xt = xa - lean
        z0, z1 = H / 2 - 0.01, H / 2 + hp
        with BuildPart() as bp:
            with BuildSketch(Plane.XZ):
                Polygon((xa, z0), (xb, z0), (xt + land, z1), (xt, z1), align=None)
            extrude(amount=g["t"] / 2, both=True)
        return bp.part

    def _pilots(self, g: dict, xa: float, xb: float, ys: list[float], p: dict) -> list[Part]:
        """Pilot holes along each post axis from above the tip to the depth in the body."""
        H, hp, r, land, lean = g["H"], g["hp"], g["rake"], g["land"], g["lean"]
        wall, ch = f(p, "wall_mm", 1.2), f(p, "channel_mm", 1.5)
        top = (xa - lean + land / 2, H / 2 + hp)
        out = []
        for y in ys:
            # the blind tendon channel runs at y = 0 from the proximal face to x = 0
            over_channel = abs(y) < ch / 2 + WIRE_PILOT_MM / 2 + 0.4 and (xa + xb) / 2 < 0.5
            depth = wall - 0.4 if over_channel else WIRE_DEPTH_MM
            length = (hp + depth) / math.cos(r) + 0.5
            ux, uz = math.sin(r), -math.cos(r)            # down the axis, toward +X
            cx = top[0] + ux * (length / 2 - 0.5)
            cz = top[1] + uz * (length / 2 - 0.5)
            out.append(Cylinder(WIRE_PILOT_MM / 2, length, rotation=(0, -math.degrees(r), 0))
                       .moved(Location((cx, y, cz))))
        return out

    def build(self, p: dict) -> Part:
        g = self.geometry(p)
        part = _pad_body(g["L"], g["W"], g["H"], p, round_top=False)
        spines, holes = [], []
        for xa, xb in g["rows"]:
            blade = self._spine(g, xa, xb)
            spines += [blade.moved(Location((0, y, 0))) for y in g["ys"]]
            if g["steel"]:
                holes += self._pilots(g, xa, xb, g["ys"], p)
        for s in spines:
            part = part + s
        for hole in holes:
            part = part - hole
        return part.translate((0, 0, -g["hp"] / 2))

    def check(self, p: dict) -> list[str]:
        return list(self.geometry(p)["messages"])

    def part_materials(self, p: dict) -> dict[str, str]:
        """The pad and its spines are TPU 95A whatever the hook (the brick has no material
        parameter; steel hooks are BOM items)."""
        return {"": "tpu95a"}

    def hardware(self, p: dict) -> list[dict]:
        """Steel wires for `hook: steel_insert` (BOM); none for TPU spines."""
        g = self.geometry(p)
        if not g["steel"]:
            return []
        length = (g["hp"] + WIRE_DEPTH_MM) / math.cos(g["rake"]) + WIRE_PROUD_MM
        length = math.ceil(length * 2) / 2
        return [{"part": "spine_wire", "material": f"spring_steel_{WIRE_D_MM}x{length:g}",
                 "qty": len(g["rows"]) * len(g["ys"]), "length_mm": length}]

    def pin_holes(self, p: dict) -> dict:
        """As `PadPlainCAD.pin_holes`: the pad body is the last segment's section, flush with
        its flexion face; the spines stand above z = 0."""
        L, W, H = _dims(p)
        return {"pins": [[PIN_EDGE, -H + PIN_EDGE]], "L": L, "W": W, "H": H}

    def channel_ports(self, p: dict) -> list[dict]:
        L, _, H = _dims(p)
        return _ports(L, H, p)


TREAD_LAND_MIN_MM = 0.8       # two 0.4 mm lines (YAML min_feature_mm)
TREAD_GROOVE_MIN_MM = 0.4     # one line; a narrower groove closes in TPU 95A
TREAD_ZONE_X0_MM = 2 * PIN_EDGE   # relief starts behind the pin zone (pin hole, channel)
TREAD_KNURL_HALF_DEG = 30.0   # knurl groove families at direction_deg +/- 30 deg (diamonds)
TREAD_FLOOR_MIN_MM = 1.8      # pad under the groove floor: four 0.2 mm solid layers + 1 mm


class PadTreadCAD(PadPlainCAD):
    """Tread pad: a TPU 95A pad (the `pad_plain` body, contact face edges kept sharp) whose
    contact face carries a relief cut as grooves (Suder 2021 knurled TPU inserts; frog toe-pad
    channels, primate friction ridges, shark riblets). Decision
    `docs/decisions/2026-10-20-pad_tread-template.md`.

    Relief zone: the whole width, from `TREAD_ZONE_X0_MM` (4.4 mm, the pin zone) behind the
    proximal face to the distal face, so every groove runs out at a side or the distal face
    and drains. Grooves are `relief_mm` deep with vertical walls and flat floors: printed with
    the contact face up (orientation `flat`) the floors are top surfaces and the walls
    perimeters, nothing overhangs, and the land area stays `contact_frac` at any load (a
    V-flank would make it load-dependent). Each pattern is set by `pitch_mm` P (land plus
    groove, normal to the grooves, or the hexagon centre spacing), `contact_frac` c, and
    rotated by `direction_deg` (from the finger's long axis X; 90 = across the stroke):

    - `ridge`: parallel lands along `direction_deg`, land width c P.
    - `knurl`: two groove families at `direction_deg` +/- 30 deg, land a P each, a = sqrt(c);
      diamond lands with their long axis along `direction_deg`.
    - `hex_channel`: hexagonal lands on a triangular lattice of spacing P with one channel
      family along `direction_deg`; across-flats a P, a = sqrt(c), channels (1 - a) P wide.

    Lands are at least `TREAD_LAND_MIN_MM` and grooves at least `TREAD_GROOVE_MIN_MM` wide; a
    `contact_frac` the pitch cannot hold is clamped and `check()` says "reduced to fit". The
    blind tendon channel stops 0.8 mm before the relief zone (as in `tip_nail_scoop`), so no
    groove reaches it. Bounding box: length x width x height of the last segment (the lands
    are flush with the chain's flexion face). Part lands cut by the zone border may be under
    0.8 mm; the slicer drops what it cannot print.
    """

    PATTERNS = ("knurl", "hex_channel", "ridge")

    def geometry(self, p: dict) -> dict:
        L, W, H = _dims(p)
        pattern = str(p.get("pattern") or "knurl")
        if pattern not in self.PATTERNS:
            raise ValueError(f"pad_tread.pattern={pattern!r}: must be one of {self.PATTERNS}")
        P = f(p, "pitch_mm", 2.4)
        d = f(p, "relief_mm", 0.8)
        c = f(p, "contact_frac", 0.6)
        th = f(p, "direction_deg", 90.0)
        msgs: list[str] = []
        two_d = pattern != "ridge"
        a_want = math.sqrt(c) if two_d else c          # land fraction per groove family
        lo, hi = TREAD_LAND_MIN_MM / P, 1.0 - TREAD_GROOVE_MIN_MM / P
        a = min(max(a_want, lo), hi) if lo <= hi else lo
        c_eff = a * a if two_d else a
        if abs(c_eff - c) > 1e-6:
            msgs.append(f"pad_tread: contact_frac {c:.2f} at pitch {P:.1f} mm needs lands under "
                        f"{TREAD_LAND_MIN_MM} or grooves under {TREAD_GROOVE_MIN_MM} mm; reduced "
                        f"to fit, built {c_eff:.2f}")
        zone = (-L / 2 + TREAD_ZONE_X0_MM, L / 2)
        if zone[1] - zone[0] < 2 * P:
            msgs.append(f"pad_tread: relief zone {zone[1] - zone[0]:.1f} mm holds under two "
                        f"pitches of {P:.1f} mm; pattern reduced to fit")
        if H - d < TREAD_FLOOR_MIN_MM:
            msgs.append(f"pad_tread: {H - d:.1f} mm of pad under the relief (needs "
                        f"{TREAD_FLOOR_MIN_MM} mm)")
        return {"L": L, "W": W, "H": H, "pattern": pattern, "P": P, "d": d, "a": a,
                "contact_frac": c_eff, "direction_deg": th, "land": a * P,
                "groove": (1 - a) * P, "zone": zone, "messages": msgs,
                "channel_depth": TREAD_ZONE_X0_MM - 0.8}

    @staticmethod
    def _strip_centres(g: dict, ang: float) -> list[tuple[float, float]]:
        """Groove centre points of one groove family along `ang` (deg); a land is centred on
        the zone centre."""
        (xa, xb), W, P = g["zone"], g["W"], g["P"]
        cx = (xa + xb) / 2
        nx, ny = -math.sin(math.radians(ang)), math.cos(math.radians(ang))
        k_max = int((math.hypot(xb - xa, W) / 2 + P) // P) + 1
        return [(cx + (k + 0.5) * P * nx, (k + 0.5) * P * ny) for k in range(-k_max, k_max)]

    @staticmethod
    def _hex_centres(g: dict) -> list[tuple[float, float]]:
        """Land centres: lattice vectors normal to the channel family along `direction_deg` and
        60 deg from it, a land on the zone centre."""
        (xa, xb), W, P = g["zone"], g["W"], g["P"]
        cx = (xa + xb) / 2
        phi = math.radians(g["direction_deg"]) + math.pi / 2
        e1 = (P * math.cos(phi), P * math.sin(phi))
        e2 = (P * math.cos(phi + math.pi / 3), P * math.sin(phi + math.pi / 3))
        n = int(math.hypot(xb - xa, W) / (P * math.sqrt(3) / 2)) + 2
        out = []
        for i in range(-n, n + 1):
            for j in range(-n, n + 1):
                x, y = cx + i * e1[0] + j * e2[0], i * e1[1] + j * e2[1]
                if xa - P <= x <= xb + P and -W / 2 - P <= y <= W / 2 + P:
                    out.append((x, y))
        return out

    def land_polygons(self, p: dict) -> list[list[tuple[float, float]]]:
        """Knurl diamonds or hexagons (part frame x, y; mm) that touch the relief zone."""
        g = self.geometry(p)
        (xa, xb), W, P, a = g["zone"], g["W"], g["P"], g["a"]
        cx = (xa + xb) / 2
        polys: list[list[tuple[float, float]]] = []
        if g["pattern"] == "hex_channel":
            r = a * P / math.sqrt(3)                  # across-flats a P -> circumradius
            phi = math.radians(g["direction_deg"]) + math.pi / 2
            for x, y in self._hex_centres(g):
                polys.append([(x + r * math.cos(phi + math.pi / 6 + k * math.pi / 3),
                               y + r * math.sin(phi + math.pi / 6 + k * math.pi / 3))
                              for k in range(6)])
        elif g["pattern"] == "knurl":
            a1 = math.radians(g["direction_deg"] + TREAD_KNURL_HALF_DEG)
            a2 = math.radians(g["direction_deg"] - TREAD_KNURL_HALF_DEG)
            n1, n2 = (-math.sin(a1), math.cos(a1)), (-math.sin(a2), math.cos(a2))
            det = n1[0] * n2[1] - n1[1] * n2[0]

            def pt(s1: float, s2: float) -> tuple[float, float]:
                return (cx + (s1 * n2[1] - s2 * n1[1]) / det, (n1[0] * s2 - n2[0] * s1) / det)

            k = int(math.hypot(xb - xa, W) / P) + 2
            h = a * P / 2
            for i in range(-k, k + 1):
                for j in range(-k, k + 1):
                    s1, s2 = i * P, j * P
                    q = [pt(s1 - h, s2 - h), pt(s1 + h, s2 - h), pt(s1 + h, s2 + h),
                         pt(s1 - h, s2 + h)]
                    xs, ys = [v[0] for v in q], [v[1] for v in q]
                    if max(xs) > xa and min(xs) < xb and max(ys) > -W / 2 and min(ys) < W / 2:
                        polys.append(q)
        return polys

    def relief(self, p: dict) -> Part:
        """The groove volume, subtracted from the pad: the relief zone minus the lands.

        Knurl and hex: the lands wholly inside the zone are holes of one face (no boolean per
        land, which took 11 s and 54 s at a 1.2 mm pitch on a 40 mm pad); the lands on the zone
        border are subtracted in one boolean. Ridge: groove strips intersected with the zone."""
        g = self.geometry(p)
        (xa, xb), W, H, d = g["zone"], g["W"], g["H"], g["d"]
        z = H / 2 - d
        x1, y1 = xb + 0.01, W / 2 + 0.01
        if g["pattern"] == "ridge":
            zl, zc = xb - xa + 0.02, (xa + xb) / 2 + 0.01
            diag = 2 * math.hypot(xb - xa, W) + 4 * g["P"]
            ang = g["direction_deg"]
            with BuildSketch(Plane.XY.offset(z)) as sk:
                with Locations(*self._strip_centres(g, ang)):
                    Rectangle(diag, g["groove"], rotation=ang)
                with Locations((zc, 0)):
                    Rectangle(zl, W + 0.02, mode=Mode.INTERSECT)
            face = sk.sketch
        else:
            inner, border = [], []
            for q in self.land_polygons(p):
                inside = all(xa + 0.02 < x < xb - 0.02 and abs(y) < W / 2 - 0.02 for x, y in q)
                (inner if inside else border).append(Wire.make_polygon([(x, y, z) for x, y in q]))
            outer = Wire.make_polygon([(xa, -y1, z), (x1, -y1, z), (x1, y1, z), (xa, y1, z)])
            face = Face(outer, inner)
            if border:
                face = face - Compound([Face(w) for w in border])
        return extrude(face, amount=d + 0.5)

    def build(self, p: dict) -> Part:
        g = self.geometry(p)
        body = _pad_body(g["L"], g["W"], g["H"], p, round_top=False,
                         channel_depth=g["channel_depth"])
        return body - self.relief(p)

    def check(self, p: dict) -> list[str]:
        return list(self.geometry(p)["messages"])

    def part_materials(self, p: dict) -> dict[str, str]:
        """TPU 95A only (the YAML `material` enum has one value)."""
        return {"": "tpu95a"}

    def on_land(self, p: dict, x: float, y: float) -> bool:
        """True where the contact face at (x, y) (part frame, mm) is a land, for the tips bench
        and coupon predictions; the pin zone before the relief is land."""
        g = self.geometry(p)
        (xa, xb), P, a = g["zone"], g["P"], g["a"]
        if x < xa:
            return True
        cx = (xa + xb) / 2

        def in_land(ang: float) -> bool:
            s = (x - cx) * -math.sin(math.radians(ang)) + y * math.cos(math.radians(ang))
            return abs((s + P / 2) % P - P / 2) <= a * P / 2

        if g["pattern"] == "ridge":
            return in_land(g["direction_deg"])
        if g["pattern"] == "knurl":
            return (in_land(g["direction_deg"] + TREAD_KNURL_HALF_DEG)
                    and in_land(g["direction_deg"] - TREAD_KNURL_HALF_DEG))
        best = min(self._hex_centres(g), key=lambda q: (q[0] - x) ** 2 + (q[1] - y) ** 2)
        dx, dy = x - best[0], y - best[1]
        phi = math.radians(g["direction_deg"]) + math.pi / 2
        return all(abs(dx * math.cos(phi + k * math.pi / 3) + dy * math.sin(phi + k * math.pi / 3))
                   <= a * P / 2 + 1e-9 for k in range(3))

    def channel_ports(self, p: dict) -> list[dict]:
        g = self.geometry(p)
        return _ports(g["L"], g["H"], p, blind=g["channel_depth"])


# pad_miura (2026-10-21, docs/decisions/2026-10-21-pad_miura-template.md)
MIURA_COLS = 2                # one zigzag crease on the mid-plane: the smallest true Miura strip
MIURA_ROWS_MIN = 2            # fewer rows do not fold as a Miura face (promotion entry)
MIURA_ROWS_MAX = 4            # more are reduced to fit: the part count (1 + 2 rows)
MIURA_MOUNT_MM = 4.0          # mount block before the first crease: pin hole edge 3.2 + 0.8 wall
MIURA_PED_MIN_MM = 1.6        # least TPU pedestal under the hinge sheet
MIURA_PANEL_END_MIN_MM = 1.6  # least panel edge (the narrow end at the zigzag), four lines
MIURA_KEY_X_MM = 1.2          # TPU key through each panel (three lines along X)
MIURA_KEY_X_MIN_MM = 0.8      # a panel short along X narrows its key down to this (two lines)
MIURA_KEY_Y_MM = 3.2          # key length across; shortened to fit a narrow panel
MIURA_KEY_Y_MIN_MM = 1.6      # under it the panel has no key (check())
MIURA_KEY_WALL_MM = 1.2       # panel wall round the key slot, three lines (2026-10-21 addendum)
MIURA_KEY_WALL_MIN_MM = 1.0   # the X walls of a panel short along X, before the key narrows
MIURA_RIDGE_W_MM = 1.2        # relief ridges: three lines wide, across the finger (along Y)
MIURA_RIDGE_LEN_MIN_MM = 1.2  # a shorter ridge piece is left out (no stubs)
MIURA_BLUNT_MM = 1.2          # chord cut across each acute panel corner (no wedge thinner than this)
MIURA_RIDGE_PITCH_MM = 2.0
MIURA_RIDGE_INSET_MM = 0.4    # ridges stop this far inside the panel edges


def miura_rows(p: dict) -> dict:
    """Row layout of a `pad_miura` face from its parameters, without CAD: the row pitch along
    the finger (`panel_mm` sin `acute_deg`), the zigzag amplitude across (`panel_mm` cos
    `acute_deg`), the rows that fit behind the mount block and the rows built (at most
    `MIURA_ROWS_MAX`). Read by `effective.parts_of` (1 + 2 rows parts)."""
    L = f(p, "length_mm", 36.0)
    a, gam, g = f(p, "panel_mm", 12.0), f(p, "acute_deg", 40.0), f(p, "hinge_mm", 1.2)
    pitch = a * math.sin(math.radians(gam))
    fit = int((L - MIURA_MOUNT_MM - g / 2) // pitch + 1e-9) if pitch > 0 else 0
    return {"pitch": pitch, "amp": a * math.cos(math.radians(gam)), "fit": fit,
            "rows": max(0, min(fit, MIURA_ROWS_MAX))}


class PadMiuraCAD(PadPlainCAD):
    """Miura-ori panel face (Alebooyeh 2026: PLA panels on TPU hinges picking microfibre).

    Rigid panels (`material`, PLA or PETG) on a TPU 95A body, mounted as `pad_plain` on the last
    segment's section (pin2 hole 2.2 mm from the proximal and dorsal faces, the blind tendon
    channel). Separate parts, no printed bond (kit rule, repairability; the promotion's bonded
    two-material print is not taken): the TPU part (suffix "", `f<i>_tip`) and 2 x rows panels
    (`panel<row><col>`), pressed on, all printed flat (contact face up) on the H2D, panels on
    the hard nozzle, the TPU part on the TPU nozzle.

    Face (+Z up, X distal): a mount block of full section height, then `rows` rows along X of
    two panels across; the straight creases run across the finger at the row boundaries, one
    zigzag crease runs along the finger on the mid-plane. A row is `panel_mm` sin `acute_deg`
    long; the zigzag segment of each row is `panel_mm` long at `acute_deg` to the straight
    creases, alternating, so its amplitude across is `panel_mm` cos `acute_deg`. Panels are
    the Miura cells clipped by the section's sides (right trapezoids, the acute corner at the
    zigzag cut by a 1.2 mm flat), `hinge_mm` apart at every crease. Rows: as many as fit behind
    the 4 mm mount block, at most four (more: reduced to fit, the mount block takes the rest);
    fewer than two is invalid.

    Stack under the contact plane: relief ridges (`relief_mm`, 1.2 mm wide, 2 mm pitch, across
    the finger, square-ended), the panel plate (`panel_t_mm`), the TPU hinge sheet
    (`hinge_t_mm`), continuous over the face and exposed only in the crease gaps, and under it one TPU pedestal per panel,
    split along the same creases down to the dorsal face. Each panel sits on a TPU key (1.2 x up
    to 3.2 mm, narrower along X on a short panel) that stands on the sheet and passes through
    the panel's slot with 1.2 mm of panel wall round it (1.0 mm along X on a short panel),
    flush with its plate top: a line-to-line press fit (TPU prints oversize), as the nail tang of
    `tip_nail_scoop`.

    Rest fold: flat as printed, held by the sheet; each straight crease folds concave (the face
    wrapping a pipe) until the panel edges meet and convex (the face pressed into a bowl, or
    the pinch load bending the tip back) until the pedestal feet meet: two stops set by
    `hinge_mm` and the stack (`geometry()["stop_concave_deg"]`, `["stop_convex_deg"]`).
    """

    MATERIALS = ("pla", "petg")

    def _material(self, p: dict) -> str:
        m = str(p.get("material") or "pla")
        if m not in self.MATERIALS:
            raise ValueError(f"pad_miura: panel material {m!r} must be one of {self.MATERIALS} "
                             f"(the hinge body is always tpu95a)")
        return m

    def need_width(self, p: dict) -> float:
        """Least pad width (mm) that holds two panel columns: every panel end at least
        MIURA_PANEL_END_MIN_MM beside the zigzag and every key with its walls; 0.25 mm steps."""
        r = miura_rows(p)
        g, gam = f(p, "hinge_mm", 1.2), f(p, "acute_deg", 40.0)
        w = r["amp"] + 2 * (MIURA_PANEL_END_MIN_MM + g / 2 / math.sin(math.radians(gam)))
        for _ in range(200):
            msgs = self._layout(p, w)["messages"]
            if not [m for m in msgs if "narrows to" in m or "no room for" in m]:
                return w
            w += 0.25
        return w

    def geometry(self, p: dict) -> dict:
        """Face layout on the section the compiler passes; a section narrower than
        `need_width` is widened (pad grown to fit, as `pad_pocket`), centred on the finger."""
        W0 = f(p, "width_mm", 16.0)
        need = self.need_width(p) if miura_rows(p)["rows"] else W0
        if need <= W0 + 1e-9:
            return self._layout(p, W0)
        g = self._layout(p, need)
        g["messages"].append(f"pad_miura: pad grown to {need:.2f} mm across (from {W0:g} mm) to "
                             f"hold two panel columns and their keys (zigzag amplitude "
                             f"{g['amp']:.1f} mm)")
        return g

    def _layout(self, p: dict, W: float) -> dict:
        L, H = f(p, "length_mm", 36.0), f(p, "height_mm", 10.0)
        tp, g, th = f(p, "panel_t_mm", 2.4), f(p, "hinge_mm", 1.2), f(p, "hinge_t_mm", 0.6)
        rel = f(p, "relief_mm", 0.4)
        r = miura_rows(p)
        pitch, amp, rows = r["pitch"], r["amp"], r["rows"]
        msgs: list[str] = []
        if r["fit"] < MIURA_ROWS_MIN:
            msgs.append(f"pad_miura: {r['fit']} panel row(s) of {pitch:.1f} mm fit in length_mm "
                        f"{L:g} behind the {MIURA_MOUNT_MM:g} mm mount block (panel_mm {f(p, 'panel_mm', 12.0):g}, "
                        f"acute_deg {f(p, 'acute_deg', 40.0):g}); needs {MIURA_ROWS_MIN}")
        elif r["fit"] > MIURA_ROWS_MAX:
            msgs.append(f"pad_miura: {r['fit']} rows fit; reduced to fit, built {MIURA_ROWS_MAX} "
                        f"(mount block {L - MIURA_ROWS_MAX * pitch:.1f} mm)")
        mount = L - rows * pitch
        xc = [-L / 2 + mount + i * pitch for i in range(rows + 1)]
        yz = [amp / 2 if i % 2 == 0 else -amp / 2 for i in range(rows + 1)]
        zp1 = H / 2 - rel               # panel plate top
        zs1 = zp1 - tp                  # sheet top = panel underside
        zs0 = zs1 - th                  # sheet underside = pedestal tops
        ped = zs0 + H / 2
        if ped < MIURA_PED_MIN_MM:
            msgs.append(f"pad_miura: {ped:.1f} mm of TPU pedestal under the hinge sheet in a "
                        f"{H:g} mm section (relief + panel_t + hinge_t = {rel + tp + th:.1f} mm; "
                        f"needs {MIURA_PED_MIN_MM} mm)")
        zm = (zs0 + zs1) / 2
        e_top, e_bot = zp1 - zm, zm + H / 2
        g_out = {"L": L, "W": W, "H": H, "rows": rows, "fit": r["fit"], "pitch": pitch,
                 "amp": amp, "mount": mount, "xc": xc, "yz": yz, "g": g, "tp": tp, "th": th,
                 "rel": rel, "zp1": zp1, "zs1": zs1, "zs0": zs0, "ped": ped,
                 "stop_concave_deg": math.degrees(2 * math.atan2(g / 2, max(e_top, 1e-6))),
                 "stop_convex_deg": math.degrees(2 * math.atan2(g / 2, max(e_bot, 1e-6))),
                 "channel_depth": max(1.0, mount - g / 2 - 0.8), "messages": msgs}
        panels, keys = {}, {}
        for i in range(rows):
            for j in range(MIURA_COLS):
                q = self._panel(g_out, i, j, 0.0)
                ends = self._ends(q)
                q = _blunt(q, MIURA_BLUNT_MM)
                panels[f"panel{i}{j}"] = q
                if min(ends) < MIURA_PANEL_END_MIN_MM - 1e-9:
                    msgs.append(f"pad_miura: panel {i}{j} narrows to {min(ends):.1f} mm at the zigzag "
                                f"(amplitude {amp:.1f} mm in a {W:g} mm section; needs "
                                f"{MIURA_PANEL_END_MIN_MM} mm): lower panel_mm or raise acute_deg")
                    continue
                k = self._key(q)
                if k is None:
                    msgs.append(f"pad_miura: panel {i}{j} has no room for its {MIURA_KEY_X_MIN_MM} x "
                                f"{MIURA_KEY_Y_MIN_MM} mm key with {MIURA_KEY_WALL_MIN_MM} mm walls "
                                f"along and {MIURA_KEY_WALL_MM} mm across")
                else:
                    keys[f"panel{i}{j}"] = k
        g_out["panels"], g_out["keys"] = panels, keys
        if panels:
            areas = [_poly_area(q) for q in panels.values()]
            g_out["panel_area_mm2"] = sum(areas)
        return g_out

    @staticmethod
    def _panel(g: dict, i: int, j: int, inset: float) -> list[tuple[float, float]]:
        """Footprint of panel (row i, column j: 0 on -Y, 1 on +Y), shrunk by `inset` on every
        edge beyond the half-gap at the creases; a right trapezoid, counter-clockwise."""
        xc, yz, L, W, hg = g["xc"], g["yz"], g["L"], g["W"], g["g"] / 2
        last = i == g["rows"] - 1
        xp = xc[i] + hg + inset
        xd = (L / 2 if last else xc[i + 1] - hg) - inset
        s = (yz[i + 1] - yz[i]) / (xc[i + 1] - xc[i])
        off = (hg + inset) * math.sqrt(1 + s * s)

        def zz(x: float) -> float:
            return yz[i] + s * (x - xc[i])

        if j == 0:
            return [(xp, -W / 2 + inset), (xd, -W / 2 + inset), (xd, zz(xd) - off), (xp, zz(xp) - off)]
        return [(xp, zz(xp) + off), (xd, zz(xd) + off), (xd, W / 2 - inset), (xp, W / 2 - inset)]

    @staticmethod
    def _ends(q: list[tuple[float, float]]) -> tuple[float, float]:
        """Lengths of the two straight-crease edges (x = const) of a panel footprint."""
        return abs(q[3][1] - q[0][1]), abs(q[2][1] - q[1][1])

    @staticmethod
    def _key(q: list[tuple[float, float]]) -> tuple | None:
        """Key rectangle (x centre, y centre, length across, width along X) in the panel
        footprint `q`, or None. Centred between the panel's straight creases with
        MIURA_KEY_WALL_MM of wall along X; a panel too short for that keeps
        MIURA_KEY_WALL_MIN_MM and narrows the key down to MIURA_KEY_X_MIN_MM. Across, it sits
        where the footprint inset by MIURA_KEY_WALL_MM (perpendicular to every edge, the
        blunted corners included) is widest over the key's run, shortened to fit down to
        MIURA_KEY_Y_MIN_MM."""
        xp, xd = min(x for x, _ in q), max(x for x, _ in q)
        room = xd - xp
        wx = min(MIURA_KEY_WALL_MM, (room - MIURA_KEY_X_MM) / 2)
        kx = MIURA_KEY_X_MM
        if wx < MIURA_KEY_WALL_MIN_MM - 1e-9:
            wx, kx = MIURA_KEY_WALL_MIN_MM, room - 2 * MIURA_KEY_WALL_MIN_MM
        if kx < MIURA_KEY_X_MIN_MM - 1e-9:
            return None
        xk = (xp + xd) / 2
        qi = _offset(q, lambda a, b: wx if abs(a[0] - b[0]) < 1e-9 else MIURA_KEY_WALL_MM)
        if qi is None:
            return None
        s0, s1 = _span(qi, xk - kx / 2), _span(qi, xk + kx / 2)
        if s0 is None or s1 is None:
            return None
        lo, hi = max(s0[0], s1[0]), min(s0[1], s1[1])
        ky = min(MIURA_KEY_Y_MM, hi - lo)
        if ky < MIURA_KEY_Y_MIN_MM - 1e-9:
            return None
        return xk, (lo + hi) / 2, ky, kx

    def ridges(self, g: dict, name: str) -> list[tuple[float, float, float]]:
        """Relief ridges of one panel as (x centre, y start, y end): MIURA_RIDGE_W_MM wide at
        MIURA_RIDGE_PITCH_MM along X, one on the key's centre line, square-ended inside the
        footprint inset by MIURA_RIDGE_INSET_MM; the centre ridge stops MIURA_RIDGE_INSET_MM
        short of the key slot; pieces under MIURA_RIDGE_LEN_MIN_MM are left out."""
        q = g["panels"][name]
        qi = _offset(q, lambda a, b: MIURA_RIDGE_INSET_MM)
        if qi is None or g["rel"] <= 0:
            return []
        xa, xb = min(x for x, _ in qi), max(x for x, _ in qi)
        key = g["keys"].get(name)
        xm = key[0] if key else (xa + xb) / 2
        hw = MIURA_RIDGE_W_MM / 2
        n = int(((xb - xa) / 2 - hw) // MIURA_RIDGE_PITCH_MM + 1e-9) if xb - xa >= 2 * hw else -1
        out = []
        for k in range(-n, n + 1):
            x = xm + k * MIURA_RIDGE_PITCH_MM
            if x - hw < xa - 1e-9 or x + hw > xb + 1e-9:
                continue
            s0, s1 = _span(qi, x - hw), _span(qi, x + hw)
            if s0 is None or s1 is None:
                continue
            segs = [(max(s0[0], s1[0]), min(s0[1], s1[1]))]
            if key and k == 0:
                c0 = key[1] - key[2] / 2 - MIURA_RIDGE_INSET_MM
                c1 = key[1] + key[2] / 2 + MIURA_RIDGE_INSET_MM
                segs = [(segs[0][0], min(segs[0][1], c0)), (max(segs[0][0], c1), segs[0][1])]
            out += [(x, a, b) for a, b in segs if b - a >= MIURA_RIDGE_LEN_MIN_MM - 1e-9]
        return out

    def check(self, p: dict) -> list[str]:
        return list(self.geometry(p)["messages"])

    def body(self, p: dict, g: dict | None = None) -> Part:
        """The TPU part: mount block, hinge sheet, pedestals, keys, pin hole, tendon channel."""
        g = g or self.geometry(p)
        L, W, H, hg = g["L"], g["W"], g["H"], g["g"] / 2
        x_m = g["xc"][0] - hg if g["rows"] else L / 2          # mount block distal face
        wall, ch = f(p, "wall_mm", 1.2), f(p, "channel_mm", 1.5)
        with BuildPart() as bp:
            with Locations(((-L / 2 + x_m) / 2, 0, 0)):
                Box(x_m + L / 2, W, H)
            if g["rows"]:
                x0 = x_m - 0.01
                with Locations(((x0 + L / 2) / 2, 0, (g["zs0"] + g["zs1"]) / 2)):
                    Box(L / 2 - x0, W, g["th"])
                for q in g["panels"].values():
                    with BuildSketch(Plane.XY.offset(-H / 2)):
                        Polygon(*q, align=None)
                    extrude(amount=g["ped"] + 0.01)
                for xk, yk, ky, kx in g["keys"].values():
                    zk0, zk1 = g["zs1"] - 0.01, g["zp1"]
                    with Locations((xk, yk, (zk0 + zk1) / 2)):
                        Box(kx, ky, zk1 - zk0)
            with Locations((-L / 2 + PIN_EDGE, 0, -H / 2 + PIN_EDGE)):
                Cylinder(PIN_R, W + 2, rotation=(90, 0, 0), mode=Mode.SUBTRACT)
            d = g["channel_depth"]
            with Locations((-L / 2 + d / 2 - 0.5, 0, H / 2 - wall - ch / 2)):
                Cylinder(ch / 2, d + 1, rotation=(0, 90, 0), mode=Mode.SUBTRACT)
        return bp.part

    def panel(self, p: dict, name: str, g: dict | None = None) -> Part:
        """One panel: plate, relief ridges, the key slot through both."""
        g = g or self.geometry(p)
        q = g["panels"][name]
        with BuildPart() as bp:
            with BuildSketch(Plane.XY.offset(g["zs1"])):
                Polygon(*q, align=None)
            extrude(amount=g["tp"])
            rs = self.ridges(g, name)
            if rs:
                with BuildSketch(Plane.XY.offset(g["zp1"] - 0.01)) as sk:
                    for x, y0, y1 in rs:
                        with Locations((x, (y0 + y1) / 2)):
                            Rectangle(MIURA_RIDGE_W_MM, y1 - y0)
                extrude(sk.sketch, amount=g["rel"] + 0.01)
            if name in g["keys"]:
                xk, yk, ky, kx = g["keys"][name]
                with Locations((xk, yk, g["zs1"] + (g["tp"] + g["rel"]) / 2)):
                    Box(kx, ky, g["tp"] + g["rel"] + 1.0, mode=Mode.SUBTRACT)
        return bp.part

    def parts(self, p: dict) -> list[tuple[str, Part]]:
        self._material(p)
        g = self.geometry(p)
        return [("", self.body(p, g))] + [(n, self.panel(p, n, g)) for n in g["panels"]]

    def part_materials(self, p: dict) -> dict[str, str]:
        m = self._material(p)
        return {"": "tpu95a", **{f"panel{i}{j}": m for i in range(miura_rows(p)["rows"])
                                 for j in range(MIURA_COLS)}}

    def part_orientations(self, p: dict) -> dict[str, str]:
        return {"": "flat", **{f"panel{i}{j}": "flat" for i in range(miura_rows(p)["rows"])
                               for j in range(MIURA_COLS)}}

    def build(self, p: dict) -> Part:
        return compound([pt for _, pt in self.parts(p)])

    def pin_holes(self, p: dict) -> dict:
        g = self.geometry(p)
        return {"pins": [[PIN_EDGE, -g["H"] + PIN_EDGE]], "L": g["L"], "W": g["W"], "H": g["H"]}

    def channel_ports(self, p: dict) -> list[dict]:
        g = self.geometry(p)
        return _ports(g["L"], g["H"], p, blind=g["channel_depth"])


def _span(q: list[tuple[float, float]], x: float) -> tuple[float, float] | None:
    """(least, greatest) y of the convex polygon `q` on the line at `x`, or None off it."""
    ys = []
    for k in range(len(q)):
        (x0, y0), (x1, y1) = q[k], q[(k + 1) % len(q)]
        if abs(x1 - x0) < 1e-9:
            if abs(x - x0) < 1e-9:
                ys += [y0, y1]
        elif min(x0, x1) - 1e-9 <= x <= max(x0, x1) + 1e-9:
            t = min(1.0, max(0.0, (x - x0) / (x1 - x0)))
            ys.append(y0 + (y1 - y0) * t)
    return (min(ys), max(ys)) if ys else None


def _offset(q: list[tuple[float, float]], d) -> list[tuple[float, float]] | None:
    """Convex counter-clockwise polygon `q` with every edge (a, b) moved inward by d(a, b)
    (the intersection of the moved half-planes, so short edges may vanish); None when empty."""
    n = len(q)
    out = list(q)
    for k in range(n):
        (x0, y0), (x1, y1) = q[k], q[(k + 1) % n]
        ln = math.hypot(x1 - x0, y1 - y0)
        nx, ny = -(y1 - y0) / ln, (x1 - x0) / ln            # inward (left) normal
        c = nx * x0 + ny * y0 + d(q[k], q[(k + 1) % n])
        clipped = []
        for m in range(len(out)):
            pa, pb = out[m], out[(m + 1) % len(out)]
            sa, sb = nx * pa[0] + ny * pa[1] - c, nx * pb[0] + ny * pb[1] - c
            if sa >= 0:
                clipped.append(pa)
            if (sa >= 0) != (sb >= 0):
                t = sa / (sa - sb)
                clipped.append((pa[0] + t * (pb[0] - pa[0]), pa[1] + t * (pb[1] - pa[1])))
        out = clipped
        if len(out) < 3:
            return None
    return out if _poly_area(out) > 1e-6 else None


def _blunt(q: list[tuple[float, float]], chord: float) -> list[tuple[float, float]]:
    """Polygon `q` with every corner under 89 degrees cut by a flat `chord` mm long, square to
    its bisector (the acute panel corner at the zigzag: no knife edge for the walls)."""
    out = []
    n = len(q)
    for k in range(n):
        v, a, b = q[k], q[k - 1], q[(k + 1) % n]
        u1 = (a[0] - v[0], a[1] - v[1])
        u2 = (b[0] - v[0], b[1] - v[1])
        l1, l2 = math.hypot(*u1), math.hypot(*u2)
        ang = math.acos(max(-1.0, min(1.0, (u1[0] * u2[0] + u1[1] * u2[1]) / (l1 * l2))))
        if ang < math.radians(89.0):
            t = min(chord / 2 / math.sin(ang / 2), 0.45 * l1, 0.45 * l2)
            out += [(v[0] + t * u1[0] / l1, v[1] + t * u1[1] / l1),
                    (v[0] + t * u2[0] / l2, v[1] + t * u2[1] / l2)]
        else:
            out.append(v)
    return out


def _poly_area(q: list[tuple[float, float]]) -> float:
    return abs(sum(q[k][0] * q[(k + 1) % len(q)][1] - q[(k + 1) % len(q)][0] * q[k][1]
                   for k in range(len(q)))) / 2


CORE_BASE_MM = 2 * PIN_EDGE   # dorsal base holding the pin hole (0.8 mm walls round it)
CORE_MIN_MM = 2.0             # least core height; below it the pad is built solid
CORE_GAP_MIN_MM = 0.8         # least open gap between core walls (perpendicular to them)
CORE_LEAN_DEG = 45.0          # lamella lean from the face normal (target; less where it does not fit)
CORE_LEAN_MIN_DEG = 10.0      # under it the lamellae are posts: the core is reported reduced
CORE_RIB_LEAN_DEG = 35.0      # auxetic rib: lean of each half of the chevron (target)
CORE_RIB_LEAN_MIN_DEG = 15.0  # under it the ribs are nearly posts: reported reduced to fit
CORE_RIB_RUN_MIN_MM = 1.5     # least height of one straight run of a zigzag rib
CORE_LAMELLA_MAX_MM = 6.0     # lamella core height cap; a taller section thickens the base


class PadCoreCAD(PadPlainCAD):
    """Pad with a printed compliant core between a dorsal base and a solid contact skin
    (`pad_plain` split, docs/decisions/2026-10-20-pad_plain-split.md; lamella and auxetic_rib
    redrawn 2026-10-20, docs/decisions/2026-10-20-tip-template-fixes.md).

    The section is a side profile (XZ) extruded over the width: a base `CORE_BASE_MM` thick
    holding the pin hole, a skin `skin_mm` thick under the contact face, and between them the
    core, `core`:

    - `lamella`: sheets `wall_mm` thick leaning `CORE_LEAN_DEG` toward the distal end, at a pitch
      of at least `cell_mm` across the whole pad. The first sheet starts at the proximal end of
      the base, the last ends at the distal end of the skin: the outermost sheets are the end
      walls, so no upright member joins the base to the skin and every load path bends a sheet
      (InstaGrasp spring lamellae). The skin overhangs the open notch at the proximal end, the
      base the one at the distal end. The core is at most `CORE_LAMELLA_MAX_MM` high (a taller
      section thickens the base): 14 mm sheets would carry 0.3 N/mm together.
    - `auxetic_rib`: zigzag ribs `wall_mm` thick, straight runs meeting at kinks (one kink at
      mid-height on a low core, more on a tall one, runs at least `CORE_RIB_RUN_MIN_MM` high),
      neighbouring ribs mirrored, so the cells alternate between re-entrant bow-ties and
      hexagons (Tawk 2022 auxetic liner). Under a press each rib folds at its kinks (bending),
      the bow-tie cells close and the core narrows. The outermost ribs sit at the pad ends with
      their kinks inward (no end wall). Each run leans up to `CORE_RIB_LEAN_DEG`, less where
      the bow-tie waist would close under `CORE_GAP_MIN_MM`.
    - `buckling_post`: upright posts `wall_mm` thick at `cell_mm` pitch between end walls
      `wall_mm` thick; stiff until they buckle, then soft, which caps the contact pressure
      (buckling-gated TPU posts).

    Printed on its side (orientation `edge_flat`, Y up) the whole part is the profile stacked
    in layers: no bridge and no overhang, and the core cells are open at both side faces. No
    tendon channel (the core leaves no room for it; `channel_ports()` is empty, as for
    `tip_bistable`). Bounding box: length x width x height of the last segment.
    """

    CORES = ("lamella", "auxetic_rib", "buckling_post")

    def geometry(self, p: dict) -> dict:
        L, W, H = _dims(p)
        core = str(p.get("core") or "lamella")
        if core not in self.CORES:
            raise ValueError(f"pad_core.core={core!r}: must be one of {self.CORES}")
        t, cell, skin = f(p, "wall_mm", 0.8), f(p, "cell_mm", 3.0), f(p, "skin_mm", 1.2)
        msgs: list[str] = []
        zb, zs = -H / 2 + CORE_BASE_MM, H / 2 - skin
        if core == "lamella":   # longer sheets only get floppier (0.3 N/mm at 14 mm): cap them
            zb = max(zb, zs - CORE_LAMELLA_MAX_MM)
        xa, xb = -L / 2 + t, L / 2 - t
        hc = zs - zb
        g = {"L": L, "W": W, "H": H, "core": core, "t": t, "cell": cell, "skin": skin,
             "zb": zb, "zs": zs, "hc": hc, "xa": xa, "xb": xb, "n": 0, "solid": True,
             "members": [], "lean_deg": 0.0, "kink_mm": 0.0, "pitch": cell, "messages": msgs}
        if hc < CORE_MIN_MM or xb - xa < cell:
            msgs.append(f"pad_core: core {max(hc, 0):.1f} x {max(xb - xa, 0):.1f} mm under the "
                        f"{CORE_MIN_MM} x {cell:.1f} mm a cell needs; reduced to fit, built solid")
            return g
        if core == "lamella":
            return self._lamella(g)
        if core == "auxetic_rib":
            return self._auxetic(g)
        if cell - t < CORE_GAP_MIN_MM:
            msgs.append(f"pad_core: cell {cell:.1f} mm with {t:.1f} mm walls leaves gaps under "
                        f"{CORE_GAP_MIN_MM} mm; reduced to fit, cell {t + CORE_GAP_MIN_MM:.1f} mm")
            g["cell"] = g["pitch"] = cell = t + CORE_GAP_MIN_MM
        g["n"] = max(0, int((xb - xa) // cell))
        g["solid"] = g["n"] < 1
        return g

    @staticmethod
    def _lamella(g: dict) -> dict:
        """Sheets across the whole pad: base centres `members`, `lean_deg`, `pitch`."""
        L, t, cell, hc, msgs = g["L"], g["t"], g["cell"], g["hc"], g["messages"]

        def fit(a: float) -> tuple[float, int]:
            """Pitch and gap count at lean `a` (rad): base centres from -L/2 + w/2 to
            L/2 - w/2 - hc tan a; perpendicular gap pitch cos a - t >= CORE_GAP_MIN_MM."""
            w = t / math.cos(a)
            span = L - w - hc * math.tan(a)
            pmin = max(cell, (t + CORE_GAP_MIN_MM) / math.cos(a))
            m = int(span // pmin) if span > 0 else 0
            return (span / m if m else pmin), m

        a = math.radians(CORE_LEAN_DEG)
        if (t + CORE_GAP_MIN_MM) / math.cos(a) > cell:
            msgs.append(f"pad_core: cell {cell:.1f} mm with {t:.1f} mm sheets at {CORE_LEAN_DEG:g} deg "
                        f"leaves gaps under {CORE_GAP_MIN_MM} mm; reduced to fit, pitch "
                        f"{(t + CORE_GAP_MIN_MM) / math.cos(a):.1f} mm or more")
        pitch, m = fit(a)
        if m < 2:   # fewer than three sheets: lean less until three fit
            lo, hi = 0.0, a
            for _ in range(50):
                mid = (lo + hi) / 2
                lo, hi = (mid, hi) if fit(mid)[1] >= 2 else (lo, mid)
            a = lo
            pitch, m = fit(a)
            if m < 2 or math.degrees(a) < CORE_LEAN_MIN_DEG:
                msgs.append(f"pad_core: lamella core {hc:.1f} mm high on a {L:.1f} mm pad leaves "
                            f"no room for three sheets leaning {CORE_LEAN_MIN_DEG:g} deg or more; "
                            f"reduced to fit, built solid")
                return g
            msgs.append(f"pad_core: lamella lean reduced to fit, {math.degrees(a):.1f} deg (target "
                        f"{CORE_LEAN_DEG:g}) so three sheets span the {L:.1f} mm pad over a "
                        f"{hc:.1f} mm core")
        w = t / math.cos(a)
        x0 = -L / 2 + w / 2
        g.update(members=[x0 + k * pitch for k in range(m + 1)], lean_deg=math.degrees(a),
                 pitch=pitch, n=m, solid=False, w=w)
        return g

    @staticmethod
    def _auxetic(g: dict) -> dict:
        """Zigzag ribs across the whole pad: base centres `members` (an even count, so the kinks
        alternate and the outermost point inward), `segments` straight runs per rib (even: the
        rib ends where it starts), kink offset `kink_mm`, `lean_deg` of every run."""
        L, t, cell, hc, msgs = g["L"], g["t"], g["cell"], g["hc"], g["messages"]

        def width(r: float, hs: float) -> float:       # rib width along X, runs hs high
            return t * math.hypot(r, hs) / hs

        def waist(r: float, hs: float, m: int) -> float:   # bow-tie gap, vertex to vertex
            return (L - width(r, hs)) / m - width(r, hs) - 2 * r

        if cell - t < CORE_GAP_MIN_MM:
            msgs.append(f"pad_core: cell {cell:.1f} mm with {t:.1f} mm ribs leaves gaps under "
                        f"{CORE_GAP_MIN_MM} mm; reduced to fit, cell {t + CORE_GAP_MIN_MM:.1f} mm")
        pmin = max(cell, t + CORE_GAP_MIN_MM)
        # the odd gap count nearest to (L - t) / cell (the end ribs kink inward), pitch at
        # least a rib and a gap
        m = 2 * round(((L - t) / pmin - 1) / 2) + 1
        while m > 1 and (L - t) / m < t + CORE_GAP_MIN_MM:
            m -= 2
        tan_t = math.tan(math.radians(CORE_RIB_LEAN_DEG))
        best = None                                    # (lean, runs, r): fewest runs at the target
        runs = 2
        while runs == 2 or hc / runs >= CORE_RIB_RUN_MIN_MM:
            hs = hc / runs
            r = hs * tan_t
            if waist(r, hs, m) < CORE_GAP_MIN_MM:
                lo, hi = 0.0, r
                for _ in range(50):
                    mid = (lo + hi) / 2
                    lo, hi = (mid, hi) if waist(mid, hs, m) >= CORE_GAP_MIN_MM else (lo, mid)
                r = lo
            lean = math.degrees(math.atan2(r, hs))
            if best is None or lean > best[0] + 0.1:
                best = (lean, runs, r)
            if lean >= CORE_RIB_LEAN_DEG - 0.1:
                break
            runs += 2
        lean, runs, r = best
        hs = hc / runs
        w = width(r, hs)
        if lean < CORE_RIB_LEAN_MIN_DEG:
            msgs.append(f"pad_core: auxetic ribs lean {lean:.1f} deg (target {CORE_RIB_LEAN_DEG:g}) "
                        f"at a {(L - w) / m:.2f} mm pitch with {t:.1f} mm ribs, nearly posts; reduced "
                        f"to fit (a larger cell_mm or a thinner wall_mm bends them)")
        x0 = -L / 2 + w / 2
        g.update(members=[x0 + k * (L - w) / m for k in range(m + 1)], kink_mm=r, lean_deg=lean,
                 segments=runs, pitch=(L - w) / m, n=m, solid=False, w=w)
        return g

    def holes(self, g: dict) -> list[list[tuple[float, float]]]:
        """The open cells of the core as XZ polygons (end notches reach past the pad ends; the
        build clips every hole to the core's height)."""
        if g["solid"]:
            return []
        L, t, cell, n, zb, zs, hc = g["L"], g["t"], g["cell"], g["n"], g["zb"], g["zs"], g["hc"]
        e = 1.0                                        # past the pad ends
        out = []
        if g["core"] == "lamella":
            ms, w = g["members"], g["w"]
            s = hc * math.tan(math.radians(g["lean_deg"]))
            # proximal notch above the first sheet, gaps between sheets, distal notch under the last
            out.append([(-L / 2 - e, zb), (ms[0] - w / 2, zb), (ms[0] - w / 2 + s, zs),
                        (-L / 2 - e, zs)])
            for xl, xr in itertools.pairwise(ms):
                out.append([(xl + w / 2, zb), (xr - w / 2, zb), (xr - w / 2 + s, zs),
                            (xl + w / 2 + s, zs)])
            xr = ms[-1] + w / 2
            out.append([(xr, zb), (L / 2 + e, zb), (L / 2 + e, zs), (L / 2, zs)])
            return out
        if g["core"] == "auxetic_rib":
            ms, w, r, runs = g["members"], g["w"], g["kink_mm"], g["segments"]
            zs_ = [zb + j * hc / runs for j in range(runs + 1)]
            kink = [j % 2 for j in range(runs + 1)]                  # 1 at a kink
            sign = [1 if k % 2 == 0 else -1 for k in range(len(ms))]  # kinks toward +X or -X

            def face(x: float, sg: int) -> list[tuple[float, float]]:   # a rib face, base to skin
                return [(x + sg * r * kink[j], zs_[j]) for j in range(runs + 1)]

            # end notches outside the first and last rib, the cells between the ribs
            out.append([(-L / 2 - e, zb)] + face(ms[0] - w / 2, sign[0]) + [(-L / 2 - e, zs)])
            for k in range(len(ms) - 1):
                left = face(ms[k] + w / 2, sign[k])
                right = face(ms[k + 1] - w / 2, sign[k + 1])
                out.append(right + left[::-1])
            out.append(face(ms[-1] + w / 2, sign[-1])[::-1] + [(L / 2 + e, zb), (L / 2 + e, zs)])
            return out
        x0 = (g["xa"] + g["xb"]) / 2 - n * cell / 2     # posts: cells centred in the core
        for k in range(n):
            xl, xr = x0 + k * cell, x0 + (k + 1) * cell
            out.append([(xl + t / 2, zb), (xr - t / 2, zb), (xr - t / 2, zs), (xl + t / 2, zs)])
        return out

    def build(self, p: dict) -> Part:
        g = self.geometry(p)
        L, W, H = g["L"], g["W"], g["H"]
        holes = self.holes(g)
        with BuildPart() as bp:
            Box(L, W, H)
            # one cut per cell, clipped to the core's height: a sketch of every cell is a
            # multi-face result whose face order OCCT draws from a pointer-keyed map, so the
            # cut's face order (and quad diagonals in the STL) changed run to run
            # (docs/decisions/2026-10-21-stl-export-determinism.md)
            for q in holes:
                with BuildSketch(Plane.XZ):
                    Polygon(*q, align=None)
                    with Locations((0, (g["zb"] + g["zs"]) / 2)):
                        Rectangle(L + 4, g["hc"], mode=Mode.INTERSECT)
                extrude(amount=W / 2 + 1, both=True, mode=Mode.SUBTRACT)
            with Locations((-L / 2 + PIN_EDGE, 0, -H / 2 + PIN_EDGE)):
                Cylinder(PIN_R, W + 2, rotation=(90, 0, 0), mode=Mode.SUBTRACT)
        return bp.part

    def check(self, p: dict) -> list[str]:
        return list(self.geometry(p)["messages"])

    def part_materials(self, p: dict) -> dict[str, str]:
        return {"": "tpu95a"}

    def part_orientations(self, p: dict) -> dict[str, str]:
        return {"": "edge_flat"}

    def channel_ports(self, p: dict) -> list[dict]:
        return []


BISTABLE_TAB_T_MM = 1.6          # leaf tab along X (four TPU lines), the slot the same: press fit
BISTABLE_TAB_MM = 3.0            # tab depth into the end block
BISTABLE_TAB_MIN_MM = 1.5        # under it the slot does not hold the leaf (check())
BISTABLE_SLOT_WALL_MM = 1.2      # frame walls beside the slot (closed slot)


class TipBistableCAD(PadPlainCAD):
    """Pad on a pre-stressed bistable leaf (Venus flytrap).

    A frame of two end blocks joined by side rails on the dorsal side; a leaf printed as a
    shallow arch (rise 8 % of the span) spans the blocks on the contact side, with a 1.5 mm pad
    on its crown. Clamped at both ends the arch snaps through to its inverted state under a
    point load. `snap_n` is the target snap-through force in newtons at the pad centre; the
    template maps it linearly to the leaf thickness, 0.6 mm at 1 N to 1.5 mm at 10 N, an
    equivalent-thickness law the Task 18 coupon calibrates (the spec gives only `snap_n`).

    `frame` (2026-10-21, docs/decisions/2026-10-21-tip_bistable-frame.md): `none` is the one
    part above, in `material`. `pla` or `petg` splits it into two parts held by a press fit,
    no printed bond (kit rule: soft and hard parts separate): the frame (suffix "", the end
    blocks, rails and pin hole, in the frame material, printed flat) with a closed slot down
    into each end block, and the leaf (suffix "leaf", in `material`): the same arch and crown
    pad, lands over both block tops and a tab down each slot, printed on its side (profile on
    the bed). The arch's thrust bears on the slot walls, so the leaf is clamped by the rigid
    frame (Weaver and Mailen 2025: TPU beams snap only against a rigid restraint). Both routes
    print the leaf in its rest state, crown proud, the state it returns to: the press that
    triggers the snap is the high-force direction and the return the low-force one (6 N
    against about 3 N in the source).
    """

    FRAMES = ("none", "pla", "petg")

    @staticmethod
    def leaf_t(p: dict) -> float:
        return 0.5 + 0.1 * f(p, "snap_n", 4.0)

    @staticmethod
    def frame(p: dict) -> str:
        fr = str(p.get("frame") or "none")
        if fr not in TipBistableCAD.FRAMES:
            raise ValueError(f"tip_bistable.frame={fr!r}: must be one of {TipBistableCAD.FRAMES}")
        return fr

    def geometry(self, p: dict) -> dict:
        """Dimensions shared by both routes (mm, part frame); `slot_*` for a frame."""
        L, W, H = _dims(p)
        t = self.leaf_t(p)
        block = max(2 * PIN_EDGE, 0.2 * L)
        span = L - 2 * block
        rise = 0.08 * span
        pad_t = 1.5
        z_leaf = H / 2 - pad_t - rise - t
        # slot: closed on four sides, BISTABLE_SLOT_WALL_MM walls; at most BISTABLE_TAB_MM deep
        # and 0.8 mm clear of the pin hole of the proximal block
        floor = -H / 2 + PIN_EDGE + PIN_R + 0.8
        depth = min(BISTABLE_TAB_MM, z_leaf - floor)
        msgs = []
        if self.frame(p) != "none" and depth < BISTABLE_TAB_MIN_MM:
            msgs.append(f"tip_bistable: frame slot {depth:.1f} mm deep in a {H:g} mm section "
                        f"(needs {BISTABLE_TAB_MIN_MM} mm to hold the leaf tabs)")
        return {"L": L, "W": W, "H": H, "t": t, "block": block, "rail_h": max(1.6, 0.25 * H),
                "span": span, "rise": rise, "pad_t": pad_t, "z_leaf": z_leaf,
                "slot_x": L / 2 - block / 2, "slot_t": BISTABLE_TAB_T_MM,
                "slot_w": W - 2 * BISTABLE_SLOT_WALL_MM, "slot_depth": depth, "messages": msgs}

    def snap_restraint(self, p: dict) -> dict:
        """What holds the leaf's ends, and whether a snap is expected without a coupon: a TPU
        leaf in its own TPU blocks (`material: tpu95a`, `frame: none`) has no rigid restraint,
        and a TPU switch did not snap at all in the filament study (blk_filament_choice_for_
        printed_bistable); that combination needs the coupon bs_tpu_none to show a snap
        (coupons.yaml coupons.tip_bistable). Printed state: always the rest state."""
        fr, mat = self.frame(p), str(p.get("material") or "tpu95a")
        rigid = fr != "none" or mat != "tpu95a"
        return {"restraint": "frame" if fr != "none" else "self", "frame": fr, "leaf": mat,
                "rigid": rigid, "snap_verified": rigid,
                "needs": None if rigid else "coupon bs_tpu_none shows a snap",
                "printed_state": "rest"}

    def check(self, p: dict) -> list[str]:
        return list(self.geometry(p)["messages"])

    def parts(self, p: dict) -> list[tuple[str, Part]]:
        if self.frame(p) == "none":
            return [("", self._monolithic(p))]
        return [("", self.frame_part(p)), ("leaf", self.leaf_part(p))]

    def part_materials(self, p: dict) -> dict[str, str]:
        mat = str(p.get("material") or "tpu95a")
        fr = self.frame(p)
        return {"": mat} if fr == "none" else {"": fr, "leaf": mat}

    def part_orientations(self, p: dict) -> dict[str, str]:
        return {"": "flat"} if self.frame(p) == "none" else {"": "flat", "leaf": "edge_flat"}

    def build(self, p: dict) -> Part:
        if self.frame(p) == "none":
            return self._monolithic(p)
        return compound([pt for _, pt in self.parts(p)])

    def _arch_profile(self, g: dict, x_end: float) -> list[tuple[float, float]]:
        """The arch band (XZ) from -x_end to x_end: the circular segment through the two ends
        and the crown, flat at z_leaf .. z_leaf + t beyond the span."""
        span, rise, t, z_leaf = g["span"], g["rise"], g["t"], g["z_leaf"]
        R = (span ** 2 / 4 + rise ** 2) / (2 * rise)
        zc = z_leaf + rise - R
        n = 24
        outer, inner = [], []
        for k in range(n + 1):
            x = -span / 2 + span * k / n
            z = zc + math.sqrt(R * R - x * x)
            inner.append((x, z))
            outer.append((x, z + t))
        return ([(-x_end, z_leaf)] + inner + [(x_end, z_leaf)] + [(x_end, z_leaf + t)]
                + outer[::-1] + [(-x_end, z_leaf + t)])

    def frame_part(self, p: dict) -> Part:
        """End blocks (tops at the leaf underside), rails, pin hole and the two leaf slots."""
        g = self.geometry(p)
        L, W, H, block, z_leaf = g["L"], g["W"], g["H"], g["block"], g["z_leaf"]
        with BuildPart() as bp:
            for sx in (-1, 1):
                with Locations((sx * (L / 2 - block / 2), 0, (z_leaf - H / 2) / 2)):
                    Box(block, W, z_leaf + H / 2)
            with Locations((0, 0, -H / 2 + g["rail_h"] / 2)):
                Box(L, W, g["rail_h"])
            d = g["slot_depth"]
            with Locations(*[(sx * g["slot_x"], 0, z_leaf - d / 2 + 0.005) for sx in (-1, 1)]):
                Box(g["slot_t"], g["slot_w"], d + 0.01, mode=Mode.SUBTRACT)
            with Locations((-L / 2 + PIN_EDGE, 0, -H / 2 + PIN_EDGE)):
                Cylinder(PIN_R, W + 2, rotation=(90, 0, 0), mode=Mode.SUBTRACT)
        return bp.part

    def leaf_part(self, p: dict) -> Part:
        """Arch, lands over both block tops, a tab down each slot (line-to-line: a press fit,
        as the nail tang of tip_nail_scoop) and the crown pad; in the rest state."""
        g = self.geometry(p)
        L, W, z_leaf, d = g["L"], g["W"], g["z_leaf"], g["slot_depth"]
        with BuildPart() as bp:
            with BuildSketch(Plane.XZ):
                Polygon(*self._arch_profile(g, L / 2), align=None)
            extrude(amount=W / 2, both=True)
            with Locations(*[(sx * g["slot_x"], 0, z_leaf - d / 2 + 0.05) for sx in (-1, 1)]):
                Box(g["slot_t"], g["slot_w"], d + 0.1)
            with Locations((0, 0, z_leaf + g["rise"] + g["t"] + g["pad_t"] / 2 - 0.05)):
                Box(min(0.5 * g["span"], 10.0), W, g["pad_t"] + 0.1)
        return bp.part

    def _monolithic(self, p: dict) -> Part:
        """`frame: none`, unchanged since 2026-10-14."""
        L, W, H = _dims(p)
        t = self.leaf_t(p)
        block = max(2 * PIN_EDGE, 0.2 * L)
        rail_h = max(1.6, 0.25 * H)
        span = L - 2 * block
        rise = 0.08 * span
        pad_t = 1.5
        z_leaf = H / 2 - pad_t - rise - t     # leaf underside at the ends
        with BuildPart() as bp:
            for sx in (-1, 1):
                with Locations((sx * (L / 2 - block / 2), 0, (z_leaf + t - H / 2) / 2 - 0.0)):
                    Box(block, W, z_leaf + t + H / 2)
            with Locations((0, 0, -H / 2 + rail_h / 2)):
                Box(L, W, rail_h)
            # arch: a circular segment band of thickness t through the two ends and the crown
            R = (span ** 2 / 4 + rise ** 2) / (2 * rise)
            zc = z_leaf + rise - R
            n = 24
            outer, inner = [], []
            for k in range(n + 1):
                x = -span / 2 + span * k / n
                z = zc + math.sqrt(R * R - x * x)
                inner.append((x, z))
                outer.append((x, z + t))
            with BuildSketch(Plane.XZ):
                Polygon(*([(-span / 2 - 0.5, z_leaf)] + inner + [(span / 2 + 0.5, z_leaf)]
                          + [(span / 2 + 0.5, z_leaf + t)] + outer[::-1]
                          + [(-span / 2 - 0.5, z_leaf + t)]), align=None)
            extrude(amount=W / 2, both=True)
            with Locations((0, 0, z_leaf + rise + t + pad_t / 2 - 0.05)):
                Box(min(0.5 * span, 10.0), W, pad_t + 0.1)
            with Locations((-L / 2 + PIN_EDGE, 0, -H / 2 + PIN_EDGE)):
                Cylinder(PIN_R, W + 2, rotation=(90, 0, 0), mode=Mode.SUBTRACT)
        return bp.part

    def channel_ports(self, p: dict) -> list[dict]:
        return []


class TipNailScoopCAD:
    """Stiff nail (PETG or PLA, `material`) projecting `protrusion_mm` past a TPU 95A pad.

    Two parts, `parts(p)`: the pad (suffix "", so the compiler names it `f<i>_tip` like every
    tip) and the nail (`f<i>_tip_nail`), both in the brick frame (assembled pose). The nail is a
    side profile extruded over `nail_width_mm`: a tang press-fitted into a closed slot in the
    pad and a blade ending in the wedge (contact-side face flat, dorsal face slanted at
    `wedge_deg`, edge land `edge_mm`). Both print with the profile on the bed (Y up,
    orientation `edge_flat`), so the wedge and the edge are traced by perimeters. The pad is
    `max(width_mm, nail_width_mm + 2.4)` wide (1.2 mm TPU walls beside the slot). `yield_deg`
    > 0 adds the one-way hinge of `nail_geometry.py`. Bounding box: `length_mm` x pad width x
    `height_mm`.
    """

    MATERIALS = ("petg", "pla")

    @staticmethod
    def geometry(p: dict) -> dict:
        return nail_scoop_geometry(p)

    def _buildable(self, p: dict) -> dict:
        """The geometry, or ValueError when a clause leaves nothing to build (2026-10-21:
        `check()` and `pin_holes()` report and lay out such sections, `build` refuses)."""
        g = self.geometry(p)
        if g["unbuildable"]:
            raise ValueError("; ".join(m for m in g["messages"]
                                       if any(c in m for c in ("cannot hold", "no room for"))))
        return g

    def _material(self, p: dict) -> str:
        m = str(p.get("material") or "petg")
        if m not in self.MATERIALS:
            raise ValueError(f"tip_nail_scoop: nail material {m!r} must be one of "
                             f"{self.MATERIALS} (the pad is always tpu95a)")
        return m

    def nail(self, p: dict) -> Part:
        g = self._buildable(p)
        with BuildPart() as bp:
            with BuildSketch(Plane.XZ):
                Polygon(*nail_profile(g), align=None)
            extrude(amount=g["nail_w"] / 2, both=True)
        return bp.part

    def pad(self, p: dict) -> Part:
        g = self._buildable(p)
        H, Wp, nw = g["H"], g["Wp"], g["nail_w"] + g["fit"]
        x0, x_p, z_t, z_b = g["x0"], g["x_p"], g["z_t"], g["z_b"] - g["fit"]
        h = g["hinge"]
        big = Wp + 2
        with BuildPart() as bp:
            with Locations(((x0 + x_p) / 2, 0, 0)):
                Box(x_p - x0, Wp, H)
            # mech_in pin hole and the blind tendon channel, as every tip
            with Locations((x0 + PIN_EDGE, 0, -H / 2 + PIN_EDGE)):
                Cylinder(PIN_R, big, rotation=(90, 0, 0), mode=Mode.SUBTRACT)
            d = g["channel_depth"]
            with Locations((x0 + d / 2 - 0.5, 0, g["channel_z"])):
                Cylinder(g["channel"] / 2, d + 1, rotation=(0, 90, 0), mode=Mode.SUBTRACT)
            # nail slot (sleeve), open at the distal face
            xs = h["x_c"] if h is not None else g["x_s0"]
            with Locations(((xs + x_p + 0.5) / 2, 0, (z_t + z_b) / 2)):
                Box(x_p + 0.5 - xs, nw, z_t - z_b, mode=Mode.SUBTRACT)
            # nose ramp, 45 degrees from the contact plane to the nail top
            rl = g["ramp"]
            if rl > 0.05:
                with BuildSketch(Plane.XZ):
                    Polygon((x_p - rl, H / 2), (x_p + 0.01, z_t), (x_p + 0.01, H / 2 + 1),
                            (x_p - rl, H / 2 + 1), align=None)
                extrude(amount=big / 2, both=True, mode=Mode.SUBTRACT)
            if h is not None:
                # tail pocket: floor flush with the slot, roof clearance = the stop
                xa, xb = h["pocket_x0"], h["x_c"]
                with Locations(((xa + xb) / 2, 0, (z_t + h["roof"] + z_b) / 2)):
                    Box(xb - xa, nw, z_t + h["roof"] - z_b, mode=Mode.SUBTRACT)
                s = h["slit"]
                # slit through the contact layer (above the slot) and the dorsal layer with
                # its relief; the side walls beside the slot stay as the hinge webs
                with Locations((h["x_c"], 0, (z_t + H / 2 + 1) / 2)):
                    Box(s, big, H / 2 + 1 - z_t, mode=Mode.SUBTRACT)
                with BuildSketch(Plane.XZ):
                    Polygon((h["x_c"] - s / 2, z_b), (h["x_c"] + s / 2, z_b),
                            (h["x_c"] + s / 2, -H / 2 - 0.01),
                            (h["x_c"] - s / 2 - h["relief"], -H / 2 - 0.01), align=None)
                extrude(amount=big / 2, both=True, mode=Mode.SUBTRACT)
        return bp.part

    def parts(self, p: dict) -> list[tuple[str, Part]]:
        self._material(p)
        return [("", self.pad(p)), ("nail", self.nail(p))]

    def part_materials(self, p: dict) -> dict[str, str]:
        return {"": "tpu95a", "nail": self._material(p)}

    def build(self, p: dict) -> Part:
        return compound([pt for _, pt in self.parts(p)])

    def check(self, p: dict) -> list[str]:
        return list(self.geometry(p)["messages"])

    def pin_holes(self, p: dict) -> dict:
        """The pad's mech_in pin hole in the tip's chain frame (as `PadPlainCAD.pin_holes`)."""
        g = self.geometry(p)
        return {"pins": [[PIN_EDGE, -g["H"] + PIN_EDGE]], "L": g["x_p"] - g["x0"],
                "W": g["Wp"], "H": g["H"]}

    def channel_ports(self, p: dict) -> list[dict]:
        g = self.geometry(p)
        H, ch = g["H"], g["channel"]
        return [{"name": "tendon_in", "kind": "tendon", "point": [0.0, 0.0, g["channel_z"] - H / 2],
                 "dir": [1.0, 0.0, 0.0], "diameter_mm": ch, "blind_mm": g["channel_depth"]}]


# ---- tip_corner_scraper (engineered brick, prereg question 19;
# docs/decisions/2026-10-26-tip-corner-scraper.md)
CORNER_CLEAR_MM = 2.0        # gap the shoulder keeps to each wall with the edge seated, aligned
CORNER_MIN_GAP_MM = 1.0      # least body-to-wall gap check() accepts (cloth squeezed under 20 N)
CORNER_TILT_DEG = 10.0       # shoulder at 45 - this to the axis: the body clears a pose error
CORNER_PIN_ZONE_MM = 2 * PIN_EDGE   # full section behind the proximal face (pin hole and wall)
CORNER_FORCE_N = 20.0        # surface force limit of the trials (prereg item 12)
# nominal moduli for the lip compression estimate only (MPa): TPU 95A as the params.yaml
# antagonist default, PETG a datasheet order of magnitude; the coupon measures the real lip
CORNER_E_MPA = {"tpu95a": 26.0, "petg": 2000.0}
CORNER_ARC_N = 12            # segments of each nose fillet
# The catfish-tooth lip (form: tooth, 2026-11-14, docs/decisions/2026-11-14-tip-corner-scraper-catfish-lip.md):
# the wedge's outline with a keyhole cut behind the lip, so the lip (the crown) hangs on a thin
# neck on the dorsal side (-Z) and a slit to the flexion side (+Z) is its stop. A design without
# `form` is a design from before 2026-11-14 and keeps the solid wedge, byte for byte.
CORNER_FORMS = ("wedge", "tooth", "tooth_prebent")
# 2026-11-17 (docs/decisions/2026-11-17-scraper-lip-prebend.md): `tooth_prebent` is the tooth with
# its crown drawn turned dorsally about the neck by the stop angle, so the press that closes the
# slit brings the outline back to the wedge's. TPU 95A only: a PETG neck never reaches its stop.
CORNER_TOOTH_FORMS = ("tooth", "tooth_prebent")
PREBEND_MATERIALS = ("tpu95a",)
NECK_KEY_MM = 1.6            # keyhole diameter: the neck's length along the axis (card proposes 0.8 to 2.5)
NECK_SLIT_MM = 0.6           # stop slit from the keyhole to the flexion face (1.5 lines; TPU closes 0.4)
NECK_MIN_MM = 0.8            # printability min_wall_mm: two 0.4 mm lines
NECK_STOP_MAX_DEG = 10.0     # the keyhole moves proximally until the slit closes within this
NECK_YIELD_STRAIN = {"tpu95a": None, "petg": 0.04}   # nominal; TPU 95A takes the bend elastically
NECK_STEP_MM = 0.05          # search step for the keyhole position


class TipCornerScraperCAD:
    """Inside-corner scraper (`form: tooth`: a catfish-tooth lip on a one-way neck; no `form`:
    the solid wedge of 2026-10-26, kept for the designs drawn before 2026-11-14): one part whose
    edge runs across the width (Y) at the distal end, for a 90 degree inside corner (task S4)
    and the bowl rim (S2) with the folded cloth over it. The outline and the corner seating are
    engineered (cards 195 and 218 of batch 4); the neck of the tooth form follows the bending
    teeth of suckermouth catfishes (cards blk_catfish_soft_dentin_bending_scraper,
    blk_soft_epithelial_socket_per_scraper_tooth, blk_fused_parrotfish_beak_scraping_edge).

    Tooth form (`neck_geometry`): the same side profile, and behind the lip a keyhole of
    `NECK_KEY_MM` whose centre keeps `neck_mm` of material to the dorsal face (-Z): the neck. A
    slit of `NECK_SLIT_MM` runs from the keyhole to the flexion face (+Z). The crown (nose,
    flanks, the shoulder up to the keyhole) bends freely toward -Z, opening the slit; toward +Z
    the slit closes after `theta_stop_deg` and the crown bears on the body (the stop). A press
    along the axis, which acts on the nose above the neck, rotates the crown onto its stop, so
    in the corner the lip is held as a rigid wedge tilted by at most `theta_stop_deg`.

    Side profile (XZ, extruded over `lip_width_mm`, symmetric about z = 0):
    - the edge: a land `lip_mm` thick at x = +L/2 whose two corners are rounded with
      `lip_radius_mm` (the nose; capped at the full round, a "reduced to fit" warning);
    - the lip: two flanks at `wedge_deg / 2` to the axis, back to the junction J where the
      flank meets the line `CORNER_CLEAR_MM` off the wall (the wall at 45 degrees through the
      corner in which the nose sits, aligned pose);
    - the shoulder: from J at `45 - CORNER_TILT_DEG` degrees to the axis up to the full section
      (`height_mm`, the last segment's), so the body behind the lip clears both walls by at
      least `CORNER_CLEAR_MM` aligned and still clears them tilted by the pose error;
    - the block: full section for `CORNER_PIN_ZONE_MM` behind the proximal face, with the pin2
      hole and the blind tendon channel as every tip; where the shoulder has not reached the
      full section there, the block steps up (a short tip on a tall section).
    `check()` fails a combination whose body comes closer than `CORNER_MIN_GAP_MM` to a wall
    with the edge seated (a low wedge budget on a tall section), not `build()`.
    Bounding box: `length_mm` x `lip_width_mm` x `height_mm`. Printed on its side
    (`edge_flat`, profile on the bed) so the flanks and the nose are traced by perimeters; in
    the tooth form the neck, keyhole and slit are in the same profile, so the neck is a
    vertical wall of perimeters and nothing overhangs.
    `profile()` stays the outline (the MJCF meshes and the tips bench read it): it is the
    unbent tooth with the keyhole and slit filled.
    """

    MATERIALS = ("tpu95a", "petg")

    def _material(self, p: dict) -> str:
        m = str(p.get("material") or "tpu95a")
        if m not in self.MATERIALS:
            raise ValueError(f"tip_corner_scraper: material {m!r} must be one of {self.MATERIALS}")
        return m

    @staticmethod
    def form(p: dict) -> str:
        """`tooth` or `wedge`; no `form` is `wedge` (every design before 2026-11-14)."""
        v = p.get("form")
        v = "wedge" if v is None else str(v)
        if v not in CORNER_FORMS:
            raise ValueError(f"tip_corner_scraper: form {v!r} must be one of {CORNER_FORMS}")
        return v

    def _lower(self, p: dict) -> list[tuple[float, float]]:
        """The dorsal half (z <= 0) of the outline, from the edge back to the proximal face."""
        pts = self.profile(p, arc_n=24)
        low = [q for q in pts if q[1] <= 1e-9]
        return sorted(low, key=lambda q: -q[0])

    @staticmethod
    def _seg_foot(c: tuple[float, float], a: tuple[float, float], b: tuple[float, float]):
        ax, az = a
        dx, dz = b[0] - ax, b[1] - az
        n2 = dx * dx + dz * dz
        u = 0.0 if n2 < 1e-18 else max(0.0, min(1.0, ((c[0] - ax) * dx + (c[1] - az) * dz) / n2))
        q = (ax + u * dx, az + u * dz)
        return math.dist(c, q), q

    def _dist_low(self, low, c) -> tuple[float, tuple[float, float]]:
        return min((self._seg_foot(c, a, b) for a, b in itertools.pairwise(low)), key=lambda t: t[0])

    def neck_geometry(self, p: dict) -> dict | None:
        """The tooth form's neck (mm, part frame; s back from the edge plane), or None for the
        wedge. The keyhole starts right behind the lip (its distal edge at s_b) and moves
        proximally until the slit closes within `NECK_STOP_MAX_DEG`; it must stay
        `NECK_MIN_MM` distal of the pin block and of the tendon channel's blind end
        (`fits` False otherwise, which `check()` reports).

        `form: tooth_prebent` (2026-11-17): the same keyhole, neck and hinge (the search above is
        the tooth's), and the crown drawn turned dorsally about the hinge by `prebend_deg`, the
        angle that brings the body's slit corner B = (x_k - slit/2, h(s_k + slit/2)), turned with
        the crown, onto the crown's slit face x_k + slit/2. Turning the crown back by that angle
        closes the slit at B and restores the wedge outline exactly, so `theta_stop_deg` (the
        rotation from the as-drawn pose to the stop) equals `prebend_deg`. Slightly under the
        tooth's stop angle, which closes the crown's corner at h(s_k - slit/2) instead
        (`theta_slit_deg`, the tooth's value, kept for reference)."""
        if self.form(p) not in CORNER_TOOTH_FORMS:
            return None
        g = self.geometry(p)
        L = g["L"]
        neck = f(p, "neck_mm", 1.2)
        rk = NECK_KEY_MM / 2
        low = self._lower(p)
        s_chan_end = L - g["channel_depth"]           # the blind channel lies behind this
        s_max = min(g["s_step"], s_chan_end) - rk - NECK_MIN_MM
        s = g["s_b"] + rk
        best = None
        while s <= s_max + 1e-9:
            x = L / 2 - s
            top = self._h(g, s)
            # keyhole centre: neck + rk from the dorsal outline (bisection; distance grows with z)
            z_lo, z_hi = -top, top
            if self._dist_low(low, (x, z_hi))[0] >= neck + rk:
                for _ in range(50):
                    zm = (z_lo + z_hi) / 2
                    z_lo, z_hi = (zm, z_hi) if self._dist_low(low, (x, zm))[0] < neck + rk else (z_lo, zm)
                z_k = z_hi
                _, foot = self._dist_low(low, (x, z_k))
                lam = (rk + neck / 2) / (rk + neck)
                hinge = (x + (foot[0] - x) * lam, z_k + (foot[1] - z_k) * lam)
                # the stop: the crown's slit face (x + slit/2) closes on the body's (x - slit/2)
                xc = x + NECK_SLIT_MM / 2
                zt = self._h(g, s - NECK_SLIT_MM / 2)
                arm = math.hypot(xc - hinge[0], zt - hinge[1])
                phi0 = math.atan2(zt - hinge[1], xc - hinge[0])
                # rotation (edge toward +Z) at which that corner reaches x - slit/2
                target = (x - NECK_SLIT_MM / 2 - hinge[0]) / arm
                th = (math.acos(max(-1.0, min(1.0, target))) - phi0) if zt > z_k + rk else math.pi
                if zt - z_k > rk and th <= math.radians(NECK_STOP_MAX_DEG) + 1e-12:
                    best = (s, x, z_k, hinge, zt, th)
                    break
                if best is None or th < best[5]:
                    best = (s, x, z_k, hinge, zt, th)
            s += NECK_STEP_MM
        fits = best is not None and best[5] <= math.radians(NECK_STOP_MAX_DEG) + 1e-12
        if best is None:
            return {"fits": False, "neck": neck, "s_max": s_max, "s_b": g["s_b"],
                    "reason": "no room for the keyhole between the lip and the pin block"}
        s_k, x_k, z_k, hinge, zt, th = best
        mat = self._material(p)
        E = CORNER_E_MPA[mat]
        k = E * g["W"] * neck ** 3 / (12 * NECK_KEY_MM)     # the neck as a beam NECK_KEY_MM long
        ey = NECK_YIELD_STRAIN[mat]
        reason = "" if fits else ("the slit closes only after "
                                  f"{math.degrees(th):.1f} deg (stop at most {NECK_STOP_MAX_DEG:g})")
        extra: dict = {}
        if self.form(p) == "tooth_prebent" and fits:
            # the body's slit corner B, turned dorsally (edge toward -Z) with the crown, reaches the
            # crown's slit face: the as-drawn slit is NECK_SLIT_MM wide and closes at B on the stop
            bx, bz = x_k - NECK_SLIT_MM / 2, self._h(g, s_k + NECK_SLIT_MM / 2)
            arm_b = math.hypot(bx - hinge[0], bz - hinge[1])
            phi_b = math.atan2(bz - hinge[1], bx - hinge[0])
            pre = phi_b - math.acos(max(-1.0, min(1.0, (x_k + NECK_SLIT_MM / 2 - hinge[0]) / arm_b)))
            lam = (rk + neck / 2) / (rk + neck)
            foot = (x_k + (hinge[0] - x_k) / lam, z_k + (hinge[1] - z_k) / lam)
            extra = {"prebend_deg": math.degrees(pre), "theta_slit_deg": math.degrees(th),
                     "stop_corner": (bx, bz), "foot": foot}
            th = pre
        return {"fits": fits, "neck": neck, "s_k": s_k, "x_k": x_k, "z_k": z_k, **extra,
                "hinge": hinge, "z_top": zt, "theta_stop_deg": math.degrees(th),
                "crown_len": s_k - rk, "tip_lever": L / 2 - hinge[0],
                "press_arm": -hinge[1], "s_max": s_max, "s_b": g["s_b"],
                "k_nmm_per_rad": k,
                "yield_deg": None if ey is None else math.degrees(ey * NECK_KEY_MM / (neck / 2)),
                "reason": reason}

    @staticmethod
    def prebend_deg(ng: dict | None) -> float:
        """The as-drawn dorsal turn of the crown (deg; 0 for the tooth, the wedge and a neck that
        does not fit). Every neck angle of `_pose`, `corner_gap`, `edge_seats`, the MJCF hinge and
        the bench counts from the as-drawn pose, so the stop is at `theta_stop_deg` for both forms."""
        return float(ng.get("prebend_deg", 0.0)) if ng is not None and ng.get("fits") else 0.0

    @staticmethod
    def turn(q: tuple[float, float], hinge: tuple[float, float], deg: float) -> tuple[float, float]:
        """(x, z) turned by `deg` about `hinge` (positive: the edge toward +Z, as `_pose`)."""
        c, s_ = math.cos(math.radians(deg)), math.sin(math.radians(deg))
        dx, dz = q[0] - hinge[0], q[1] - hinge[1]
        return (hinge[0] + dx * c - dz * s_, hinge[1] + dx * s_ + dz * c)

    def rest_extents(self, p: dict) -> dict:
        """`tooth_prebent`: how far the as-drawn crown passes the driving box (mm): the nose past
        `length_mm` (`nose_overshoot_mm`), the crown's dorsal face below -height_mm / 2
        (`dorsal_overshoot_mm`) and the crown's slit-face corner above +height_mm / 2
        (`top_overshoot_mm`); the last two only where the crown reaches the full section, at most
        a few hundredths of a mm. Zeros otherwise."""
        ng = self.neck_geometry(p)
        pre = self.prebend_deg(ng)
        g = self.geometry(p)
        if not pre:
            return {"nose_overshoot_mm": 0.0, "dorsal_overshoot_mm": 0.0, "top_overshoot_mm": 0.0,
                    "x_max": g["L"] / 2, "z_min": -g["H"] / 2, "z_max": g["H"] / 2}
        xs = ng["x_k"] - NECK_SLIT_MM / 2
        pts = [q for q in self.profile(p, arc_n=48)
               if q[0] > ng["x_k"] or (q[1] > 0 and q[0] > xs)] + [ng["stop_corner"]]
        crown = [self.turn(q, ng["hinge"], -pre) for q in pts]
        x_max = max(q[0] for q in crown)
        z_min = min(q[1] for q in crown)
        z_max = max(q[1] for q in crown)
        return {"nose_overshoot_mm": max(0.0, x_max - g["L"] / 2),
                "dorsal_overshoot_mm": max(0.0, -g["H"] / 2 - z_min),
                "top_overshoot_mm": max(0.0, z_max - g["H"] / 2),
                "x_max": x_max, "z_min": z_min, "z_max": z_max}

    def _pose(self, p: dict, bend_deg: float) -> tuple[list, list]:
        """The lip (s < s_b) and the rest as point sets with the crown bent by `bend_deg` about
        the neck (positive: the edge toward +Z, onto the stop). The wedge does not bend.
        `bend_deg` counts from the as-drawn pose: for `tooth_prebent` the crown stands at
        -`prebend_deg` from the wedge outline, so `bend_deg` = `theta_stop_deg` gives the wedge
        outline itself (the pressed pose) and 0 the as-drawn (rest) pose."""
        g = self.geometry(p)
        pts = self.profile(p, arc_n=48)
        x_b = g["L"] / 2 - g["s_b"] + 1e-9
        ng = self.neck_geometry(p)
        bend_deg = bend_deg - self.prebend_deg(ng)       # from the wedge outline
        if ng is None or not ng.get("fits") or abs(bend_deg) < 1e-12:
            return [q for q in pts if q[0] > x_b], [q for q in pts if q[0] <= x_b]
        xk = ng["x_k"]
        hk = self._h(g, g["L"] / 2 - xk)
        pts = pts + [(xk, hk), (xk, -hk)]
        hx, hz = ng["hinge"]
        c, s_ = math.cos(math.radians(bend_deg)), math.sin(math.radians(bend_deg))

        def rot(q):
            dx, dz = q[0] - hx, q[1] - hz
            return (hx + dx * c - dz * s_, hz + dx * s_ + dz * c)

        lip = [rot(q) for q in pts if q[0] > x_b]
        body = [rot(q) for q in pts if xk - 1e-9 <= q[0] <= x_b] + [q for q in pts if q[0] <= xk + 1e-9]
        return lip, body

    def _supports(self, p: dict, tilt_deg: float, bend_deg: float):
        lip, body = self._pose(p, bend_deg)
        out = []
        for ang in (45.0 - tilt_deg, -45.0 - tilt_deg):
            n = (math.cos(math.radians(ang)), math.sin(math.radians(ang)))
            i = max(range(len(lip)), key=lambda j: lip[j][0] * n[0] + lip[j][1] * n[1])
            sup_body = max(x * n[0] + z * n[1] for x, z in body)
            out.append((lip[i][0] * n[0] + lip[i][1] * n[1], sup_body, lip[i]))
        return out

    def edge_seats(self, p: dict, bend_deg: float = 0.0) -> bool:
        """Both walls touch the lip on its nose (the land and fillets), not on a flank or the
        crown, with the crown bent by `bend_deg` (in the lip's own frame the nose is s <= s_t)."""
        g = self.geometry(p)
        ng = self.neck_geometry(p)
        th = math.radians(bend_deg - self.prebend_deg(ng)) if ng is not None and ng.get("fits") else 0.0
        hinge = ng["hinge"] if th else (0.0, 0.0)
        lip, body = self._pose(p, bend_deg)
        for ang in (45.0, -45.0):
            n = (math.cos(math.radians(ang)), math.sin(math.radians(ang)))
            q = max(lip, key=lambda v: v[0] * n[0] + v[1] * n[1])
            if max(x * n[0] + z * n[1] for x, z in body) >= q[0] * n[0] + q[1] * n[1] - 1e-9:
                return False                                       # a flank's end or the body first
            dx, dz = q[0] - hinge[0], q[1] - hinge[1]
            x0 = hinge[0] + dx * math.cos(th) + dz * math.sin(th)   # back to the unbent frame
            if g["L"] / 2 - x0 > g["s_t"] + 0.05:
                return False
        return True

    def geometry(self, p: dict) -> dict:
        """Derived dimensions (mm, part frame; s is the distance back from the edge plane)."""
        L = f(p, "length_mm", 18.0)
        W = f(p, "lip_width_mm", 16.0)
        H = f(p, "height_mm", 10.0)
        t = f(p, "lip_mm", 1.2)
        a = f(p, "wedge_deg", 40.0)
        r_req = f(p, "lip_radius_mm", 0.6)
        b = math.radians(a / 2)
        tb = math.tan(b)
        k = math.tan(math.pi / 4 - b / 2)        # fillet tangent length per unit radius
        r_max = (t / 2) / k
        r = min(r_req, r_max)
        T = r * k
        zc = max(0.0, t / 2 - T)                  # half the flat land left between the fillets
        # the virtual corner point beyond the edge plane with the nose seated (aligned)
        delta = (zc + r * (math.sqrt(2) - 1)) if r > 0 else t / 2
        gam = max(b, math.radians(45.0 - CORNER_TILT_DEG))
        tg = math.tan(gam)
        sJ = (CORNER_CLEAR_MM * math.sqrt(2) + t / 2 - delta) / (1 - tb)
        hJ = t / 2 + sJ * tb
        s_step = L - CORNER_PIN_ZONE_MM
        s_lf = (H / 2 - t / 2) / tb               # the flank alone reaches the full section
        s_ef = sJ + (H / 2 - hJ) / tg             # the shoulder reaches it
        s_full = min(s_step, s_lf if s_lf <= sJ else s_ef)
        s_b = min(sJ, s_lf, s_step)               # where the lip ends and the body begins
        return {"L": L, "W": W, "H": H, "t": t, "wedge_deg": a, "beta": b, "gamma": gam,
                "r": r, "r_req": r_req, "r_max": r_max, "T": T, "zc": zc, "delta": delta,
                "sJ": sJ, "hJ": hJ, "s_step": s_step, "s_lf": s_lf, "s_ef": s_ef,
                "s_full": s_full, "s_b": s_b, "s_t": r * (1 - math.sin(b)),
                "channel": f(p, "channel_mm", 1.5), "wall": f(p, "wall_mm", 1.2),
                "channel_depth": min(L / 2, L - s_full)}

    @staticmethod
    def _h(g: dict, s: float) -> float:
        """Half-thickness of the profile s mm behind the edge plane (behind the nose)."""
        if s >= g["s_step"] - 1e-9:
            return g["H"] / 2
        hl = g["t"] / 2 + s * math.tan(g["beta"])
        he = g["hJ"] + (s - g["sJ"]) * math.tan(g["gamma"])
        return min(g["H"] / 2, max(hl, he))

    def profile(self, p: dict, arc_n: int = CORNER_ARC_N) -> list[tuple[float, float]]:
        """The closed side profile (x, z), counter-clockwise from the edge's upper end: the
        wedge outline, the same for every form (keyhole and slit filled). For `tooth_prebent` it
        is the pressed pose on the stop; the as-drawn crown is this outline distal of x_k turned
        by -`prebend_deg` about the hinge (`turn`), which `build()`, the MJCF meshes
        (`build_mjcf.corner_tooth_meshes`) and the bench's cloth strips apply."""
        g = self.geometry(p)
        L, H, r, zc, b = g["L"], g["H"], g["r"], g["zc"], g["beta"]
        up: list[tuple[float, float]] = []
        if r > 1e-6:
            for i in range(arc_n + 1):
                th = (math.pi / 2 - b) * i / arc_n
                up.append((L / 2 - r + r * math.cos(th), zc + r * math.sin(th)))
        else:
            up.append((L / 2, g["t"] / 2))
        s_step = g["s_step"]
        for s in sorted({g["sJ"], g["s_lf"], g["s_ef"]}):
            if g["s_t"] + 1e-6 < s < s_step - 1e-6:
                up.append((L / 2 - s, self._h(g, s)))
        h_step = min(H / 2, max(g["t"] / 2 + s_step * math.tan(b),
                                g["hJ"] + (s_step - g["sJ"]) * math.tan(g["gamma"])))
        up.append((L / 2 - s_step, h_step))
        if h_step < H / 2 - 1e-6:
            up.append((L / 2 - s_step, H / 2))
        up.append((-L / 2, H / 2))
        clean: list[tuple[float, float]] = []
        for q in up:                               # drop repeats and collinear middles
            if clean and math.dist(q, clean[-1]) < 1e-6:
                continue
            if len(clean) >= 2:
                (x0, z0), (x1, z1) = clean[-2], clean[-1]
                if abs((x1 - x0) * (q[1] - z0) - (z1 - z0) * (q[0] - x0)) < 1e-9:
                    clean[-1] = q
                    continue
            clean.append(q)
        low = [(x, -z) for x, z in reversed(clean)]   # proximal bottom back to the edge
        if zc <= 1e-9 and r > 1e-6:                # full round: the apex is shared
            low = low[:-1]
        return clean + low

    def corner_gap(self, p: dict, tilt_deg: float = 0.0, bend_deg: float = 0.0) -> float:
        """Least gap (mm) between the body (everything behind the lip, s >= s_b) and the two
        walls of a 90 degree inside corner with the nose seated in it, the tip tilted by
        `tilt_deg` from the corner's bisector; rigid lip, bare tip (a uniform cloth layer
        offsets nose and body alike). Negative: the body, not the edge, meets a wall.
        `bend_deg` (tooth forms): the crown bent about its neck, positive toward +Z (the stop),
        from the as-drawn pose (`_pose`): for `tooth_prebent` 0 is the as-drawn crown and
        `theta_stop_deg` the wedge outline."""
        if bend_deg or self.form(p) == "tooth_prebent":
            return min(sl - sb for sl, sb, _ in self._supports(p, tilt_deg, bend_deg))
        g = self.geometry(p)
        pts = self.profile(p, arc_n=48)
        x_b = g["L"] / 2 - g["s_b"] + 1e-9
        lip = [q for q in pts if q[0] > x_b]
        body = [q for q in pts if q[0] <= x_b]
        gaps = []
        for ang in (45.0 - tilt_deg, -45.0 - tilt_deg):
            n = (math.cos(math.radians(ang)), math.sin(math.radians(ang)))
            sup_lip = max(x * n[0] + z * n[1] for x, z in lip)
            sup_body = max(x * n[0] + z * n[1] for x, z in body)
            gaps.append(sup_lip - sup_body)
        return min(gaps)

    def tilt_tolerance_deg(self, p: dict, step: float = 0.5, bend_deg: float = 0.0) -> float:
        """Largest tilt (deg, either way: the profile is symmetric) at which the body keeps
        `CORNER_MIN_GAP_MM` to both walls; 0 when the aligned pose already fails. With
        `bend_deg` the crown is bent (tooth form), and both tilt directions are tried; also for
        `tooth_prebent`, whose as-drawn crown is not symmetric."""
        both = bool(bend_deg) or self.form(p) == "tooth_prebent"
        tol = 0.0
        phi = step
        while phi < 45.0 and min(self.corner_gap(p, phi, bend_deg),
                                 self.corner_gap(p, -phi, bend_deg) if both else 1e9) >= CORNER_MIN_GAP_MM:
            tol = phi
            phi += step
        return tol

    def lip_compression_mm(self, p: dict, force_n: float = CORNER_FORCE_N) -> float:
        """Axial shortening (mm) of the lip from the edge to s_b under `force_n` along the
        bisector, aligned: a tapered bar of width W, thickness 2 h(s), nominal modulus
        (`CORNER_E_MPA`); the wall reactions' lateral parts cancel. An estimate the coupon
        replaces."""
        g = self.geometry(p)
        E = CORNER_E_MPA[self._material(p)]
        hb = max(self._h(g, g["s_b"]), g["t"] / 2)
        return force_n / (2 * g["W"] * E * math.tan(g["beta"])) * math.log(hb / (g["t"] / 2))

    def check(self, p: dict) -> list[str]:
        g = self.geometry(p)
        msgs = []
        if g["r"] < g["r_req"] - 1e-9:
            msgs.append(f"tip_corner_scraper: lip_radius_mm {g['r_req']:g} reduced to fit the "
                        f"{g['t']:g} mm lip at wedge_deg {g['wedge_deg']:g} (full round "
                        f"{g['r_max']:.2f} mm)")
        prebent = self.form(p) == "tooth_prebent"
        if prebent and self._material(p) not in PREBEND_MATERIALS:
            msgs.append(f"tip_corner_scraper: form tooth_prebent needs material "
                        f"{' or '.join(PREBEND_MATERIALS)}: a {self._material(p)} neck turns about 1 deg "
                        f"under the press and never reaches its stop, so the pre-bent crown would stay "
                        f"a dorsally tilted wedge; use form tooth")
        # the wedge outline: the tooth unbent, the pre-bent tooth pressed onto its stop
        gap = self.corner_gap({**p, "form": "tooth"} if prebent else p)
        if gap < CORNER_MIN_GAP_MM:
            # a short tip on a tall section steps up at the pin block; otherwise the flank itself
            # reaches the full section too close to the walls
            fix = ("raise length_mm" if g["s_full"] >= g["s_step"] - 1e-9
                   else "lower wedge_deg or lip_mm")
            msgs.append(f"tip_corner_scraper: the body stands {gap:.2f} mm off the corner walls "
                        f"with the edge seated (needs {CORNER_MIN_GAP_MM:g} mm) on a "
                        f"{g['H']:g} mm section; {fix}")
        ng = self.neck_geometry(p)
        if ng is None:
            return msgs
        if ng["neck"] < NECK_MIN_MM - 1e-9:
            msgs.append(f"tip_corner_scraper: neck_mm {ng['neck']:g} is under the "
                        f"{NECK_MIN_MM:g} mm wall minimum; raise neck_mm")
        if not ng["fits"]:
            msgs.append(f"tip_corner_scraper: no neck fits behind the lip ({ng['reason']}) on a "
                        f"{g['H']:g} mm section; raise length_mm or lower neck_mm")
            return msgs
        th = ng["theta_stop_deg"]
        if prebent:
            # pressed onto the stop the outline is the wedge's (checked above); as drawn, with no
            # press or a light one, the crown stands turned dorsally by prebend_deg
            pre = ng["prebend_deg"]
            if not self.edge_seats(p, 0.0):
                msgs.append(f"tip_corner_scraper: as drawn (crown pre-bent {pre:.1f} deg) the crown "
                            f"meets a wall before the nose: the edge does not seat; lower wedge_deg")
            gap_rest = self.corner_gap(p, 0.0, 0.0)
            if gap_rest < CORNER_MIN_GAP_MM and gap >= CORNER_MIN_GAP_MM:
                msgs.append(f"tip_corner_scraper: as drawn (crown pre-bent {pre:.1f} deg) the body "
                            f"stands {gap_rest:.2f} mm off the corner walls with the edge seated (needs "
                            f"{CORNER_MIN_GAP_MM:g} mm) on a {g['H']:g} mm section; raise length_mm "
                            f"or lower wedge_deg")
            return msgs
        if not self.edge_seats(p, th):
            msgs.append(f"tip_corner_scraper: on its stop ({th:.1f} deg) the crown meets a wall "
                        f"before the nose: the edge does not seat; lower wedge_deg")
        gap_stop = self.corner_gap(p, 0.0, th)
        if gap_stop < CORNER_MIN_GAP_MM and gap >= CORNER_MIN_GAP_MM:
            msgs.append(f"tip_corner_scraper: on its stop ({th:.1f} deg) the body stands "
                        f"{gap_stop:.2f} mm off the corner walls with the edge seated (needs "
                        f"{CORNER_MIN_GAP_MM:g} mm) on a {g['H']:g} mm section; raise length_mm "
                        f"or lower wedge_deg")
        return msgs

    def split_regions(self, p: dict, ng: dict) -> tuple[list, list]:
        """`tooth_prebent`: the two half-planes (x, z polygons, wedge frame) that split the
        outline into crown (distal) and body (proximal): the body's slit face x_k - slit/2 from
        above down to the keyhole centre K, then the neck's mid-line K, hinge, foot F and on past
        the dorsal face."""
        g = self.geometry(p)
        big = 4 * (g["L"] + g["H"])
        xk, zk = ng["x_k"], ng["z_k"]
        fx, fz = ng["foot"]
        n = math.hypot(fx - xk, fz - zk)
        ex, ez = fx + 3.0 * (fx - xk) / n, fz + 3.0 * (fz - zk) / n   # past the dorsal face
        xs = xk - NECK_SLIT_MM / 2
        distal = [(xs, big), (xs, zk), (xk, zk), (fx, fz), (ex, ez), (ex, -big), (big, -big), (big, big)]
        proximal = [(xs, big), (-big, big), (-big, -big), (ex, -big), (ex, ez), (fx, fz), (xk, zk), (xs, zk)]
        return distal, proximal

    def _rest_outline(self, p: dict, ng: dict) -> Part:
        """`tooth_prebent`: the as-drawn solid before the holes: the wedge outline split along
        the body's slit face x_k - slit/2 (down to the keyhole centre) and the neck's mid-line
        (keyhole centre K, hinge, foot F on the dorsal face); the distal part turned by
        -`prebend_deg` about the hinge (the edge toward -Z) and fused to the proximal part. The
        triangle hinge-K-turned K fills the sliver the turn opens in the neck's keyhole side;
        on the dorsal side the turned crown overlaps the body (the fusion takes the union)."""
        g = self.geometry(p)
        W = g["W"]
        pre = ng["prebend_deg"]
        hx, hz = ng["hinge"]
        xk, zk = ng["x_k"], ng["z_k"]
        distal, proximal = self.split_regions(p, ng)
        kt = self.turn((xk, zk), (hx, hz), -pre)

        def prism(poly) -> Part:
            with BuildPart() as b:
                with BuildSketch(Plane.XZ):
                    Polygon(*poly, align=None)
                extrude(amount=W / 2, both=True)
            return b.part

        wedge = prism(self.profile(p))
        body = wedge & prism(proximal)
        crown = (wedge & prism(distal)).rotate(Axis((hx, 0, hz), (0, 1, 0)), pre)
        return body + crown + prism([(hx, hz), (xk, zk), kt])

    def build(self, p: dict) -> Part:
        self._material(p)
        g = self.geometry(p)
        L, W, H = g["L"], g["W"], g["H"]
        ng = self.neck_geometry(p)
        rest = self._rest_outline(p, ng) if self.prebend_deg(ng) else None
        with BuildPart() as bp:
            if rest is not None:
                add(rest)
            else:
                with BuildSketch(Plane.XZ):
                    Polygon(*self.profile(p), align=None)
                extrude(amount=W / 2, both=True)
            with Locations((-L / 2 + PIN_EDGE, 0, -H / 2 + PIN_EDGE)):
                Cylinder(PIN_R, W + 2, rotation=(90, 0, 0), mode=Mode.SUBTRACT)
            d, ch = g["channel_depth"], g["channel"]
            with Locations((-L / 2 + d / 2 - 0.5, 0, H / 2 - g["wall"] - ch / 2)):
                Cylinder(ch / 2, d + 1, rotation=(0, 90, 0), mode=Mode.SUBTRACT)
            if ng is not None and ng["fits"]:
                # the keyhole (the neck's length) and the stop slit to the flexion face
                with Locations((ng["x_k"], 0, ng["z_k"])):
                    Cylinder(NECK_KEY_MM / 2, W + 2, rotation=(90, 0, 0), mode=Mode.SUBTRACT)
                z0, z1 = ng["z_k"], H / 2 + 1.0
                with Locations((ng["x_k"], 0, (z0 + z1) / 2)):
                    Box(NECK_SLIT_MM, W + 2, z1 - z0, mode=Mode.SUBTRACT)
        return bp.part

    def pin_holes(self, p: dict) -> dict:
        """The mech_in pin hole in the tip's chain frame (as `PadPlainCAD.pin_holes`)."""
        g = self.geometry(p)
        return {"pins": [[PIN_EDGE, -g["H"] + PIN_EDGE]], "L": g["L"], "W": g["W"], "H": g["H"]}

    def channel_ports(self, p: dict) -> list[dict]:
        g = self.geometry(p)
        return _ports(g["L"], g["H"], p, blind=g["channel_depth"])


__all__ = ["PadBristleCAD", "PadMicrospineCAD", "PadMiuraCAD", "PadPlainCAD", "PadPocketCAD",
           "PadScalesCAD", "PadTreadCAD",
           "TipBistableCAD", "TipCornerScraperCAD",
           "TipNailScoopCAD"]
