"""Circular (Circos-style) views of the library: cards to bricks, bricks to designs to tasks, and
the coverage gaps per scouting class.

First made 2026-10-17 for Francis, as a prototype to react to. Run from the repo root:

    uv run python scripts/circular_viz.py --out scratchpad/circular \
        [--designs 'scratchpad/circular/designs/*.json']

Writes `chord-cards-bricks.png`, `chord-bricks-designs-tasks.png`, `gaps.png` and
`numbers.json` (every count the figures show). Data: `grammar/blocks/index.yaml` and the card
files, `grammar/bricks/*.yaml`, `experiments/scout/brief-0*.md`, `batch-0*/ranked.csv` and
`dropped.csv`, the promotion decision files, `experiments/bricks/<brick>/` (per-brick archives),
design files (`tests/fixtures`, `tests/sim/data`, `build/*/design.json`, `--designs`) and the
simulated protocol runs in `experiments/sim/*/protocol-*.json`.

Restricted cards and bricks (`restricted: true` in the index, the card file or the brick YAML,
or a decision parked as restricted) are left out of every figure and only counted.
"""

import argparse
import collections
import csv
import glob
import json
import math
import os
import re
import textwrap

import matplotlib
import numpy as np
import yaml

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch, PathPatch, Wedge
from matplotlib.path import Path

# palette of scripts/slidefigs.py (dark theme), plus two colour families
THEME = {"bg": "#121212", "fg": "#f3efe6", "muted": "#9a968d", "line": "#d8d3c8", "fill": "#1b1b1b"}
plt.rcParams["font.family"] = "Inter"
PX = 2560
DPI = 100

# organism groups: the TREE groups of scripts/taxonomy.py, humans split from the other mammals,
# molluscs and worms (radula and earthworm cards), plus engineered and other. Each card goes to the group whose keyword occurs first in its
# organism string (so "Homo sapiens finger inside a Fin Ray shell" is human).
GROUPS = [
    ("Echinoderms", ["sand dollar", "ophiur", "brittle star", "echino", "asteroid", "sea star", "starfish", "sea urchin",
                     "urchin", "holothur", "sea cucumber", "cucumaria", "crinoid", "feather star"]),
    ("Fish", ["fish", "actinopter", "teleost", "hippocamp", "seahorse", "pipehorse", "lepidotrich", "fin ray",
              "shark", "salmon", "trout", "eel", "carp", "cichlid", "danio", "catfish", "ostracioid", "parapimelodus",
              "chondrichth", "remora", "mobul", "manta", "anchov", "engraur", "gadus", "cod)", "mudskipper", "syngnath", "osteichth", "ray-finned", "lamprey"]),
    ("Hydrostats: octopus, trunk", ["octop", "cephalop", "squid", "cuttlefish", "elephant", "loxodonta",
                                           "elephas", "elephantidae", "ammonite", "tentacle", "hydrostat",
                                           "nautilus"]),
    ("Insects and arthropods", ["insect", "beetle", "apis", " bee", "bees", "bombus", "ant ", "ants", "camponotus",
                                "fly", "flies", "drosophila", "cockroach", "blatta", "periplaneta", "mantis",
                                "locust", "schistocerca", "lepidoptera", "moth", "butterfl", "caterpillar",
                                "manduca", "scorpion", "spider", "arachn", "crab", "crustace", "arthropod",
                                "shrimp", "lobster", "coleoptera", "hymenoptera", "diptera", "dermaptera",
                                "earwig", "damselfly", "dragonfly", "odonata", "ischnura", "elateridae",
                                "coccinella", "ladybird", "carausius", "stick insect", "weevil", "heteroptera",
                                "cicada", "flea", "orthoptera", "cricket", "wasp", "vaejovid", "pachnoda",
                                "termite", "isopod", "mite", "tick", "copepod", "barnacle", "krill", "mandible",
                                "hexapod", "grasshopper", "hemiptera", "thysanura", "chafer", "phasmid",
                                "mosquito", "honeybee", "bumblebee", "aphid", "louse", "bug", "ant)", "odontomachus",
                                "nymphalid", "maniola", "culicid", "topomyia", "geometridae", "inchworm"]),
    ("Reptiles", ["snake", "serpentes", "gecko", "gekk", "chamaele", "chameleon", "lizard", "reptil", "turtle",
                  "tortoise", "crocod", "alligator", "squamat", "python", "boa ", "anole", "anolis", "varanus",
                  "iguana", "skink", "rhampholeon", "brookesia", "trioceros", "furcifer"]),
    ("Birds", ["aves", "bird", "avian", "parrot", "psittac", "finch", "sparrow", "passer", "owl", "duck", "anas ",
               "goose", "geese", "hummingbird", "trochil", "woodpecker", "raptor", "falcon", "hawk", "eagle",
               "ostrich", "struthio", "kiwi", "apteryx", "pelican", "heron", "chicken", "gallus", "pigeon", "columba",
               "crow", "corvus", "taeniopygia", "shorebird", "penguin", "swift", "enantiornith", "phorusrhac",
               "flamingo", "spoonbill", "toucan", "nestor", "ploceus", "weaver", "honeycreeper",
               "scolopac", "calidris", "limosa", "godwit"]),
    ("Humans", ["homo sapiens", "human", "anthropomorph", "prosthe"]),
    ("Mammals and primates", ["primate", "monkey", "ape", "atelidae", "ateles", "alouatta", "cebus", "cebidae",
                              "cercopithec", "chimpanz", "pan troglodytes", "gorilla", "orangutan", "lemur",
                              "aye-aye", "daubentonia", "dactylopsila", "possum", "mammal", "felis", "cat ",
                              "cat)", "cats", "felid", "dog", "canis", "bos ", "cattle", "cow", "yak", "goat",
                              "capra", "ovis", "sheep", "horse", "equus", "giraffe", "giraffa", "mouse", "mice",
                              "rat ", "rodent", "squirrel", "sciur", "bat ", "bats", "chiropter", "whale",
                              "balaen", "dolphin", "tursiops", "seal", "otter", "armadillo", "dasypus", "sloth",
                              "pangolin", "anteater", "kangaroo", "marsupial", "tapir", "pig", "sus ", "deer",
                              "rhinoc", "hippopot", "bear", "ursus", "rabbit", "hare", "mole", "shrew",
                              "hedgehog", "koala", "tarsier", "loris", "tamarin", "marmoset", "macaque", "baboon",
                              "lion", "tiger", "leopard", "cheetah", "panthera", "camel", "llama", "ungulat",
                              "carnivora", "beaver", "porcupine", "manatee", "walrus", "ferret", "raccoon",
                              "platypus", "echidna", "opossum", "ruminant", "bovine", "rodentia", "gerbil",
                              "hamster", "guinea pig", "cetacea", "artiodactyl", "proboscis monkey", "pinniped",
                              "rattus"]),
    ("Vertebrate muscle pattern", ["vertebrat", "tetrapod", "musculoskeletal", "muscle-tendon",
                                           "amniote"]),
    ("Plants", ["plant", "flytrap", "dionaea", "galium", "tendril", "arctium", "burdock", "leaf", "seed", "fruit",
                "yucca", "phaseolus", "bean", "vine", "climber", "cactus", "cacti", "grass", "pollen", "flower",
                "petal", "mimosa", "drosera", "sundew", "utricularia", "bladderwort", "nepenthes", "pitcher",
                "rubiaceae", "fabaceae", "moss", "fern", "pine", "tree", "wood", "bamboo", "cucumis", "passiflora",
                "hops", "humulus", "ivy", "hedera", "bryophyt", "angiosperm", "conifer", "algae", "kelp",
                "seaweed", "fungi", "fungus", "liana", "rattan", "palm (", "desmoncus", "calamus", "cleavers",
                "velcro", "spinifex", "aloe", "agave", "rosa ", "asparagus", "cannabis", "trichome",
                "nelumbo", "lotus", "herbaceous", "petiole"]),
    ("Molluscs and worms", ["mollus", "gastropod", "snail", "slug", "limpet", "chiton", "polyplacoph", "radula",
                            "bivalv", "mytil", "mussel", "scallop", "patella", "cellana", "conus", "paludom",
                            "vermet", "pulmonat", "nudibranch", "annelid", "earthworm", "lumbricus", "oligochaet",
                            "polychaet", "nematode", "caenorhabditis", "aplysia", "sea hare", "worm", "leech"]),
    ("Engineered", []),
    ("Other organisms", []),
]
ENGINEERED_START = re.compile(r"^\s*(none|no organism|no biolog|not applicable|n/a|engineered|purely engineered|"
                              r"synthetic|industrial|none\W)", re.IGNORECASE)
