"""Mid-plane section through the distal end of a one-piece chain, before and after the
through channel (docs/decisions/2026-11-11-tip-through-channel.md).

    uv run python scripts/tip_channel_section.py OLD.stl NEW.stl OUT.png [--last-mm 30]
        [--old-id 13b4990c960c --new-id aa1cd0703174]

Both STLs are `f<i>_chain00` parts of a compile (x along the chain, y across the width, z to the
flexion side, centred on the part's bounding box as the compiler exports it). The section is the
plane y = 0 (the channel's mid-plane);
`--last-mm` sets how much of the distal end is drawn. A second row cuts the plane x = (tip end -
seat depth / 2), across the seat, to show the seat beside the channel mouth and the walls round it.
"""

from __future__ import annotations

import argparse

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import trimesh
from matplotlib.patches import PathPatch
from matplotlib.path import Path


def _patch(mesh: trimesh.Trimesh, origin, normal, to2d) -> list[np.ndarray]:
    sec = mesh.section(plane_origin=origin, plane_normal=normal)
    if sec is None:
        return []
    return [to2d(np.asarray(d)) for d in sec.discrete]


def _area(lp: np.ndarray) -> float:
    x, y = lp[:, 0], lp[:, 1]
    return 0.5 * abs(float(np.dot(x, np.roll(y, 1)) - np.dot(y, np.roll(x, 1))))


def _draw(ax, loops: list[np.ndarray], colour: str) -> None:
    """Outer loops filled, loops inside another loop (holes) white; largest first."""
    for k, lp in enumerate(sorted(loops, key=_area, reverse=True)):
        inside = k > 0 and any(Path(o).contains_point(lp.mean(axis=0)) for o in loops if _area(o) > _area(lp))
        ax.add_patch(PathPatch(Path(lp), facecolor="white" if inside else colour, edgecolor="k", lw=0.6))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("old")
    ap.add_argument("new")
    ap.add_argument("out")
    ap.add_argument("--last-mm", type=float, default=30.0)
    ap.add_argument("--seat-depth-mm", type=float, default=2.5)
    ap.add_argument("--old-id", default="")
    ap.add_argument("--new-id", default="")
    a = ap.parse_args()
    def tag(i: str) -> str:
        return f"{i}, " if i else ""

    meshes = {f"{tag(a.old_id)}blind channel": trimesh.load(a.old),
              f"{tag(a.new_id)}through channel and seat": trimesh.load(a.new)}
    x_end = max(m.bounds[1][0] for m in meshes.values())
    fig, axes = plt.subplots(2, 2, figsize=(11, 7.5), gridspec_kw={"height_ratios": [1.4, 1]})
    for col, (title, m) in enumerate(meshes.items()):
        ax = axes[0][col]
        loops = _patch(m, [0, 0, 0], [0, 1, 0], lambda d: d[:, [0, 2]])
        _draw(ax, loops, "#f2b134" if col else "#b8c4d6")
        ax.set_xlim(x_end - a.last_mm, x_end + 1)
        z_top = m.bounds[1][2]
        ax.set_ylim(z_top - 14, z_top + 1)
        ax.set_aspect("equal")
        ax.set_title(f"{title}: mid-plane y = 0", fontsize=10)
        ax.set_xlabel("x along the chain, mm")
        ax.set_ylabel("z, mm (part frame; flexion face on top)")
        ax.grid(alpha=0.3)
        xs = x_end - a.seat_depth_mm / 2
        ax2 = axes[1][col]
        loops = _patch(m, [xs, 0, 0], [1, 0, 0], lambda d: d[:, [1, 2]])
        _draw(ax2, loops, "#f2b134" if col else "#b8c4d6")
        pts = np.vstack(loops) if loops else np.zeros((1, 2))
        ax2.set_xlim(pts[:, 0].min() - 1, pts[:, 0].max() + 1)
        ax2.set_ylim(pts[:, 1].min() - 1, pts[:, 1].max() + 1)
        ax2.set_aspect("equal")
        ax2.set_title(f"cross-section x = {xs:.2f} mm (tip end - {a.seat_depth_mm / 2:.2f})", fontsize=10)
        ax2.set_xlabel("y across the width, mm")
        ax2.set_ylabel("z, mm")
        ax2.grid(alpha=0.3)
    fig.suptitle("Tip of the one-piece chain (f0_chain00): tendon channel and bead seat", fontsize=11)
    fig.tight_layout()
    fig.savefig(a.out, dpi=150)
    print(a.out)


if __name__ == "__main__":
    main()
