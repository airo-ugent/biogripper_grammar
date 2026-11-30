"""Ray-traced stills of one compiled finger fully assembled on a bench plate (straight pose).

    uv run python scripts/assembled_render.py --compile build/x/<id>/compile.json \
        --design build/x/design.json --out-dir scratchpad/render [--spp 128] [--finger 0]

Placement (no guessing, every number from the compiler's own rules):
- Finger frame (`channels.json`): x along the chain from the proximal joint plane of segment 0,
  z = 0 on the flexion face, y the mid-plane. A segment's part frame is centred on its box
  (vertebra.py), so its centre sits at (x0 + L / 2, 0, -H / 2) with x0 from `channels.json`,
  L its chain length and H its effective height (`segment_context`, as `compile_design` emits
  it). The root sits proximal of x = 0, centre (-L_root / 2, 0, -H_root / 2); the tip distal of
  the chain end, centre (x_end + L_tip / 2, 0, -H_tip / 2). Flexion faces are flush at z = 0.
- Pins: one grey 2 mm pin at every pin hole the templates cut (vertebra `geometry()`: pins_x,
  pin_z; root and tip: PIN_EDGE from the distal / proximal face and the dorsal face).
- Return strip: its STL laid against the dorsal side from the root joint (x = 0) to the chain
  end, bent over the dorsal corners of the segments (lower convex hull of the corners): the
  strip is TPU and the segments taper, so a straight strip cannot touch them all. With a
  `joints.json` (compiler, from 2026-10-16) the strip follows the compiler's contact line by arc
  length, its yoke holes on the root and tip pins (docs/decisions/2026-10-16-chain-joint-links.md).
- World: finger +X = world up, finger +Z (flexion side) = world +X, finger +Y = world -Y.
  The root's proximal face stands on the bench plate (top at z = 0). The tendon must enter the
  root from below through the plate hole, so the XL330 hangs under the plate on a spacer block,
  lying with its long side along world X and its horn axis along world Y, and the plate stands on two legs (render choices; the plate,
  legs, spacer and servo box are the only fixed numbers here).
- Tendon: spool rim (tangent, vertical) up through the plate hole, the root channel and every
  segment's tendon ports to the end of the tip's blind hole, plus one wrap on the drum.
- One-piece chains (2026-11-03, docs/decisions/2026-11-03-vertebra-chain-integrity.md): a part
  `f<i>_chain<a>` replaces its segments (and tip); `joints.json` gives its centre in the finger
  frame, and only the pins the compiler uses (strip anchors, loops) are drawn. The servo box,
  horn and horn offset come from the spool's servo model (`kit.servo`, hardware/servos.yaml).
- Views: `iso`, `side`, `joint` (close-up of joint `--joint`), `spool` (the spool on the horn).

Mitsuba 3 on the CPUs (llvm variant, at most 32 Dr.Jit threads); restricted designs refused.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import pathlib
import shutil

import numpy as np

from biogripper.viz import mitsuba_render as MR
from biogripper.viz.geoms import Item, smooth_mesh, write_ply
from biogripper.viz.still import check_unrestricted, load_design_for

COLOURS = {"tpu95a": (0.2, 0.2, 0.22), "pla": (0.9, 0.9, 0.88), "petg": (0.55, 0.62, 0.72)}
TENDON_RGB = (0.8, 0.1, 0.1)
TENDON_D = 0.7
PIN_RGB = (0.6, 0.6, 0.62)
PLATE = (120.0, 60.0, 10.0)          # bench plate x, y, z (mm), top at z = 0
LEG_W, LEG_H = 10.0, 45.0            # two legs under the plate's x ends
SERVO = (34.0, 26.0, 20.0)           # XL330 lying down: case H along world x, D (horn axis) y, W z
HORN_FROM_TOP, HORN_R, HORN_T = 10.0, 6.0, 3.0   # hardware/interfaces/dxl.md estimates
SPOOL_DROP = 22.0                    # plate underside to the spool axis
MAX_THREADS = 32

# finger frame -> world: finger x -> world z, finger y -> world -y, finger z -> world x
R_FINGER = np.array([[0.0, 0.0, 1.0], [0.0, -1.0, 0.0], [1.0, 0.0, 0.0]])
# spool part frame (horn axis z, horn side -z) -> world: z -> -y (horn side faces +y)
R_SPOOL = np.array([[1.0, 0.0, 0.0], [0.0, 0.0, -1.0], [0.0, 1.0, 0.0]])


def resolve(design, reg, finger: int) -> dict:
    """Effective parameters of root, segments, tip, return strip and spool, as compile_design
    passes them to the templates."""
    from biogripper.compiler.cad.base import load_cad
    from biogripper.grammar.bricks import with_defaults
    from biogripper.grammar.effective import (
        built_section_mm,
        finger_context,
        segment_context,
        tip_section_mm,
    )

    f = design.fingers[finger]

    def eff(b, extra=None):
        p = with_defaults(b, reg[b.type])
        for k, v in (extra or {}).items():
            if k not in b.params:
                p[k] = v
        return p

    route = with_defaults(f.tendons[0].route, reg[f.tendons[0].route.type]) if f.tendons else {}
    ch = float(route.get("channel_mm", 1.5))
    segs = []
    for s, p in zip(f.segments, segment_context(f, reg), strict=True):
        cad = load_cad(reg[s.type])
        L = float(cad.chain_length(p)) if hasattr(cad, "chain_length") else float(p["pitch_mm"])
        # the segment's built section, as the MJCF box (2026-10-26; `section_mm` has no flexure,
        # fin_ray or dxl_joint height and failed on those fingers)
        w, h = built_section_mm(s.type, p, reg)
        segs.append({"type": s.type, "p": p, "cad": cad, "L": L, "W": float(w), "H": float(h)})
    # the root takes the compiler's first-segment height (`finger_context`, the compiled root)
    root_p = eff(f.root, {"seg_height_mm": finger_context(f, reg)["seg_h"], "channel_mm": ch})
    root_cad = load_cad(reg[f.root.type])
    tw, th = tip_section_mm(f, reg)   # the compiler's tip section (2026-10-26)
    tip_p = eff(f.tip, {"width_mm": tw, "height_mm": th, "channel_mm": ch})
    chain = sum(s["L"] for s in segs)
    out = {"ch": ch, "segs": segs, "root_p": root_p, "root_cad": root_cad, "tip_p": tip_p,
           "tip_cad": load_cad(reg[f.tip.type]), "chain": chain}
    if f.antagonist is not None:
        out["ret_p"] = eff(f.antagonist, {"length_mm": chain})
        out["ret_cad"] = load_cad(reg[f.antagonist.type])
    if f.tendons and f.tendons[0].actuator.type == "spool":
        sp = eff(f.tendons[0].actuator)
        out["spool_p"] = sp
        out["spool_cad"] = load_cad(reg["spool"])
        from biogripper.compiler.cad.kit import servo as servo_model

        out["servo"] = servo_model(str(sp.get("servo", "xl330_m288")))
    return out


def lower_hull(pts: list[tuple[float, float]]) -> list[tuple[float, float]]:
    """Chain of the convex hull below the points (smallest z), sorted by x."""
    P = sorted(set(pts))
    hull: list[tuple[float, float]] = []
    for p in P:
        while len(hull) >= 2:
            (x1, z1), (x2, z2) = hull[-2], hull[-1]
            if (x2 - x1) * (p[1] - z1) - (z2 - z1) * (p[0] - x1) <= 0:   # not a left turn
                hull.pop()
            else:
                break
        hull.append(p)
    return hull


class Scene:
    def __init__(self, work: pathlib.Path, off: np.ndarray, R: np.ndarray | None = None,
                 items: list[Item] | None = None):
        self.work = work
        self.off = off            # finger frame origin in the world (mm)
        self.R = R_FINGER if R is None else np.asarray(R, float)
        self.items: list[Item] = [] if items is None else items

    def finger_to_world(self, P: np.ndarray) -> np.ndarray:
        return np.asarray(P, float) @ self.R.T + self.off

    def ribbon(self, name: str, pts, wdir, w: float, t: float, rgb, subject=True) -> None:
        """A flat strip `w` x `t` mm along the polyline `pts` (world mm), its width along
        `wdir`: one closed box mesh per segment."""
        P = np.asarray(pts, float)
        V, F = [], []
        for a, b in itertools.pairwise(P):
            d = b - a
            if np.linalg.norm(d) < 1e-9:
                continue
            e = d / np.linalg.norm(d)
            wv = np.asarray(wdir, float) - np.dot(wdir, e) * e
            wv /= np.linalg.norm(wv)
            tv = np.cross(e, wv)
            k = len(V)
            for p0 in (a, b):
                for sw, st in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                    V.append(p0 + sw * w / 2 * wv + st * t / 2 * tv)
            q = [(0, 1, 2), (0, 2, 3), (4, 6, 5), (4, 7, 6)]
            for j in range(4):
                j1 = (j + 1) % 4
                q += [(j, 4 + j, 4 + j1), (j, 4 + j1, j1)]
            F += [(k + x, k + y, k + z) for x, y, z in q]
        if V:
            self.mesh(name, np.array(V), np.array(F, int), rgb, subject)

    def mesh(self, name: str, V_world_mm: np.ndarray, F: np.ndarray, rgb, subject=True) -> None:
        V = np.asarray(V_world_mm) * 1e-3
        V2, F2, N = smooth_mesh(V, F)
        p = self.work / f"{name}.ply"
        write_ply(p, V2, F2, N)
        self.items.append(Item(kind="mesh", material=f"c_{name}", rgb=tuple(rgb), M=np.eye(4),
                               mesh=str(p), name=name, subject=subject, pts=V2))

    def box(self, name: str, lo, hi, rgb, subject=True) -> None:
        lo, hi = np.asarray(lo, float), np.asarray(hi, float)
        M = np.eye(4)
        M[:3, 3] = (lo + hi) / 2 * 1e-3
        half = tuple((hi - lo) / 2 * 1e-3)
        corners = np.array(np.meshgrid(*zip(lo, hi))).reshape(3, -1).T * 1e-3
        self.items.append(Item(kind="box", material=f"c_{name}", rgb=tuple(rgb), M=M, size=half,
                               name=name, subject=subject, pts=corners))

    def cyl(self, name: str, a, b, r: float, rgb, subject=True) -> None:
        a, b = np.asarray(a, float) * 1e-3, np.asarray(b, float) * 1e-3
        d = b - a
        n = float(np.linalg.norm(d))
        if n < 1e-9:
            return
        z = d / n
        x = np.cross(z, [0, 0, 1.0]) if abs(z[2]) < 0.9 else np.cross(z, [1.0, 0, 0])
        x /= np.linalg.norm(x)
        y = np.cross(z, x)
        M = np.eye(4)
        M[:3, :3] = np.stack([x, y, z], 1)
        M[:3, 3] = (a + b) / 2
        self.items.append(Item(kind="cylinder", material=f"c_{name}", rgb=tuple(rgb), M=M,
                               size=(r * 1e-3, n / 2), name=name, subject=subject,
                               pts=np.stack([a, b])))


def load_stl(path: pathlib.Path) -> tuple[np.ndarray, np.ndarray]:
    import trimesh

    tm = trimesh.load_mesh(path)
    return np.asarray(tm.vertices, float), np.asarray(tm.faces, int)


def build(compile_json: pathlib.Path, design_json: pathlib.Path | None, finger: int,
          work: pathlib.Path, frame: tuple[np.ndarray, np.ndarray] | None = None,
          items: list[Item] | None = None) -> tuple[list[Item], dict]:
    """One finger on the bench plate; with `frame` (R, off: finger frame to world, mm) the
    finger only (no plate, servo or spool, no tendon drawn; `info["tendon_path_world_mm"]` gives
    its path), its items appended to `items` and pins named per finger (palm mode)."""
    from biogripper.compiler.cad.tips import PIN_EDGE as TIP_PIN_EDGE
    from biogripper.grammar.bricks import load_registry

    data = json.loads(compile_json.read_text())
    check_unrestricted(compile_json, data)
    d, dpath = load_design_for(compile_json, design_json)
    reg = load_registry()
    folder = compile_json.parent
    chans = json.loads((folder / "channels.json").read_text())
    fch = next(c for c in chans["fingers"] if c["finger"] == finger)
    parts = {p["name"]: p for p in data["parts"]}
    pre = f"f{finger}_"

    def stl(name: str) -> pathlib.Path:
        s = pathlib.Path(parts[name]["stl"])
        return s if s.is_absolute() and s.exists() else folder / s.name

    def rgb(name: str):
        return COLOURS.get(str(parts[name]["material"]), (0.6, 0.6, 0.6))

    g = resolve(d, reg, finger)
    segs = g["segs"]
    rd = g["root_cad"].dims(g["root_p"]) if hasattr(g["root_cad"], "dims") else {
        "L": 20.0, "W": 18.0, "H": segs[0]["H"]}
    L_root, H_root, W_root = float(rd["L"]), float(rd["H"]), float(rd["W"])
    tip_L = float(g["tip_p"].get("length_mm", 18.0))
    tip_W, tip_H = float(g["tip_p"]["width_mm"]), float(g["tip_p"]["height_mm"])
    # finger origin: root proximal face (finger x = -L_root) on the plate top (world z = 0)
    sc = (Scene(work, np.array([0.0, 0.0, L_root])) if frame is None
          else Scene(work, frame[1], frame[0], items))
    info_origin = L_root
    info: dict = {"design_id": data["design_id"], "design_json": str(dpath), "finger": finger,
                  "checks": [], "findings": [], "finger_origin_z_mm": info_origin}

    def place(name: str, centre_f, R_extra=None) -> np.ndarray:
        V, F = load_stl(stl(name))
        if R_extra is not None:
            V = R_extra(V)
        Vf = V + np.asarray(centre_f)
        sc.mesh(name, sc.finger_to_world(Vf), F, rgb(name))
        return Vf

    # root, segments, tip
    jpath = folder / "joints.json"
    jf = {}
    if jpath.exists():
        jf = next((x for x in json.loads(jpath.read_text())["fingers"] if x["finger"] == finger), {})
    pieces = jf.get("one_piece") or []
    in_piece = {m for pc in pieces for m in pc["members"]}
    for pc in pieces:
        place(pc["part"], tuple(pc["centre_mm"]))
    place(f"{pre}root", (-L_root / 2, 0, -H_root / 2))
    x0s = {s["part"]: float(s["x0_mm"]) for s in fch["segments"]}
    spans = []
    for j, s in enumerate(segs):
        name = f"{pre}seg{j:02d}"
        x0 = x0s[name]
        if name in in_piece:
            spans.append((x0, x0 + s["L"], 0.0, -s["H"]))
            continue
        Vf = place(name, (x0 + s["L"] / 2, 0, -s["H"] / 2))
        spans.append((x0, x0 + s["L"], float(Vf[:, 2].max()), float(Vf[:, 2].min())))
    x_end = spans[-1][1]
    if abs(x_end - g["chain"]) > 1e-3:
        info["findings"].append(f"channels.json chain end {x_end} != sum of chain lengths {g['chain']}")
    if f"{pre}tip" not in in_piece:
        place(f"{pre}tip", (x_end + tip_L / 2, 0, -tip_H / 2))
    info["joint_planes_mm"] = [round(a1, 3) for _, a1, _, _ in spans[:-1]]
    # continuity check: each segment starts where the previous ends (part bodies, not bosses)
    for (_, a1, _, _), (b0, _, _, _) in itertools.pairwise(spans):
        if abs(a1 - b0) > 1e-6:
            info["findings"].append(f"gap/overlap {b0 - a1:+.3f} mm at x = {a1:.2f}")
    info["checks"].append(f"flexion faces max z per segment: {[round(s[2], 3) for s in spans]}")

    # pins at every hole the templates cut (finger frame x, z; width)
    pins: list[tuple[float, float, float, str]] = []
    from biogripper.compiler.cad.tips import PIN_R

    pins.append((-PIN_EDGE_root(g), -H_root + TIP_PIN_EDGE, W_root, "root"))
    for j, s in enumerate(segs):
        if hasattr(s["cad"], "geometry"):
            gg = s["cad"].geometry(s["p"])
            xc = x0s[f"{pre}seg{j:02d}"] + s["L"] / 2
            for px in gg["pins_x"]:
                pins.append((xc + px, gg["pin_z"] - s["H"] / 2, s["W"], f"seg{j:02d}"))
    pins.append((x_end + TIP_PIN_EDGE, -tip_H + TIP_PIN_EDGE, tip_W, "tip"))
    if pieces:   # one-piece chain: only the pins the compiler gives a loop or a strip cheek
        used = [(P["x_mm"], P["z_mm"], P["part_width_mm"], P["part"].removeprefix(pre))
                for P in jf.get("pins", []) if P["loops_per_side"] or P["strip_cheek"]]
        pins = used
    for k, (px, pz, w, who) in enumerate(pins):
        a = sc.finger_to_world([px, -(w / 2 + 1.0), pz])
        b = sc.finger_to_world([px, w / 2 + 1.0, pz])
        sc.cyl(f"pin{k:02d}" if frame is None else f"{pre}pin{k:02d}", a, b, PIN_R, PIN_RGB)
    info["pins"] = [{"part": who, "x_mm": round(px, 3), "z_mm": round(pz, 3)} for px, pz, _, who in pins]

    # return strip, bent over the dorsal corners
    ret = f"{pre}return"
    rs = jf.get("return_strip")   # compiler's joint rule (docs/decisions/2026-10-16-chain-joint-links.md)
    if ret in parts and "ret_cad" in g:
        ret_p = dict(g["ret_p"])
        if rs is not None:
            ret_p.update(length_mm=rs["hole_span_mm"] + 6.0, rise_mm=rs["rise_mm"],
                         yoke_in_mm=rs["yoke_in_mm"])
        Lr, _, t_lug = g["ret_cad"].dims(ret_p)
        if rs is not None:
            hull = [tuple(p) for p in rs["contact_line"]]
            x_start = hull[0][0] - 3.0              # first hole on the root pin
        else:
            corners = [(-1e-6, -H_root)]
            for a0, a1, _, zmin in spans:
                corners += [(a0, zmin), (a1, zmin)]
            hull = lower_hull(corners)
            x_start = 0.0
        hx, hz = np.array([p[0] for p in hull]), np.array([p[1] for p in hull])
        V, F = load_stl(stl(ret))
        xs = V[:, 0] + Lr / 2 + x_start             # strip x from x_start to x_start + Lr
        if rs is not None:
            # the strip's length runs along the contact line (arc length from the root pin foot,
            # extended straight past both ends), so the distal hole lands on the tip pin
            arc = np.concatenate([[0.0], np.cumsum(np.hypot(np.diff(hx), np.diff(hz)))])
            sv = xs - hull[0][0]
            ext_a = np.array([arc[0] - 50.0, *arc, arc[-1] + 50.0])
            d0 = np.array([hx[1] - hx[0], hz[1] - hz[0]]) / max(arc[1] - arc[0], 1e-9)
            d1 = np.array([hx[-1] - hx[-2], hz[-1] - hz[-2]]) / max(arc[-1] - arc[-2], 1e-9)
            ex = np.array([hx[0] - 50.0 * d0[0], *hx, hx[-1] + 50.0 * d1[0]])
            ez = np.array([hz[0] - 50.0 * d0[1], *hz, hz[-1] + 50.0 * d1[1]])
            xs, top = np.interp(sv, ext_a, ex), np.interp(sv, ext_a, ez)
        else:
            top = np.interp(xs, hx, hz)             # dorsal surface the strip's +Z face meets
        ztop = (float(g["ret_cad"].contact_z(ret_p)) if hasattr(g["ret_cad"], "contact_z")
                else float(V[:, 2].max()))
        Vf = np.stack([xs, V[:, 1], top + (V[:, 2] - ztop)], 1)
        sc.mesh(ret, sc.finger_to_world(Vf), F, rgb(ret))
        holes = [x_start + 3.0, x_start + Lr - 3.0]
        if rs is not None:
            arc = np.concatenate([[0.0], np.cumsum(np.hypot(np.diff(hx), np.diff(hz)))])
            hs = [0.0, Lr - 6.0]
            holes = [round(float(np.interp(a, arc, hx)), 3) for a in hs]
            zmid = [float(np.interp(a, arc, hz)) + r for a, r in zip(hs, rs["rise_mm"], strict=True)]
        else:
            zmid = [float(np.interp(h, hx, hz)) - t_lug / 2 for h in holes]
        info["return_strip"] = {"length_mm": Lr, "holes_x_mm": holes, "holes_z_mm": [round(z, 2) for z in zmid],
                                "hull": [(round(x, 2), round(z, 2)) for x, z in hull]}

    # tendon path in the finger frame
    ch = g["ch"]
    z_root = -(float(rd.get("wall", 1.2)) + ch / 2)
    path_f = [[-L_root, 0, z_root]]
    for s in fch["segments"]:
        for port in s["ports"]:
            if port.get("kind") == "tendon":
                path_f.append(port["point"])
    tip_ports = g["tip_cad"].channel_ports(g["tip_p"]) if hasattr(g["tip_cad"], "channel_ports") else []
    blind = float(tip_ports[0].get("blind_mm", tip_L / 2)) if tip_ports else tip_L / 2
    path_f.append([x_end + blind, 0, path_f[-1][2]])
    path_w = sc.finger_to_world(np.array(path_f, float))
    hole = path_w[0]                                 # root tendon entry over the plate hole
    if frame is not None:
        info["tendon_path_world_mm"] = path_w.tolist()
        info["width_dir_world"] = (np.array([0.0, 1.0, 0.0]) @ sc.R.T).tolist()
        return sc.items, info

    # bench plate, legs, servo, spacer, horn, spool
    px_c = hole[0] + 5.0
    y_lo = -20.0
    plate_lo = (px_c - PLATE[0] / 2, y_lo, -PLATE[2])
    plate_hi = (px_c + PLATE[0] / 2, y_lo + PLATE[1], 0.0)
    plate_rgb = (0.42, 0.42, 0.43)
    sc.box("plate", plate_lo, plate_hi, plate_rgb)
    ground_z = -PLATE[2] - LEG_H
    for k, xa in enumerate((plate_lo[0], plate_hi[0] - LEG_W)):
        sc.box(f"leg{k}", (xa, plate_lo[1], ground_z), (xa + LEG_W, plate_hi[1], -PLATE[2]), plate_rgb)
    sc.cyl("plate_hole", [hole[0], hole[1], -PLATE[2] - 0.05], [hole[0], hole[1], -PLATE[2] - 0.01],
           1.5, (0.05, 0.05, 0.05))
    if "spool_p" in g:
        sd = g["spool_cad"].dims(g["spool_p"])
        r_t = float(sd["r"]) + TENDON_D / 2
        Hs = float(sd["H"])
        z_s = -PLATE[2] - SPOOL_DROP
        x_s = hole[0] + r_t                         # vertical tangent through the plate hole
        drum_z = -Hs / 2 + float(sd.get("z_drum", 6.0))   # drum mid-width in the spool frame (actuator.py)
        y_c = drum_z                                 # spool part z -> world -y: drum at y = 0
        c = np.array([x_s, y_c, z_s])
        sname = f"{pre}spool0"
        V, F = load_stl(stl(sname))
        sc.mesh(sname, V @ R_SPOOL.T + c, F, rgb(sname))
        horn_y0 = y_c + Hs / 2                      # spool horn side (part -z) faces +y
        sv = g.get("servo") or {}
        bw, bh, bd = (sv.get("body_mm") or [SERVO[2], SERVO[0], SERVO[1]])
        servo_box = (float(bh), float(bd), float(bw))   # case H along world x, D (horn axis) y, W z
        horn_r = float(sv.get("horn_od_mm", 2 * HORN_R)) / 2
        horn_t = float(sv.get("horn_proud_mm", HORN_T))
        horn_top = float(sv.get("horn_from_top_mm", HORN_FROM_TOP))
        if sd.get("mount") == "shaft":
            # no horn (2026-11-09, docs/decisions/2026-11-09-spool-shaft-mount-ax12a.md): the hub
            # ring's face on the case, the bare shaft in the spool's bore
            sc.cyl("shaft", [x_s, horn_y0 - float(sd["bore_depth"]), z_s], [x_s, horn_y0, z_s],
                   float(sd["bore_d"]) / 2 - 0.05, (0.75, 0.75, 0.77))
            horn_t = 0.0
        else:
            sc.cyl("horn", [x_s, horn_y0, z_s], [x_s, horn_y0 + horn_t, z_s], horn_r, (0.75, 0.75, 0.77))
        cy0 = horn_y0 + horn_t
        # the case's top end (horn end) faces the finger (-x), its long side runs along +x
        xa = x_s - horn_top
        top = z_s + servo_box[2] / 2
        sc.box("servo", (xa, cy0, z_s - servo_box[2] / 2), (xa + servo_box[0], cy0 + servo_box[1], top),
               (0.12, 0.12, 0.13))
        if top < -PLATE[2]:
            sc.box("spacer", (xa, cy0, top), (xa + servo_box[0], cy0 + servo_box[1], -PLATE[2]),
                   (0.55, 0.55, 0.57))
        info["servo_box_mm"] = list(servo_box)
        if z_s - servo_box[2] / 2 < ground_z:
            info["findings"].append("servo reaches below the ground: raise LEG_H")
        tangent = np.array([x_s - r_t, 0.0, z_s])
        # one wrap on the drum, ending at the tangent point (angle pi in the x-z plane)
        ang = np.linspace(math.pi + 1.5 * math.pi, math.pi, 40)
        wrap = np.stack([x_s + r_t * np.cos(ang), np.zeros_like(ang), z_s + r_t * np.sin(ang)], 1)
        full = np.vstack([wrap, [tangent], [[hole[0], hole[1], -PLATE[2]]], path_w])
        info["spool"] = {"centre_mm": [round(float(v), 2) for v in c], "tendon_radius_mm": r_t,
                         "tangent_x_mm": round(float(tangent[0]), 3), "plate_hole_x_mm": round(float(hole[0]), 3)}
    else:
        full = np.vstack([[[hole[0], hole[1], -PLATE[2]]], path_w])
    for k in range(len(full) - 1):
        sc.cyl(f"tendon{k:03d}", full[k], full[k + 1], TENDON_D / 2, TENDON_RGB)
    info["tendon_points_world_mm"] = len(full)
    info["ground_z_mm"] = ground_z
    return sc.items, info


YOKE_DROP = 12.0         # plate underside to the yoke's +Z face (render choice in the 20.3 mm bay; layout is Task 26)
SPOOL_BELOW_BAY = 14.0   # drum bottom to the coupler spool's axis (render choice: the bay holds no XL330)
STRIP_RGB = (0.12, 0.35, 0.75)
HOLE_RING_RGB = (0.95, 0.45, 0.05)


def build_palm(compile_json: pathlib.Path, design_json: pathlib.Path | None,
               work: pathlib.Path) -> tuple[list[Item], dict]:
    """The whole palm design assembled (2026-11-04, docs/decisions/2026-11-04-coupler-strip-
    tendons.md): the palm in its part frame (world = palm frame, fingers up), every finger
    from `build` in the frame of its root pocket (`PalmCAD.angles`, `dims`: pocket centre at
    `rc`, turned by the finger angle plus `angle_deg`; the root's proximal face on the pocket
    floor, its flexion face toward the palm axis), the coupler's yoke under the plate in the bay,
    each tendon from the finger down through its palm hole to its yoke input (a strip drawn as
    a ribbon with its yoke-end tab and dowel, a cord as a line), the output cord to the coupler
    spool, and the servo. The mount is left out. Checks: root channel against the palm hole,
    holes against the bay opening."""
    from biogripper.compiler.cad.actuator import CouplerCAD, strip_tab
    from biogripper.compiler.cad.hub import BAY, BAY_DRUM_H_MM, POCKET_DEPTH_MM, PalmCAD
    from biogripper.compiler.cad.kit import servo as servo_model
    from biogripper.grammar.bricks import load_registry
    from biogripper.grammar.effective import (
        brick_contexts,
        coupler_context,
        with_context,
    )

    data = json.loads(compile_json.read_text())
    check_unrestricted(compile_json, data)
    d, dpath = load_design_for(compile_json, design_json)
    reg = load_registry()
    folder = compile_json.parent
    parts = {p["name"]: p for p in data["parts"]}

    def stl(name: str) -> pathlib.Path:
        s_ = pathlib.Path(parts[name]["stl"])
        return s_ if s_.is_absolute() and s_.exists() else folder / s_.name

    items: list[Item] = []
    sc = Scene(work, np.zeros(3), np.eye(3), items)
    hp = brick_contexts(d, reg, antagonists=False)[id(d.hub)]
    palm = PalmCAD()
    g = palm.dims(hp)
    T = g["T"]
    V, F = load_stl(stl("hub"))
    sc.mesh("hub", V, F, COLOURS.get(str(parts["hub"]["material"]), (0.6, 0.6, 0.6)))
    info: dict = {"design_id": data["design_id"], "design_json": str(dpath), "mode": "palm",
                  "checks": [], "findings": [], "fingers": []}
    holes = palm.tendon_holes(hp)
    angles = palm.angles(hp)
    paths = []
    for i, _f in enumerate(d.fingers):
        gi = resolve(d, reg, i)
        rd = gi["root_cad"].dims(gi["root_p"])
        L_root, H_root = float(rd["L"]), float(rd["H"])
        a = angles[i]
        th, yw = math.radians(a), math.radians(a + g["yaw"])
        c = np.array([g["rc"] * math.cos(th), g["rc"] * math.sin(th), 0.0])
        u = np.array([math.cos(yw), math.sin(yw), 0.0])
        v = np.array([-math.sin(yw), math.cos(yw), 0.0])
        ez = np.array([0.0, 0.0, 1.0])
        R = np.stack([ez, v, -u], 1)                      # finger x, y, z -> palm
        off = c - H_root / 2 * u + (T / 2 - POCKET_DEPTH_MM + L_root) * ez
        _, fi = build(compile_json, design_json, i, work, frame=(R, off), items=items)
        path = np.array(fi["tendon_path_world_mm"])
        (hx, hy), hd = holes[i]
        miss = math.hypot(path[0][0] - hx, path[0][1] - hy)
        in_bay = abs(hx) < (BAY[0] + 0.6) / 2 - hd / 2 and abs(hy) < (BAY[1] + 0.6) / 2 - hd / 2
        rec = {"finger": i, "angle_deg": a, "root_channel_to_hole_mm": round(miss, 3),
               "hole_mm": hd, "hole_xy_mm": [round(hx, 2), round(hy, 2)], "hole_inside_bay_opening": in_bay,
               "findings": fi["findings"]}
        if miss > hd / 2:
            info["findings"].append(f"f{i}: root channel {miss:.2f} mm off its palm hole ({hd} mm)")
        if g["bay"] and not in_bay:
            info["findings"].append(f"f{i}: palm hole at ({hx:.1f}, {hy:.1f}) mm lies outside the bay "
                                    f"opening ({BAY[0] + 0.6} x {BAY[1] + 0.6} mm): the tendon meets the "
                                    f"drum's solid top under the plate (bay geometry, Task 26)")
        info["fingers"].append(rec)
        # the palm hole as an orange ring 0.6 mm wide just under the pocket floor, for the `holes`
        # view (palm hidden, from below: each root's channel and its tendon inside its ring;
        # docs/decisions/2026-11-04-palm-root-hole-alignment.md)
        import trimesh

        ring = trimesh.creation.annulus(r_min=hd / 2, r_max=hd / 2 + 0.6, height=0.4)
        z_ring = T / 2 - POCKET_DEPTH_MM - 0.25
        sc.mesh(f"f{i}_palm_hole_ring", np.asarray(ring.vertices) + np.array([hx, hy, z_ring]),
                np.asarray(ring.faces, int), HOLE_RING_RGB)
        paths.append((path, np.array(fi["width_dir_world"]), (hx, hy)))

    coupled = [(i, k, t) for i, f in enumerate(d.fingers) for k, t in enumerate(f.tendons)
               if t.actuator.type == "coupler"]
    z_floor = -T / 2 - (BAY_DRUM_H_MM if g["bay"] else 0.0)
    ground = z_floor
    if coupled:
        cad = CouplerCAD()
        cp = with_context(coupled[0][2].actuator, reg, coupler_context(d, reg))
        cg = cad.dims(cp)
        ty = cg["t"]
        z_y = -T / 2 - YOKE_DROP - ty / 2
        V, F = load_stl(stl("hub_coupler_yoke"))
        sc.mesh("hub_coupler_yoke", V + np.array([0, 0, z_y]), F, COLOURS["petg"])
        ends = cad.strip_ends(cp)
        info["yoke"] = {"centre_z_mm": z_y, "pitch_radius_mm": cg["R"], "thickness_mm": ty,
                        "box_mm": [round(cg["W"], 2), round(cg["L"], 2)], "inputs": []}
        for q, ((i, k, t), e) in enumerate(zip(coupled, ends, strict=True)):
            path, wdir, (hx, hy) = paths[i]
            aq = math.radians(cg["angles"][q])
            uq = np.array([math.cos(aq), math.sin(aq), 0.0])
            vq = np.array([-math.sin(aq), math.cos(aq), 0.0])
            P = cg["R"] * uq
            under = np.array([hx, hy, -T / 2])
            if e is None:      # a cord: to the knot under the yoke
                full = np.vstack([path[::-1], [under], [P + [0, 0, z_y + ty / 2]], [P + [0, 0, z_y - ty / 2]]])
                for j in range(len(full) - 1):
                    sc.cyl(f"f{i}_cord{j:03d}", full[j], full[j + 1], TENDON_D / 2, TENDON_RGB)
                continue
            w, st = e["w"], e["t"]
            lead = np.array([P[0], P[1], z_y + ty / 2 + 2.0])
            fin = path[::-1]
            sc.ribbon(f"f{i}_strip_finger", fin, wdir, w, st, STRIP_RGB)
            sc.ribbon(f"f{i}_strip_bay", np.vstack([fin[-1:], [under], [lead]]), vq, w, st, STRIP_RGB)
            # the yoke end: tab from the end (3 mm under the -Z face) upward, its hole on the dowel
            tab = strip_tab(w, st, ty, e["L_tab"] + e["taper"] + 0.5)
            Vt, Ft = tab.tessellate(0.02)
            Vt = np.array([[p.X, p.Y, p.Z] for p in Vt])
            Rt = np.stack([ez, vq, uq], 1)                 # tab x up, y tangential, z radial
            z_end = z_y - ty / 2 - e["hole_from_end"]
            sc.mesh(f"f{i}_strip_tab", Vt @ Rt.T + np.array([P[0], P[1], z_end]), np.array(Ft, int), STRIP_RGB)
            L_pin = float(e["dowel_mm"][1])
            pc = np.array([P[0], P[1], z_y - ty / 2])
            sc.cyl(f"f{i}_yoke_dowel", pc - uq * L_pin / 2, pc + uq * L_pin / 2, 1.0, PIN_RGB)
            lean = math.degrees(math.atan2(math.hypot(hx - P[0], hy - P[1]), (-T / 2) - lead[2]))
            info["yoke"]["inputs"].append({"input": q, "finger": i, "strip_mm": [w, st],
                                           "tab_mm": [e["w_tab"], e["L_tab"]], "slot_mm": e["slot_mm"],
                                           "lean_deg": round(lean, 1)})
        # output cord to the coupler spool under the bay, the servo behind its horn
        from biogripper.compiler.cad.actuator import SpoolCAD

        sd = SpoolCAD().dims(cp)
        r_t = float(sd["r"]) + TENDON_D / 2
        z_s = z_floor - SPOOL_BELOW_BAY
        c_s = np.array([0.0, r_t, z_s])
        R_sp = np.array([[0.0, 0.0, 1.0], [0.0, 1.0, 0.0], [-1.0, 0.0, 0.0]])   # part z -> world +x
        drum_mid = -sd["H"] / 2 + 2.0 + sd["drum_h"] / 2
        V, F = load_stl(stl("hub_coupler_spool"))
        c_s = c_s - R_sp @ np.array([0.0, 0.0, drum_mid])                       # drum mid-width at x = 0
        sc.mesh("hub_coupler_spool", V @ R_sp.T + c_s, F, COLOURS.get(str(parts["hub_coupler_spool"]["material"]), (0.6, 0.6, 0.6)))
        out_top = np.array([0.0, 0.0, z_y - ty / 2])
        tangent = np.array([0.0, 0.0, z_s])
        ang = np.linspace(math.pi, math.pi + 1.5 * math.pi, 40)
        wrap = np.stack([np.zeros_like(ang), r_t + r_t * np.cos(ang), z_s + r_t * np.sin(ang)], 1)
        full = np.vstack([[out_top], [tangent], wrap])
        for j in range(len(full) - 1):
            sc.cyl(f"out_cord{j:03d}", full[j], full[j + 1], TENDON_D / 2, TENDON_RGB)
        sv = servo_model(str(cp.get("servo", "xl330_m288")))
        bw, bh, bd = sv.get("body_mm") or [20.0, 34.0, 26.0]
        horn_t = float(sv.get("horn_proud_mm", HORN_T))
        horn_r = float(sv.get("horn_od_mm", 2 * HORN_R)) / 2
        x_h = float(c_s[0]) - sd["H"] / 2                # the spool's horn side (part -z) faces -x
        sc.cyl("horn", [x_h, c_s[1], z_s], [x_h - horn_t, c_s[1], z_s], horn_r, (0.75, 0.75, 0.77))
        x0 = x_h - horn_t
        top = float(sv.get("horn_from_top_mm", HORN_FROM_TOP))
        sc.box("servo", (x0 - float(bd), c_s[1] - float(bw) / 2, z_s - (float(bh) - top)),
               (x0, c_s[1] + float(bw) / 2, z_s + top), (0.12, 0.12, 0.13))
        ground = z_s - (float(bh) - top) - 2.0
        info["spool"] = {"centre_mm": [round(float(x), 2) for x in c_s], "radius_mm": sd["r"],
                         "note": "drawn under the bay: the 30 x 24 x 20 mm bay holds no XL330 (palm-fit entry, Task 26)"}
    info["ground_z_mm"] = ground
    return items, info


def PIN_EDGE_root(g: dict) -> float:
    """Root pin hole distance from the root's distal face (the joint plane x = 0)."""
    from biogripper.compiler.cad.tips import PIN_EDGE

    a = float(g["root_p"].get("angle_deg", 0.0) or 0.0)
    if abs(a) > 1e-6:
        H = float(g["root_cad"].dims(g["root_p"])["H"])
        t = math.tan(math.radians(abs(a)))
        sgn = 1 if a >= 0 else -1
        zp = -H / 2 + PIN_EDGE
        return PIN_EDGE + t * (H / 2 + sgn * zp)
    return PIN_EDGE


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--compile", required=True, type=pathlib.Path)
    ap.add_argument("--design", type=pathlib.Path, default=None)
    ap.add_argument("--out-dir", type=pathlib.Path, default=pathlib.Path("scratchpad/render"))
    ap.add_argument("--spp", type=int, default=128)
    ap.add_argument("--finger", type=int, default=0)
    ap.add_argument("--width", type=int, default=1920)
    ap.add_argument("--height", type=int, default=1080)
    ap.add_argument("--threads", type=int, default=MAX_THREADS)
    ap.add_argument("--views", default="iso,side")
    ap.add_argument("--joint", type=int, default=1, help="joint index for the `joint` close-up")
    ap.add_argument("--tag", default="", help="suffix of the output names")
    ap.add_argument("--palm", action="store_true",
                    help="the whole palm design assembled (views iso, under, yoke)")
    a = ap.parse_args()
    out_dir = a.out_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    work = out_dir / ".assembled_work"
    work.mkdir(parents=True, exist_ok=True)
    if a.palm:
        items, info = build_palm(a.compile, a.design, work)
        if a.views == "iso,side":
            a.views = "iso,under,yoke"
    else:
        items, info = build(a.compile, a.design, a.finger, work)
    did = info["design_id"]
    pts = np.vstack([it.pts for it in items if it.subject])
    size = float(np.ptp(pts, 0).max())
    views = {"iso": (-50.0, 22.0), "side": (-90.0, 0.0), "joint": (-35.0, 25.0), "spool": (-125.0, 8.0),
             "under": (-50.0, -65.0), "yoke": (-60.0, -35.0), "holes": (-90.0, -89.0)}
    meta = {**info, "views": {}}

    def focus(v: str) -> np.ndarray:
        """Points the camera frames: all, or a box around joint `--joint` or the spool."""
        if v == "joint":
            xj = info["joint_planes_mm"][a.joint - 1] if a.joint >= 1 else 0.0
            # finger frame -> world: x -> z (finger origin at the root's proximal face height)
            zc = (info.get("finger_origin_z_mm", 0.0) + xj) * 1e-3
            sel = pts[np.abs(pts[:, 2] - zc) < 0.011]
            return sel if len(sel) else pts
        if v == "spool":
            sel = np.vstack([it.pts for it in items if it.name in ("horn", "shaft", "servo") or "spool" in it.name])
            return sel
        if v == "holes":   # the roots and the palm-hole rings
            return np.vstack([it.pts for it in items if it.name.endswith("_root")
                              or it.name.endswith("_palm_hole_ring")])
        if v == "yoke":
            return np.vstack([it.pts for it in items if it.name == "hub_coupler_yoke"
                              or "strip_tab" in it.name or "yoke_dowel" in it.name])
        return pts

    for v in a.views.split(","):
        az, el = views[v]
        cam = MR.fit_camera(focus(v), azimuth_deg=az, elevation_deg=el, aspect=a.width / a.height,
                            margin=1.06 if v in ("iso", "side", "under") else 1.25)
        out = out_dir / f"assembled_{did}{a.tag}_{v}.png"
        # the spool close-up leaves out the bench plate and legs that hide it
        shown = [it for it in items if not (v == "spool" and (it.name == "plate" or it.name.startswith("leg")))]
        if v == "yoke":   # the close-up from below leaves out the palm that hides the yoke's top
            shown = [it for it in shown if it.name != "hub"]
        if v == "holes":  # from below without the palm and what hangs under it: roots over their rings
            shown = [it for it in shown if it.name != "hub" and not it.name.startswith(("hub_coupler", "out_cord"))
                     and it.name not in ("servo", "horn") and "strip_bay" not in it.name
                     and "strip_tab" not in it.name and "yoke_dowel" not in it.name and "_cord" not in it.name]
        else:             # the rings mark the holes in the `holes` view only
            shown = [it for it in shown if not it.name.endswith("_palm_hole_ring")]
        secs, variant = MR.render_single(shown, out, threads=min(a.threads, MAX_THREADS), cam=cam,
                                         width=a.width, height=a.height, spp=a.spp,
                                         # views from below: no floor between camera and subject
                                         ground=None if v in ("under", "yoke", "holes") else "floor",
                                         ground_z=info["ground_z_mm"] * 1e-3, scale=size, env=0.4, light=0.9)
        meta["views"][v] = {"out": str(out), "azimuth": az, "elevation": el, "render_s": round(secs, 1),
                            "renderer": f"Mitsuba 3 {variant}", "spp": a.spp}
        print(f"{out}: {secs:.1f} s, {variant}")
    (out_dir / f"assembled_{did}{a.tag}.json").write_text(json.dumps(meta, indent=1))
    for k in ("findings", "pins", "return_strip", "spool", "yoke", "fingers"):
        print(k, json.dumps(meta.get(k), indent=None))
    shutil.rmtree(work, ignore_errors=True)


if __name__ == "__main__":
    main()
