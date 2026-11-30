"""Lego-style building-instruction booklet (280 x 195 mm landscape PDF) for one compiled finger.

    uv run python scripts/build_booklet.py --compile build/first-finger-v2/<id>/compile.json \
        [--design build/first-finger-v2/design.json] [--out-dir scratchpad/render]

Writes `<out-dir>/booklet_<id>.pdf` and the page PNGs `<out-dir>/booklet/pageNN.png`: a cover,
the parts inventory as cards, one page per step, and the checks.

The scene is `scripts/assembled_render.py`'s `build()` (parts at their assembled positions,
pins at the template holes, return strip on the back, tendon as red cylinders). This script
only adds presentation items the compiled bench parts do not carry: the elastic link loops (a
thin band of four cylinders around the two pins they link, one per side, in the planes of the
joint rule), the two M3 inserts and screws, the four M2 horn screws and the melted ball at the
tip's blind-hole end. Pin lengths and loop planes come from the chain-joint rule
(`biogripper/compiler/cad/links.py`, `chain_links`, decision 2026-10-16-chain-joint-links:
length = 2 x (outermost loop or strip cheek + 0.5 mm), rounded up to 0.5 mm); the pins are drawn
at those lengths. Fourth edition (Francis, 2026-10-17, guide step 4): the bench build uses no
loops and no pins (`PINS_AND_LOOPS = False`); the chain is held by the tendon under pretension
and the return strip glued at both ends, and the pin holes stay as the STLs have them. No
geometry or template changes. Step order: `hardware/assembly/first-finger-cfd08e0de7ef.md`.

Style (Lego large-set booklet): light-blue full-bleed pages, the step number in a white tab,
a white parts callout with "Nx" quantities, the build so far in full print colour, black
placement arrows with a white outline, circular zoom insets for small parts, and at most one
short line of text per step. Renders: Mitsuba 3 on the CPUs (llvm variant, at most 32 Dr.Jit
threads), emitters hidden so the background is transparent and composited onto the page colour.
"""

from __future__ import annotations

import argparse
import dataclasses
import itertools
import json
import math
import pathlib
import shutil
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import assembled_render as AR

from biogripper.viz import mitsuba_render as MR
from biogripper.viz.geoms import Item

BG_HEX = "#cfe3f5"
BG = np.array([0xCF, 0xE3, 0xF5]) / 255
WHITE = np.ones(3)
LOOP_RGB = (0.86, 0.86, 0.86)
LOOP_R = 0.35          # band wire radius (mm)
LOOP_PAD = 1.3         # band offset around the pin centre (mm)
BRASS = (0.78, 0.6, 0.25)
SCREW_RGB = (0.15, 0.15, 0.16)
VIEWS = {"iso": (-50.0, 22.0), "side": (-90.0, 0.0)}
MAX_THREADS = AR.MAX_THREADS
PINS_AND_LOOPS = False      # Francis 2026-10-17: bench build without pins and loops (guide step 4)
PAGE = (280 / 25.4, 195 / 25.4)          # inches, landscape
MAIN_WH = (1000, 900)                     # main render (about the 1280 x 720 pixel budget)
CARD_WH = (320, 260)


# ---------------------------------------------------------------- scene additions

def _cyl(name, a, b, r, rgb) -> Item:
    a, b = np.asarray(a, float) * 1e-3, np.asarray(b, float) * 1e-3
    d = b - a
    n = float(np.linalg.norm(d))
    z = d / n
    x = np.cross(z, [0, 0, 1.0]) if abs(z[2]) < 0.9 else np.cross(z, [1.0, 0, 0])
    x /= np.linalg.norm(x)
    y = np.cross(z, x)
    M = np.eye(4)
    M[:3, :3] = np.stack([x, y, z], 1)
    M[:3, 3] = (a + b) / 2
    return Item(kind="cylinder", material=f"c_{name}", rgb=tuple(rgb), M=M, size=(r * 1e-3, n / 2),
                name=name, subject=True, pts=np.stack([a, b]))


def _sphere(name, c, r, rgb) -> Item:
    c = np.asarray(c, float) * 1e-3
    M = np.eye(4)
    M[:3, 3] = c
    return Item(kind="sphere", material=f"c_{name}", rgb=tuple(rgb), M=M, size=(r * 1e-3,), name=name,
                subject=True, pts=np.stack([c - r * 1e-3, c + r * 1e-3]))


def joint_rule(compile_json: pathlib.Path, design_json, finger: int) -> dict:
    """`chain_links` on the chain as the compiler builds it (root, segments, tip, return strip)."""
    from biogripper.compiler.cad.assemble import _link_part
    from biogripper.compiler.cad.links import chain_links
    from biogripper.grammar.bricks import load_registry
    from biogripper.viz.still import load_design_for

    d, _ = load_design_for(compile_json, design_json)
    g = AR.resolve(d, load_registry(), finger)
    pre = f"f{finger}_"
    chain = [_link_part(g["root_cad"], g["root_p"], f"{pre}root", None)]
    x = 0.0
    for j, s in enumerate(g["segs"]):
        chain.append(_link_part(s["cad"], s["p"], f"{pre}seg{j:02d}", (x, x + s["L"])))
        x += s["L"]
    chain.append(_link_part(g["tip_cad"], g["tip_p"], f"{pre}tip", (x, None)))
    f = d.fingers[finger]
    return chain_links(chain, strip=f.antagonist is not None and f.antagonist.type == "return_strip")


def finger_off(items: list[Item]) -> np.ndarray:
    """Finger frame origin in the world (mm): the root's distal face, from the root mesh."""
    root = next(it for it in items if it.name.endswith("_root"))
    return np.array([0.0, 0.0, float(root.pts[:, 2].max()) * 1e3])


def to_world(P, off) -> np.ndarray:
    return np.asarray(P, float) @ AR.R_FINGER.T + off


