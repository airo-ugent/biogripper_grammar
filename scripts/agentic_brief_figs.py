"""Figures for Francis's agentic-research presentation (asked 2026-10-16 in #general):
what has run so far, the worked example, failures and fixes, tokens and wall-clock, what is
next before G0. Dark slide style (16:9, Inter) matching his deck. Run from the repo root:

    uv run python scripts/agentic_brief_figs.py --out scratchpad/agentic-brief

Numbers come from experiments/usage.csv, the batch summaries, experiments/bricks/*/elites.yaml
and docs/decisions/; the hand-curated lists (timeline events, failures, next steps) are dated
and live in this file so the figures are reproducible as of the date in the subtitle.
"""

import argparse
import csv
import os
import re
from collections import defaultdict

import matplotlib
import yaml

matplotlib.use("Agg")
import matplotlib.image as mpimg
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

BG, FG, DIM, LINE = "#121212", "#f3efe6", "#9a9a9a", "#3a3a3a"
GREEN, ORANGE, BLUE, RED = "#4caf50", "#ffa726", "#64b5f6", "#ef5350"
plt.rcParams.update({"font.family": "Inter", "text.color": FG, "axes.edgecolor": FG, "xtick.color": FG,
                     "ytick.color": FG, "axes.labelcolor": FG, "figure.facecolor": BG, "axes.facecolor": BG})
W, H = 25.6, 14.4  # inches at 100 dpi = 2560 x 1440


def page(title, subtitle=None):
    fig = plt.figure(figsize=(W, H), dpi=100)
    fig.text(0.05, 0.93, title, fontsize=44, weight="semibold", va="top")
    if subtitle:
        fig.text(0.05, 0.855, subtitle, fontsize=20, color=DIM, va="top")
    return fig


def pill(ax, x, y, w, h, text, fc=BG, ec=FG, fs=18, color=FG, lw=1.6, weight="normal"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=%.2f" % (h / 2),
                                fc=fc, ec=ec, lw=lw))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=color, weight=weight)


def canvas(fig, rect=(0.05, 0.06, 0.9, 0.76)):
    ax = fig.add_axes(rect)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")
    return ax


# ---------------------------------------------------------------- 1. what has run so far
EVENTS = [  # (date, label, kind) kind: plan | build | scout | print | human
    ("2026-10-03", "Spec, plan (27 tasks, 5 gates),\nrepo, agent team: Fable with Francis", "plan"),
    ("2026-10-05", "Team brainstorm: cleaning tasks,\ntwo-level library, Qwen scouting", "plan"),
    ("2026-10-07", "Nijs CAD handover (P5 finger)", "plan"),
    ("2026-10-12", "Slack workspace: 5 channels,\ninvestigator and reporter bots", "plan"),
    ("2026-10-14", "Execution starts 09:30: ops spec adopted;\n18 plan tasks merged by midnight\n(grammar, CAD, slicer, MJCF, sim protocol,\nQwen client, readiness, benches, 17 archives)", "build"),
    ("2026-10-14", "Batch 0 (10 curator cards), batch 1\n(211 seeds, 700 verified), promotions\n5 bricks; 3 templates the same night", "scout"),
    ("2026-10-15", "Batch 2 overnight (171 seeds, 659 verified),\npromotions 1 brick, 80 merges;\nrender pipeline; two infographics", "scout"),
    ("2026-10-15", "First print: PLA root and spool,\npaused once (mapping table), done 14:23;\ncamera recording service", "print"),
    ("2026-10-16", "TPU chain plate waits for\n'print OK'; this brief", "print"),
]
KIND_COLOR = {"plan": DIM, "build": BLUE, "scout": GREEN, "print": ORANGE}

