"""Figures of the MAP-Elites configurations (2026-10-18, asked by Elias in #investigate).

1. `mapelites-bricks.png`: the 16 per-brick archives as 8 x 8 fitness heat maps, grouped by
   family group (segments and chains, tips, wrists) with each group's bench, descriptor axes
   and fitness formula, read from `experiments/bricks/bench.yaml` and
   `experiments/bricks/<family>/archive.parquet`.
2. `mapelites-composition.png`: the composition archive of D5
   (docs/decisions/2026-10-14-ops-spec-and-brief-adoption.md): topology (6 cells) x reach
   slenderness (5 bins) x grasp compliance (5 log bins) = 150 cells, empty until the rounds,
   and the four arms that each keep their own copy of that grid.

    uv run python scripts/mapelites_configs.py --out-dir scratchpad/mapelites
"""

from __future__ import annotations

import argparse
import pathlib
import textwrap

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import yaml
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle

plt.rcParams["font.family"] = "Inter"
FG, MUTED, LINE, FILL, GREEN = "#141414", "#6a675f", "#2a2a2a", "#f6f4ef", "#4caf50"
BRICKS = pathlib.Path("experiments/bricks")
GROUP_TITLES = {"segments": "Segments and chains", "tips": "Tips and pads", "wrists": "Wrists"}
BENCH_TEXT = {
    "segments": "bench: six segments of the family on a fixed root, tendon or servo ramp to 60 % of the actuator limit, closing on a 30 mm cylinder",
    "tips": "bench: the pad pressed on a textured plane at 5 N and dragged 50 mm",
    "wrists": "bench: the wrist under a 300 g payload with a 5 N tip load",
}


def axis_label(d: dict) -> str:
    name = d["name"].replace("_", " ")
    lo, hi = d["range"]
    scale = "log" if d.get("scale") == "log" else "linear"
    return f"{name}  [{lo:g} to {hi:g}, {scale}, 8 bins]"


def fitness_text(f: dict) -> str:
    return "fitness = " + " + ".join(f"{w:g} x {k}" for k, w in f.items())


def archive_grid(family: str, grid=(8, 8)) -> tuple[np.ndarray, float, float]:
    df = pd.read_parquet(BRICKS / family / "archive.parquet")
    g = np.full(grid, np.nan)
    for _, r in df.iterrows():
        i, j = int(r["cell_d1"]), int(r["cell_d2"])
        g[j, i] = max(r["fitness"], g[j, i]) if not np.isnan(g[j, i]) else r["fitness"]
    cov = np.isfinite(g).mean()
    qd = np.nansum(g)
    return g, cov, qd


def bricks_figure(out: pathlib.Path) -> None:
    bench = yaml.safe_load((BRICKS / "bench.yaml").read_text())
    groups = bench["groups"]
    have = {p.name for p in BRICKS.iterdir() if (p / "archive.parquet").exists()}
    rows = [(k, [f for f in groups[k]["families"] if f in have]) for k in ("segments", "tips", "wrists")]
    fig = plt.figure(figsize=(25.6, 17.0), dpi=100)
    fig.patch.set_facecolor("white")
    fig.text(0.03, 0.965, "MAP-Elites per brick family: 16 archives, 8 x 8 cells, 2,000 evaluations each (seed 6001)",
             fontsize=30, weight="semibold", color=FG, va="center")
    fig.text(0.03, 0.935, "one archive per family on its group's bench; colour = fitness of the elite in the cell, grey = empty; "
             "coverage and quality-diversity score (sum of elite fitness) per archive; experiments/bricks/<family>/",
             fontsize=16, color=MUTED, va="center")
    top, bottom = 0.90, 0.04
    row_h = (top - bottom) / 3
    for r, (gk, fams) in enumerate(rows):
        y1 = top - r * row_h
        g = groups[gk]
        fig.text(0.03, y1 - 0.012, GROUP_TITLES[gk], fontsize=22, weight="semibold", color=FG, va="top")
        fig.text(0.03, y1 - 0.040, "\n".join(textwrap.wrap(BENCH_TEXT[gk], 150)), fontsize=14, color=MUTED, va="top")
        fig.text(0.03, y1 - 0.062, f"x: {axis_label(g['d1'])}      y: {axis_label(g['d2'])}      {fitness_text(g['fitness'])}",
                 fontsize=14, color=FG, va="top")
        pw = 0.135
        for c, fam in enumerate(fams):
            ax = fig.add_axes([0.03 + c * (pw + 0.022), y1 - row_h + 0.035, pw, row_h - 0.150])
            grid, cov, qd = archive_grid(fam)
            masked = np.ma.masked_invalid(grid)
            cmap = plt.get_cmap("viridis").copy()
            cmap.set_bad("#e6e3dc")
            ax.imshow(masked, origin="lower", cmap=cmap, vmin=0, vmax=1, aspect="auto")
            ax.set_xticks([]), ax.set_yticks([])
            for s in ax.spines.values():
                s.set_edgecolor(LINE)
            ax.set_title(f"{fam}\ncoverage {cov:.2f}, QD {qd:.1f}", fontsize=14, color=FG, pad=6)
            if c == 0:
                ax.set_ylabel(g["d2"]["name"].replace("_", " "), fontsize=12, color=MUTED)
            ax.set_xlabel(g["d1"]["name"].replace("_", " "), fontsize=12, color=MUTED)
    cax = fig.add_axes([0.905, 0.10, 0.012, 0.25])
    sm = plt.cm.ScalarMappable(cmap="viridis", norm=plt.Normalize(0, 1))
    cb = fig.colorbar(sm, cax=cax)
    cb.set_label("elite fitness", fontsize=13, color=MUTED)
    cb.ax.tick_params(labelsize=11)
    fig.text(0.905, 0.07, "grey: empty cell", fontsize=12, color=MUTED)
    fig.savefig(out, dpi=100, facecolor="white")
    print(out)