def band(name: str, A, B, off) -> list[Item]:
    """A thin band (four cylinders) around two pin points A, B (finger frame, same y)."""
    A, B = np.asarray(A, float), np.asarray(B, float)
    d = B - A
    d[1] = 0.0
    d /= np.linalg.norm(d)
    n = np.array([-d[2], 0.0, d[0]])
    c = [A - d * LOOP_PAD + n * LOOP_PAD, B + d * LOOP_PAD + n * LOOP_PAD,
         B + d * LOOP_PAD - n * LOOP_PAD, A - d * LOOP_PAD - n * LOOP_PAD]
    W = to_world(np.array(c), off)
    return [_cyl(f"{name}_{i}", W[i], W[(i + 1) % 4], LOOP_R, LOOP_RGB) for i in range(4)]


def additions(items: list[Item], info: dict, rule: dict) -> tuple[list[Item], dict]:
    """Pins redrawn at the rule lengths, plus presentation items keyed by group."""
    off = finger_off(items)
    rp = rule["pins"]
    if len(rp) != len(info["pins"]) or any(abs(a["x_mm"] - b["x_mm"]) > 0.05 for a, b in zip(rp, info["pins"], strict=True)):
        raise RuntimeError("joint rule pins do not match the scene pins")
    by = {it.name: it for it in items}
    new_items = []
    for it in items:
        if it.name.startswith("pin") and it.name[3:].isdigit():
            k = int(it.name[3:])
            c = it.M[:3, 3] * 1e3
            h = rp[k]["length_mm"] / 2
            new_items.append(_cyl(it.name, c + [0, -h, 0], c + [0, h, 0], 1.0, AR.PIN_RGB))
        else:
            new_items.append(it)
    items = new_items
    root = by[next(n for n in by if n.endswith("_root"))]
    rx = (float(root.pts[:, 0].min()) + float(root.pts[:, 0].max())) / 2 * 1e3
    L_root = off[2]
    out: dict = {"pins": [{"k": k, "part": p["part"].split("_", 1)[1], "len": p["length_mm"]}
                          for k, p in enumerate(rp)]}
    t = rule["loop_thickness_mm"]
    for j in rule["joints"]:
        if not j.get("linked"):
            continue
        ia, ib = j["pins"]
        y = j["loop_inner_y_mm"] + t / 2
        A, B = rp[ia], rp[ib]
        dist = j["distal"].split("_", 1)[1]
        out[f"loops_{dist}"] = [it for s in (-1, 1) for it in
                                band(f"loop_{dist}_{'np'[s > 0]}", [A["x_mm"], s * y, A["z_mm"]],
                                     [B["x_mm"], s * y, B["z_mm"]], off)]
    s = 5.0
    out["inserts"] = [_cyl(f"insert{k}", (rx, y, -6.0), (rx, y, 0.2), 2.3, BRASS) for k, y in enumerate((-s, s))]
    out["m3"] = []
    for k, y in enumerate((-s, s)):
        out["m3"] += [_cyl(f"m3shaft{k}", (rx, y, -6.0), (rx, y, L_root - 2.5), 1.5, SCREW_RGB),
                      _cyl(f"m3head{k}", (rx, y, L_root - 2.5), (rx, y, L_root + 0.3), 2.75, SCREW_RGB)]
    if "spool" in info:
        c = np.array(info["spool"]["centre_mm"], float)
        sp = next(it for it in items if "_spool" in it.name)
        y_out = float(sp.pts[:, 1].min()) * 1e3
        out["m2"] = []
        for k in range(4):
            a = k * math.pi / 2
            x, z = c[0] + 4.0 * math.cos(a), c[2] + 4.0 * math.sin(a)
            out["m2"].append(_cyl(f"m2_{k}", (x, y_out + 1.5, z), (x, y_out - 0.6, z), 1.6, SCREW_RGB))
    ten = [it for it in items if it.name.startswith("tendon")]
    out["ball"] = [_sphere("ball", ten[-1].pts[1] * 1e3, 0.9, AR.TENDON_RGB)]
    return items, out


# ---------------------------------------------------------------- loose pieces (cards, callouts)

def pieces(by: dict, add: dict, pre: str) -> dict[str, dict]:
    """Every loose piece: items (any pose), quantity, small label. Keys are used by the steps."""
    P: dict[str, dict] = {}

    def put(key, its, qty, label="", view=(-50.0, 22.0)):
        P[key] = {"items": its, "qty": qty, "label": label, "view": view}

    put("plate", [by["plate"], by["leg0"], by["leg1"], by["spacer"]], "1x", "120 x 60 mm")
    put("insert", [_cyl("c_ins", (0, 0, 0), (0, 0, 6), 2.3, BRASS)], "2x", "M3 insert")
    put("m3", [_cyl("c_m3s", (0, 0, 0), (0, 0, 17.5), 1.5, SCREW_RGB),
               _cyl("c_m3h", (0, 0, 17.5), (0, 0, 20), 2.75, SCREW_RGB)], "2x", "M3 x 20")
    put("root", [by[f"{pre}root"]], "1x", "root")
    for j in range(11):
        put(f"seg{j:02d}", [by[f"{pre}seg{j:02d}"]], "1x", f"seg{j:02d}")
    put("tip", [by[f"{pre}tip"]], "1x", "tip")
    put("return", [by[f"{pre}return"]], "1x", "return strip")
    put("spool", [by[f"{pre}spool0"]], "1x", "spool", view=(-60.0, 15.0))
    put("servo", [by["servo"], by["horn"]], "1x", "XL330", view=(-120.0, 20.0))
    put("m2", [_cyl("c_m2s", (0, 0, 0), (0, 0, 6), 0.9, SCREW_RGB),
               _cyl("c_m2h", (0, 0, 6), (0, 0, 7.5), 1.6, SCREW_RGB)], "4x", "M2")
    lens = sorted({p["len"] for p in add["pins"]}, reverse=True)
    for L in lens:
        n = sum(1 for p in add["pins"] if p["len"] == L)
        put(f"pin{L:g}", [_cyl(f"c_pin{L:g}", (-L / 2, 0, 0), (L / 2, 0, 0), 1.0, AR.PIN_RGB)],
            f"{n}x", f"pin {L:g} mm", view=(-90.0, 30.0))
    c = [(-5.3, 0, -1.3), (5.3, 0, -1.3), (5.3, 0, 1.3), (-5.3, 0, 1.3)]
    put("loop", [_cyl(f"c_loop{i}", c[i], c[(i + 1) % 4], LOOP_R, LOOP_RGB) for i in range(4)], "24x",
        "elastic loop", view=(-90.0, 20.0))
    ang = np.linspace(0, 2 * math.pi, 25)
    pts = np.stack([12 * np.cos(ang), 12 * np.sin(ang), np.zeros_like(ang)], 1)
    put("nylon", [_cyl(f"c_ny{i}", pts[i], pts[i + 1], 0.35, AR.TENDON_RGB) for i in range(24)], "40 cm",
        "nylon 0.7", view=(-90.0, 55.0))
    return P


