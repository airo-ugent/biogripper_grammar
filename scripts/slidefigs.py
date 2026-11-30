"""Slide figures for talks about the agentic workflow: how the team works (actors, flows, gate
timeline) and the pipeline as it runs today, step by step with the model or script per step
and the deviation from the plan.

First made 2026-10-16 for Francis's presentation on agentic research, in the style of his
slide (dark background, Inter, pill boxes, thin curved arrows). Run from the repo root:

    uv run python scripts/slidefigs.py --out scratchpad/agentic-brief

Writes `schematic-how-we-work.{png,svg}`, `schematic-how-we-work-light.png` and
`pipeline-as-run.{png,svg}`. The SVGs keep text as text, so the boxes and labels can be edited
in a slide tool. Edit `STEPS` when the pipeline changes.
"""

import argparse
import os
import textwrap

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch

W, H = 2560, 1440  # slide pixels; the axes use these as data units, y measured from the top
DPI = 100
PT = 100 / 72  # pixels per point at DPI 100 (fonts are given in points; 15 pt is 21 px)

DARK = {"bg": "#121212", "fg": "#f3efe6", "muted": "#9a968d", "line": "#d8d3c8", "fill": "#1b1b1b",
        "green": "#4caf50", "box": "#f3efe6"}
LIGHT = {"bg": "#ffffff", "fg": "#141414", "muted": "#6a675f", "line": "#2a2a2a", "fill": "#f6f4ef",
         "green": "#2e8b3a", "box": "#141414"}

plt.rcParams["font.family"] = "Inter"
plt.rcParams["svg.fonttype"] = "none"

ROW_Y = [436 + 118 * i for i in range(5)]  # the side columns' pill rows (schematic)

GATES = [("G0", "31 October", True), ("G1", "30 November", False), ("G2", "20 December", False),
         ("G3", "31 January", False), ("G4", "22 February", False), ("Submission", "1 March 2027", False)]


def canvas(theme):
    fig = plt.figure(figsize=(W / DPI, H / DPI), dpi=DPI)
    fig.patch.set_facecolor(theme["bg"])
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(H, 0)
    ax.axis("off")
    return fig, ax


def pill(ax, theme, x, y, w, h, text, size=24, weight="medium", lw=2.0, fill=None, edge=None, color=None,
         rounding=None):
    """Rounded box centred at (x, y) with its text; x, y, w, h in slide pixels."""
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                                boxstyle=f"round,pad=0,rounding_size={rounding if rounding is not None else h / 2}",
                                fc=fill or theme["bg"], ec=edge or theme["box"], lw=lw))
    ax.text(x, y, text, ha="center", va="center", fontsize=size, weight=weight, color=color or theme["fg"],
            linespacing=1.25)


def arrow(ax, theme, a, b, rad=0.0, label=None, offset=(0, 0), size=16, color=None, both=False):
    ax.add_patch(FancyArrowPatch(a, b, connectionstyle=f"arc3,rad={rad}", arrowstyle="<|-|>" if both else "-|>",
                                 mutation_scale=22, lw=1.6, color=color or theme["line"], shrinkA=4, shrinkB=4))
    if label:
        mx, my = (a[0] + b[0]) / 2 + offset[0], (a[1] + b[1]) / 2 + offset[1]
        ax.text(mx, my, label, ha="center", va="center", fontsize=size, color=theme["muted"],
                bbox={"boxstyle": "square,pad=0.25", "fc": theme["bg"], "ec": "none"})


def timeline(ax, theme, y, x0=230, x1=2330, size=24):
    ax.plot([x0, x1], [y, y], color=theme["line"], lw=2.2, solid_capstyle="round", zorder=1)
    n = len(GATES)
    for i, (name, date, done) in enumerate(GATES):
        x = x0 + (x1 - x0) * i / (n - 1)
        if name == "Submission":
            ax.plot([x, x], [y - 16, y + 16], color=theme["line"], lw=2.2)
        else:
            ax.add_patch(Circle((x, y), 13, fc=theme["green"] if done else theme["bg"],
                                ec=theme["green"] if done else theme["line"], lw=2.4, zorder=3))
        ax.text(x, y - 40, name, ha="center", va="bottom", fontsize=size, weight="medium",
                color=theme["green"] if done else theme["fg"])
        ax.text(x, y + 40, date, ha="center", va="top", fontsize=size - 2, color=theme["fg"])


