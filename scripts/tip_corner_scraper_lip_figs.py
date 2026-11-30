"""Figures for docs/decisions/2026-11-14-tip-corner-scraper-catfish-lip.md.

    uv run python scripts/tip_corner_scraper_lip_figs.py [--out docs/decisions/fig]

1. `2026-11-14-tip-corner-scraper-lip-compare.png`: the solid wedge (designs before 2026-11-14,
   no `form`) and the catfish-tooth lip (`form: tooth`) at the YAML defaults on a 10 mm section,
   same scale: mid-plane profile (y = 0) and a 3/4 view of each.
2. `2026-11-14-tip-corner-scraper-lip-corner.png`: the lip seated in a 90 degree inside corner,
   mid-plane section: unloaded; on its stop (the crown turned by `theta_stop_deg` about the neck,
   the pose a press along the axis drives it to: geometry, not a simulation); and bent 20 deg
   toward the dorsal side (drawn, not simulated: a smooth rotation over the neck). The folded
   cloth is not drawn. Both from the template (`TipCornerScraperCAD`).
"""

from __future__ import annotations

import argparse
import itertools
import math
import pathlib
import tempfile

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import trimesh
from matplotlib.patches import PathPatch, Polygon
from matplotlib.path import Path
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

from biogripper.compiler.cad.base import export_part
from biogripper.compiler.cad.tips import NECK_KEY_MM, TipCornerScraperCAD
from biogripper.grammar.bricks import load_registry, with_defaults
from biogripper.grammar.schema import Brick

CAD = TipCornerScraperCAD()
WEDGE_C, LIP_C, WALL_C = "#7f8c99", "#2a7ab9", "#c9c2b4"


def params(form: str | None) -> dict:
    spec = load_registry()["tip_corner_scraper"]
    p = with_defaults(Brick(type="tip_corner_scraper", params={"form": form} if form else {}), spec)
    p["height_mm"] = 10.0
    return p


def mesh_of(p: dict, tmp: pathlib.Path, name: str) -> trimesh.Trimesh:
    stl, _ = export_part(CAD.build(p), name, tmp)
    return trimesh.load(stl)


def section_loops(mesh: trimesh.Trimesh) -> list[np.ndarray]:
    """Closed loops (x, z) of the mid-plane y = 0, densified to 0.1 mm."""
    sec = mesh.section(plane_origin=[0, 0, 0], plane_normal=[0, 1, 0])
    loops = []
    for d in sec.discrete:
        q = np.asarray(d)[:, [0, 2]]
        dense = [q[0]]
        for a, b in itertools.pairwise(q):
            n = max(1, int(np.linalg.norm(b - a) / 0.1))
            dense += [a + (b - a) * k / n for k in range(1, n + 1)]
        loops.append(np.array(dense))
    return loops


def bend(loops: list[np.ndarray], p: dict, deg: float) -> list[np.ndarray]:
    """The crown turned by `deg` about the hinge (positive: edge toward +Z); over the neck the
    angle ramps smoothly from 0 to `deg` across the keyhole (a drawing, not a simulation)."""
    if abs(deg) < 1e-9:
        return loops
    ng = CAD.neck_geometry(p)
    hx, hz = ng["hinge"]
    x0, x1 = ng["x_k"] - NECK_KEY_MM / 2, ng["x_k"] + NECK_KEY_MM / 2
    out = []
    for q in loops:
        w = np.clip((q[:, 0] - x0) / (x1 - x0), 0.0, 1.0)
        w = w * w * (3 - 2 * w)
        t = np.radians(deg) * w
        dx, dz = q[:, 0] - hx, q[:, 1] - hz
        out.append(np.c_[hx + dx * np.cos(t) - dz * np.sin(t), hz + dx * np.sin(t) + dz * np.cos(t)])
    return out