# body part or organ (regex at word starts): searched in the organism field's parentheses and the card name, first matching
# class in this priority order wins; engineered cards get the device part their name names
BODY_PARTS = [
    ("Mouthparts", ["tongue", "radul", "beak", "bill", "tooth", "teeth", "mandib", "mouth", "buccal", "lamella", "baleen",
                    "gill raker", "proboscis", "lingual", "odontophore", r"lips?\b"]),
    ("Hairs and setae", ["hair", "seta", "bristle", r"combs?\b", "trichome", "brush", "cilia", "chaet", "fibril",
                         "tuft"]),
    ("Claws, nails, hooks", ["claw", "nail", "spine", "hook", "talon", "barb", "thorn", "prickle", "asperit",
                             "needle"]),
    ("Pads and skin", [r"pads?\b", "pulp", "skin", "fingertip", r"toes?\b", "epiderm", "dermis", "heel",
                       r"soles?\b", "plantar", "cushion", "palmar", "liner", "foot", "paw", "sucker"]),
    ("Fingers and digits", ["finger", "digit", "phalan", "thumb", "knuckle", "metacarp", r"mcp\b", r"pip\b",
                            r"dip\b"]),
    ("Hand, palm, wrist", [r"hands?\b", "palm", "wrist", "carpal", "grasp synergy"]),
    ("Joints, tendons, muscles", ["joint", "tendon", "muscle", "ligament", "sheath", "pulley", "ossicle",
                                 "vertebra", "hinge", "flexure", "bone", "catch", "latch", r"lock(s|ing)?\b",
                                 "tissue"]),
    ("Tails, arms, trunks", ["tail", r"arms?\b", "trunk", "tentacle", r"legs?\b", "limb", "neck", "tars",
                             "appendage", "body wall", "spiral", "cervical", "backbone", "spine chain"]),
    ("Plant organs", ["leaf", "leaves", r"stems?\b", "tendril", "fruit", "seed", "petiole", r"roots?\b", "flower",
                      "stalk"]),
    ("Shells, scales, plates", ["scale", "shell", "armou?r", "valve", "plate", r"body\b", "cuticle",
                                "exoskeleton", "elytr"]),
    ("Unspecified", []),
]
PART_RE = [(name, re.compile(r"\b(?:" + "|".join(keys) + ")")) for name, keys in BODY_PARTS if keys]
PART_COL = ["#f28e8e", "#f6c177", "#e9a3c9", "#9ccfd8", "#c4a7e7", "#b5e48c", "#ebbcba", "#7fc8a9", "#a8d672",
            "#d3b99f", "#5a5751"]
STATUSES = ["verified", "promoted", "merged", "parked", "rejected"]
STATUS_COL = {"verified": "#6d6a64", "promoted": "#4caf50", "merged": "#2bb3a6", "parked": "#e0a43a",
              "rejected": "#d9534f", "dropped": "#3a3936"}
GROUP_COL = ["#e8c170", "#e39b5b", "#d9745a", "#c9a227", "#b7c35a", "#8fbf5f", "#e8836e", "#d4a373",
             "#bf8f6b", "#7fb069", "#c4a7e7", "#a39e93", "#857f74"]  # warm family for biology
FAMILY_COL = {"segment": "#5b8def", "tip": "#8f7cf0", "wrist": "#c07cf0", "mount": "#5f6f8a", "lock": "#4fb3e8",
              "tendon": "#3fc1c9", "actuator": "#6aa9ff", "antagonist": "#7f9cf5", "hub": "#a0b4ff",
              "root": "#9ec5fe", "chain": "#6fd3ff", "interface": "#b1a7ff"}  # cool family for bricks
TASK_FAMILIES = [("surface", "Surfaces S1-S4", "#f07c5c"), ("instrument", "Instruments I1-I4", "#f0c75c"),
                 ("media", "Media M1-M4", "#7ccf8a")]
CLASS_SHORT = {"servo-integrated hands and grippers": "servo hands and grippers",
               "compliant mechanisms origami and prosthetics": "origami and prosthetics",
               "TPU and PETG compliant elements": "TPU and PETG elements"}
# card tags to task families (my mapping, from the task table of spec section 6.1)
TAG_TASK = {"wipe": "surface", "scrape": "surface", "clean": "surface", "conform": "surface",
            "brush": "instrument", "lock": "instrument", "stiffen": "instrument", "reach": "instrument",
            "grasp": "media", "wrap": "media", "capture": "media", "adhere": "media"}


# ----------------------------------------------------------------------------------------- data
def front_matter(path):
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    try:
        return yaml.safe_load(text[3:end]) or {}
    except yaml.YAMLError:
        return {}


