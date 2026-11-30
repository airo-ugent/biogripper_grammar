"""Three-stage pipeline figure (blocks, bricks, compositions) in Elias's layout (2026-10-18):
a funnel shape per stage (count of components), a title row with arrows, and per stage a
description, an inventory and a judgment. Numbers measured 2026-10-18 from the repo
(grammar/blocks/index.yaml, grammar/bricks/*.yaml, experiments/bricks/, build/*/design.json,
scratchpad/circular/numbers.json, docs/research-plan.md). Light theme, 2560 x 1800.

    uv run python scripts/pipeline_three_stages.py --out scratchpad/pipeline-three-stages.png
"""

from __future__ import annotations

import argparse
import textwrap

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Polygon, Rectangle

plt.rcParams["font.family"] = "Inter"
FG, MUTED, LINE, FILL, ACCENT = "#141414", "#6a675f", "#2a2a2a", "#f6f4ef", "#4caf50"
W, H = 2560, 1800

STAGES = [
    {
        "title": "1  Blocks",
        "sub": "found and verified, not modelled",
        "count": ("1,369 cards", "10³"),
        "desc": ("Literature mined into level-1 mechanism cards: organism, mechanism, numbers, limits, "
                 "parameter ranges, references. Qwen flash workers (one qwen-task run per seed) over "
                 "OpenAlex, Semantic Scholar, Crossref and arXiv; every reference resolved and "
                 "title-matched (scout/verify.py); the Opus brick-curator promotes, merges, parks or "
                 "rejects against six written criteria."),
        "inv": ["3 batches, 392 seeds, 1,369 verified cards, 38 dropped",
                "1.9 references per card, 17 % with FDM print evidence",
                "259 decided (16 promoted, 104 merged, 100 parked, 39 rejected), 1,110 undecided"],
        "judge": ("An unworked stock, not a dump. Harvest runs at 10³ cards per batch, judgment at 10² "
                  "decisions per pass; verification checks citations, never the physics. Two classes "
                  "with 10² cards source no brick (stiffness switching, adhesion); insects, plants and "
                  "molluscs barely reach the kit, humans and mammals carry it."),
        "blockers": "curation throughput; mechanism correctness unchecked",
    },
    {
        "title": "2  Bricks",
        "sub": "interpreted and modelled",
        "count": ("34 bricks", "10¹"),
        "desc": ("Cards interpreted into parametric bricks: one build123d template of at most eight "
                 "parameters, ports, print rules, an MJCF model, a bench and a per-brick MAP-Elites "
                 "archive. Opus cad-engineer and sim-engineer, with a decision entry per template; "
                 "MuJoCo on the CPUs; slice.sh and the DfM critic for printability."),
        "inv": ["34 bricks: 6 new from scouting, 1 kit part (link_loop)",
                "30 with a CAD template; 7 in status template until their coupons print; 3 pending drawings or the servo inventory",
                "16 with a MAP-Elites archive (2,000 evaluations each); stiffness laws placeholders until the coupons",
                "5 bricks with no source card (mounts), 14 on one or two cards, pad_plain on 17"],
        "judge": ("A wide, well-cited parts shelf whose maturity lags the registry: half benched, a "
                  "quarter stubs, the wrists benched but never composed. The first assembled render "
                  "found that the chain had no joint connection; the kit gained it the same day."),
        "blockers": "calibration coupons (G1); servo inventory; drawings",
    },
    {
        "title": "3  Compositions",
        "sub": "searched, scored, printed",
        "count": ("6 designs", "10⁰"),
        "desc": ("Bricks composed into fingers and grippers by the grammar (derivation, mutation, "
                 "crossover), validated, compiled to STL and MJCF, scored on the UR5e task protocol "
                 "(twelve task-target pairs), checked for readiness, printed on the H2D under Slack "
                 "approval with camera checks. Ten agent design rounds against blind and MAP-Elites "
                 "arms, then 720 trials on the cobots."),
        "inv": ["6 designs, all human-built: P5 copy, four variants, a Robotiq pinch control",
                "15 of 33 bricks ever composed, no wrist; the same ten bricks in every finger design",
                "1 finger printed and confirmed (two plates), bench curl pending for G0",
                "first scores that separate designs: 0.017 (P5 copy) vs 0.36 (pinch control); 0 rounds, 0 trials"],
        "judge": ("The thin stage. Every scored design is a P5 copy or a control; nothing novel exists "
                  "yet, and the hypothesis (does the search find grippers humans would not?) is "
                  "untested. Rounds and trials wait for the prereg-v1 freeze on 30 November; the "
                  "wipe medium (block vs draping cloth) is being settled this week."),
        "blockers": "G0 bench curl; prereg-v1 (cloth model, mesh dependence); rounds not started",
    },
]


def wrap(text: str, width: int) -> str:
    return "\n".join(textwrap.wrap(text, width))