# ---------------------------------------------------------------- rendering

def project(cam: MR.Camera, P_m: np.ndarray, width: int, height: int) -> np.ndarray:
    """World points (m) to pixel (u, v) for Mitsuba's look_at camera (fov along x)."""
    o, t = np.array(cam.origin), np.array(cam.target)
    f = (t - o) / np.linalg.norm(t - o)
    right = np.cross(f, [0, 0, 1.0])
    right /= np.linalg.norm(right)
    up = np.cross(right, f)
    R = np.atleast_2d(P_m) - o
    depth = R @ f
    th = math.tan(math.radians(cam.fov_deg) / 2)
    u = width / 2 * (1 + (R @ right) / (depth * th))
    v = height / 2 - (R @ up) / (depth * th) * width / 2
    return np.stack([u, v], 1)


def render_rgba(items: list[Item], tmp: pathlib.Path, cam: MR.Camera, width: int, height: int, spp: int,
                scale: float, threads: int) -> np.ndarray:
    """Render with the emitters hidden (transparent background, no ground); RGBA float image."""
    MR._variant()
    import drjit as dr
    import mitsuba as mi

    dr.set_thread_count(min(threads, MAX_THREADS))
    sc = MR.scene_dict(items, cam, width, height, spp, ground=None, scale=scale, env=0.4, light=0.9,
                       tmpdir=str(tmp))
    sc["sensor"]["film"]["pixel_format"] = "rgba"
    sc["integrator"]["hide_emitters"] = True
    img = mi.render(mi.load_dict(sc))
    arr = np.array(mi.Bitmap(img).convert(mi.Bitmap.PixelFormat.RGBA, mi.Struct.Type.Float32, srgb_gamma=True))
    return np.clip(arr, 0, 1)


def over(arr: np.ndarray, bg: np.ndarray) -> np.ndarray:
    a = arr[..., 3:4]
    return np.clip(arr[..., :3] * a + (1 - a) * bg, 0, 1)


def render_piece(pc: dict, tmp: pathlib.Path, spp: int, threads: int, wh=CARD_WH) -> np.ndarray:
    P = np.vstack([it.pts for it in pc["items"]])
    az, el = pc["view"]
    cam = MR.fit_camera(P, azimuth_deg=az, elevation_deg=el, aspect=wh[0] / wh[1], margin=1.12)
    return over(render_rgba(pc["items"], tmp, cam, wh[0], wh[1], spp, float(np.ptp(P, 0).max()), threads), WHITE)


def mask_of(all_items: list[Item], sel: set[str], cam, width, height, scale, threads, tmp) -> np.ndarray:
    """Visible pixels of the selected items: a quick render with them white, the rest black."""
    import cv2

    its = [dataclasses.replace(it, rgb=(1.0, 1.0, 1.0) if it.name in sel else (0.0, 0.0, 0.0))
           for it in all_items]
    arr = render_rgba(its, tmp, cam, width // 2, height // 2, 8, scale, threads)
    m = (arr[..., :3].mean(-1) * arr[..., 3] > 0.3).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    return cv2.resize(m, (width, height), interpolation=cv2.INTER_NEAREST)


def lead_point(m: np.ndarray, d) -> tuple[float, float] | None:
    """The pixel where a part moving along screen direction d meets its place: the middle of the
    mask's leading edge (the 4 % of mask pixels furthest against d)."""
    vv, uu = np.nonzero(m)
    if len(uu) == 0:
        return None
    d = np.asarray(d, float) / np.linalg.norm(d)
    s = uu * d[0] + vv * d[1]
    k = s <= np.quantile(s, 0.04)
    return float(np.median(uu[k])), float(np.median(vv[k]))


# ---------------------------------------------------------------- steps

def steps_for(items: list[Item], add: dict, pre: str) -> list[dict]:
    ten_up = [it.name for it in items if it.name.startswith("tendon")
              and it.pts[:, 2].min() >= -AR.PLATE[2] * 1e-3 - 1e-6]
    ten_dn = [it.name for it in items if it.name.startswith("tendon") and it.name not in ten_up]

    def g(key):
        return [it.name for it in add.get(key, [])]

    S = [{"view": "iso", "new": ["plate", "leg0", "leg1", "spacer", "plate_hole", f"{pre}root"] + g("inserts") + g("m3"),
          "main": [f"{pre}root"], "dir": (0, 1),
          "box": [("plate", "1x"), ("insert", "2x"), ("root", "1x"), ("m3", "2x")],
          "zoom": None, "note": None},
         {"view": "iso", "new": [f"{pre}seg00"], "main": [f"{pre}seg00"], "dir": (0.35, 1),
          "box": [("seg00", "1x")], "zoom": [f"{pre}seg00"], "note": "chain held by tendon and strip, no loops"}]
    for j in range(1, 11):
        s = f"seg{j:02d}"
        S.append({"view": "iso", "new": [f"{pre}{s}"], "main": [f"{pre}{s}"], "dir": (0.35, 1),
                  "box": [(s, "1x")], "zoom": [f"{pre}{s}"], "note": "channel side aligned"})
    S.append({"view": "iso", "new": [f"{pre}tip"], "main": [f"{pre}tip"], "dir": (0.35, 1),
              "box": [("tip", "1x")], "zoom": [f"{pre}tip"], "note": "channel side aligned"})
    S.append({"view": "side", "new": [f"{pre}return"], "main": [f"{pre}return"], "dir": (1, 0.0),
              "box": [("return", "1x")], "zoom": None, "note": "glue both ends"})
    S.append({"view": "iso", "new": ten_up + g("ball"), "main": ten_up, "dir": (0, -1),
              "box": [("nylon", "40 cm")], "zoom": [f"{pre}tip"] + g("ball"), "note": "ball inside the tip"})
    S.append({"view": "side", "new": [f"{pre}spool0", "horn", "servo"] + g("m2"), "main": ["servo", f"{pre}spool0"],
              "dir": (0, -1), "box": [("servo", "1x"), ("spool", "1x"), ("m2", "4x")], "zoom": None, "note": None})
    S.append({"view": "side", "new": ten_dn, "main": [f"{pre}spool0"], "dir": (0.6, 0.8), "box": [],
              "zoom": None, "note": "knot + 2 turns"})
    S.append({"view": "iso", "new": [], "main": [], "dir": None, "box": [], "zoom": None,
              "note": "curl test: XL330 at 5 V, 10 % steps, film from the side"})
    return S


# ---------------------------------------------------------------- pages

def _fig():
    import matplotlib.pyplot as plt

    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 14})
    return plt.figure(figsize=PAGE, facecolor=BG_HEX)