def schematic(theme, out_png, out_svg=None):
    fig, ax = canvas(theme)
    ax.text(120, 86, "How the biogripper grammar team works", fontsize=44, weight="semibold", va="center",
            color=theme["fg"])
    ax.text(120, 142, "Qwen proposes, Opus selects, simulation scores, humans approve prints and gates",
            fontsize=22, va="center", color=theme["muted"])

    # Humans in Slack (top band)
    hx, hy, hw, hh = 1250, 262, 1000, 150
    ax.add_patch(FancyBboxPatch((hx - hw / 2, hy - hh / 2), hw, hh, boxstyle="round,pad=0,rounding_size=28",
                                fc=theme["fill"], ec=theme["box"], lw=2.0))
    ax.text(hx, hy - 44, "Humans in Slack: Francis, Raman, Elias", ha="center", va="center", fontsize=26,
            weight="medium", color=theme["fg"])
    chans = [("#request", "approvals, decisions"), ("#general", "progress"), ("#show-and-tell", "results"),
             ("#reports", "18:00 PDF"), ("#investigate", "read-only Qwen")]
    cw = 192
    cx0 = hx - cw * (len(chans) - 1) / 2
    for i, (c, what) in enumerate(chans):
        x = cx0 + i * cw
        ax.text(x, hy + 16, c, ha="center", va="center", fontsize=18, weight="medium", color=theme["fg"])
        ax.text(x, hy + 48, what, ha="center", va="center", fontsize=15, color=theme["muted"])

    # Orchestrator (centre)
    ox, oy, ow, oh = 1250, 520, 900, 160
    ax.add_patch(FancyBboxPatch((ox - ow / 2, oy - oh / 2), ow, oh, boxstyle="round,pad=0,rounding_size=40",
                                fc=theme["bg"], ec=theme["box"], lw=2.4))
    ax.text(ox, oy - 48, "Fable orchestrator", ha="center", va="center", fontsize=30, weight="semibold",
            color=theme["fg"])
    ax.text(ox, oy - 10, "Claude Fable 5.1 in the Slack-connected Claude Code session on Mammoet",
            ha="center", va="center", fontsize=16, color=theme["muted"])
    ax.text(ox, oy + 42, "runs the plan, dispatches, reviews every diff, merges,\n"
            "keeps the Research Plan and the tracker, posts to Slack",
            ha="center", va="center", fontsize=17, color=theme["fg"], linespacing=1.3)

    # Opus subagents
    px, py, pw, ph = 1250, 750, 960, 200
    ax.add_patch(FancyBboxPatch((px - pw / 2, py - ph / 2), pw, ph, boxstyle="round,pad=0,rounding_size=28",
                                fc=theme["fill"], ec=theme["box"], lw=2.0))
    ax.text(px, py - 70, "Opus subagents (Claude Opus 5.5), one git worktree each", ha="center",
            va="center", fontsize=22, weight="medium", color=theme["fg"])
    rows = [[("brick-curator", 200), ("cad-engineer", 190), ("sim-engineer", 190), ("design-lead", 180)],
            [("reviewer", 150), ("writer", 120), ("experiment-registrar", 270)]]
    for r, row in enumerate(rows):
        x = px - (sum(w for _, w in row) + 12 * (len(row) - 1)) / 2
        for name, w in row:
            pill(ax, theme, x + w / 2, py - 14 + r * 66, w, 52, name, size=18, lw=1.6)
            x += w + 12

    # Qwen workers
    qx, qy, qw, qh = 1250, 975, 960, 150
    ax.add_patch(FancyBboxPatch((qx - qw / 2, qy - qh / 2), qw, qh, boxstyle="round,pad=0,rounding_size=28",
                                fc=theme["fill"], ec=theme["box"], lw=2.0))
    ax.text(qx, qy - 44, "Qwen workers: qwen3.8-flash-next on vLLM, two RTX PRO 6000 GPUs", ha="center",
            va="center", fontsize=20, weight="medium", color=theme["fg"])
    jobs = [("read-only qwen-task runs", "scouting, one per seed"), ("one-shot JSON jobs", "DfM summary, assembly guide"),
            ("design-proposal swarms", "later, after prereg-v1")]
    for i, (a, b) in enumerate(jobs):
        x = qx - 310 + i * 310
        ax.text(x, qy + 16, a, ha="center", va="center", fontsize=17, weight="medium", color=theme["fg"])
        ax.text(x, qy + 48, b, ha="center", va="center", fontsize=15, color=theme["muted"])

    def column(x, w, title, items):
        ax.text(x, 380, title, ha="center", va="center", fontsize=22, weight="medium", color=theme["fg"])
        for i, (a, b) in enumerate(items):
            y = ROW_Y[i]
            pill(ax, theme, x, y, w, 50, a, size=18, lw=1.6, rounding=25)
            ax.text(x, y + 31, "\n".join(textwrap.wrap(b, 48)), ha="center", va="top", fontsize=15,
                    color=theme["muted"], linespacing=1.15)

    rx, rw = 330, 540
    column(rx, rw, "Repository (private)", [
        ("docs/decisions/", "every decision, dated: promotions and template entries from the curator and the engineers"),
        ("docs/research-plan.md, docs/tasks.xlsx", "living state and tracker, kept by the orchestrator after every merge"),
        ("grammar/blocks, grammar/bricks", "1,370 cards from the workers, 33 bricks: templates from the cad-engineer"),
        ("experiments/usage.csv", "one row per dispatch, job and worker run: tokens, wall-clock, model"),
        ("hardware/prints/", "print log, written by the orchestrator after a human's print OK")])
    tx, tw = 2230, 540
    column(tx, tw, "Tools on Mammoet and in the lab", [
        ("Compiler", "designs from the orchestrator: build123d to STL and STEP, slice.sh to Bambu Studio, MJCF"),
        ("MuJoCo 3.15 on 64 CPU cores", "benches and archives from the sim-engineer, the UR5e protocol"),
        ("Mitsuba 3 renders", "stills and rollout videos on the CPUs, for #show-and-tell"),
        ("Bambu H2D with camera", "bambu print after approval, snapshots back to #request, recordings under /data"),
        ("Literature APIs", "OpenAlex, Semantic Scholar, Crossref, arXiv, searched and fetched for the scout workers")])

    # Flows: vertical, between the centre boxes
    arrow(ax, theme, (1150, hy + hh / 2), (1150, oy - oh / 2), label="approvals, print OK, gate decisions",
          offset=(-260, 0), size=15)
    arrow(ax, theme, (1350, oy - oh / 2), (1350, hy + hh / 2), label="requests, progress, results",
          offset=(220, 0), size=15)
    arrow(ax, theme, (1150, oy + oh / 2), (1150, py - ph / 2), label="dispatch with a brief", offset=(-200, 0), size=15)
    arrow(ax, theme, (1350, py - ph / 2), (1350, oy + oh / 2), label="diff to review and merge", offset=(220, 0),
          size=15)
    arrow(ax, theme, (1150, py + ph / 2), (1150, qy - qh / 2), label="qwen-task runs, JSON jobs", offset=(-220, 0),
          size=15)
    arrow(ax, theme, (1350, qy - qh / 2), (1350, py + ph / 2), label="cards, proposals, summaries", offset=(230, 0),
          size=15)
    # to the repository (left)
    lx = px - pw / 2
    arrow(ax, theme, (lx, py - 30), (rx + rw / 2, ROW_Y[0]), rad=-0.12)
    arrow(ax, theme, (ox - ow / 2, oy), (rx + rw / 2, ROW_Y[1]), rad=0.0)
    arrow(ax, theme, (lx, py + 30), (rx + rw / 2, ROW_Y[2]), rad=0.0)
    arrow(ax, theme, (qx - qw / 2, qy), (rx + rw / 2, ROW_Y[3]), rad=0.0)
    arrow(ax, theme, (ox - ow / 2, oy + 50), (rx + rw / 2, ROW_Y[4]), rad=0.45)
    # to the tools (right)
    rxr = px + pw / 2
    arrow(ax, theme, (ox + ow / 2, oy - 20), (tx - tw / 2, ROW_Y[0]), rad=0.12)
    arrow(ax, theme, (rxr, py - 30), (tx - tw / 2, ROW_Y[1]), rad=0.0)
    arrow(ax, theme, (ox + ow / 2, oy + 40), (tx - tw / 2, ROW_Y[2]), rad=-0.2)
    arrow(ax, theme, (rxr, py + 40), (tx - tw / 2, ROW_Y[3]), rad=0.0)
    arrow(ax, theme, (qx + qw / 2, qy), (tx - tw / 2, ROW_Y[4]), rad=0.0)

    timeline(ax, theme, 1250)
    ax.text(120, 1385, "Planned 3 October 2026, execution on the Mammoet workstation from 14 October",
            fontsize=22, va="center", color=theme["muted"])
    fig.savefig(out_png, dpi=DPI, facecolor=theme["bg"])
    if out_svg:
        fig.savefig(out_svg, facecolor=theme["bg"])
    plt.close(fig)


