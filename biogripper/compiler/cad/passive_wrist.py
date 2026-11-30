"""Passive wrist bricks of scouting batch 1: `wrist_cross_flexure` and `wrist_waterbomb`.

Decision `docs/decisions/2026-10-14-passive-wrist-templates.md`; promotions in
`docs/decisions/2026-10-14-promotions-batch-01.md`. Both are multi-part bricks: `parts(p)` gives
the printed parts in their assembled pose (emitted one STL each by `assemble.py`), `build(p)`
the stack as one compound centred on the origin. Frame as `wrist.py`: +X along the flange
normal away from the robot, x = 0 on the mount face, Y and Z across. The axial length is
`passive_wrist_depth_mm(p)` (`biogripper/grammar/bricks.py`), which the MJCF body and the
validator's TCP offset use too. Rigid disks are PETG (PLA when the brick's material is PLA),
soft parts are separate parts, pinned or bolted (kit rule). Per-part print orientation and
material: `part_orientations(p)`, `part_materials(p)`.

`wrist_cross_flexure` (cross-axis flexural pivot, Domerg 2024): per axis one blade set, two
blades of `blade_len_mm` crossing at their midpoints at `CF_CROSS_DEG` (90 deg), thickness
`blade_t_mm` at the roots and `taper * blade_t_mm` at the crossing, width `blade_w_mm` along the
pivot axis, ending in two feet. The second pivot is the same blade set turned 90 deg about the
wrist axis on a shared middle disk. Each foot carries two M3 inserts (thread-forming screws in
2.5 mm pilots for TPU 95A) for screws from the far face of its disk. The hard stop at
+-`range_deg` is a pair of posts on the proximal foot that meet the distal foot. The blade set
prints with its pivot axis vertical (blades built from perimeters), the disks flat. Every
blade set is cut clear of the hub screws so they can be reached through the last pivot.

`wrist_waterbomb` (constant-force tapered waterbomb panels, Ni 2025): a ring of `panels`
trapezoidal panels on the faces of a polygonal frustum (lower side `base_mm`, legs at
`taper_deg` in the panel plane, free height `height_mm`), each with a waterbomb vertex pushed
`protrusion_mm` inwards at its centre (six creases: four to the corners, two horizontal to the
edge midpoints), plus creases along the panel edges. Facets are `facet_mm` thick, creases
`crease_mm` over a `CREASE_BAND_MM` band. The ring is one TPU 95A part printed axis vertical in
its protruded shape (the source's printed state; a crease is then a one-line wall in the
slice), with a vertical tab at each end that slides over a boss on the disk and takes one
radial 2 mm pin per panel. Disks 63 mm (`WB_DISK_D_MM`, iso50 footprint).
"""

from __future__ import annotations

import math

import numpy as np
from build123d import Axis, Compound, Face, Part, Plane, Shell, Solid, Vector, Wire

from biogripper.grammar.bricks import (
    CF_CROSS_DEG,
    CF_FOOT_MM,
    PW_DISK_MM,
    PW_MOUNT_DISK_MM,
    WB_DISK_D_MM,
    WB_TAB_MM,
    passive_wrist_depth_mm,
)

from .kit import (
    INSERT_DEPTH_MM,
    INSERT_R,
    M3_CLEAR_MM,
    M3_HEAD_CB_DEPTH_MM,
    M3_HEAD_CB_MM,
    PIN_R,
    compound,
    f,
    hub_pattern,
)

MIN_FEATURE_MM = 0.8          # YAML printability.min_feature_mm
MIN_WALL_MM = 0.8
CB_R = M3_HEAD_CB_MM / 2
ACCESS_R = CB_R + 0.25        # a screw head passes through the last blade set to the hub disk
DISK_ORIENT = "wrist_axis_vertical"   # disks flat on the bed (wrist axis X up)

# cross flexure
FOOT_W_MIN_MM = 8.0           # 4.0 mm insert bore with 2 mm walls
SCREW_EDGE_MM = INSERT_R + MIN_WALL_MM   # insert bore clear of the blade root
POST_T_MM = 3.0               # stop post thickness in the bending direction
POST_INSET_MM = 0.5           # post outer face inside the foot end
TPU_PILOT_MM = 2.5            # M3 thread-forming screw pilot in a TPU foot
CF_CABLE_D_MM = 8.0           # cable passage through the disks, on the 45 deg diagonal
EXT_MM = 2.0                  # blades run this far into the feet