def _rbox(fig, x, y, w, h, lw=2.0, fc="white", ec="black", pad=0.008):
    from matplotlib.patches import FancyBboxPatch

    fig.patches.append(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad={pad},rounding_size=0.015",
                                      transform=fig.transFigure, fc=fc, ec=ec, lw=lw, zorder=-1))


def _note(fig, x, y, text, ha="left"):
    fig.text(x, y, text, fontsize=15, weight="bold", ha=ha, va="center", zorder=5,
             bbox={"boxstyle": "round,pad=0.45", "fc": "white", "ec": "black", "lw": 1.5})


def arrow(ax, start, end, lw=9):
    """Thick black arrow with a white outline, in data (pixel) coordinates of `ax`."""
    import matplotlib.patheffects as pe
    from matplotlib.patches import FancyArrowPatch

    a = FancyArrowPatch(start, end, arrowstyle=f"simple,head_length={lw * 0.22},head_width={lw * 0.2},"
                        f"tail_width={lw * 0.07}", mutation_scale=18, fc="black", ec="black", lw=0.5, zorder=6,
                        path_effects=[pe.withStroke(linewidth=5, foreground="white")], shrinkB=2)
    ax.add_patch(a)


def page_cover(img, did) -> object:
    fig = _fig()
    ax = fig.add_axes([0.16, 0.02, 0.68, 0.96], zorder=-2)
    ax.imshow(img)
    ax.axis("off")
    _rbox(fig, 0.025, 0.86, 0.40, 0.1)
    fig.text(0.04, 0.93, f"First finger {did}", fontsize=20, weight="bold", va="center")
    fig.text(0.04, 0.885, "bench build", fontsize=15, va="center", color="#333")
    return fig


def page_inventory(cards: list[tuple[np.ndarray, str, str]]) -> object:
    fig = _fig()
    n = len(cards)
    cols = 8
    rows = math.ceil(n / cols)
    gx, gy = 0.012, 0.018
    x0, y0, x1, y1 = 0.02, 0.03, 0.98, 0.97
    cw = (x1 - x0 - gx * (cols - 1)) / cols
    ch = (y1 - y0 - gy * (rows - 1)) / rows
    for k, (img, qty, label) in enumerate(cards):
        r, c = divmod(k, cols)
        x = x0 + c * (cw + gx)
        y = y1 - (r + 1) * ch - r * gy
        _rbox(fig, x, y, cw, ch, lw=1.2, ec="#7a8ea3", pad=0.0)
        if img is not None:
            ax = fig.add_axes([x + 0.004, y + 0.045, cw - 0.008, ch - 0.085])
            ax.imshow(img)
            ax.axis("off")
        fig.text(x + 0.008, y + 0.022, qty, fontsize=16, weight="bold", va="center", zorder=5)
        fig.text(x + 0.008, y + ch - 0.02, label, fontsize=12, va="center", color="#333", zorder=5)
    return fig


def page_step(n, step, main_img, box_imgs, arrow_se, zoom, zoom_px, note) -> object:
    from matplotlib.patches import Circle, ConnectionPatch

    fig = _fig()
    W, H = MAIN_WH
    axm = fig.add_axes([0.24, 0.0, 0.62, 1.0], zorder=-2)
    axm.imshow(main_img)
    axm.set_xlim(0, W)
    axm.set_ylim(H, 0)
    axm.axis("off")
    # step number tab
    tw = 0.115 if n < 10 else 0.20
    _rbox(fig, 0.015, 0.80, tw, 0.175, lw=0)
    fig.text(0.015 + tw / 2, 0.885, str(n), fontsize=110, weight="bold", ha="center", va="center", zorder=5)
    # parts callout
    if box_imgs:
        k = len(box_imgs)
        cols = 1 if k <= 2 else 2
        rows = math.ceil(k / cols)
        cw, chh = 0.105, 0.155
        bw, bh = cols * cw + (cols - 1) * 0.008, rows * chh + (rows - 1) * 0.006
        bx, by_ = 0.02, 0.77 - bh
        _rbox(fig, bx, by_, bw, bh, lw=2.0, pad=0.01)
        for i, (img, qty, label) in enumerate(box_imgs):
            r, c = divmod(i, cols)
            x = bx + c * (cw + 0.008)
            y = by_ + bh - (r + 1) * chh - r * 0.006
            ax = fig.add_axes([x, y + 0.035, cw, chh - 0.04], zorder=1)
            ax.imshow(img)
            ax.axis("off")
            fig.text(x + 0.004, y + 0.02, qty, fontsize=17, weight="bold", va="center", zorder=5)
            if label:
                fig.text(x + cw - 0.002, y + 0.02, label, fontsize=11, ha="right", va="center", color="#333",
                         zorder=5)
    if arrow_se is not None:
        arrow(axm, *arrow_se)
    if zoom is not None:
        axz = fig.add_axes([0.80, 0.42, 0.19, 0.19 * PAGE[0] / PAGE[1]], zorder=1)
        im = axz.imshow(zoom)
        circ = Circle((0.5, 0.5), 0.49, transform=axz.transAxes, fc="none", ec="black", lw=3)
        im.set_clip_path(Circle((0.5, 0.5), 0.49, transform=axz.transAxes))
        axz.add_patch(circ)
        axz.axis("off")
        if zoom_px is not None:
            axm.add_patch(Circle(zoom_px, 28, fc="none", ec="black", lw=2.5, zorder=6))
            fig.add_artist(ConnectionPatch(xyA=(0.5 - 0.49 * 0.707, 0.5 - 0.49 * 0.707), coordsA=axz.transAxes,
                                           xyB=(zoom_px[0] + 20, zoom_px[1] + 20), coordsB=axm.transData,
                                           color="black", lw=2))
    if note:
        _note(fig, 0.97, 0.07, note, ha="right")
    return fig