COUNTS = [  # row label, batch 0, batch 1, batch 2, total
    ("Query seeds", "10 (curator)", "211", "171", "392"),
    ("Qwen worker runs", "0", "300", "213", "513"),
    ("Cards written", "10", "717", "680 (2 by Opus)", "1,407"),
    ("Cards verified (DOI or arXiv id resolved, title checked)", "10", "700", "659", "1,369"),
    ("Cards dropped (unresolved reference, duplicate)", "0", "17", "21", "38"),
    ("Seeds escalated to Opus (schema failed twice)", "0", "5", "2", "7"),
    ("Cards decided by the curator", "0", "43", "206", "249"),
    ("Promoted to new bricks", "0", "5", "1", "6 (library: 27 to 33 bricks)"),
    ("Merged into bricks as variants", "0", "24", "80", "104"),
    ("Parked / rejected", "0 / 0", "10 / 4", "90 / 35", "100 / 39"),
    ("Worker wall-clock", "", "6 h 10 min", "4 h 20 min", "10 h 30 min"),
]
OTHER = [
    ("Agent design rounds (Qwen proposes, Opus selects)", "0 of 10", "wait for prereg-v1 (G1)"),
    ("Per-brick MAP-Elites evaluations", "17 families x 2,000 = 34,000", "MuJoCo benches, CPUs, 2026-10-14"),
    ("Candidates through the full UR5e protocol", "about 50", "fixture (2 ids), 40 screen, 10 blind smoke"),
    ("Composite scores so far", "best 0.22", "fixture 0.198; no design wipes yet (request 10)"),
    ("Shortlisted", "0", "G2, after the arms"),
    ("Prints", "1 of 2 plates done", "cfd08e0de7ef; confirmation pending"),
    ("Trials on the cobot", "0 of 720", "G3"),
]


def fig_ran_so_far(out, date):
    fig = page("What has run so far", "Execution on the Mammoet workstation from 14 October 2026; state on " + date)
    ax = canvas(fig, (0.05, 0.50, 0.9, 0.31))
    days = ["2026-10-03", "2026-10-05", "2026-10-07", "2026-10-12", "2026-10-14", "2026-10-15", "2026-10-16"]
    xs = dict(zip(days, [3, 12, 21, 30, 48, 70, 92]))
    ax.plot([2, 98], [78, 78], color=FG, lw=1.5)
    for d, x in xs.items():
        ax.plot([x], [78], "o", ms=12, color=BG, mec=FG, mew=1.8)
        ax.text(x, 86, f"{int(d[8:])} Oct", ha="center", fontsize=17)
    slots = defaultdict(int)
    for d, label, kind in EVENTS:
        n = slots[d]
        slots[d] += 1
        x = xs[d]
        y = 66 - n * 44
        if d < "2026-10-14" and days.index(d) % 2 == 1:
            y = 40
        ax.plot([x, x], [78, 70], color=LINE, lw=1)
        x0 = x - 2.5
        ax.text(x0 + 1.2, y, label, fontsize=12.6, va="top", color=FG, linespacing=1.25)
        ax.plot([x0 + 0.4], [y - 1.2], "s", ms=8, color=KIND_COLOR[kind])

    # counts table
    ax2 = canvas(fig, (0.05, 0.04, 0.56, 0.46))
    ax2.text(0, 100, "Scouting (Qwen workers under the Opus brick-curator)", fontsize=20, weight="semibold", va="top")
    cols = [0, 52, 63, 74, 87]
    heads = ["", "batch 0", "batch 1", "batch 2", "total"]
    for c, h in zip(cols, heads):
        ax2.text(c, 90, h, fontsize=15, color=DIM, va="top", ha="left" if c == 0 else "center")
    y = 83
    for row in COUNTS:
        for c, v in zip(cols, row):
            ax2.text(c, y, v, fontsize=14.5, va="top", ha="left" if c == 0 else "center")
        ax2.plot([0, 100], [y - 6.2, y - 6.2], color=LINE, lw=0.6)
        y -= 7.6
    ax3 = canvas(fig, (0.63, 0.04, 0.34, 0.46))
    ax3.text(0, 100, "Design search, prints, trials", fontsize=20, weight="semibold", va="top")
    y = 88
    for label, val, note in OTHER:
        ax3.text(0, y, label, fontsize=14.5, va="top")
        ax3.text(0, y - 5.5, val, fontsize=15, va="top", color=GREEN if val not in ("0", "0 of 10", "0 of 720") else ORANGE, weight="semibold")
        ax3.text(38, y - 5.5, note, fontsize=12.5, va="top", color=DIM)
        y -= 12.5
    fig.savefig(os.path.join(out, "ran-so-far.png"), facecolor=BG)
    plt.close(fig)