# waterbomb
CREASE_BAND_MM = 1.2          # crease width along the surface
CREASE_MIN_MM = 0.40          # one 0.4 mm line (Arachne keeps beads down to 0.34 mm)
CREASE_RATIO_MAX = 0.75       # crease / facet thickness (source 0.29 to 0.72)
EMBED_MM = 0.5                # crease wall ends buried this deep in the tab rings
TAB_GAP_MM = 0.3              # tab ring ends below the panel edge (part of the crease band)
FIT_MM = 0.15                 # tab over boss, per side
BOSS_WALL_MM = 4.0
WB_CABLE_D_MM = 10.0
PIN_DEPTH_MM = 4.0            # pin hole into the boss below the tab
DISK_EDGE_MM = 0.5            # ring corner inside the disk rim


def _disk_material(p: dict) -> str:
    return "pla" if str(p.get("material", "petg")) == "pla" else "petg"


def _x_cyl(r: float, x0: float, x1: float, y: float = 0.0, z: float = 0.0) -> Solid:
    return Solid.make_cylinder(r, x1 - x0, Plane(origin=(x0, y, z), z_dir=(1, 0, 0)))


def _part(shape) -> Part:
    """A shape's solids as a Part (a Part around a bare solid reports no volume)."""
    return Part(Compound(list(shape.solids())).wrapped)


def _fuse(solids: list) -> Part:
    out = solids[0].fuse(*solids[1:]) if len(solids) > 1 else solids[0]
    return _part(out.clean())


def _cut(base, tools: list) -> Part:
    return _part(base.cut(*tools).clean()) if tools else _part(base)


def _prism(pts: list, direction: Vector) -> Solid:
    """Solid swept from the planar polygon `pts` along `direction`."""
    return Solid.extrude(Face(Wire.make_polygon([Vector(*q) for q in pts], close=True)),
                         direction)


def _slab(tri: np.ndarray, t: float) -> Solid:
    """Triangle `tri` (3 x 3) thickened by t, centred on its plane."""
    n = np.cross(tri[1] - tri[0], tri[2] - tri[0])
    n = n / np.linalg.norm(n)
    base = [tuple(q - n * t / 2) for q in tri]
    return _prism(base, Vector(*(n * t)))


def _inset(tri: np.ndarray, d: tuple[float, float, float]) -> np.ndarray:
    """Triangle with edge k (vertex k to k+1) moved d[k] towards the inside (negative: out)."""
    n = np.cross(tri[1] - tri[0], tri[2] - tri[0])
    n = n / np.linalg.norm(n)
    lines = []
    for k in range(3):
        a, b, c = tri[k], tri[(k + 1) % 3], tri[(k + 2) % 3]
        u = (b - a) / np.linalg.norm(b - a)
        m = np.cross(n, u)
        if np.dot(m, c - a) < 0:
            m = -m
        lines.append((a + m * d[k], u))
    out = []
    for k in range(3):   # vertex k is on edges k-1 and k
        (p1, u1), (p2, u2) = lines[k - 1], lines[k]
        A = np.stack([u1, -u2], axis=1)
        ts, *_ = np.linalg.lstsq(A, p2 - p1, rcond=None)
        out.append(p1 + u1 * ts[0])
    return np.array(out)


def _screws(x_face: float, t: float, pts: list, cb_from_low: bool) -> list[Solid]:
    """M3 clearance holes through a disk at (y, z) points, counterbored from one face."""
    out = []
    for y, z in pts:
        out.append(_x_cyl(M3_CLEAR_MM / 2, x_face - 1, x_face + t + 1, y, z))
        if cb_from_low:
            out.append(_x_cyl(CB_R, x_face - 1, x_face + M3_HEAD_CB_DEPTH_MM, y, z))
        else:
            out.append(_x_cyl(CB_R, x_face + t - M3_HEAD_CB_DEPTH_MM, x_face + t + 1, y, z))
    return out


def _inserts(x_face: float, pts: list) -> list[Solid]:
    """Kit insert bores from the low face of a disk, INSERT_DEPTH_MM deep."""
    return [_x_cyl(INSERT_R, x_face - 1, x_face + INSERT_DEPTH_MM, y, z) for y, z in pts]


class _PassiveWrist:
    name = ""

    def parts(self, p: dict) -> list[tuple[str, Part]]:
        raise NotImplementedError

    def build(self, p: dict) -> Part:
        L = passive_wrist_depth_mm(p)
        return compound([pt for _, pt in self.parts(p)]).translate((-L / 2, 0, 0))

    def depth(self, p: dict) -> float:
        return passive_wrist_depth_mm(p)


# --------------------------------------------------------------------------- cross flexure