def page_checks() -> object:
    fig = _fig()
    _rbox(fig, 0.04, 0.06, 0.92, 0.88, lw=2.0, pad=0.0)
    fig.text(0.07, 0.88, "Checks while building", fontsize=22, weight="bold", va="center")
    checks = ["Every joint swings freely, about 20 degrees",
              "Return strip glued at both ends",
              "Tendon ball holds: pull by hand before the servo goes on"]
    findings = ["Measured hole, width, channel, spool and counterbore sizes",
                "Pin holes to size or not (first TPU print)",
                "How tendon and strip hold the chain without loops",
                "How the strip glue holds",
                "Ball anchor holds, or a knot pocket is needed",
                "XL330 stall step and the side video"]
    y = 0.79
    for t in checks:
        fig.text(0.075, y, "□", fontsize=20, va="center")
        fig.text(0.11, y, t, fontsize=16, va="center")
        y -= 0.07
    y -= 0.03
    fig.text(0.07, y, "Report in #request", fontsize=22, weight="bold", va="center")
    y -= 0.08
    for t in findings:
        fig.text(0.08, y, "•", fontsize=18, va="center")
        fig.text(0.11, y, t, fontsize=16, va="center")
        y -= 0.062
    return fig


# ---------------------------------------------------------------- story pages (A, B, C)
# Every number and claim below comes from the files named next to it. The block cards carry the
# title and year of each reference only; the first author was looked up from its DOI or arXiv id
# (Crossref and the arXiv API, 2026-10-16).

STORY_A_LINES = [  # hardware/assembly/first-finger-cfd08e0de7ef.md steps 6 and 11; blk_brittle_star_ossicle
    ("Pull", "the servo winds the tendon, the chain curls from the tip inward"),
    ("Stop", "each lock sets how far a joint bends, the taper makes the tip bend first"),
    ("Return", "the strip on the back straightens the finger when the tendon slackens")]

STORY_B_TEXT = [  # docs/research/2026-10-03-nijs-thesis-brief.md; grammar/blocks/blk_brittle_star_ossicle.md
    ("A brittle star's arm is a chain of calcite ossicles, joined by ball-and-socket articulations "
    "and ligament and pulled by intervertebral muscle bands; it bends mainly in one plane "
    "(Nijs 2026, pp. 30-31)."),
    ("Many small rotations add up to a large curl, so the arm wraps around and holds objects of "
    "varied shape."),
    ("The P5 gripper copied this chain in TPU: 11 vertebrae, a 0.7 mm nylon tendon for the muscles "
    "and a TPU return strip on the back for the ligaments (Nijs 2026, pp. 60, 64)."),
    ("Each ossicle's protrusion seats in the next one's recess as the arm curls (Tomholt 2020). "
    "The boss-and-recess lock copies it: stable in plane without a full-width hinge, free out of "
    "plane (Nijs 2026, p. 61).")]

# brick, biology line of grammar/bricks/<brick>.yaml ("none" -> engineered), source card, "organism, author year"
STORY_C = [
    ("vertebra", "brittle-star arm ossicle", "blk_brittle_star_ossicle", "Ophiuroidea, LeClair 1997"),
    ("intervertebral", "brittle-star half-round boss and recess", "blk_brittle_star_lock",
     "Ophiuroidea, Tomholt 2020"),
    ("return_strip", "extensor ligaments", "blk_graded_restoring_stiffness_along_the", "Homo sapiens, Wang 2026"),
    ("route", "intersegmental muscle bands", "blk_spider_monkey_prehensile_tail_chain", "Ateles, Doerfler 2023"),
    ("spool", "engineered", "blk_servo_horn_pulley_tendon_finger_drive", "engineered, Ridwan 2026"),
    ("finger_root", "engineered", "blk_thumb_saddle_cmc_opposition_joint", "Homo sapiens, Bauer 2021"),
    ("pad_plain", "engineered", "blk_mammalian_fingertip_digital_pulp", "Mammalia, Wolterink 2021")]
STORY_C_TITLES = {"vertebra": "vertebra", "intervertebral": "intervertebral\n(the lock)",
                  "return_strip": "return_strip", "route": "route\n(tendon channel)", "spool": "spool",
                  "finger_root": "finger_root", "pad_plain": "pad_plain\n(the tip)"}


def _story_title(fig, text):
    _rbox(fig, 0.02, 0.885, 0.05 + 0.0195 * len(text), 0.08, lw=0)
    fig.text(0.04, 0.925, text, fontsize=26, weight="bold", va="center")


