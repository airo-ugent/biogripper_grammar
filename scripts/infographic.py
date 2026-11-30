"""One-page overview of the brick library: bricks by family with the animal or mechanism each
comes from and its state, the grippers and fingers built so far, and the catalogue numbers.

First made 2026-10-15 for Francis's meeting with biologists. Run from the repo root:

    uv run python scripts/infographic.py --out scratchpad/render/infographic.png

The animal lines are curated here (the YAML `biology` fields are too long for a card); edit
`GROUPS` when bricks are promoted. Restricted bricks are never drawn. Images on the right
come from `--images` (path and caption pairs); defaults point at the 2026-10-15 renders.
"""

import argparse
import glob
import os
import textwrap

import matplotlib
import yaml

matplotlib.use("Agg")
import matplotlib.image as mpimg
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

GROUPS = [
    ("Segments (the finger chain)", [
        ("vertebra", "brittle star, arm ossicle"), ("fin_ray", "fish, fin ray (lepidotrichia)"),
        ("log_spiral", "octopus arm, elephant trunk"), ("dxl_joint", "segmental muscle, servo at the joint"),
        ("flexure", "engineered living hinge (TPU)"), ("jamming_string", "beaded jamming joint (engineered)"),
        ("rolling_contact", "human knee, rolling contact")]),
    ("Hub and root", [("palm", "brittle star central disc"), ("finger_root", "finger base on the palm (engineered)")]),
    ("Tips and pads", [
        ("pad_plain", "mammal heel and foot pads, fingertip"), ("tip_nail_scoop", "primate fingernail, scooping edge"),
        ("pad_bristle", "insect grooming setae and combs"), ("pad_scales", "snake ventral scales, one-way friction"),
        ("pad_microspine", "caterpillar and cockroach leg spines"), ("tip_bistable", "Venus flytrap, snap-through leaf"),
        ("pad_pocket", "sensor pocket (engineered)")]),
    ("Wrists and compliant mounts", [
        ("dxl_wrist", "vertebrate wrist, servo driven"), ("wrist_cross_flexure", "two-axis flexure, limb-joint analogue"),
        ("wrist_waterbomb", "origami waterbomb, force-limiting"),
        ("wrist_buckle_ring", "human wrist co-contraction, buckling ring")]),
    ("Locks, tendons, antagonists", [
        ("intervertebral", "brittle star, boss-and-recess lock"), ("ratchet", "bird digital tendon lock"),
        ("return_strip", "extensor ligaments, elastic return"), ("route", "segmental muscle bands, tendon sheaths"),
        ("spool", "servo horn pulley (engineered)"), ("taper", "brittle star and octopus tapers")]),
]
COLUMNS = [[0, 1], [2], [3, 4]]  # group indices per column
MOUNTS = "Mount bricks, engineering interfaces without biology: iso50 and rm49 (UR5e flanges), rq85_finger (Robotiq 2F-85), dg2f_tip, host_jaw."
DEFAULT_IMAGES = [
    ("scratchpad/render/still_cfd08e0de7ef.png", "0.10,0.98,0.22,0.75",
     "First finger as compiled: 11 TPU vertebrae on a PLA root, tendon\nspool and return strip (design cfd08e0de7ef, ray-traced)"),
    ("scratchpad/render/grasp_a460bbd39fbb_ur5e_protocol_t3.jpg", "0,1,0.18,0.82",
     "Three-finger vertebral gripper on the UR5e in simulation,\nabove the sponge of the trial set (design a460bbd39fbb)"),
    ("scratchpad/prints/plate-pla-done-20261015-1422.jpg", "0.25,0.85,0.25,0.80",
     "2026-10-15 14:22: the finger's root and spool just printed on the H2D;\nthe TPU chain prints next (first print of the grammar)"),
]


def registry():
    out = {}
    for f in glob.glob("grammar/bricks/*.yaml"):
        with open(f, encoding="utf-8") as handle:
            out[os.path.basename(f)[:-5]] = yaml.safe_load(handle)
    return out


def status(brick, archives):
    if brick.get("rule") and not brick.get("cad"):   # taper: a compiler rule, no part
        return "compiler rule, no part", "#1565c0"
    if brick.get("cad") and brick["name"] in archives:
        return "modelled + optimised", "#2e7d32"
    if brick.get("cad"):
        return "modelled", "#1565c0"
    return "promoted, template pending", "#ef6c00"