# ---------------------------------------------------------------- 3. worked example
def fig_worked_example(out):
    with open("experiments/bricks/tip_nail_scoop/elites.yaml", encoding="utf-8") as handle:
        e = yaml.safe_load(handle)
    best = e["calibration_elites"][0]
    p = best["params"]
    fig = page("One worked example: from a scouted card to a scored candidate",
               "Batch 1, 14 October 2026: card rank 3 of 700, promoted the same evening, templated at 21:27, archived at 23:00")
    ax = canvas(fig, (0.03, 0.04, 0.94, 0.78))
    boxes = [(1, 24), (26, 24), (51, 24), (76, 23)]
    titles = ["1  Card (Qwen scout worker, seed s184)", "2  Brick (Opus curates, cad-engineer templates)",
              "3  Per-brick MAP-Elites (MuJoCo bench)", "4  Candidate and score"]
    for (x, w), t in zip(boxes, titles):
        ax.add_patch(FancyBboxPatch((x, 2), w, 96, boxstyle="round,pad=0,rounding_size=2", fc="#1b1b1b", ec=LINE, lw=1.2))
        ax.text(x + 1.5, 95, t, fontsize=15.5, weight="semibold", va="top")
    for x in (25.2, 50.2, 75.2):
        ax.annotate("", xy=(x + 0.9, 50), xytext=(x - 0.3, 50), arrowprops={"arrowstyle": "-|>", "color": FG, "lw": 1.6})
    # 1 card
    card = ("blk_nail_backed_slanted_peeling_lip\n"
            "Nail-backed slanted peeling lip\n\n"
            "Organism: primates, incl. Homo sapiens\n"
            "(nail-backed fingertip pinch)\n\n"
            "Mechanism: a stiff nail behind a soft lip\n"
            "concentrates the closing force at a thin\n"
            "leading edge, so the wedge slips under\n"
            "a sheet instead of pushing it away.\n\n"
            "FDM evidence: PETG backing plate and\n"
            "TPU 98A variant, Proesmans & wyffels 2023\n"
            "(resolved DOI); print scale 40 to 60 mm.\n\n"
            "Rank score 9.51 (refs 1.0, FDM 1.0,\n"
            "actuation 1.0, scale 1.0, tags 1.0,\n"
            "novelty 0.56); verified by scout verify.")
    ax.text(2.5, 89, card, fontsize=13.2, va="top", linespacing=1.3, family="Inter")
    # 2 brick
    img = "scratchpad/render/bricks/tip_nail_scoop.png"
    if os.path.exists(img):
        a = fig.add_axes([0.29, 0.44, 0.19, 0.3])
        a.axis("off")
        a.imshow(mpimg.imread(img))
    brick = ("tip_nail_scoop, family tip, status template\n"
             "Decision: 2026-10-14-promotions-batch-01.md\n"
             "(promote, with 4 sibling cards merged)\n"
             "Template: biogripper/compiler/cad/tip_nail_scoop.py\n"
             "(2026-10-14-tip-nail-scoop-template.md)\n\n"
             "2 parts: PETG or PLA nail press-fit in a TPU 95A\n"
             "pad; 8 parameters (length, nail width, protrusion,\n"
             "edge, wedge angle, pad, yield angle, material);\n"
             "port pin2 like every tip; 1.55 g at the defaults.\n"
             "Now 11 source cards after batch 2.")
    ax.text(27.5, 42, brick, fontsize=12.6, va="top", linespacing=1.3)
    # 3 archive
    hm = "experiments/bricks/tip_nail_scoop/heatmap.png"
    if os.path.exists(hm):
        a = fig.add_axes([0.535, 0.40, 0.21, 0.36])
        a.axis("off")
        a.imshow(mpimg.imread(hm))
    arch = ("Bench: the tip dragged on a textured plane and\n"
            "a cloth scoop; axes: contact patch area against\n"
            "lateral-to-normal force ratio (8 x 8 cells).\n"
            "Fitness 0.7 contact cells + 0.3 print cost.\n"
            f"{e['evals']:,} evaluations, seed {e['seed']}, {e['wall_s']:.0f} s on {e['processes']} CPU\n"
            f"processes; {e['invalid']} invalid draws; coverage {e['coverage']:.2f},\n"
            f"QD-score {e['qd_score']:.1f}, best fitness {e['best_fitness']:.3f}.\n"
            "Stiffness factors are placeholders until the\n"
            "coupon (hardware/calibration/coupons.yaml) prints.")
    ax.text(52.5, 36, arch, fontsize=12.6, va="top", linespacing=1.3)
    # 4 candidate
    cand = ("Elite of cell (0, 1), evaluation %d of 2,000\n\n"  # noqa: UP031
            "length %.1f mm, nail width %.1f mm,\nprotrusion %.1f mm, edge %.2f mm,\nwedge %d deg, pad %.1f mm, yield %d deg, %s\n\n"
            "Fitness %.3f\n"
            "patch area %.0f mm2, lateral/normal %.2f,\n"
            "cloth lifted fully (lift fraction %.1f),\n"
            "print mass %.2f g.\n\n"
            "Composition level (Task 20, UR5e protocol):\n"
            "the 3-finger fixture a460bbd39fbb scores\n"
            "0.198 over 12 task pairs x 5 poses (success\n"
            "0.017): it pinches but cannot wipe or\n"
            "envelop. That is the gap a scooping tip\n"
            "like this one is meant to close; the\n"
            "composed candidate waits for the agent\n"
            "rounds after prereg-v1.") % (
        best["eval"], p["length_mm"], p["nail_width_mm"], p["protrusion_mm"], p["edge_mm"], p["wedge_deg"],
        p["pad_mm"], p["yield_deg"], p["material"].upper(), best["fitness"], best["metrics"]["patch_area_mm2"],
        best["metrics"]["lateral_to_normal_textured"], best["metrics"]["scoop_lift_fraction"], best["metrics"]["print_g"])
    ax.text(77.5, 89, cand, fontsize=12.8, va="top", linespacing=1.3)
    fig.savefig(os.path.join(out, "worked-example.png"), facecolor=BG)
    plt.close(fig)