def check_cards(root: pathlib.Path) -> None:
    """The quoted biology lines and source cards still match the YAML; no restricted card."""
    import yaml

    for brick, bio, card, _ in STORY_C:
        y = yaml.safe_load((root / "grammar" / "bricks" / f"{brick}.yaml").read_text())
        want = "none" if bio == "engineered" else bio
        if str(y.get("biology")).split(" (")[0] != want or card not in y.get("sources", []):
            raise RuntimeError(f"{brick}: biology or sources changed; update STORY_C")
        fm = yaml.safe_load((root / "grammar" / "blocks" / f"{card}.md").read_text().split("---")[1])
        if fm.get("restricted") or y.get("restricted"):
            raise RuntimeError(f"{card}: restricted, not for the booklet")


def page_story_a(curl_img, side_img, labels) -> object:
    fig = _fig()
    _story_title(fig, "What you are building")
    _rbox(fig, 0.03, 0.29, 0.39, 0.56, lw=2.0, pad=0.0)
    ax = fig.add_axes([0.035, 0.35, 0.38, 0.49], zorder=1)
    ax.imshow(curl_img)
    ax.axis("off")
    fig.text(0.225, 0.32, "simulated curl: 190 degrees at 30 % pull", fontsize=14, ha="center",
             va="center", zorder=5)
    H, W = side_img.shape[:2]
    axs = fig.add_axes([0.575, 0.26, 0.25, 0.72], zorder=1)
    axs.imshow(side_img)
    axs.set_xlim(0, W)
    axs.set_ylim(H, 0)
    axs.axis("off")
    for (u, v), text, (fx, fy) in labels:
        axs.annotate(text, xy=(u, v), xytext=(fx * W, fy * H), fontsize=14, va="center",
                     ha="left" if fx > 0.5 else "right", zorder=6, annotation_clip=False,
                     bbox={"boxstyle": "round,pad=0.25", "fc": "white", "ec": "black", "lw": 1.0},
                     arrowprops={"arrowstyle": "-", "color": "black", "lw": 1.3, "shrinkA": 0, "shrinkB": 0})
        axs.plot(u, v, "o", ms=5, color="black", zorder=6)
    for k, (head, line) in enumerate(STORY_A_LINES):
        y = 0.20 - k * 0.075
        _rbox(fig, 0.03, y - 0.03, 0.94, 0.06, lw=2.0, pad=0.0)
        fig.text(0.045, y, head, fontsize=16, weight="bold", va="center", zorder=5)
        fig.text(0.14, y, line, fontsize=16, va="center", zorder=5)
    return fig


def page_story_b() -> object:
    import textwrap

    from matplotlib.patches import Circle, FancyArrowPatch, Polygon

    fig = _fig()
    _story_title(fig, "The brittle star arm")
    _rbox(fig, 0.03, 0.05, 0.50, 0.79, lw=2.0, pad=0.0)
    ax = fig.add_axes([0.04, 0.07, 0.48, 0.75], zorder=1)
    ax.set_xlim(0, 100)
    ax.set_ylim(8, 74)
    ax.set_aspect("equal")
    ax.axis("off")
    # schematic: six tapering ossicles from the disc (left) to the tip (right), oral (ventral) side down
    x, y0, gap = 10.0, 40.0, 2.4
    heights = [16.0, 14.0, 12.0, 10.0, 8.5, 7.0]
    lengths = [13.0, 12.0, 11.0, 10.0, 9.0, 8.0]
    joints, tops, bots = [], [], []
    for k, (h, L) in enumerate(zip(heights, lengths, strict=True)):
        w = 0.3 * h                                    # ventral wedge: room for the joints to close
        poly = [(x, y0 + h / 2), (x + L, y0 + h / 2), (x + L, y0 - h / 2 + 0.3 * w), (x + L - w, y0 - h / 2),
                (x + w, y0 - h / 2), (x, y0 - h / 2 + 0.3 * w)]
        ax.add_patch(Polygon(poly, closed=True, fc="#e9e4d8", ec="#333", lw=1.5, zorder=2))
        tops.append((x + L / 2, y0 + h / 2 + 1.3))
        bots.append((x + L / 2, y0 - h / 2 - 1.3))
        if k < len(heights) - 1:
            joints.append((x + L + gap / 2, y0))
            ax.add_patch(Circle((x + L + gap / 2, y0), 1.1, fc="white", ec="#333", lw=1.3, zorder=3))
        x += L + gap
    ax.plot(*zip(*tops, strict=True), color="#8a8a8a", lw=4, solid_capstyle="round", zorder=3)
    ax.plot(*zip(*bots, strict=True), color="#c0392b", lw=4, solid_capstyle="round", zorder=3)
    ax.add_patch(FancyArrowPatch((x - 3, y0 - 10), (x - 20, y0 - 24), connectionstyle="arc3,rad=-0.35",
                                 arrowstyle="simple,head_length=10,head_width=10,tail_width=3", fc="black",
                                 ec="black", zorder=4))
    lbl = {"fontsize": 14, "va": "center", "zorder": 6,
           "bbox": {"boxstyle": "round,pad=0.25", "fc": "white", "ec": "black", "lw": 1.0},
           "arrowprops": {"arrowstyle": "-", "color": "black", "lw": 1.2}}
    ax.annotate("ossicle", xy=(16.5, y0 + 3), xytext=(6, 66), **lbl)
    ax.annotate("ligament", xy=tops[2], xytext=(36, 66), **lbl)
    ax.annotate("articulation", xy=joints[3], xytext=(66, 60), **lbl)
    ax.annotate("muscle", xy=bots[1], xytext=(6, 14), **lbl)
    ax.text(x - 22, y0 - 30, "curl", fontsize=14, ha="center", va="center", zorder=6)
    ax.text(4, y0, "disc", fontsize=13, ha="center", va="center", rotation=90, color="#555")
    _rbox(fig, 0.56, 0.05, 0.41, 0.79, lw=2.0, pad=0.0)
    y = 0.80
    for para in STORY_B_TEXT:
        lines = textwrap.wrap(para, 43)
        fig.text(0.575, y, "\n".join(lines), fontsize=14, va="top", linespacing=1.3, zorder=5)
        y -= 0.0385 * len(lines) + 0.03
    return fig