def composition_figure(out: pathlib.Path) -> None:
    W, H = 2560, 1500
    fig = plt.figure(figsize=(W / 100, H / 100), dpi=100)
    fig.patch.set_facecolor("white")
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W), ax.set_ylim(H, 0), ax.axis("off")
    ax.text(70, 70, "MAP-Elites over compositions: one grid, four arms (D5, frozen at prereg-v1)", fontsize=32,
            weight="semibold", va="center", color=FG)
    ax.text(70, 116, "150 cells = morphology class (6) x reach slenderness (5 bins) x grasp compliance (5 log bins); "
            "fitness = the pre-registered composite score of the task protocol; empty until the design rounds (after G1, 30 November)",
            fontsize=17, va="center", color=MUTED)
    # six topology panels, each a 5 x 5 grid
    topo = ["finger set on host, no wrist", "finger set on host, wrist", "two-finger, no wrist",
            "two-finger, wrist", "three-finger, no wrist", "three-finger, wrist"]
    px, py, cell, gapx = 300, 230, 44, 110
    for t, name in enumerate(topo):
        x0 = px + t * (5 * cell + gapx)
        for i in range(5):
            for j in range(5):
                ax.add_patch(Rectangle((x0 + i * cell, py + j * cell), cell, cell, fc="#e6e3dc", ec="white", lw=2))
        ax.text(x0 + 2.5 * cell, py - 14, name, ha="center", va="bottom", fontsize=13, color=FG)
        ax.text(x0 + 2.5 * cell, py + 5 * cell + 22, "reach slenderness: 5 bins", ha="center", va="top", fontsize=11, color=MUTED)
        if t == 0:
            ax.text(x0 - 14, py + 2.5 * cell, "grasp compliance\n5 log bins", ha="right", va="center", fontsize=11, color=MUTED)
    ax.text(px, py + 5 * cell + 60, "\n".join(textwrap.wrap(
        "morphology cells (b1): finger set on a host gripper, complete two-finger, complete three-finger, each without or "
        "with a wrist; a design lands in one cell of one panel; the cell keeps the best composite score seen there, with "
        "its design_id, proposer, round and parent", 150)), fontsize=14, color=MUTED, va="top", linespacing=1.3)
    # arms
    arms = [
        ("Agent rounds", "Opus design-lead writes a directive at empty or weak cells; a Qwen swarm proposes; funnel; the lead selects 10 per round; 10 rounds", GREEN),
        ("Blind arm", "100 designs sampled at random from the grammar (seed 1001); no archive feedback", LINE),
        ("MAP-Elites arm", "emitters mutate and cross the archive's elites, 10 batches of 10 (seed 2001)", LINE),
        ("Library run", "2,000 evaluations over the frozen library (seed 7001), after the arms; the reference map", LINE),
    ]
    ay = 720
    aw, ah, agap = 560, 300, 50
    for i, (name, desc, col) in enumerate(arms):
        x = 120 + i * (aw + agap)
        ax.add_patch(FancyBboxPatch((x, ay), aw, ah, boxstyle="round,pad=0,rounding_size=18", fc="white", ec=col, lw=2.6))
        ax.text(x + 24, ay + 40, name, fontsize=22, weight="semibold", va="center", color=FG)
        ax.text(x + 24, ay + 80, "\n".join(textwrap.wrap(desc, 44)), fontsize=15, va="top", color=FG, linespacing=1.35)
        ax.text(x + 24, ay + ah - 24, "own archive, same 150 cells, same score", fontsize=13, va="bottom", color=MUTED)
        ax.add_patch(FancyArrowPatch((x + aw / 2, ay - 8), (x + aw / 2, py + 5 * cell + 120), arrowstyle="-|>",
                                     mutation_scale=22, lw=2, color=col))
    ax.text(120, ay + ah + 60, "Shared by every arm: the simulator (MuJoCo, UR5e task protocol, twelve task-target pairs), the composite score, "
            "the validators and the readiness checks. Compared across arms: coverage, QD score, the elites per cell, and the shortlist from "
            "three cells with readiness evidence and finger proofs (G2). The lead and the workers never see the other arms' results.",
            fontsize=15, va="top", color=FG, wrap=True)
    ax.text(120, ay + ah + 150, "Descriptors are behaviours, not parameters: reach = finger length over the width of the distal half (the difficult-to-reach axis); "
            "compliance = lateral stiffness of the grasp frame under a 5 N probe. Everything else measured in the protocol is logged as metrics and can be re-binned later.",
            fontsize=15, va="top", color=MUTED, wrap=True)
    fig.savefig(out, dpi=100, facecolor="white")
    print(out)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", type=pathlib.Path, default=pathlib.Path("scratchpad/mapelites"))
    a = ap.parse_args()
    a.out_dir.mkdir(parents=True, exist_ok=True)
    bricks_figure(a.out_dir / "mapelites-bricks.png")
    composition_figure(a.out_dir / "mapelites-composition.png")


if __name__ == "__main__":
    main()