# ---------------------------------------------------------------- 4. failures and fixes
FAILURES = [  # (date, what broke, what was done, who/kind)
    ("14 Oct", "qwen3.8-27b answers 404; vLLM ignores guided_json", "model order flash-next first, 27b on 'does not exist'; structured_outputs for schemas", "retry rule"),
    ("14 Oct", "16 scout workers push runs past the 15 min qwen-task limit; the 18:00 reporter fails under the load", "10 workers; no swarm 16:00 to 18:30; Elias ran the report by hand", "capacity"),
    ("14 Oct", "5 seeds (batch 1) and 2 seeds (batch 2) fail the card schema twice; 42 batch-2 runs return invalid output", "resumed once; after the second failure the Opus curator writes the card itself (escalation rule)", "Qwen to Opus"),
    ("14 Oct", "embedded-instruction check flags 136 cards (regex matched 'no embedded instructions found')", "negation guard; 1 real flag left (a publisher proof query in an abstract), not acted on", "false positive"),
    ("14 Oct", "harness refuses the curator's write of the batch summary (both batches)", "orchestrator writes summary.md from the curator's report", "tooling"),
    ("14 Oct", "seven print-orientation keys were silently treated as flat by the DfM critic and slicer", "every key resolves or fails loudly; per-part orientations for four bricks; first-finger plates keep their pass", "bug"),
    ("14 Oct", "samplers draw metre-long fingers that the slicer rejects", "validator bounds fingers and return strips by the bed diagonal", "bug"),
    ("14 Oct", "Genesis fails the cloth scene (no rigid-to-PBD friction); offscreen MuJoCo render has no OSMesa or EGL", "MuJoCo only (decision 2026-10-14); renders with Mitsuba 3 on the CPUs", "decision"),
    ("14 Oct", "a chained merge-and-commit committed a conflict; notes ran 2.5 h ahead of the clock", "merge, check, then commit; `date` before every timestamp (orchestrator memory)", "process"),
    ("15 Oct", "batch-2 branch committed 305 fetched full texts (8.5 MB)", "untracked and ignored", "data hygiene"),
    ("15 Oct", "reporter aborts on its 900 s wall-clock budget", "budget optional (QWEN_TIME unset); rerun by hand (Elias's request)", "capacity"),
    ("15 Oct", "first print pauses at layer 0: 'failed to get mapping table' (empty filament map without the AMS)", "bambu CLI maps external spools (254 left, 255 right); stopped, resent 45 min later, finished", "hardware"),
    ("15 Oct", "camera recorder: 20 s of stream play as 1.3 s; MKV corrupt when stopped", "wall-clock timestamps, MPEG-TS segments, frames extracted after the job", "hardware"),
    ("15 Oct", "a guard-off 'press into the sponge' video shows a grasp that is a solver artefact (Francis: 'sticks magically')", "marked as artefact in the thread; rule: only protocol runs or labelled model checks are posted as results", "human review"),
]