def organism_group(org):
    s = (org or "").lower()
    if not s.strip() or ENGINEERED_START.match(s):
        return "Engineered"
    best, pos = None, len(s) + 1
    for name, keys in GROUPS:
        for k in keys:
            i = s.find(k)
            if 0 <= i < pos:
                best, pos = name, i
    return best or "Other organisms"


def body_part(org, name):
    paren = " ".join(re.findall(r"\(([^)]*)\)", org or ""))
    text = f" {paren} {name} ".lower()
    for part, rx in PART_RE:
        if rx.search(text):
            return part
    return "Unspecified"


def seed_classes():
    """seed id -> class, from the YAML block of each brief."""
    out = {}
    for f in sorted(glob.glob("experiments/scout/brief-0*.md")):
        with open(f, encoding="utf-8") as fh:
            text = fh.read()
        for m in re.finditer(r"\{id:\s*([A-Za-z0-9_]+),\s*class:\s*([^,}]+)", text):
            out[m.group(1)] = m.group(2).strip()
    return out


def load(extra_designs):
    with open("grammar/blocks/index.yaml", encoding="utf-8") as fh:
        index = yaml.safe_load(fh)
    cards = {}
    for e in index:
        fm = front_matter(e["card"]) if os.path.exists(e["card"]) else {}
        refs = [r.get("doi") or r.get("arxiv") or r.get("title") for r in (fm.get("references") or [])
                if isinstance(r, dict)]
        cards[e["id"]] = {"id": e["id"], "organism": e["organism"], "status": e["status"],
                          "restricted": bool(e.get("restricted")) or bool(fm.get("restricted")),
                          "group": organism_group(e["organism"]), "part": body_part(e["organism"], e["name"]), "refs": [str(r).lower() for r in refs if r],
                          "tags": fm.get("tags") or [], "seed": None, "batch": None}
    # decisions: card -> (action, brick); restricted parks
    decisions = {}
    for f in sorted(glob.glob("docs/decisions/*promotions-batch-0*.md")):
        with open(f, encoding="utf-8") as fh:
            text = fh.read()
        for block in re.findall(r"```yaml\n(.*?)```", text, re.DOTALL):
            try:
                doc = yaml.safe_load(block)
            except yaml.YAMLError:
                continue
            for d in (doc or {}).get("decisions", []) or []:
                if isinstance(d, dict) and d.get("card"):
                    decisions[d["card"]] = d
                    if "restricted" in str(d.get("reason", "")).lower() and d["card"] in cards:
                        cards[d["card"]]["restricted"] = True
    # scouting provenance: seed -> class
    classes = seed_classes()
    found = []  # (card id, class, verified?)
    for b in sorted(glob.glob("experiments/scout/batch-0*")):
        batch = os.path.basename(b)
        if os.path.exists(f"{b}/ranked.csv"):
            with open(f"{b}/ranked.csv", encoding="utf-8") as fh:
                for r in csv.DictReader(fh):
                    if r["id"] in cards:
                        cards[r["id"]]["seed"], cards[r["id"]]["batch"] = r["seed"], batch
                    found.append((r["id"], classes.get(r["seed"], "unclassed"), True))
        if os.path.exists(f"{b}/dropped.csv"):
            with open(f"{b}/dropped.csv", encoding="utf-8") as fh:
                for r in csv.DictReader(fh):
                    found.append((r["id"], classes.get(r["seed"], "unclassed"), False))
        if batch == "batch-00":
            for f in glob.glob(f"{b}/cards/*.json"):
                cid = os.path.basename(f)[:-5]
                if cid in cards:
                    cards[cid]["batch"] = batch
                    found.append((cid, "batch-0 seed cards", True))
    for c in cards.values():
        c["cls"] = classes.get(c["seed"], "batch-0 seed cards" if c["batch"] == "batch-00" else "unclassed")
    bricks = {}
    for f in sorted(glob.glob("grammar/bricks/*.yaml")):
        with open(f, encoding="utf-8") as fh:
            b = yaml.safe_load(fh)
        name = os.path.basename(f)[:-5]
        bricks[name] = {"name": name, "family": b.get("family"), "status": b.get("status"),
                        "restricted": bool(b.get("restricted")),
                        # a rule brick (taper) has no part and counts as built
                        "cad": b.get("cad") or b.get("rule"),
                        "sources": list(b.get("sources") or []),
                        "archive": os.path.isdir(f"experiments/bricks/{name}")}
    # card -> brick links: the brick's sources plus promote and merge decisions
    links = collections.defaultdict(set)
    decision_only = []
    for name, b in bricks.items():
        for cid in b["sources"]:
            links[name].add(cid)
    for cid, d in decisions.items():
        if d.get("action") in ("promote", "merge") and d.get("brick") in bricks:
            if cid not in links[d["brick"]]:
                decision_only.append((cid, d["brick"]))
            links[d["brick"]].add(cid)
    designs = load_designs(extra_designs)
    sims = load_sims()
    return cards, bricks, dict(links), decisions, found, designs, sims, decision_only


def brick_types(x, acc):
    if isinstance(x, dict):
        if isinstance(x.get("type"), str):
            acc[x["type"]] += 1
        for v in x.values():
            brick_types(v, acc)
    elif isinstance(x, list):
        for v in x:
            brick_types(v, acc)
    return acc


def load_designs(extra):
    from biogripper.grammar.schema import Design

    paths = sorted(glob.glob("tests/fixtures/*.json")) + sorted(glob.glob("tests/sim/data/*.json")) + \
        sorted(glob.glob("build/*/design.json"))
    for g in extra or []:
        paths += sorted(glob.glob(g))
    out = {}
    for p in paths:
        try:
            with open(p, encoding="utf-8") as fh:
                raw = json.load(fh)
            d = Design.model_validate(raw)
        except Exception:  # noqa: BLE001, S112 - files that are not designs are skipped
            continue
        if d.design_id in out:
            out[d.design_id]["paths"].append(p)
            continue
        body = d.model_dump(mode="json", exclude={"provenance"})
        out[d.design_id] = {"id": d.design_id, "agent": d.provenance.agent, "paths": [p],
                            "bricks": dict(brick_types(body, collections.Counter())),
                            "fingers": len(d.fingers)}
    return out


def load_sims():
    """design_id -> {task: [trials, mean quality]} from the latest protocol file per design."""
    out = {}
    for f in sorted(glob.glob("experiments/sim/*/protocol-*.json")):
        with open(f, encoding="utf-8") as fh:
            d = json.load(fh)
        if not isinstance(d, dict) or not d.get("design_id"):
            continue
        per = collections.defaultdict(list)
        for t in d.get("trial_results", []):
            per[t["task_id"]].append(t.get("quality") or 0.0)
        out[d["design_id"]] = {"file": f, "tasks": {k: (len(v), float(np.mean(v))) for k, v in per.items()}}
    return out