def catalogue_line():
    with open("grammar/blocks/index.yaml", encoding="utf-8") as handle:
        idx = yaml.safe_load(handle)
    cards = idx if isinstance(idx, list) else idx.get("cards") or next(iter(idx.values()))
    from collections import Counter
    st = Counter(c.get("status") for c in cards)
    return (f"Scouted catalogue: {len(cards):,} bio-block cards from the scouting batches (Qwen workers, Opus curator); "
            f"{st.get('promoted', 0)} promoted to bricks, {st.get('merged', 0)} merged into bricks as variants, "
            f"{st.get('parked', 0)} parked, {st.get('rejected', 0)} rejected.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="scratchpad/render/infographic.png")
    ap.add_argument("--date", default=None, help="state date shown in the subtitle")
    ap.add_argument("--organisms", default="human 322, insect 143, bird 48, fish 37, octopus 35, mollusc 33, other primate 33, "
                    "plant 28, elephant 20, brittle star 19, snake 14, gecko 14; 356 cards describe engineered mechanisms",
                    help="organism counts line (see the 2026-10-15 count script in the transcript)")
    args = ap.parse_args()
    import datetime
    date = args.date or datetime.date.today().isoformat()
    reg = registry()
    archives = set(os.listdir("experiments/bricks"))
    public = [n for n in reg if not reg[n].get("restricted")]
    drawn = {n for _, items in GROUPS for n, _ in items}
    missing = [n for n in drawn if n not in reg or reg[n].get("restricted")]
    if missing:
        raise SystemExit(f"GROUPS names bricks that are missing or restricted: {missing}")

    fig = plt.figure(figsize=(18, 10.5), dpi=150)
    fig.patch.set_facecolor("white")
    fig.text(0.03, 0.97, "biogripper grammar: bio-inspired building blocks for cleaning grippers", fontsize=20, weight="bold", va="top")
    fig.text(0.03, 0.932, f"State on {date}: {len(public)} public bricks ({len(reg) - len(public)} restricted omitted). "
             "Green: CAD template and MAP-Elites archive.   Blue: CAD template.   Orange: promoted from the catalogue, template pending.",
             fontsize=10.5, va="top", color="#333")
    ax = fig.add_axes([0.03, 0.09, 0.64, 0.79])
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")
    cols = [(0, 32), (34, 66), (68, 100)]
    for (x0, x1), gidx in zip(cols, COLUMNS):
        y = 100
        for gi in gidx:
            title, items = GROUPS[gi]
            ax.text(x0, y, title, fontsize=11.5, weight="bold", va="top", color="#222")
            y -= 4.0
            for n, animal in items:
                lab, colr = status(reg[n], archives)
                nsrc = len(reg[n].get("sources") or [])
                ax.add_patch(FancyBboxPatch((x0, y - 6.4), x1 - x0, 6.2, boxstyle="round,pad=0.15,rounding_size=0.6",
                                            fc="#f6f6f6", ec="#dddddd", lw=0.8))
                ax.add_patch(FancyBboxPatch((x0 + 0.35, y - 6.1), 1.0, 5.6, boxstyle="square,pad=0", fc=colr, ec="none"))
                ax.text(x0 + 2.0, y - 0.9, n, fontsize=10, weight="bold", family="monospace", va="top")
                ax.text(x0 + 2.0, y - 3.7, animal, fontsize=8.6, va="top", color="#222")
                ax.text(x1 - 0.6, y - 0.9, lab, fontsize=7.4, va="top", ha="right", color=colr)
                ax.text(x1 - 0.6, y - 3.9, f"{nsrc} source card{'s' if nsrc != 1 else ''}", fontsize=7.4, va="top", ha="right", color="#666")
                y -= 7.2
            y -= 2.0
    fig.text(0.03, 0.075, MOUNTS, fontsize=8.8, color="#555", va="top")
    cat = catalogue_line() + " Organisms named on the cards: " + args.organisms + "."
    fig.text(0.03, 0.052, "\n".join(textwrap.wrap(cat, 190)), fontsize=9.2, va="top", color="#222")
    fig.text(0.70, 0.905, "What came out so far", fontsize=12.5, weight="bold", va="top")
    top = 0.875
    for path, crop, cap in DEFAULT_IMAGES:
        if not os.path.exists(path):
            continue
        r0, r1, c0, c1 = (float(v) for v in crop.split(","))
        im = mpimg.imread(path)
        h, w = im.shape[:2]
        im = im[int(h * r0):int(h * r1), int(w * c0):int(w * c1)]
        a = fig.add_axes([0.70, top - 0.215, 0.28, 0.215])
        a.axis("off")
        a.imshow(im)
        fig.text(0.70, top - 0.222, cap, fontsize=8.6, va="top", color="#222")
        top -= 0.275
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    fig.savefig(args.out, facecolor="white")
    fig.savefig(os.path.splitext(args.out)[0] + ".pdf", facecolor="white")
    print(args.out)


if __name__ == "__main__":
    main()