def fig_failures(out):
    fig = page("Failures and fixes, 14 to 16 October", "What broke, what was retried, what went from Qwen to Opus, what a human caught")
    ax = canvas(fig, (0.04, 0.03, 0.93, 0.77))
    ax.text(0, 100, "when", fontsize=15, color=DIM, va="top")
    ax.text(6, 100, "what broke", fontsize=15, color=DIM, va="top")
    ax.text(52, 100, "what was done", fontsize=15, color=DIM, va="top")
    ax.text(92, 100, "kind", fontsize=15, color=DIM, va="top")
    import textwrap
    y = 95.5
    for d, broke, fix, kind in FAILURES:
        b = "\n".join(textwrap.wrap(broke, 62))
        f = "\n".join(textwrap.wrap(fix, 56))
        n = max(b.count("\n"), f.count("\n")) + 1
        ax.text(0, y, d, fontsize=13, va="top", color=DIM)
        ax.text(6, y, b, fontsize=13, va="top", linespacing=1.2)
        ax.text(52, y, f, fontsize=13, va="top", linespacing=1.2)
        col = {"Qwen to Opus": ORANGE, "human review": RED, "retry rule": BLUE}.get(kind, DIM)
        ax.text(92, y, kind, fontsize=12.5, va="top", color=col)
        y -= 2.45 * n + 1.7
        ax.plot([0, 100], [y + 1.0, y + 1.0], color=LINE, lw=0.5)
    fig.savefig(os.path.join(out, "failures-fixes.png"), facecolor=BG)
    plt.close(fig)