# ------------------------------------------------------------------------------------- geometry
def xy(a, r):
    t = math.radians(a)
    return r * math.sin(t), r * math.cos(t)


def arc(ax, a0, a1, r0, r1, **kw):
    ax.add_patch(Wedge((0, 0), r1, 90 - a1, 90 - a0, width=r1 - r0, **kw))


def ribbon(ax, a0, a1, b0, b1, r, pull=0.0, **kw):
    """Ribbon between arc [a0, a1] and arc [b0, b1] on radius r, quadratic Beziers through the centre."""
    def pts(s, e):
        n = max(2, int(abs(e - s) / 0.5) + 2)
        return [xy(a, r) for a in np.linspace(s, e, n)]
    ctrl = (0.0, 0.0)
    if pull:
        mid = (a0 + a1 + b0 + b1) / 4
        ctrl = xy(mid, pull)
    va = pts(a0, a1)
    vb = pts(b0, b1)
    verts = va + [ctrl, vb[0]] + vb[1:] + [ctrl, va[0], va[0]]
    codes = [Path.MOVETO] + [Path.LINETO] * (len(va) - 1) + [Path.CURVE3, Path.CURVE3] + \
        [Path.LINETO] * (len(vb) - 1) + [Path.CURVE3, Path.CURVE3, Path.CLOSEPOLY]
    ax.add_patch(PathPatch(Path(verts, codes), **kw))


def radial_text(ax, a, r, s, size, color, weight="normal", inward=False):
    a = a % 360
    right = a < 180
    rot = 90 - a if right else 270 - a
    ha = "left" if right else "right"
    if inward:
        ha = "right" if right else "left"
    x, y = xy(a, r)
    ax.text(x, y, s, rotation=rot, rotation_mode="anchor", ha=ha, va="center", fontsize=size, color=color,
            weight=weight)


def tangent_text(ax, a, r, s, size, color, weight="normal"):
    a = a % 360
    rot = -a if (a < 90 or a > 270) else 180 - a
    x, y = xy(a, r)
    ax.text(x, y, s, rotation=rot, rotation_mode="anchor", ha="center", va="center", fontsize=size,
            color=color, weight=weight)


def canvas(w=PX, h=PX, lim=1.32):
    fig = plt.figure(figsize=(w / DPI, h / DPI), dpi=DPI)
    fig.patch.set_facecolor(THEME["bg"])
    ax = fig.add_axes([0, 0, h / w, 1])
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)
    ax.set_aspect("equal")
    ax.axis("off")
    return fig, ax


def layout(items, start, end, gap):
    """items: [(key, weight)]; returns key -> (a0, a1) over [start, end] with gaps."""
    total = sum(w for _, w in items)
    span = end - start - gap * (len(items) - 1)
    out, a = {}, start
    for k, w in items:
        d = span * w / total
        out[k] = (a, a + d)
        a += d + gap
    return out