def draw_loops(ax, loops, color, alpha=1.0, offset=(0.0, 0.0), rot=0.0):
    c, s = math.cos(rot), math.sin(rot)
    verts, codes = [], []

    def area(q):
        return 0.5 * float(np.sum(q[:-1, 0] * q[1:, 1] - q[1:, 0] * q[:-1, 1]))

    outer = max(loops, key=lambda q: abs(area(q)))
    sign = np.sign(area(outer))
    # holes wound against the outline, so the nonzero fill leaves them open
    loops = [q if (q is outer or np.sign(area(q)) != sign) else q[::-1] for q in loops]
    for q in loops:
        q = np.c_[q[:, 0] * c - q[:, 1] * s + offset[0], q[:, 0] * s + q[:, 1] * c + offset[1]]
        verts += list(q) + [q[0]]
        codes += [Path.MOVETO] + [Path.LINETO] * (len(q) - 1) + [Path.CLOSEPOLY]
    ax.add_patch(PathPatch(Path(verts, codes), facecolor=color, edgecolor="k", lw=0.6, alpha=alpha))


def view34(ax, mesh, color, title):
    # small facets, so matplotlib's per-facet depth sort draws the hidden faces behind
    vv, ff = trimesh.remesh.subdivide_to_size(mesh.vertices, mesh.faces, max_edge=0.6)
    mesh = trimesh.Trimesh(vv, ff, process=False)
    v = mesh.vertices
    tris = v[mesh.faces]
    light = np.array([0.4, -0.5, 0.75]) / np.linalg.norm([0.4, -0.5, 0.75])
    shade = 0.35 + 0.65 * np.clip(mesh.face_normals @ light, 0, 1)
    rgb = np.array(matplotlib.colors.to_rgb(color))
    pc = Poly3DCollection(tris, facecolors=np.clip(rgb[None, :] * shade[:, None] + 0.1, 0, 1),
                          edgecolors="none")
    ax.add_collection3d(pc)
    lo, hi = v.min(0), v.max(0)
    mid, r = (lo + hi) / 2, 10.0
    ax.set_xlim(mid[0] - r, mid[0] + r)
    ax.set_ylim(mid[1] - r, mid[1] + r)
    ax.set_zlim(mid[2] - r, mid[2] + r)
    ax.set_box_aspect((1, 1, 1))
    ax.view_init(elev=28, azim=-58)
    ax.set_axis_off()
    ax.set_title(title, fontsize=10)


def fig_compare(out: pathlib.Path, tmp: pathlib.Path) -> None:
    pw, pt = params(None), params("tooth")
    mw, mt = mesh_of(pw, tmp, "wedge"), mesh_of(pt, tmp, "lip")
    ng = CAD.neck_geometry(pt)
    fig = plt.figure(figsize=(12, 8.2))
    for k, (m, p, col, name) in enumerate(((mw, pw, WEDGE_C, "Solid wedge (2026-10-26; designs without form)"),
                                           (mt, pt, LIP_C, "Catfish-tooth lip (form: tooth, 2026-11-14)"))):
        ax = fig.add_subplot(2, 2, 1 + k)
        draw_loops(ax, section_loops(m), col)
        ax.set_xlim(-10, 10.5)
        ax.set_ylim(-6.5, 6.5)
        ax.set_aspect("equal")
        ax.grid(True, lw=0.3)
        ax.set_xlabel("x (mm), edge at +9")
        ax.set_ylabel("z (mm), flexion side up")
        ax.set_title(name + ", mid-plane profile", fontsize=10)
        if k == 1:
            hx, hz = ng["hinge"]
            ax.annotate(f"neck {p['neck_mm']:g} mm\n(bends freely down)", (hx, hz), (hx - 6.5, -5.8), fontsize=8,
                        arrowprops={"arrowstyle": "->", "lw": 0.7})
            ax.annotate(f"slit 0.6 mm: the stop\n(closes after {ng['theta_stop_deg']:.1f} deg up)",
                        (ng["x_k"], 2.6), (ng["x_k"] - 8.5, 4.6), fontsize=8,
                        arrowprops={"arrowstyle": "->", "lw": 0.7})
            ax.annotate(f"crown {ng['crown_len']:.1f} mm", (7.0, 0.0), (5.0, 4.2), fontsize=8,
                        arrowprops={"arrowstyle": "->", "lw": 0.7})
        ax3 = fig.add_subplot(2, 2, 3 + k, projection="3d")
        view34(ax3, m, col, "3/4 view (pin hole and channel at the proximal block)")
    fig.suptitle("tip_corner_scraper at the defaults: 18 x 16 x 10 mm, 40 deg wedge, 1.2 mm lip; same scale",
                 fontsize=11)
    fig.tight_layout()
    fig.savefig(out / "2026-11-14-tip-corner-scraper-lip-compare.png", dpi=170)
    plt.close(fig)