# ---------------------------------------------------------------- 5. tokens and wall-clock
def usage():
    with open("experiments/usage.csv", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    opus = defaultdict(lambda: [0.0, 0, 0])  # wall s, tokens, dispatches
    qwen = defaultdict(lambda: [0.0, 0])     # wall s, runs
    for r in rows:
        try:
            wall = float(r["wall_s"] or 0)
        except ValueError:
            wall = 0.0
        m = re.search(r"total_tokens=(\d+)", " ".join(v or "" for v in r.values()))
        tok = int(m.group(1)) if m else 0
        if r["model"].startswith("claude") or r["model"] == "opus":
            key = r["role"].replace("-dispatch", "")
            if key in ("brick-curator",) and r["phase"] == "G0":
                key = "brick-curator (batch 1)"
            elif key == "brick-curator":
                key = "brick-curator (batch 2)"
            if r["phase"] == "render":
                key = "sim-engineer (render)"
            o = opus[key]
            o[0] += wall
            o[1] += tok
            o[2] += 1
        elif r["role"] == "scout-worker":
            q = qwen[r["phase"]]
            q[0] += wall
            q[1] += 1
    return opus, qwen


def fig_tokens(out):
    opus, qwen = usage()
    fig = page("Tokens and wall-clock per task, batch and dispatch",
               "From experiments/usage.csv (561 rows). Opus tokens as reported by the agent harness; qwen-task reports no token counts, so the Qwen side is run time")
    # Opus dispatches
    items = sorted(opus.items(), key=lambda kv: -kv[1][1])
    names = [k for k, _ in items]
    toks = [v[1] / 1e3 for _, v in items]
    walls = [v[0] / 60 for _, v in items]
    ax = fig.add_axes([0.13, 0.08, 0.34, 0.70])
    ypos = range(len(names))[::-1]
    ax.barh(list(ypos), toks, color=BLUE, height=0.62)
    ax.set_yticks(list(ypos))
    ax.set_yticklabels(names, fontsize=13)
    ax.set_xlabel("thousand tokens per Opus dispatch (in + out, prompt cache included)", fontsize=14)
    ax.tick_params(axis="x", labelsize=12)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    for y, t, w, (_, v) in zip(ypos, toks, walls, items):
        ax.text(t + 8, y, f"{t:,.0f}k  |  {w:.0f} min" + (f"  |  {v[2]} dispatches" if v[2] > 1 else ""), va="center", fontsize=11.5, color=DIM)
    ax.set_xlim(0, max(toks) * 1.45)
    ax.set_title(f"Opus subagents (Claude Opus 5.5): {sum(v[1] for _, v in items)/1e6:.2f} M tokens, "
                 f"{sum(v[0] for _, v in items)/3600:.1f} h of agent wall-clock over {sum(v[2] for _, v in items)} dispatches",
                 fontsize=16, loc="left", pad=14)
    # Qwen
    ax2 = fig.add_axes([0.56, 0.47, 0.38, 0.31])
    labels = ["batch 1 (14 Oct)", "batch 2 (14 to 15 Oct, night)"]
    keys = ["scout-batch-01", "scout-batch-02"]
    runs = [qwen[k][1] for k in keys]
    hrs = [qwen[k][0] / 3600 for k in keys]
    wall = [6.17, 4.33]
    x = range(2)
    ax2.bar([i - 0.2 for i in x], hrs, width=0.38, color=GREEN, label="worker run time, summed (h)")
    ax2.bar([i + 0.2 for i in x], wall, width=0.38, color=ORANGE, label="batch wall-clock (h)")
    ax2.set_xticks(list(x))
    ax2.set_xticklabels(labels, fontsize=13)
    ax2.tick_params(axis="y", labelsize=12)
    for sp in ("top", "right"):
        ax2.spines[sp].set_visible(False)
    for i in x:
        ax2.text(i - 0.2, hrs[i] + 1, f"{hrs[i]:.0f} h\n{runs[i]} runs", ha="center", fontsize=12)
        ax2.text(i + 0.2, wall[i] + 1, f"{wall[i]:.1f} h", ha="center", fontsize=12)
    ax2.set_ylim(0, 62)
    ax2.legend(fontsize=12, frameon=False, loc="upper right")
    ax2.set_title("Qwen scout workers (qwen3.8-flash-next through qwen-task, 16 then 10 in parallel)", fontsize=16, loc="left", pad=14)
    # GPU and CPU text
    ax3 = canvas(fig, (0.56, 0.06, 0.40, 0.36))
    txt = ("GPU load\n"
           "Two NVIDIA RTX PRO 6000 Blackwell (96 GB each). vLLM holds the Qwen\n"
           "model resident on both (91 and 96 GB in use at 09:36 today). The GPUs\n"
           "belong to Qwen: scouting workers, the investigator and the reporter are\n"
           "their only users so far. Serving bench (14 Oct): 121 tok/s single stream,\n"
           "1,303 tok/s aggregate at the 32-stream cap. No training, no Genesis,\n"
           "no GPU rendering; the night GPU window has not been used.\n\n"
           "CPU load\n"
           "64 cores: per-brick MAP-Elites 17 families x 2,000 evaluations in about\n"
           "15 min; a full-protocol candidate on the UR5e 22 to 43 s on 24 processes;\n"
           "Mitsuba renders about 1.5 s per 720p frame.\n\n"
           "Qwen worker tokens are not reported by qwen-task; a server-side counter\n"
           "is on the follow-up list. One-shot Qwen JSON jobs so far: 4 (DfM\n"
           "summaries, assembly guide), 5.7k tokens.")
    ax3.text(0, 100, txt, fontsize=13.6, va="top", linespacing=1.35)
    fig.savefig(os.path.join(out, "tokens-wallclock.png"), facecolor=BG)
    plt.close(fig)


# ---------------------------------------------------------------- 7. next before G0
G0 = [  # (gate need, state, next step)
    ("Environment: vLLM with tool calling, qwen-task, throughput figure", "done 14 Oct", "121 / 1,303 tok/s; decision 2026-10-14-qwen-serving.md"),
    ("Operations: Slack bots, Research Plan, tracker", "done 14 Oct", "reporter now uncapped (15 Oct)"),
    ("Sim back-end decision with the arm scene", "done 14 Oct", "MuJoCo only; UR5e on the 0.75 m platform"),
    ("Grammar v0 with wrist and Dynamixel bricks", "done 14 Oct", "33 bricks, 29 templated; 4 stubs wait for the cad-engineer"),
    ("Compiler to STL and MJCF", "done 14 Oct", "47-part fixture compiles, slices, simulates"),
    ("Scouting batch 1 (40 verified cards) and promotion list", "done 14 Oct", "700 verified; Francis reads the list (requests 12, 13)"),
    ("A grammar-compiled vertebral finger printed, confirmed, curling", "in progress", "plate 1 printed 15 Oct ('print OK' pending); TPU plate 2; assembly; curl on the bench"),
    ("Gate review", "to do", "/gate-review G0 with the reviewer agent, then Francis's go/no-go in #request"),
]
NEXT = [
    "This week: plate 2 (TPU chain, 2 h 20) after 'print OK'; assembly; bench curl filmed next to the simulated curl",
    "Open human decisions: platform height (1), wiping protocol (10), promotion lists (12, 13)",
    "Started early for G1: templates for wrist_buckle_ring, pad_microspine, rolling_contact; wrist bench; coupon prints once TPU is proven",
    "Sponge model (finer flex grid, measured modulus) before any enveloping result; brief 03 for the scouting gaps (TPU bristles, hooks, corner tools)",
    "Agent design rounds (Qwen proposers, Opus lead) start after prereg-v1; until then only the blind sampler and MAP-Elites run on the archive",
]


def fig_next(out):
    fig = page("What is next before G0 on 31 October", "Gate needs from CLAUDE.md against the state on 16 October; then the first G1 work already started")
    ax = canvas(fig, (0.05, 0.04, 0.9, 0.75))
    y = 100
    for need, state, nxt in G0:
        col = GREEN if state.startswith("done") else ORANGE if state.startswith("in") else DIM
        ax.plot([1], [y - 1.6], "o", ms=14, color=col if col != DIM else BG, mec=col, mew=2)
        ax.text(4, y, need, fontsize=17, va="top")
        ax.text(52, y, state, fontsize=16, va="top", color=col)
        ax.text(64, y, nxt, fontsize=13.5, va="top", color=DIM, wrap=True)
        y -= 7.4
    ax.plot([0, 100], [y + 1.5, y + 1.5], color=LINE, lw=0.8)
    y -= 2
    ax.text(0, y, "Next steps", fontsize=20, weight="semibold", va="top")
    y -= 6
    for n in NEXT:
        ax.text(1, y, "•  " + n, fontsize=15.5, va="top")
        y -= 6.2
    fig.savefig(os.path.join(out, "next-before-g0.png"), facecolor=BG)
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="scratchpad/agentic-brief")
    ap.add_argument("--date", default="2026-10-16")
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)
    fig_ran_so_far(args.out, args.date)
    fig_worked_example(args.out)
    fig_failures(args.out)
    fig_tokens(args.out)
    fig_next(args.out)
    print(args.out)


if __name__ == "__main__":
    main()