# --------------------------------------------------------------------------------- figure 1
def fig_cards_bricks(cards, bricks, links, out, top_n, key="group"):
    """Ring segments by `key` (organism group or body part); the inner band shows the other one."""
    pub = {k: c for k, c in cards.items() if not c["restricted"]}
    other = "part" if key == "group" else "group"
    group_names = [g for g, _ in (GROUPS if key == "group" else BODY_PARTS)]
    gcols = GROUP_COL if key == "group" else PART_COL
    inner_names = [g for g, _ in (BODY_PARTS if key == "group" else GROUPS)]
    icols = PART_COL if key == "group" else GROUP_COL
    by_group = collections.defaultdict(list)
    for c in pub.values():
        by_group[c[key]].append(c)
    gitems = [(g, len(by_group[g])) for g in group_names if by_group[g]]
    pbricks = {k: b for k, b in bricks.items() if not b["restricted"]}
    # group -> brick flows (public cards only)
    flow = collections.Counter()
    for bname, cids in links.items():
        if bname not in pbricks:
            continue
        for cid in cids:
            if cid in pub:
                flow[(pub[cid][key], bname)] += 1
    nsrc = {b: sum(n for (g, bb), n in flow.items() if bb == b) for b in pbricks}
    fam_order = ["segment", "chain", "interface", "lock", "tendon", "antagonist", "actuator", "root", "hub", "tip",
                 "wrist", "mount"]
    border = sorted(pbricks, key=lambda b: (fam_order.index(pbricks[b]["family"])
                                           if pbricks[b]["family"] in fam_order else 99, b))
    G0, G1 = 0.0, 222.0
    B0, B1 = 232.0, 352.0
    gl = layout(gitems, G0, G1, 1.6)
    bl = layout([(b, max(nsrc[b], 1.6)) for b in border], B0, B1, 0.9)
    fig, ax = canvas(lim=1.5)
    R_RIB, R_IN1, R_TICK0, R_TICK1 = 0.735, 0.795, 0.82, 0.90
    # group arcs, the inner band of the other grouping, and card ticks
    for i, (g, n) in enumerate(gitems):
        a0, a1 = gl[g]
        col = gcols[group_names.index(g) % len(gcols)]
        arc(ax, a0, a1, R_IN1 + 0.004, R_TICK0 - 0.004, fc=col, ec="none")
        order = sorted(by_group[g], key=lambda c: (inner_names.index(c[other]), STATUSES.index(c["status"])))
        for j, c in enumerate(order):
            a = a0 + (a1 - a0) * (j + 0.5) / n
            ic = icols[inner_names.index(c[other]) % len(icols)]
            p, q = xy(a, R_RIB + 0.004), xy(a, R_IN1)
            ax.plot([p[0], q[0]], [p[1], q[1]], color=ic, lw=1.1, solid_capstyle="butt")
        for j, c in enumerate(order):
            a = a0 + (a1 - a0) * (j + 0.5) / n
            p, q = xy(a, R_TICK0), xy(a, R_TICK1)
            ax.plot([p[0], q[0]], [p[1], q[1]], color=STATUS_COL[c["status"]], lw=0.55, solid_capstyle="butt")
        # papers: unique references in the group, as an outer bar
        refs = {r for c in by_group[g] for r in c["refs"]}
        h = 0.06 * math.sqrt(len(refs) / 450)
        arc(ax, a0, a1, 0.915, 0.915 + h, fc=col, ec="none", alpha=0.4)
        radial_text(ax, (a0 + a1) / 2, 0.995, f"{g}  {n} / {len(refs)}", 18, THEME["fg"])
    # brick arcs
    for b in border:
        a0, a1 = bl[b]
        bb = pbricks[b]
        col = FAMILY_COL.get(bb["family"], "#8899aa")
        tmpl = bb["status"] == "template" or not bb["cad"]
        arc(ax, a0, a1, R_RIB + 0.004, R_TICK1, fc=col if not tmpl else THEME["bg"], ec=col, lw=2.5)
        mid = (a0 + a1) / 2
        mark = "● " if bb["archive"] else "○ "
        lab = f"{mark}{b}  {nsrc[b]}"
        radial_text(ax, mid, 0.93, lab, 17, col if nsrc[b] else THEME["muted"], weight="medium")
    # ribbons, top_n by width
    flows = sorted(flow.items(), key=lambda kv: -kv[1])
    shown, hidden = flows[:top_n], flows[top_n:]
    gcur = {g: gl[g][0] for g, _ in gitems}
    bcur = {b: bl[b][0] for b in border}
    gscale = {g: (gl[g][1] - gl[g][0]) / len(by_group[g]) for g, _ in gitems}
    bscale = {b: (bl[b][1] - bl[b][0]) / max(nsrc[b], 1.6) for b in border}
    # order ribbons so they do not cross needlessly: per group by brick angle, per brick by group angle
    shown_n = collections.Counter()
    for (g, _), n in shown:
        shown_n[g] += n
    for (g, b), n in sorted(shown, key=lambda kv: (gl[kv[0][0]][0], -bl[kv[0][1]][0])):
        # group side widened up to x6 so one card shows, never past the group's arc; see README
        w = n * min(gscale[g] * 6, (gl[g][1] - gl[g][0]) / shown_n[g])
        a0 = gcur[g]
        gcur[g] = a0 + w
        col = gcols[group_names.index(g) % len(gcols)]
        flow_b = bscale[b] * n
        ribbon(ax, a0, a0 + min(w, gl[g][1] - a0), bcur[b], bcur[b] + flow_b, R_RIB, fc=col, ec="none",
               alpha=0.55)
        bcur[b] += flow_b
    # centre text and legend
    nres_c = sum(c["restricted"] for c in cards.values())
    nres_b = sum(b["restricted"] for b in bricks.values())
    what = "organism groups" if key == "group" else "body parts"
    ax.text(-1.48, 1.46, f"Cards to bricks, by {what[:-1]}", ha="left", va="top", fontsize=34, color=THEME["fg"],
            weight="bold")
    ax.text(-1.48, 1.37, f"{len(pub)} cards in {len(gitems)} {what}, {len(pbricks)} bricks; "
            f"{len(shown)} of {len(flows)} links drawn (top {top_n} by cards)",
            ha="left", va="top", fontsize=20, color=THEME["muted"])
    ax.text(-1.48, 1.31, "Segment label: cards / unique papers they cite", ha="left", va="top", fontsize=18,
            color=THEME["muted"])
    handles = [Line2D([], [], color=STATUS_COL[s], lw=6, label=f"card {s}") for s in STATUSES]
    handles += [Patch(fc=FAMILY_COL["segment"], ec=FAMILY_COL["segment"], label="brick with a CAD template"),
                Patch(fc=THEME["bg"], ec=FAMILY_COL["segment"], lw=2.5, label="brick without template (status "
                      "template or cad null)"),
                Line2D([], [], marker="o", ls="", color=THEME["fg"], ms=12, label="● per-brick archive, "
                       "○ none"),
                Patch(fc=gcols[0], alpha=0.55, label="outer bar: unique papers per segment (sqrt)")]
    ihandles = [Patch(fc=icols[i % len(icols)], label=n) for i, n in enumerate(inner_names)
                if any(c[other] == n for c in pub.values())]
    ileg = ax.legend(handles=ihandles, loc="upper left", bbox_to_anchor=(-1.5, 1.27), bbox_transform=ax.transData, fontsize=15, frameon=False,
                     labelcolor=THEME["fg"], title=f"inner band: {'body part' if key == 'group' else 'organism group'}",
                     title_fontsize=16)
    ileg.get_title().set_color(THEME["fg"])
    ax.add_artist(ileg)
    leg = ax.legend(handles=handles, loc="lower left", bbox_to_anchor=(-1.5, -1.5), bbox_transform=ax.transData, fontsize=16, frameon=False,
                    labelcolor=THEME["fg"], ncol=1)
    leg.set_zorder(5)
    ax.text(1.48, -1.48, f"Left out: {nres_c} restricted cards and {nres_b} restricted brick(s).\n"
            "Ribbon width: number of cards of the segment that source the brick\n"
            "(segment side widened up to x6 so one card shows; brick side to scale).\n"
            "Number after a brick: its source cards. Bricks ordered by family.",
            ha="right", va="bottom", fontsize=16, color=THEME["muted"], linespacing=1.4)
    fname = "chord-cards-bricks.png" if key == "group" else "chord-cards-bricks-bodypart.png"
    fig.savefig(os.path.join(out, fname), facecolor=THEME["bg"])
    plt.close(fig)
    return {"groups": {g: {"cards": len(by_group[g]),
                           "status": dict(collections.Counter(c["status"] for c in by_group[g])),
                           "papers": len({r for c in by_group[g] for r in c["refs"]})} for g, _ in gitems},
            "bricks": {b: {"family": pbricks[b]["family"], "status": pbricks[b]["status"],
                           "source_cards_public": nsrc[b], "archive": pbricks[b]["archive"],
                           "template": bool(pbricks[b]["cad"]) and pbricks[b]["status"] != "template"}
                       for b in border},
            "links_total": len(flows), "links_drawn": len(shown),
            "links_hidden": [f"{g} -> {b} ({n})" for (g, b), n in hidden],
            "restricted_cards": nres_c, "restricted_bricks": nres_b}


# --------------------------------------------------------------------------------- figure 2
def brick_task_affinity(cards, links):
    aff = {}
    for b, cids in links.items():
        c = collections.Counter()
        for cid in cids:
            if cid in cards and not cards[cid]["restricted"]:
                for t in cards[cid]["tags"]:
                    if t in TAG_TASK:
                        c[TAG_TASK[t]] += 1
        aff[b] = c
    return aff