def draw(out: str) -> None:
    fig = plt.figure(figsize=(W / 100, H / 100), dpi=100)
    fig.patch.set_facecolor("white")
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(H, 0)
    ax.axis("off")
    ax.text(70, 70, "The pipeline in three stages: blocks, bricks, compositions", fontsize=36, weight="semibold",
            va="center", color=FG)
    ax.text(70, 118, "state on 18 October 2026; counts from the repository, judgments from the investigator thread of the same morning",
            fontsize=18, va="center", color=MUTED)

    colw, gap, x0 = 760, 70, 70
    funnel_bot = 420
    heights = [230, 110, 40]  # 10^3, 10^1, 10^0 on a log-ish ladder
    title_y, title_h = 460, 90
    panel_y, panel_bottom = 600, H - 60
    for i, s in enumerate(STAGES):
        x = x0 + i * (colw + gap)
        # funnel: a trapezoid, left edge tall, right edge the next stage's height
        h_l = heights[i]
        h_r = heights[i + 1] if i + 1 < len(heights) else 12
        pts = [(x, funnel_bot - h_l), (x + colw * 0.62, funnel_bot - h_r), (x + colw * 0.62, funnel_bot), (x, funnel_bot)]
        ax.add_patch(Polygon(pts, closed=True, fc=FILL, ec=LINE, lw=2))
        ax.text(x + colw * 0.62 + 16, funnel_bot - 8, f"{s['count'][0]}  ({s['count'][1]})", fontsize=22,
                weight="semibold", va="bottom", color=FG)
        ax.text(x + colw * 0.62 + 16, funnel_bot - 44, "components", fontsize=15, va="bottom", color=MUTED)
        # title box
        ax.add_patch(Rectangle((x, title_y), colw, title_h, fc="white", ec=LINE, lw=2.2))
        ax.text(x + 24, title_y + 30, s["title"], fontsize=28, weight="semibold", va="center", color=FG)
        ax.text(x + 24, title_y + 66, s["sub"], fontsize=18, va="center", color=MUTED)
        if i < len(STAGES) - 1:
            ax.add_patch(FancyArrowPatch((x + colw + 6, title_y + title_h / 2), (x + colw + gap - 6, title_y + title_h / 2),
                                         arrowstyle="-|>", mutation_scale=28, lw=2.2, color=LINE))
        # panel
        ax.add_patch(Rectangle((x, panel_y), colw, panel_bottom - panel_y, fc="white", ec=LINE, lw=2.2))
        pad = 22
        y = panel_y + pad
        # description
        desc_h = 310
        ax.add_patch(Rectangle((x + pad, y), colw - 2 * pad, desc_h, fc="white", ec=LINE, lw=1.6))
        ax.text(x + pad + 18, y + 16, "description", fontsize=15, weight="semibold", va="top", color=MUTED)
        ax.text(x + pad + 18, y + 48, wrap(s["desc"], 60), fontsize=16, va="top", color=FG, linespacing=1.3)
        y += desc_h + 14
        # inventory
        inv_h = 380
        ax.add_patch(Rectangle((x + pad, y), colw - 2 * pad, inv_h, fc="white", ec=LINE, lw=1.6))
        ax.text(x + pad + 18, y + 16, "inventory", fontsize=15, weight="semibold", va="top", color=MUTED)
        yy = y + 50
        for line in s["inv"]:
            t = wrap(line, 58)
            ax.text(x + pad + 18, yy, "•", fontsize=16, va="top", color=FG)
            ax.text(x + pad + 40, yy, t, fontsize=16, va="top", color=FG, linespacing=1.3)
            yy += 26 * (t.count("\n") + 1) + 8
        ax.text(x + pad + 18, y + inv_h - 14, wrap("blockers: " + s["blockers"], 64), fontsize=15, va="bottom",
                color="#b00020", linespacing=1.3)
        y += inv_h + 18
        # separator line (hand-drawn feel kept straight)
        ax.plot([x + pad + 10, x + colw - pad - 10], [y, y], color=LINE, lw=2.2)
        y += 18
        # judgment
        judge_h = panel_bottom - pad - y
        ax.add_patch(Rectangle((x + pad, y), colw - 2 * pad, judge_h, fc=FILL, ec=LINE, lw=1.6))
        ax.text(x + pad + 18, y + 16, "judgment on where things stand", fontsize=15, weight="semibold", va="top", color=MUTED)
        ax.text(x + pad + 18, y + 48, wrap(s["judge"], 60), fontsize=16, va="top", color=FG, linespacing=1.3)
    ax.text(W - 70, H - 22, "sources: grammar/blocks/index.yaml, grammar/bricks/, experiments/bricks/, build/*/design.json, "
            "scratchpad/circular/numbers.json, docs/research-plan.md", fontsize=12, ha="right", va="bottom", color=MUTED)
    fig.savefig(out, dpi=100, facecolor="white")
    print(out)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="scratchpad/pipeline-three-stages.png")
    draw(ap.parse_args().out)


if __name__ == "__main__":
    main()