STEPS = [
    ("Brief", "brick-curator (Opus) writes experiments/scout/brief-NN.md: classes, 150 to 250 seeds, criteria", None, True),
    ("Search, prefetch", "biogripper scout search|fetch: OpenAlex, S2, Crossref, arXiv; cache in state/scout-cache",
     "workers read pre-fetched text, read-only (decision 2026-10-14)", True),
    ("Scout workers", "qwen-task on qwen3.8-flash-next, one run per seed, schema-checked cards; two failures: Opus writes the card",
     "10 workers, not 16, after the 15 min limit and the reporter clash", True),
    ("Verify, rank", "biogripper scout verify|rank: every DOI and arXiv id resolved, title checked, dedupe, deterministic score",
     None, True),
    ("Promote", "brick-curator (Opus) writes the decision file in docs/decisions/; biogripper scout promote applies statuses, stubs, merges",
     None, True),
    ("Template, bench", "cad-engineer: build123d template and coupon; sim-engineer: MuJoCo bench; a decision entry each",
     None, True),
    ("Brick MAP-Elites", "biogripper bricks qd (pyribs): 2,000 evaluations per family on 16 to 24 CPU processes",
     "ran at G0 already: 14 + 3 families, placeholder stiffness factors until the coupons", True),
    ("Compose, validate", "blind sampler and MAP-Elites over the composition archive; validators",
     "agent rounds with Qwen proposers not started: they wait for the protocol freeze", False),
    ("Compile, slice", "biogripper compile: STL, STEP, compile.json; slice through slice.sh and Bambu Studio; DfM and readiness critics (one Qwen one-shot)",
     None, True),
    ("Simulate", "biogripper sim: UR5e on the 0.75 m platform, twelve task pairs, composite score",
     "MuJoCo only, Genesis dropped after the Task 5 spike; wiping protocol open (request 10)", False),
    ("Render, report", "biogripper render still|sim with Mitsuba 3 on the CPUs; posts in #show-and-tell; reporter PDF at 18:00",
     None, True),
    ("Print", "approval in #request, bambu print with external-spool mapping, layer-3 snapshot, bambu wait, camera recording, print OK, hardware/prints log",
     "AMS removed 2026-10-15: TPU right nozzle via the bypass, PLA left", True),
]