def page_story_c(thumbs: dict[str, np.ndarray]) -> object:
    import textwrap

    fig = _fig()
    _story_title(fig, "From animal to bricks")
    cw, ch, g = 0.225, 0.39, 0.017
    for k, (brick, bio, _card, src) in enumerate(STORY_C):
        r, c = divmod(k, 4)
        n_row = 4 if r == 0 else 3
        x = (1 - (n_row * cw + (n_row - 1) * g)) / 2 + c * (cw + g)
        y = 0.455 - r * (ch + 0.03)
        _rbox(fig, x, y, cw, ch, lw=2.0, pad=0.0)
        if brick in thumbs:
            ax = fig.add_axes([x + 0.03, y + 0.15, cw - 0.06, ch - 0.25], zorder=1)
            ax.imshow(thumbs[brick])
            ax.axis("off")
        fig.text(x + 0.012, y + ch - 0.015, STORY_C_TITLES[brick], fontsize=15, weight="bold", va="top",
                 zorder=5, linespacing=1.1)
        fig.text(x + 0.012, y + 0.135, "\n".join(textwrap.wrap(bio, 24)), fontsize=14, va="top", zorder=5,
                 linespacing=1.1, style="italic" if bio == "engineered" else "normal")
        org, who = src.split(", ")
        fig.text(x + 0.012, y + 0.015, f"{org}\n{who}", fontsize=14, va="bottom", color="#333", zorder=5,
                 linespacing=1.1)
    return fig


# ---------------------------------------------------------------- main