def seat(loops, p, deg):
    """Corner apex A (x, z) with both walls touching the outline (nose seated) for the crown
    bent by `deg`; and the body gap to each wall (template's corner model)."""
    pts = np.vstack(loops)
    s1 = (pts @ np.array([1, 1]) / math.sqrt(2)).max()
    s2 = (pts @ np.array([1, -1]) / math.sqrt(2)).max()
    ax_ = (s1 + s2) / math.sqrt(2)
    az = (s1 - s2) / math.sqrt(2)
    return (ax_, az), CAD.corner_gap(p, 0.0, deg)


def fig_corner(out: pathlib.Path, tmp: pathlib.Path) -> None:
    pt = params("tooth")
    ng = CAD.neck_geometry(pt)
    loops = section_loops(mesh_of(pt, tmp, "lip_corner"))
    th = ng["theta_stop_deg"]
    cases = [(0.0, "unloaded, seated (nose on both walls)"),
             (th, f"pressed along the axis: crown on its stop, {th:.1f} deg (geometry)"),
             (-20.0, "bent 20 deg to the dorsal side (drawn, not simulated)")]
    fig, axs = plt.subplots(1, 3, figsize=(15, 5.6))
    for ax, (deg, title) in zip(axs, cases, strict=True):
        lp = bend(loops, pt, deg)
        (axp, azp), gap = seat(lp, pt, deg)
        # the tip axis along the corner's bisector, the corner opening to the left: rotate the
        # figure so the bisector is vertical (corner at the bottom)
        rot = -math.pi / 2
        c, s = math.cos(rot), math.sin(rot)

        def tf(x, z, axp=axp, azp=azp, c=c, s=s):
            return (x - axp) * c - (z - azp) * s, (x - axp) * s + (z - azp) * c

        # the two tiles, 4 mm thick, 30 mm long, as one L (inside corner at the apex)
        d1, d2 = np.array([-1.0, 1.0]) / math.sqrt(2), np.array([-1.0, -1.0]) / math.sqrt(2)
        n1, n2 = np.array([1.0, 1.0]) / math.sqrt(2), np.array([1.0, -1.0]) / math.sqrt(2)
        quad = [d1 * 30, np.zeros(2), d2 * 30, d2 * 30 + n2 * 4, 4 * (n1 + n2), d1 * 30 + n1 * 4]
        ax.add_patch(Polygon([tf(axp + q[0], azp + q[1]) for q in quad], closed=True,
                             facecolor=WALL_C, edgecolor="k", lw=0.5))
        q2 = [np.c_[tf(q[:, 0], q[:, 1])[0], tf(q[:, 0], q[:, 1])[1]] for q in lp]
        draw_loops(ax, q2, LIP_C)
        ax.set_xlim(-14, 14)
        ax.set_ylim(-2, 24)
        ax.set_aspect("equal")
        ax.grid(True, lw=0.3)
        seats = CAD.edge_seats(pt, deg)
        ax.set_title(f"{title}\nbody to wall {gap:.2f} mm (check needs 1.0); "
                     f"edge seats: {'yes' if seats else 'no'}", fontsize=9)
        ax.set_xlabel("mm across the corner (flexion side right)")
    axs[0].set_ylabel("mm along the bisector from the corner line")
    fig.suptitle("tip_corner_scraper form tooth at the defaults in a 90 deg inside corner, mid-plane section "
                 "(cloth not drawn)", fontsize=11)
    fig.tight_layout()
    fig.savefig(out / "2026-11-14-tip-corner-scraper-lip-corner.png", dpi=170)
    plt.close(fig)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="docs/decisions/fig")
    a = ap.parse_args()
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as t:
        fig_compare(out, pathlib.Path(t))
        fig_corner(out, pathlib.Path(t))
    print(out)


if __name__ == "__main__":
    main()