class WristCrossFlexureCAD(_PassiveWrist):
    name = "wrist_cross_flexure"

    def geometry(self, p: dict) -> dict:
        axes = int(p.get("axes", 2))
        if axes not in (1, 2):
            raise ValueError(f"wrist_cross_flexure.axes={axes}: 1 or 2")
        mat = str(p.get("material", "petg"))
        if mat not in ("petg", "pla", "tpu95a"):
            raise ValueError(f"wrist_cross_flexure.material={mat!r}: petg, pla or tpu95a")
        L, t = f(p, "blade_len_mm", 20.0), f(p, "blade_t_mm", 1.2)
        w, taper = f(p, "blade_w_mm", 8.0), f(p, "taper", 1.0)
        d, rng = f(p, "outer_d_mm", 56.0), f(p, "range_deg", 30.0)
        h = math.radians(CF_CROSS_DEG / 2)
        a, s = L * math.cos(h), L * math.sin(h)          # axial and lateral span of a blade
        F = CF_FOOT_MM
        G = 2 * F + a                                    # disk face to disk face
        wf = max(w, FOOT_W_MIN_MM)
        root = t / (2 * math.cos(h))                     # half extent of a blade root on a foot
        # foot screws: clear of the blade root, and their counterbores on the middle disk
        # clear of the other pivot's foot (which spans +-wf/2 across them)
        u = max(s / 2 + root + SCREW_EDGE_MM, wf / 2 + CB_R + MIN_WALL_MM)
        fz = u + INSERT_R + 1.6                          # foot half length
        # stop posts on the proximal foot: their outer top edge meets the distal foot face
        # turned by range_deg about the crossing
        th = math.radians(rng)
        z_o = fz - POST_INSET_MM
        lam = (z_o - a / 2 * math.sin(th)) / math.cos(th)
        x_t = a / 2 * math.cos(th) - lam * math.sin(th)
        hp = x_t + a / 2                                 # post height over the proximal foot face
        r_c = math.sqrt(2) * (wf / 2 + CF_CABLE_D_MM / 2 + MIN_WALL_MM)
        t0, t1 = PW_MOUNT_DISK_MM, PW_DISK_MM
        x_disk = [0.0]                                   # low face of each disk
        x_piv = []                                       # crossing of each pivot
        x = t0
        for k in range(axes):
            x_piv.append(x + G / 2)
            x += G
            x_disk.append(x)
            x += t1
        return {"axes": axes, "mat": mat, "L": L, "t": t, "w": w, "taper": taper, "d": d,
                "R": d / 2, "rng": rng, "a": a, "s": s, "F": F, "G": G, "wf": wf, "root": root,
                "u": u, "fz": fz, "z_o": z_o, "hp": hp, "gap": a - hp, "r_c": r_c,
                "x_disk": x_disk, "x_piv": x_piv, "depth": x}

    # blade set of pivot 0 in its local frame: crossing at the origin, pivot axis Y, the
    # blades in the XZ plane flush with the foot face y = -wf/2 (that face goes on the bed)
    def _blades(self, g: dict, ext: float = EXT_MM) -> list[Solid]:
        h = math.radians(CF_CROSS_DEG / 2)
        y0 = -g["wf"] / 2
        t, tm, half = g["t"], g["taper"] * g["t"], g["L"] / 2
        out = []
        for sgn in (1, -1):
            u = np.array([math.cos(h), sgn * math.sin(h)])
            v = np.array([-u[1], u[0]])
            ends = [-(half + ext), -half, 0.0, half, half + ext]
            thick = [t, t, tm, t, t]
            top = [u * e + v * th / 2 for e, th in zip(ends, thick, strict=True)]
            bot = [u * e - v * th / 2 for e, th in zip(ends, thick, strict=True)]
            poly = top + bot[::-1]
            out.append(_prism([(q[0], y0, q[1]) for q in poly], Vector(0, g["w"], 0)))
        return out

    def blade_set(self, g: dict) -> Part:
        G, F, wf, fz, a = g["G"], g["F"], g["wf"], g["fz"], g["a"]
        y0 = -wf / 2
        solids = []
        for sx in (-1, 1):                                      # feet
            x0 = -G / 2 if sx < 0 else G / 2 - F
            solids.append(_prism([(x0, y0, -fz), (x0 + F, y0, -fz), (x0 + F, y0, fz),
                                  (x0, y0, fz)], Vector(0, wf, 0)))
        if g["hp"] > 0:                                         # stop posts
            for sz in (-1, 1):
                z1, z2 = sorted((sz * g["z_o"], sz * (g["z_o"] - POST_T_MM)))
                x0 = -a / 2 - 0.01
                solids.append(_prism([(x0, y0, z1), (-a / 2 + g["hp"], y0, z1),
                                      (-a / 2 + g["hp"], y0, z2), (x0, y0, z2)],
                                     Vector(0, wf, 0)))
        solids += self._blades(g)
        part = _fuse(solids)
        r = TPU_PILOT_MM / 2 if g["mat"] == "tpu95a" else INSERT_R
        tools = []
        for sz in (-1, 1):
            tools.append(_x_cyl(r, -G / 2 - 1, -G / 2 + INSERT_DEPTH_MM, 0.0, sz * g["u"]))
            tools.append(_x_cyl(r, G / 2 - INSERT_DEPTH_MM, G / 2 + 1, 0.0, sz * g["u"]))
        tools += [_x_cyl(ACCESS_R, -G / 2 - 1, G / 2 + 1, y, z) for y, z in hub_pattern()]
        return _cut(part, tools)

    def _foot_pts(self, g: dict, k: int) -> list[tuple[float, float]]:
        """(y, z) of the foot screws of pivot k in the wrist frame."""
        u = g["u"]
        return [(0.0, u), (0.0, -u)] if k == 0 else [(u, 0.0), (-u, 0.0)]

    def _cable(self, g: dict, x0: float, x1: float) -> Solid:
        c = g["r_c"] / math.sqrt(2)
        return _x_cyl(CF_CABLE_D_MM / 2, x0 - 1, x1 + 1, c, c)

    def disks(self, g: dict) -> list[Part]:
        R, axes = g["R"], g["axes"]
        out = []
        for j, x0 in enumerate(g["x_disk"]):
            t = PW_MOUNT_DISK_MM if j == 0 else PW_DISK_MM
            disk = _x_cyl(R, x0, x0 + t)
            tools = [self._cable(g, x0, x0 + t)]
            if j == 0:                                   # mount side: kit inserts, pivot 0 feet
                tools += _inserts(x0, hub_pattern())
                tools += _screws(x0, t, self._foot_pts(g, 0), cb_from_low=True)
            else:
                # distal foot of pivot j-1: screws counterbored from the far (distal) face
                tools += _screws(x0, t, self._foot_pts(g, j - 1), cb_from_low=False)
                if j < axes:                             # middle disk: proximal foot of pivot j
                    tools += _screws(x0, t, self._foot_pts(g, j), cb_from_low=True)
                else:                                    # hub side: kit clearance, cb inside
                    tools += _screws(x0, t, hub_pattern(), cb_from_low=True)
            out.append(_cut(disk, tools))
        return out

    def parts(self, p: dict) -> list[tuple[str, Part]]:
        g = self.geometry(p)
        bs = self.blade_set(g)
        disks = self.disks(g)
        out = [("disk0", disks[0])]
        for k in range(g["axes"]):
            b = bs.rotate(Axis.X, 90 * k) if k else bs
            out.append((f"blades{k}", b.translate((g["x_piv"][k], 0, 0))))
            out.append((f"disk{k + 1}", disks[k + 1]))
        return out

    def part_orientations(self, p: dict) -> dict[str, str]:
        axes = int(p.get("axes", 2))
        o = {f"disk{j}": DISK_ORIENT for j in range(axes + 1)}
        # pivot axis vertical: Y for pivot 0, Z for pivot 1 (blades flush with the low face)
        o.update({"blades0": "pin_axis_vertical", "blades1": "flat"})
        return {k: v for k, v in o.items() if k != "blades1" or axes == 2}

    def part_materials(self, p: dict) -> dict[str, str]:
        axes = int(p.get("axes", 2))
        m = {f"disk{j}": _disk_material(p) for j in range(axes + 1)}
        m.update({f"blades{k}": str(p.get("material", "petg")) for k in range(axes)})
        return m

    def check(self, p: dict) -> list[str]:
        g = self.geometry(p)
        n = self.name
        msg = []
        tm = g["taper"] * g["t"]
        if tm < MIN_FEATURE_MM - 1e-9:
            msg.append(f"{n}: blade {tm:.2f} mm thick at the crossing (taper x blade_t_mm), "
                       f"under the {MIN_FEATURE_MM} mm minimum feature")
        if g["R"] < 21.0 + CB_R + MIN_WALL_MM:
            msg.append(f"{n}: outer_d_mm {g['d']:.1f} cannot carry the kit hub pattern "
                       f"(42 mm circle, 6.5 mm counterbores): at least "
                       f"{2 * (21.0 + CB_R + MIN_WALL_MM):.1f} mm")
        if g["fz"] + MIN_WALL_MM > g["R"]:
            msg.append(f"{n}: blade-set feet reach {g['fz']:.1f} mm from the axis, outside the "
                       f"{g['d']:.0f} mm disks; raise outer_d_mm or shorten blade_len_mm")
        if g["hp"] <= 0:
            msg.append(f"{n}: range_deg {g['rng']:.0f} is beyond the feet's own contact; "
                       f"no stop post fits")
        elif g["gap"] < 0.5:
            msg.append(f"{n}: stop gap {g['gap']:.2f} mm at rest for range_deg "
                       f"{g['rng']:.0f}; under 0.5 mm the pivot cannot be assembled reliably")
        if g["r_c"] + CF_CABLE_D_MM / 2 + MIN_WALL_MM > g["R"]:
            msg.append(f"{n}: no room for the {CF_CABLE_D_MM:.0f} mm cable passage")
        # the hub screw access must not cut into the blades themselves
        blades = _fuse(self._blades(g, ext=0.0))           # the free length only
        cut = 0.0
        for y, z in hub_pattern():
            hit = blades.intersect(_x_cyl(ACCESS_R, -g["G"], g["G"], y, z))
            cut += sum(sol.volume for sol in hit.solids()) if hit is not None else 0.0
        if cut > 1e-3:
            msg.append(f"{n}: hub screw access cuts {cut:.1f} mm3 from the blades; narrow "
                       f"blade_w_mm or shorten blade_len_mm")
        return msg

    def channel_ports(self, p: dict) -> list[dict]:
        g = self.geometry(p)
        c = g["r_c"] / math.sqrt(2)
        return [{"name": "cable", "kind": "dxl3", "point": [0.0, c, c], "dir": [1.0, 0.0, 0.0],
                 "diameter_mm": CF_CABLE_D_MM, "length_mm": g["depth"]}]

    def hardware(self, p: dict) -> list[dict]:
        """Screws the brick needs besides its kit inserts (BOM)."""
        axes = int(p.get("axes", 2))
        kind = "m3_thread_forming_screw" if str(p.get("material")) == "tpu95a" else "m3_screw"
        return [{"part": "wrist_foot_screw", "material": kind, "qty": 4 * axes}]