def fig_bricks_designs(cards, bricks, links, designs, sims, out):
    used = collections.Counter()
    for d in designs.values():
        for b, n in d["bricks"].items():
            used[b] += n
    pbricks = [b for b in sorted(bricks) if not bricks[b]["restricted"]]
    hidden_designs = [d for d in designs.values() if any(bricks.get(b, {}).get("restricted") for b in d["bricks"])]
    dlist = [d for d in designs.values() if d not in hidden_designs]
    dlist.sort(key=lambda d: (d["agent"], d["id"]))
    aff = brick_task_affinity(cards, links)
    fig, ax = canvas(lim=1.5)
    R = 0.80
    B0, B1 = 190.0, 350.0
    used_b = [b for b in pbricks if used[b]]
    unused_b = [b for b in pbricks if not used[b]]
    border = used_b + unused_b
    bl = layout([(b, 2.0 if used[b] else 1.0) for b in border], B0, B1, 0.7)
    D0, D1 = 10.0, 100.0
    dl = layout([(d["id"], 1) for d in dlist], D0, D1, 3.0)
    T0, T1 = 110.0, 180.0
    tl = layout([(t, 1) for t, _, _ in TASK_FAMILIES], T0, T1, 3.0)
    # brick arcs with the task-affinity ring
    for b in border:
        a0, a1 = bl[b]
        bb = bricks[b]
        col = FAMILY_COL.get(bb["family"], "#8899aa")
        tmpl = bb["status"] == "template" or not bb["cad"]
        arc(ax, a0, a1, R, R + 0.07, fc=col if not tmpl else THEME["bg"], ec=col, lw=2.0,
            alpha=1.0 if used[b] else 0.45)
        c = aff.get(b, collections.Counter())
        tot = sum(c.values())
        r = R + 0.085
        if tot:
            for t, _, tc in TASK_FAMILIES:
                h = 0.09 * c[t] / tot
                arc(ax, a0, a1, r, r + h, fc=tc, ec="none")
                r += h
        else:
            arc(ax, a0, a1, r, r + 0.09, fc="none", ec=THEME["muted"], lw=0.8, ls=":")
        mark = "● " if bb["archive"] else "○ "
        radial_text(ax, (a0 + a1) / 2, R + 0.20, f"{mark}{b}" + (f"  x{used[b]}" if used[b] else ""), 17,
                    col if used[b] else THEME["muted"], weight="medium" if used[b] else "normal")
    # design arcs
    agent_col = {"human": "#f3efe6", "blind": "#e0a43a", "team": "#4caf50", "map_elites": "#c07cf0"}
    for d in dlist:
        a0, a1 = dl[d["id"]]
        col = agent_col.get(d["agent"], "#cccccc")
        arc(ax, a0, a1, R, R + 0.07, fc=col, ec="none")
        sim = " sim" if d["id"] in sims else ""
        radial_text(ax, (a0 + a1) / 2, R + 0.10, f"{d['id']}{sim}", 18, col, weight="bold")
    table = ["design        agent   bricks  file"]
    for d in dlist:
        name = d["paths"][0] if not d["paths"][0].startswith("scratchpad/circular/designs/") else \
            "build/" + os.path.basename(d["paths"][0])[:-5] + "/design.json"
        table.append(f"{d['id']}  {d['agent']:<6}  {sum(d['bricks'].values()):>4}    {name}")
    ax.text(0.40, 1.48, "\n".join(table), ha="left", va="top", fontsize=15, color=THEME["muted"],
            family="monospace", linespacing=1.45)
    # task arcs
    for t, label, tc in TASK_FAMILIES:
        a0, a1 = tl[t]
        arc(ax, a0, a1, R, R + 0.07, fc=tc, ec="none")
        tangent_text(ax, (a0 + a1) / 2, R + 0.12, label, 19, tc, weight="bold")
    # brick -> design ribbons: width = instances of the brick in the design (sqrt)
    tot_in_d = {d["id"]: sum(math.sqrt(n) for n in d["bricks"].values()) for d in dlist}
    bout = {b: sum(math.sqrt(d["bricks"].get(b, 0)) for d in dlist) for b in border}
    bcur = {b: bl[b][0] for b in border}
    dcur = {d["id"]: dl[d["id"]][0] for d in dlist}
    dspan = {d["id"]: (dl[d["id"]][1] - dl[d["id"]][0]) * 0.62 for d in dlist}
    nrib = 0
    for b in border:
        for d in sorted(dlist, key=lambda d: -dl[d["id"]][0]):
            n = d["bricks"].get(b, 0)
            if not n:
                continue
            wb = (bl[b][1] - bl[b][0]) * math.sqrt(n) / bout[b]
            wd = dspan[d["id"]] * math.sqrt(n) / tot_in_d[d["id"]]
            col = FAMILY_COL.get(bricks[b]["family"], "#8899aa")
            ribbon(ax, bcur[b], bcur[b] + wb, dcur[d["id"]], dcur[d["id"]] + wd, R, fc=col, ec="none", alpha=0.42)
            bcur[b] += wb
            dcur[d["id"]] += wd
            nrib += 1
    # design -> task ribbons from simulated protocol runs: width = trials, colour = task family
    tcur = {t: tl[t][0] for t, _, _ in TASK_FAMILIES}
    fam_of = {"S": "surface", "I": "instrument", "M": "media"}
    sim_rows = []
    total_trials = sum(n for s in sims.values() for n, _ in s["tasks"].values()) or 1
    for d in dlist:
        if d["id"] not in sims:
            continue
        per = collections.defaultdict(lambda: [0, []])
        for task, (n, q) in sims[d["id"]]["tasks"].items():
            per[fam_of[task[0]]][0] += n
            per[fam_of[task[0]]][1].append(q)
        a = dl[d["id"]][0] + dspan[d["id"]] + 0.4
        for t, (n, qs) in per.items():
            w = (dl[d["id"]][1] - a) * n / sum(v[0] for v in per.values())
            wt = (tl[t][1] - tl[t][0]) * 0.9 * n / total_trials
            tc = {k: c for k, _, c in TASK_FAMILIES}[t]
            q = float(np.mean(qs))
            ribbon(ax, a, a + w, tcur[t], tcur[t] + wt, R, fc=tc, ec="none", alpha=0.25 + 0.6 * q)
            sim_rows.append((d["id"], t, n, round(q, 3)))
            a += w
            tcur[t] += wt
    ax.text(-1.48, 1.46, "Bricks to designs to tasks", ha="left", va="top", fontsize=34, color=THEME["fg"],
            weight="bold")
    ax.text(-1.48, 1.37, f"{len(dlist)} designs, {len(used_b)} of {len(pbricks)} bricks used; "
            "x n = instances over all designs", ha="left", va="top", fontsize=20, color=THEME["muted"])
    ax.text(1.48, -1.48, "Brick to design ribbons: width = sqrt(instances of the brick in the design).\n"
            "Design to task ribbons: simulated protocol trials (experiments/sim/*/protocol-*.json),\n"
            "opacity = mean quality. Only surface trials exist so far.\n"
            "Outer ring on a brick: share of its source cards' tags per task family\n"
            "(wipe/scrape/clean/conform -> surface; brush/lock/stiffen/reach -> instrument;\n"
            "grasp/wrap/capture/adhere -> media); dotted = no source cards.\n"
            f"Left out: {sum(bricks[b]['restricted'] for b in bricks)} restricted brick, "
            f"{len(hidden_designs)} designs using it.",
            ha="right", va="bottom", fontsize=16, color=THEME["muted"], linespacing=1.4)
    handles = [Patch(fc=c, label=f"design by {a}") for a, c in agent_col.items()
               if any(d["agent"] == a for d in dlist)]
    handles += [Patch(fc=FAMILY_COL["segment"], label="brick (colour by family); faded = unused"),
                Patch(fc=THEME["bg"], ec=FAMILY_COL["segment"], lw=2, label="brick without template"),
                Line2D([], [], ls="", marker="o", color=THEME["fg"], label="● per-brick archive, ○ none")]
    ax.legend(handles=handles, loc="upper left", bbox_to_anchor=(-1.5, 1.3), bbox_transform=ax.transData,
              fontsize=16, frameon=False, labelcolor=THEME["fg"])
    fig.savefig(os.path.join(out, "chord-bricks-designs-tasks.png"), facecolor=THEME["bg"])
    plt.close(fig)
    return {"designs": {d["id"]: {"agent": d["agent"], "paths": d["paths"], "bricks": d["bricks"],
                                  "simulated": d["id"] in sims} for d in dlist},
            "designs_hidden_restricted": len(hidden_designs), "brick_design_ribbons": nrib,
            "bricks_used": used_b, "bricks_unused": unused_b, "sim": sim_rows,
            "brick_task_affinity": {b: dict(aff.get(b, {})) for b in border}}