def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--compile", required=True, type=pathlib.Path)
    ap.add_argument("--design", type=pathlib.Path, default=None)
    ap.add_argument("--out-dir", type=pathlib.Path, default=pathlib.Path("scratchpad/render"))
    ap.add_argument("--finger", type=int, default=0)
    ap.add_argument("--spp", type=int, default=64)
    ap.add_argument("--box-spp", type=int, default=32)
    ap.add_argument("--threads", type=int, default=MAX_THREADS)
    ap.add_argument("--only", default="", help="comma-separated page numbers to render (debug)")
    ap.add_argument("--curl-image", type=pathlib.Path, default=None,
                    help="simulated curl frame (default <out-dir>/curl_<id>_f0_t3.jpg)")
    ap.add_argument("--bricks-dir", type=pathlib.Path, default=None,
                    help="brick thumbnails <name>.png (default <out-dir>/bricks)")
    a = ap.parse_args()
    import cv2
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.backends.backend_pdf import PdfPages

    out_dir = a.out_dir
    pages_dir = out_dir / "booklet"
    if pages_dir.exists():
        shutil.rmtree(pages_dir)
    pages_dir.mkdir(parents=True)
    work = out_dir / ".booklet_work"
    work.mkdir(parents=True, exist_ok=True)
    items, info = AR.build(a.compile, a.design, a.finger, work)
    did = info["design_id"]
    pre = f"f{a.finger}_"
    rule = joint_rule(a.compile, a.design, a.finger)
    items, add = additions(items, info, rule)
    if not PINS_AND_LOOPS:   # decision 2026-10-17 (guide step 4): no pins, no loops in the bench build
        items = [it for it in items if not (it.name.startswith("pin") and it.name[3:].isdigit())]
        add = {k: v for k, v in add.items() if not k.startswith("loops_")}
    extra = [it for k, v in add.items() if k != "pins" for it in v]
    full = items + extra
    by = {it.name: it for it in full}
    P = pieces(by, add, pre)
    steps = steps_for(items, add, pre)
    only = {int(s) for s in a.only.split(",") if s}
    W, H = MAIN_WH
    pts = np.vstack([it.pts for it in items if it.subject])
    size = float(np.ptp(pts, 0).max())
    cams = {v: MR.fit_camera(pts, azimuth_deg=az, elevation_deg=el, aspect=W / H, margin=1.03)
            for v, (az, el) in VIEWS.items()}
    piece_img: dict[str, np.ndarray] = {}

    def pimg(key):
        if key not in piece_img:
            piece_img[key] = render_piece(P[key], work, a.box_spp, a.threads)
        return piece_img[key]

    figs = []
    log = {"design_id": did, "pin_lengths_mm": [p["len"] for p in add["pins"]], "pin_rule":
           "biogripper/compiler/cad/links.py chain_links", "pages": []}
    n_story = 3
    first_step = 3 + n_story                  # cover, A, B, C, inventory, steps..., checks
    n_pages = len(steps) + first_step

    # cover, story pages, inventory
    if not only or 1 in only:
        cam = MR.fit_camera(pts, azimuth_deg=-50.0, elevation_deg=22.0, aspect=0.68 * PAGE[0] / (0.96 * PAGE[1]),
                            margin=1.02)
        cw = 1000
        chh = int(cw * 0.96 * PAGE[1] / (0.68 * PAGE[0]))
        img = over(render_rgba(full, work, cam, cw, chh, a.spp, size, a.threads), BG)
        figs.append((1, page_cover(img, did)))
    if not only or 2 in only:
        cam = cams["side"]
        side_a = render_rgba(full, work, cam, W, H, a.spp, size, a.threads)
        side = over(side_a, BG)
        curl_path = a.curl_image or out_dir / f"curl_{did}_f{a.finger}_t3.jpg"
        curl = cv2.imread(str(curl_path))[..., ::-1]
        ch_, cw_ = curl.shape[:2]
        curl = curl[int(0.0 * ch_):int(0.56 * ch_), int(0.22 * cw_):int(0.68 * cw_)]   # crop to the finger

        def at(P_m):
            return tuple(project(cam, np.asarray(P_m, float)[None], W, H)[0])

        def ctr(name):
            q = by[name].pts
            return (q.min(0) + q.max(0)) / 2

        s02 = by[f"{pre}seg02"].pts
        lock = [(s02[:, 0].min() + s02[:, 0].max()) / 2, 0.0, s02[:, 2].min()]
        ten = sorted([it for it in items if it.name.startswith("tendon") and it.pts[:, 2].min() > 0.02],
                     key=lambda it: it.pts[:, 2].min())
        labels = [(at(ctr(f"{pre}root")), "root", (1.0, 0.60)),
                  (at(ctr(f"{pre}seg05")), "vertebra\n11, tapering\n20 to 7 mm wide", (1.0, 0.20)),
                  (at(lock), "lock\nboss and recess\nbetween vertebrae", (1.0, 0.40)),
                  (at(ten[len(ten) // 2].pts.mean(0)), "tendon\nnylon 0.7 mm,\nflexion side", (1.0, 0.0)),
                  (at(ctr(f"{pre}return")), "return strip\nTPU, back side", (-0.03, 0.10)),
                  (at(ctr(f"{pre}spool0")), "spool", (-0.08, 0.86)),
                  (at(ctr("servo")), "XL330", (1.0, 0.82))]
        # crop the side render to the scene (alpha bounding box) and move the anchors with it
        vv, uu = np.nonzero(side_a[..., 3] > 0.02)
        u0, u1 = max(int(uu.min()) - 15, 0), min(int(uu.max()) + 15, W)
        v0, v1 = max(int(vv.min()) - 15, 0), min(int(vv.max()) + 15, H)
        side = side[v0:v1, u0:u1]
        labels = [((u - u0, v - v0), t, xy) for (u, v), t, xy in labels]
        figs.append((2, page_story_a(curl, side, labels)))
    if not only or 3 in only:
        figs.append((3, page_story_b()))
    if not only or 4 in only:
        check_cards(pathlib.Path(__file__).resolve().parent.parent)
        bdir = a.bricks_dir or out_dir / "bricks"
        thumbs = {}
        for brick, *_ in STORY_C:
            f = bdir / f"{brick}.png"
            if f.exists():
                thumbs[brick] = cv2.imread(str(f))[..., ::-1]
        figs.append((4, page_story_c(thumbs)))
    if not only or 5 in only:
        order = ["root"] + [f"seg{j:02d}" for j in range(11)] + ["tip", "return", "spool", "servo", "m2"]
        if PINS_AND_LOOPS:
            order += [k for k in P if k.startswith("pin")] + ["loop"]
        order += ["nylon", "insert", "m3", "plate"]
        cards = [(pimg(k), P[k]["qty"], P[k]["label"]) for k in order]
        cards += [(None, "1x", "CA glue"), (None, "1x", "lighter")]
        figs.append((5, page_inventory(cards)))

    for i, s in enumerate(steps, 1):
        pg = i + first_step - 1
        if only and pg not in only:
            continue
        upto = set().union(*[set(t["new"]) for t in steps[:i]])
        if i == len(steps):
            upto = set(by)
        shown = [it for it in full if it.name in upto]
        cam = cams[s["view"]]
        img = over(render_rgba(shown, work, cam, W, H, a.spp, size, a.threads), BG)
        cv2.imwrite(str(pages_dir / f"page{pg:02d}_main.png"), (img[..., ::-1] * 255 + 0.5).astype(np.uint8))
        arrow_se = None
        if s["main"]:
            m = mask_of(shown, set(s["main"]), cam, W, H, size, a.threads, work)
            tip_pt = lead_point(m, s["dir"])
            if tip_pt is not None:
                d = np.asarray(s["dir"], float) / np.linalg.norm(s["dir"])
                L = 150.0
                arrow_se = (tuple(np.array(tip_pt) - d * L), tuple(np.array(tip_pt) - d * 6))
        zoom = zoom_px = None
        if s["zoom"]:
            mz = mask_of(shown, set(s["zoom"]), cam, W, H, size, a.threads, work)
            ctx = np.vstack([by[nm].pts for nm in s["zoom"]])
            c0 = (ctx.min(0) + ctx.max(0)) / 2
            if mz.any():
                vv, uu = np.nonzero(mz)
                zoom_px = (float(np.median(uu)), float(np.median(vv)))
            else:
                zoom_px = tuple(project(cam, c0[None], W, H)[0])
            half = max(float(np.ptp(ctx, 0).max()) * 0.6, 0.007)
            box_pts = np.array([c0 + half * np.array(dd) for dd in itertools.product((-1, 1), repeat=3)])
            az, el = VIEWS[s["view"]]
            camz = MR.fit_camera(box_pts, azimuth_deg=az, elevation_deg=el, aspect=1.0, margin=0.9)
            zoom = over(render_rgba(shown, work, camz, 520, 520, a.spp, size, a.threads), WHITE)
        box_imgs = [(pimg(k), q, P[k]["label"].replace("pin ", "") if k.startswith("pin") else "") for k, q in s["box"]]
        figs.append((pg, page_step(i, s, img, box_imgs, arrow_se, zoom, zoom_px, s["note"])))
        log["pages"].append({"page": pg, "step": i, "view": s["view"], "new": sorted(s["new"]),
                             "arrow": arrow_se, "zoom_px": zoom_px})
        print(f"page {pg}: step {i}")
    if not only or n_pages in only:
        figs.append((n_pages, page_checks()))

    pdf_path = out_dir / f"booklet_{did}.pdf"
    with PdfPages(pdf_path) as pdf:
        for pg, fig in sorted(figs, key=lambda t: t[0]):
            fig.savefig(pages_dir / f"page{pg:02d}.png", dpi=110, facecolor=BG_HEX)
            pdf.savefig(fig, facecolor=BG_HEX)
            plt.close(fig)
    (out_dir / f"booklet_{did}.json").write_text(json.dumps(log, indent=1))
    shutil.rmtree(work, ignore_errors=True)
    print(f"{pdf_path}: {len(figs)} pages")


if __name__ == "__main__":
    main()