# --------------------------------------------------------------------------- waterbomb

class WristWaterbombCAD(_PassiveWrist):
    name = "wrist_waterbomb"

    def geometry(self, p: dict) -> dict:
        n = int(p.get("panels", 4))
        if n < 3:
            raise ValueError(f"wrist_waterbomb.panels={n}: at least 3")
        H, b = f(p, "height_mm", 32.5), f(p, "base_mm", 40.0)
        tau = math.radians(f(p, "taper_deg", 4.0))
        dp, c, fc = f(p, "protrusion_mm", 3.0), f(p, "crease_mm", 0.54), f(p, "facet_mm", 1.5)
        tp = math.tan(math.pi / n)
        delta = math.tan(tau) / tp
        hs = H / math.sqrt(1 - delta ** 2)              # slant height of a panel
        bu = b - 2 * hs * math.tan(tau)                  # upper side
        rb, rt = b / (2 * tp), bu / (2 * tp)             # apothems (mid-surface)
        beta = math.atan2(rb - rt, H)
        e = WB_TAB_MM
        t0, t1 = PW_MOUNT_DISK_MM, PW_DISK_MM
        xb, xt = t0 + e, t0 + e + H                      # panel bottom and top edges
        # clock the panels so their pins sit farthest from the hub screws
        pat = [math.degrees(math.atan2(z, y)) for y, z in hub_pattern()]
        best = max((min(abs((k * 360 / n + s - a + 180) % 360 - 180) for k in range(n)
                        for a in pat), s) for s in np.arange(0.0, 360.0 / n, 0.5))
        psi0 = float(best[1])
        corner_out = b / (2 * math.sin(math.pi / n)) + fc / 2 / math.cos(math.pi / n)
        return {"n": n, "H": H, "b": b, "bu": bu, "tau": tau, "dp": dp, "c": c, "fc": fc,
                "rb": rb, "rt": rt, "beta": beta, "e": e, "t0": t0, "t1": t1, "xb": xb,
                "xt": xt, "psi0": psi0, "R": WB_DISK_D_MM / 2, "corner_out": corner_out,
                "depth": passive_wrist_depth_mm(p)}

    @staticmethod
    def _pt(x: float, r: float, phi_deg: float) -> np.ndarray:
        ph = math.radians(phi_deg)
        return np.array([x, r * math.cos(ph), r * math.sin(ph)])

    def panel_points(self, g: dict, k: int) -> dict:
        n = g["n"]
        psi = g["psi0"] + 360.0 * k / n
        hb, ht = g["b"] / (2 * math.sin(math.pi / n)), g["bu"] / (2 * math.sin(math.pi / n))
        BL, BR = self._pt(g["xb"], hb, psi - 180 / n), self._pt(g["xb"], hb, psi + 180 / n)
        TL, TR = self._pt(g["xt"], ht, psi - 180 / n), self._pt(g["xt"], ht, psi + 180 / n)
        M = (self._pt(g["xb"], g["rb"], psi) + self._pt(g["xt"], g["rt"], psi)) / 2
        er = self._pt(0.0, 1.0, psi)
        nrm = er * math.cos(g["beta"]) + np.array([math.sin(g["beta"]), 0, 0])
        C = M - g["dp"] * nrm
        return {"psi": psi, "BL": BL, "BR": BR, "TL": TL, "TR": TR, "ML": (BL + TL) / 2,
                "MR": (BR + TR) / 2, "C": C}

    def _ring_ring(self, g: dict, x0: float, x1: float, apothem: float) -> Solid:
        """Polygonal tube of the panel clocking, wall fc centred on `apothem`."""
        n, fc = g["n"], g["fc"]

        def poly(ap: float) -> list:
            rr = ap / math.cos(math.pi / n)
            return [tuple(self._pt(x0, rr, g["psi0"] + 360.0 * (k + 0.5) / n)) for k in range(n)]
        outer = _prism(poly(apothem + fc / 2), Vector(x1 - x0, 0, 0))
        inner = _prism(poly(apothem - fc / 2), Vector(x1 - x0, 0, 0))
        return outer.cut(inner)

    def _pin_holes(self, g: dict, x: float, apothem: float) -> list[Solid]:
        out = []
        for k in range(g["n"]):
            psi = g["psi0"] + 360.0 * k / g["n"]
            er = self._pt(0.0, 1.0, psi)
            start = self._pt(x, apothem - g["fc"] / 2 - FIT_MM - PIN_DEPTH_MM, psi)
            length = g["fc"] + FIT_MM + PIN_DEPTH_MM + 3.0
            out.append(Solid.make_cylinder(PIN_R, length, Plane(origin=tuple(start),
                                                                  z_dir=tuple(er))))
        return out

    def _crease_wall(self, g: dict) -> Solid:
        """The panel ring at crease thickness as one closed polyhedron: the mid-surface (a
        vertical band into each tab, four triangles per panel around its vertex C) offset by
        +-c/2. Each offset vertex lies c/2 off the planes of its adjacent faces (exact where two
        planes meet, least squares where more do), so the ring's corners are mitred and keep
        the full crease thickness. Watertight by construction, no boolean."""
        n, c = g["n"], g["c"]
        s = 2 * math.sin(math.pi / n)
        hb, ht = g["b"] / s, g["bu"] / s
        x0, x1 = g["t0"] + EMBED_MM, g["t0"] + 2 * g["e"] + g["H"] - EMBED_MM
        ang = [g["psi0"] + 360.0 * (j - 0.5) / n for j in range(n)]   # corner j: left of panel j
        pts: list[np.ndarray] = []

        def add(q: np.ndarray) -> int:
            pts.append(q)
            return len(pts) - 1
        B0 = [add(self._pt(x0, hb, a)) for a in ang]
        B = [add(self._pt(g["xb"], hb, a)) for a in ang]
        T = [add(self._pt(g["xt"], ht, a)) for a in ang]
        T1 = [add(self._pt(x1, ht, a)) for a in ang]
        Cs = [add(self.panel_points(g, k)["C"]) for k in range(n)]
        tris = []
        for j in range(n):
            k = (j + 1) % n
            tris += [(B0[j], B0[k], B[k]), (B0[j], B[k], B[j]),
                     (T[j], T[k], T1[k]), (T[j], T1[k], T1[j]),
                     (Cs[j], B[j], B[k]), (Cs[j], B[k], T[k]), (Cs[j], T[k], T[j]),
                     (Cs[j], T[j], B[j])]
        V = np.array(pts)
        normals, oriented = [], []
        for t in tris:
            a, b, cc = V[list(t)]
            nr = np.cross(b - a, cc - a)
            cen = (a + b + cc) / 3
            if np.dot(nr, [0.0, cen[1], cen[2]]) < 0:          # outward
                t, nr = (t[0], t[2], t[1]), -nr
            oriented.append(t)
            normals.append(nr / np.linalg.norm(nr))
        adj: dict[int, list] = {}
        for t, nr in zip(oriented, normals, strict=True):
            for v in t:
                adj.setdefault(v, []).append(np.round(nr, 9))
        off = np.zeros_like(V)
        for v, ns in adj.items():
            N = np.unique(np.array(ns), axis=0)
            o, *_ = np.linalg.lstsq(N, np.full(len(N), c / 2), rcond=None)
            if np.linalg.norm(o) > 2 * c:                         # ill-conditioned: plain normal
                m = N.mean(axis=0)
                o = m / np.linalg.norm(m) * c / 2
            off[v] = o
        out, inn = V + off, V - off

        def tri(a, b, cc) -> Face:
            return Face(Wire.make_polygon([Vector(*a), Vector(*b), Vector(*cc)], close=True))
        faces = []
        for a, b, cc in oriented:
            faces += [tri(out[a], out[b], out[cc]), tri(inn[a], inn[cc], inn[b])]
        for ring_ids in (B0, T1):                                 # end rims, buried in the tabs
            for j in range(n):
                a, b = ring_ids[j], ring_ids[(j + 1) % n]
                faces += [tri(out[a], inn[a], inn[b]), tri(out[a], inn[b], out[b])]
        solid = Solid(Shell(faces))
        if solid.volume < 0:
            solid = Solid(solid.wrapped.Reversed())
        return solid

    def ring(self, g: dict) -> Part:
        fc, w2 = g["fc"], CREASE_BAND_MM / 2
        tab_in = CREASE_BAND_MM - TAB_GAP_MM             # crease band at a tab: CREASE_BAND_MM
        pads = []
        for k in range(g["n"]):
            q = self.panel_points(g, k)
            C, BL, BR, TL, TR, ML, MR = (q[s] for s in ("C", "BL", "BR", "TL", "TR", "ML", "MR"))
            # facets at full thickness, inset half a crease band from every crease (the
            # horizontal creases C-ML and C-MR split the side facets); the pads touch only the
            # crease wall, never each other
            for tri, d in (((C, BL, BR), (w2, tab_in, w2)),
                           ((C, BR, MR), (w2, w2, w2)), ((C, MR, TR), (w2, w2, w2)),
                           ((C, TR, TL), (w2, tab_in, w2)),
                           ((C, TL, ML), (w2, w2, w2)), ((C, ML, BL), (w2, w2, w2))):
                pads.append(_slab(_inset(np.array(tri), d), fc))
        t0, e, H = g["t0"], g["e"], g["H"]
        pads.append(self._ring_ring(g, t0, g["xb"] - TAB_GAP_MM, g["rb"]))
        pads.append(self._ring_ring(g, g["xt"] + TAB_GAP_MM, t0 + 2 * e + H, g["rt"]))
        part = _fuse([self._crease_wall(g), *pads])
        holes = self._pin_holes(g, t0 + e / 2, g["rb"]) + \
            self._pin_holes(g, t0 + 1.5 * e + H, g["rt"])
        return _cut(part, holes)

    def _boss(self, g: dict, x0: float, x1: float, apothem_tab: float) -> Solid:
        n = g["n"]
        ap = apothem_tab - g["fc"] / 2 - FIT_MM

        def poly(a: float) -> list:
            rr = a / math.cos(math.pi / n)
            return [tuple(self._pt(x0, rr, g["psi0"] + 360.0 * (k + 0.5) / n)) for k in range(n)]
        boss = _prism(poly(ap), Vector(x1 - x0, 0, 0))
        if ap - BOSS_WALL_MM > WB_CABLE_D_MM / 2 + MIN_WALL_MM:
            boss = boss.cut(_prism(poly(ap - BOSS_WALL_MM), Vector(x1 - x0, 0, 0)))
        return boss

    def disks(self, g: dict) -> tuple[Part, Part]:
        R, t0, t1, e, H = g["R"], g["t0"], g["t1"], g["e"], g["H"]
        boss_h = e - 0.5
        mount = _x_cyl(R, 0.0, t0).fuse(self._boss(g, t0 - 0.01, t0 + boss_h, g["rb"]))
        tools = _inserts(0.0, hub_pattern()) + [_x_cyl(WB_CABLE_D_MM / 2, -1, t0 + e + 1)]
        tools += self._pin_holes(g, t0 + e / 2, g["rb"])
        mount = _cut(mount.clean(), tools)
        xh = t0 + 2 * e + H                              # hub disk inner face
        hub = _x_cyl(R, xh, xh + t1).fuse(self._boss(g, xh - boss_h, xh + 0.01, g["rt"]))
        tools = [_x_cyl(WB_CABLE_D_MM / 2, xh - e - 1, xh + t1 + 1)]
        tools += self._pin_holes(g, t0 + 1.5 * e + H, g["rt"])
        for y, z in hub_pattern():
            # clearance hole, counterbore from the inner face, continued through the boss so
            # the screw goes in before the ring is pinned on (and out after it is pulled off)
            tools.append(_x_cyl(M3_CLEAR_MM / 2, xh - 1, xh + t1 + 1, y, z))
            tools.append(_x_cyl(CB_R, xh - e - 1, xh + M3_HEAD_CB_DEPTH_MM, y, z))
        hub = _cut(hub.clean(), tools)
        return mount, hub

    def parts(self, p: dict) -> list[tuple[str, Part]]:
        g = self.geometry(p)
        mount, hub = self.disks(g)
        return [("disk0", mount), ("ring", self.ring(g)), ("disk1", hub)]

    def part_orientations(self, p: dict) -> dict[str, str]:
        # the hub disk's boss is on its proximal face: it prints the other way up
        return {"disk0": DISK_ORIENT, "ring": DISK_ORIENT, "disk1": "wrist_axis_reversed"}

    def part_materials(self, p: dict) -> dict[str, str]:
        # the YAML's material enum is the panels' (tpu95a); the disks are PETG (PLA also works)
        return {"disk0": "petg", "ring": str(p.get("material", "tpu95a")), "disk1": "petg"}

    def check(self, p: dict) -> list[str]:
        g = self.geometry(p)
        n = self.name
        msg = []
        if g["c"] < CREASE_MIN_MM - 1e-9:
            msg.append(f"{n}: crease_mm {g['c']:.2f} under one {CREASE_MIN_MM} mm line; the "
                       f"slice would drop it")
        if g["c"] > CREASE_RATIO_MAX * g["fc"] + 1e-9:
            msg.append(f"{n}: crease_mm {g['c']:.2f} is {g['c'] / g['fc']:.2f} of facet_mm "
                       f"{g['fc']:.2f}; above {CREASE_RATIO_MAX} the creases do not lead the "
                       f"fold")
        lim = g["R"] - DISK_EDGE_MM
        if g["corner_out"] > lim:
            bmax = 2 * math.sin(math.pi / g["n"]) * (lim - g["fc"] / 2 / math.cos(math.pi / g["n"]))
            msg.append(f"{n}: ring corners at {g['corner_out']:.1f} mm from the axis, outside "
                       f"the {WB_DISK_D_MM:.0f} mm disks; {g['n']} panels need base_mm <= "
                       f"{bmax:.1f}")
        ap_top = g["rt"] - g["fc"] / 2 - FIT_MM
        if ap_top < WB_CABLE_D_MM / 2 + MIN_WALL_MM + 2 * PIN_R:
            msg.append(f"{n}: upper side {g['bu']:.1f} mm leaves no room for the hub boss "
                       f"around the {WB_CABLE_D_MM:.0f} mm cable passage; lower taper_deg or "
                       f"height_mm")
        # pins in the hub boss must stay clear of the hub screw counterbores
        x_pin = g["t0"] + 1.5 * g["e"] + g["H"]
        for k in range(g["n"]):
            psi = math.radians(g["psi0"] + 360.0 * k / g["n"])
            ur = np.array([math.cos(psi), math.sin(psi)])
            for y, z in hub_pattern():
                q = np.array([y, z])
                along = float(np.dot(q, ur))
                dist = abs(float(ur[0] * q[1] - ur[1] * q[0]))
                inner = g["rt"] - g["fc"] / 2 - FIT_MM - PIN_DEPTH_MM
                if along > inner - CB_R and dist < CB_R + PIN_R + MIN_WALL_MM:
                    msg.append(f"{n}: pin {k} of the hub boss (x {x_pin:.1f} mm) runs into a "
                               f"hub screw counterbore")
        return msg

    def channel_ports(self, p: dict) -> list[dict]:
        g = self.geometry(p)
        return [{"name": "cable", "kind": "dxl3", "point": [0.0, 0.0, 0.0],
                 "dir": [1.0, 0.0, 0.0], "diameter_mm": WB_CABLE_D_MM, "length_mm": g["depth"]}]

    def hardware(self, p: dict) -> list[dict]:
        """Pins the brick needs besides its kit inserts (BOM): one per panel and end."""
        g = self.geometry(p)
        length = math.ceil(g["fc"] + FIT_MM + PIN_DEPTH_MM)
        return [{"part": "wrist_pin", "material": f"steel_dowel_2x{length}",
                 "qty": 2 * int(p.get("panels", 4))}]


__all__ = ["WristCrossFlexureCAD", "WristWaterbombCAD"]