def pipeline(theme, out_png, out_svg=None):
    fig, ax = canvas(theme)
    ax.text(120, 86, "The pipeline as it runs today (16 October 2026)", fontsize=44, weight="semibold", va="center",
            color=theme["fg"])
    ax.text(120, 142, "one chain from literature to printed part; each step names the model or script that runs it",
            fontsize=22, va="center", color=theme["muted"])
    cols, colw, x0 = 6, 406, 62
    pw = colw - 30
    rows_y = [280, 760]
    line_h = 17 * PT * 1.3 * 1.21  # Inter line box is 1.21 em
    for i, (name, who, dev, ran) in enumerate(STEPS):
        r, c = divmod(i, cols)
        x = x0 + c * colw + colw / 2
        y = rows_y[r]
        ax.add_patch(FancyBboxPatch((x - pw / 2, y - 33), pw, 66, boxstyle="round,pad=0,rounding_size=33",
                                    fc=theme["fill"], ec=theme["box"], lw=2.0))
        ax.add_patch(Circle((x - pw / 2 + 30, y), 10, fc=theme["green"] if ran else theme["bg"],
                            ec=theme["green"], lw=2.4, zorder=4))
        ax.text(x + 18, y, f"{i + 1}  {name}", ha="center", va="center", fontsize=20, weight="semibold",
                color=theme["fg"])
        lines = textwrap.wrap(who, 29)
        ax.text(x, y + 56, "\n".join(lines), ha="center", va="top", fontsize=17, color=theme["fg"], linespacing=1.3)
        if dev:
            ax.text(x, y + 56 + len(lines) * line_h + 14, "\n".join(textwrap.wrap("differs from the plan: " + dev, 33)),
                    ha="center", va="top", fontsize=15, color=theme["muted"], linespacing=1.3)
        if c < cols - 1:
            arrow(ax, theme, (x + pw / 2, y), (x + colw - pw / 2, y))
    # connector from step 6 (end of row 1) to step 7 (start of row 2), around the text
    xa = x0 + 5 * colw + colw / 2 + pw / 2 + 12
    xb = x0 + colw / 2 - pw / 2 - 12
    ym = rows_y[1] - 100
    ax.plot([xa, xa + 16, xa + 16, xb - 16, xb - 16], [rows_y[0], rows_y[0], ym, ym, rows_y[1] - 12],
            color=theme["line"], lw=1.6, solid_joinstyle="round")
    arrow(ax, theme, (xb - 16, rows_y[1] - 12), (xb - 16, rows_y[1]))

    # approvals band
    by = 1172
    ax.add_patch(FancyBboxPatch((62, by - 52), 2436, 104, boxstyle="round,pad=0,rounding_size=28",
                                fc=theme["fill"], ec=theme["box"], lw=1.6))
    ax.text(100, by, "Who\ndecides", fontsize=21, weight="semibold", va="center", color=theme["fg"], linespacing=1.2)
    band = [("humans in #request", "print approval, print OK, gate go/no-go, shortlist, stopping Qwen"),
            ("Opus", "selection of candidates, promotion of cards into bricks"),
            ("simulation", "the scores; no agent edits a score")]
    for i, (a, b) in enumerate(band):
        x = 330 + i * 760
        ax.text(x, by - 20, a, fontsize=21, weight="medium", va="center", color=theme["fg"])
        ax.text(x, by + 20, b, fontsize=16, va="center", color=theme["muted"])
    # legend
    ly = 1290
    ax.add_patch(Circle((100, ly), 10, fc=theme["green"], ec=theme["green"], lw=2.4))
    ax.text(126, ly, "run at least once on real data", fontsize=19, va="center", color=theme["fg"])
    ax.add_patch(Circle((560, ly), 10, fc=theme["bg"], ec=theme["green"], lw=2.4))
    ax.text(586, ly, "code merged and tested, not yet run on candidates", fontsize=19, va="center", color=theme["fg"])
    ax.text(120, 1385, "Plan: docs/plans/2026-10-03-biogripper-grammar-plan.md; deviations recorded in docs/decisions/ "
            "and docs/research-plan.md", fontsize=20, va="center", color=theme["muted"])
    fig.savefig(out_png, dpi=DPI, facecolor=theme["bg"])
    if out_svg:
        fig.savefig(out_svg, facecolor=theme["bg"])
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="scratchpad/agentic-brief")
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)
    schematic(DARK, os.path.join(args.out, "schematic-how-we-work.png"),
              os.path.join(args.out, "schematic-how-we-work.svg"))
    schematic(LIGHT, os.path.join(args.out, "schematic-how-we-work-light.png"))
    pipeline(DARK, os.path.join(args.out, "pipeline-as-run.png"), os.path.join(args.out, "pipeline-as-run.svg"))
    pipeline(LIGHT, os.path.join(args.out, "pipeline-as-run-light.png"))
    print(args.out)


if __name__ == "__main__":
    main()