# --------------------------------------------------------------------------------- figure 3
def fig_gaps(cards, bricks, links, found, out):
    """Both directions of biomimicry: biology with cards but no brick (left), bricks with few cards (right)."""
    pub = {k: c for k, c in cards.items() if not c["restricted"]}
    pbricks = {k: b for k, b in bricks.items() if not b["restricted"]}
    card_bricks = collections.defaultdict(set)
    for b, cids in links.items():
        if b in pbricks:
            for cid in cids:
                if cid in pub:
                    card_bricks[cid].add(b)
    dropped = collections.Counter(cls for cid, cls, ok in found if not ok)
    # left: mechanism classes
    rows = []
    for k in sorted({c["cls"] for c in pub.values()}):
        cs = [c for c in pub.values() if c["cls"] == k]
        src = [c for c in cs if card_bricks.get(c["id"])]
        st = collections.Counter(c["status"] for c in cs)
        bs = collections.Counter(b for c in cs for b in card_bricks.get(c["id"], ()))
        rows.append({"class": k, "cards": len(cs), "sourcing": len(src), "dropped": dropped[k],
                     "papers": len({r for c in cs for r in c["refs"]}), "status": dict(st), "bricks": dict(bs)})
    rows.sort(key=lambda r: -r["cards"])
    # organism groups, for the text list
    grows = []
    for g, _ in GROUPS:
        cs = [c for c in pub.values() if c["group"] == g]
        if cs:
            grows.append({"group": g, "cards": len(cs),
                          "sourcing": sum(bool(card_bricks.get(c["id"])) for c in cs),
                          "bricks": sorted({b for c in cs for b in card_bricks.get(c["id"], ())})})
    # right: bricks
    brows = []
    for b, bb in pbricks.items():
        cs = [pub[c] for c in links.get(b, ()) if c in pub]
        brows.append({"brick": b, "family": bb["family"], "cards": len(cs),
                      "papers": len({r for c in cs for r in c["refs"]}),
                      "template": bool(bb["cad"]) and bb["status"] != "template", "bench": bb["archive"],
                      "status": bb["status"]})
    brows.sort(key=lambda r: (-r["cards"], r["brick"]))
    W = 3600
    fig = plt.figure(figsize=(W / DPI, PX / DPI), dpi=DPI)
    fig.patch.set_facecolor(THEME["bg"])
    ax = fig.add_axes([0, 0, PX / W, 1])
    lim = 1.62
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)
    ax.set_aspect("equal")
    ax.axis("off")
    R0, RMAX = 0.26, 0.98
    vmax = max(r["cards"] for r in rows)

    def rad(v):
        return R0 + (RMAX - R0) * math.sqrt(v / vmax)
    for gv in (1, 5, 20, 50, 100, 200):
        if gv <= vmax:
            ax.add_patch(plt.Circle((0, 0), rad(gv), fill=False, ec="#2a2a2a", lw=1.4, zorder=0))
            ax.text(0, rad(gv) + 0.004, str(gv), fontsize=14, color=THEME["muted"], ha="center", va="bottom")
            ax.text(0, -rad(gv) - 0.004, str(gv), fontsize=14, color=THEME["muted"], ha="center", va="top")
    BIO, BIO_DIM, ENG, RED, AMBER = "#e8a15c", "#5a4632", "#5b8def", "#ff6b6b", "#e0a43a"
    gtop, gbot = 22.0, 6.0
    # left half: classes, from the top going counter-clockwise
    lstep = (180 - gtop - gbot) / len(rows)
    for i, r in enumerate(rows):
        a1 = 360 - gtop - i * lstep
        a0 = a1 - lstep * 0.78
        mid = (a0 + a1) / 2
        arc(ax, a0, a1, R0, rad(r["cards"]), fc=BIO_DIM, ec="none")
        if r["sourcing"]:
            arc(ax, a0, a1, R0, rad(r["sourcing"]), fc=BIO, ec="none")
        none = r["sourcing"] == 0
        radial_text(ax, mid, rad(r["cards"]) + 0.02,
                    f"{CLASS_SHORT.get(r['class'], r['class'])}  {r['sourcing']} / {r['cards']}", 17,
                    RED if none else THEME["fg"], weight="bold" if none else "normal")
    # right half: bricks, from the top going clockwise
    rstep = (180 - gtop - gbot) / len(brows)
    r_lab = rad(max(r["cards"] for r in brows)) + 0.03
    for i, r in enumerate(brows):
        a0 = gtop + i * rstep
        a1 = a0 + rstep * 0.78
        mid = (a0 + a1) / 2
        col = RED if r["cards"] == 0 else AMBER if r["cards"] <= 2 else ENG
        if r["cards"]:
            arc(ax, a0, a1, R0, rad(r["cards"]), fc=col if r["template"] else THEME["bg"], ec=col, lw=2.0)
        else:
            arc(ax, a0, a1, R0, R0 + 0.012, fc=RED, ec="none")
        mark = "●" if r["bench"] else "○"
        radial_text(ax, mid, r_lab,
                    f"{mark} {r['brick']}  {r['cards']} / {r['papers']}", 17,
                    RED if r["cards"] == 0 else THEME["fg"], weight="bold" if r["cards"] == 0 else "normal")
    ax.plot([0, 0], [-R0 + 0.02, R0 - 0.02], color="#2a2a2a", lw=1.4)
    ax.text(-0.04, 0.0, "biology\n→ brick", ha="right", va="center", fontsize=20, color=BIO, weight="bold",
            linespacing=1.3)
    ax.text(0.04, 0.0, "brick\n← biology", ha="left", va="center", fontsize=20, color=ENG, weight="bold",
            linespacing=1.3)
    n_nobrick = sum(r["sourcing"] == 0 for r in rows)
    n_zero = sum(r["cards"] == 0 for r in brows)
    n_few = sum(1 <= r["cards"] <= 2 for r in brows)
    ax.text(-1.60, 1.60, "Coverage in both directions", ha="left", va="top", fontsize=34, color=THEME["fg"],
            weight="bold")
    handles = [Patch(fc=BIO, label="cards that source a brick"), Patch(fc=BIO_DIM, label="other verified cards"),
               Patch(fc=ENG, label="brick, 3 or more source cards"),
               Patch(fc=AMBER, label="brick, 1 or 2 source cards"), Patch(fc=RED, label="brick, no source card"),
               Patch(fc=THEME["bg"], ec=ENG, lw=2, label="hollow: brick without a CAD template"),
               Line2D([], [], ls="", marker="o", color=THEME["fg"], ms=12,
                      label="● per-brick archive (bench), ○ none")]
    ax.legend(handles=handles, loc="lower left", bbox_to_anchor=(-1.62, -1.62), bbox_transform=ax.transData,
              fontsize=16, frameon=False, labelcolor=THEME["fg"])
    nres_c = sum(c["restricted"] for c in cards.values())
    nres_b = sum(b["restricted"] for b in bricks.values())
    ax.text(1.60, -1.60, "Radial axis: cards, square-root scale, shared by both halves.\n"
            f"Verified cards only ({len(pub)}); {sum(dropped.values())} cards dropped at verification not shown.\n"
            f"Left out: {nres_c} restricted cards, {nres_b} restricted brick.\n"
            "Card-to-brick links: brick sources plus promote and merge decisions.",
            ha="right", va="bottom", fontsize=16, color=THEME["muted"], linespacing=1.4)
    # text panel
    tx = fig.add_axes([PX / W + 0.005, 0.03, 1 - PX / W - 0.015, 0.94])
    tx.axis("off")
    lines = [((f"Left half: {len(rows)} scouting classes, cards that source a brick / all cards; {n_nobrick} classes "
              "source no brick."), 18, THEME["muted"], "normal"),
             ((f"Right half: {len(brows)} bricks, source cards / unique papers they cite; {n_zero} bricks have no "
              f"source card, {n_few} have one or two."), 18, THEME["muted"], "normal"),
             ("", 12, THEME["fg"], "normal"),
             ("Gaps, biology side", 24, BIO, "bold")]
    for r in rows:
        if r["sourcing"] == 0:
            lines.append((f"{r['class']}: {r['cards']} cards, {r['papers']} papers, no brick", 18, THEME["fg"],
                          "normal"))
    lines.append(("Organism groups with at most two sourcing cards:", 18, THEME["muted"], "normal"))
    for g in grows:
        if g["sourcing"] <= 2:
            lines.append((f"{g['group']}: {g['sourcing']} of {g['cards']} cards"
                          + (f" ({', '.join(g['bricks'])})" if g["bricks"] else ""), 18, THEME["fg"], "normal"))
    lines.append(("", 12, THEME["fg"], "normal"))
    lines.append(("Gaps, engineering side", 24, ENG, "bold"))
    zero = [r["brick"] for r in brows if r["cards"] == 0]
    few = [f"{r['brick']} ({r['cards']})" for r in brows if 1 <= r["cards"] <= 2]
    lines.append((f"No source card ({len(zero)}): " + ", ".join(zero), 18, THEME["fg"], "normal"))
    lines.append((f"One or two ({len(few)}): " + ", ".join(few), 18, THEME["fg"], "normal"))
    tpl = [r["brick"] for r in brows if not r["template"]]
    bench = [r["brick"] for r in brows if not r["bench"]]
    lines.append((f"No CAD template ({len(tpl)}): " + ", ".join(tpl), 18, THEME["fg"], "normal"))
    lines.append((f"No per-brick archive ({len(bench)}): " + ", ".join(bench), 18, THEME["fg"], "normal"))
    undecided = sum(c["status"] == "verified" for c in pub.values())
    lines.append(("", 12, THEME["fg"], "normal"))
    lines.append((f"Verified cards still without a decision: {undecided} of {len(pub)}", 18, THEME["muted"],
                  "normal"))
    y = 0.99
    for s, size, col, wt in lines:
        for part in textwrap.wrap(s, 50, subsequent_indent="   ") or [""]:
            tx.text(0, y, part, fontsize=size, color=col, weight=wt, va="top", transform=tx.transAxes)
            y -= size * 1.55 / 72 * DPI / (0.94 * PX)
    fig.savefig(os.path.join(out, "gaps.png"), facecolor=THEME["bg"])
    plt.close(fig)
    return {"classes": rows, "organism_groups": grows, "bricks": brows, "classes_without_brick": n_nobrick,
            "bricks_no_source": zero, "bricks_one_or_two": few, "bricks_no_template": tpl,
            "bricks_no_archive": bench, "verified_undecided": undecided}


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", default="scratchpad/circular")
    ap.add_argument("--designs", action="append", default=[], help="extra design.json globs")
    ap.add_argument("--top", type=int, default=45, help="ribbons drawn in the cards-to-bricks figure")
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)
    cards, bricks, links, _decisions, found, designs, sims, decision_only = load(args.designs)
    nums = {"cards_total": len(cards),
            "cards_status": dict(collections.Counter(c["status"] for c in cards.values())),
            "cards_by_batch": dict(collections.Counter(c["batch"] for c in cards.values())),
            "decision_only_links": decision_only}
    nums["fig1"] = fig_cards_bricks(cards, bricks, links, args.out, args.top)
    nums["fig1_bodypart"] = fig_cards_bricks(cards, bricks, links, args.out, args.top, key="part")
    nums["fig2"] = fig_bricks_designs(cards, bricks, links, designs, sims, args.out)
    nums["fig3"] = fig_gaps(cards, bricks, links, found, args.out)
    with open(os.path.join(args.out, "numbers.json"), "w", encoding="utf-8") as fh:
        json.dump(nums, fh, indent=1, default=str)
    print(json.dumps({k: nums[k] for k in ("cards_total", "cards_status", "cards_by_batch")}))


if __name__ == "__main__":
    main()
