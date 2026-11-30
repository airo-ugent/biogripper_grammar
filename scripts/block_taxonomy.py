"""Group the level-1 cards of `grammar/blocks/index.yaml` by organism group.

    uv run python scripts/block_taxonomy.py [--out docs/kit/taxonomy.md] [--png <file>] [--unmatched]

The `organism` field is free text, so the grouping is a keyword match (`GROUPS`): the group whose
keyword appears earliest in the text wins; generic plant words (`FALLBACK`) count only when
no other group matches. Cards whose organism starts with "none", "no" or "not
biological" are engineered. Text no keyword matches lands in "Unclassified"; extend `GROUPS`.
"""

import argparse
import collections
import re

import yaml

GROUPS = [
    ("Mammals: humans", "Chordata, Mammalia", r"homo sapiens|human|\bhomo\b"),
    ("Mammals: other primates", "Chordata, Mammalia", r"primat|ateles|cebus|atelidae|daubentonia|macaca|\bpan\b|gorilla|pongo|hylobat|lemur|monkey|gibbon|chimpanz|tarsi|loris|aye-aye|callithrix|saimiri|alouatta|brachyteles|lagothrix|orangutan"),
    ("Mammals: elephants", "Chordata, Mammalia", r"loxodonta|elephas|elephant|proboscid"),
    ("Mammals: other", "Chordata, Mammalia", r"mammal|phyllostom|\bbats\b|quadruped|felis|felid|\bcat\b|canis|\bdog\b|\bbos\b|cattle|dasypus|armadillo|pholidota|pangolin|manis|giraffa|balaen|whale|cetace|dolphin|rodent|rattus|\bmus\b|mouse|\brat\b|squirrel|sciur|\bbat\b|chiropter|equus|horse|\bsus\b|\bpig\b|ovis|sheep|capra|goat|kangaroo|macropus|marsupial|opossum|didelph|sloth|bradypus|enhydra|lontra|choloepus|anteater|myrmecophag|tamandua|kinkajou|potos|otter|seal\b|phoc|walrus|odoben|manatee|sirenia|trichechus|mole\b|talpa|hedgehog|erinace|porcupine(?!fish)|beaver|castor|camel|ursus|\bbear\b|panda|ailur|tapir|rhino|hippopot|deer|cervid|antelope|bovid|ungulate|platypus|ornithorhynch|echidna|tachygloss|rabbit|lepus|leporid|binturong|coati|procyon|raccoon|mustel|lion|panthera|tiger|cheetah|acinonyx|carnivora|aardvark|hyrax|shrew|sorex|pig-tailed|harvest mouse|micromys"),
    ("Birds", "Chordata, Aves", r"\baves\b|bird|phoeniculus|woodhoopoe|ibis|spoonbill|platalea|nymphicus|cockatiel|eolophus|galah|charadri|plover|remiz|hirundo|swallow|ploceus|trochilid|anas\b|anatid|picid|woodpecker|struthio|ostrich|columba|pigeon|passer|parrot|psittac|owl\b|strig|tyto|falco|eagle|accipit|hawk|vulture|gyps|penguin|sphenisc|calidris|scolopac|duck|goose|anser|swan|cygnus|gallus|chicken|hummingbird|weaver|finch|carpodacus|corvus|corvid|crow\b|heron|flamingo|phoenicopter|pelican|toucan|kingfisher|alcedo|swift\b|apodid|raptor|osprey|pandion|feather|cormorant|woodcock|shorebird|kiwi|apteryx|crossbill|loxia"),
    ("Reptiles: snakes", "Chordata, Reptilia", r"serpentes|snake|python|\bboa\b|viper|colubr|crotal|elapid"),
    ("Reptiles: geckos", "Chordata, Reptilia", r"gekk|gecko"),
    ("Reptiles: chameleons", "Chordata, Reptilia", r"chamaele|chameleon|furcifer|bradypodion|trioceros"),
    ("Reptiles: other", "Chordata, Reptilia", r"reptil|tanystropheus|archosaur|anolis|lizard|testudin|turtle|tortoise|crocod|alligator|squamat|iguana|skink|scinc|varan|eunotosaurus|dinosaur|pterosaur|agam|lacert"),
    ("Amphibians", "Chordata, Amphibia", r"amphibia|litoria|tree frog|\bfrogs?\b|staurois|\banura\b|hyla|hylid|rana\b|ranid|toad|bufo|salamand|urodel|caudata|newt|caecilian|xenopus|plethodont"),
    ("Fishes", "Chordata, fishes", r"actinopteryg|fish|gadus|loach|gastromyzon|anchovy|engrau|selachimorph|shark|hippocampus|seahorse|syngnath|pipefish|ostracioid|monacanthid|mobulid|echeneid|remora|\bray\b|batoid|elasmobranch|teleost|lamprey|petromyzon|hagfish|myxin|\beel\b|anguill|clingfish|gobies|gobiid|goby|lumpsucker|cyprin|salmon|tuna|thunnus|scombr|lepidotrich|polypterus|\bgar\b|lepisoste|sturgeon|tetraodon|puffer|chondrichth|coelacanth|catfish|silurif|loricari|cichlid|zebrafish|danio|carp\b|mudskipper|periophthalm|moray|muraen|wrasse|labrid|bichir|arapaima|suckermouth|pleco"),
    ("Vertebrates (general)", "Chordata", r"vertebrat|tetrapod|spinal column|spine-inspired|\bbone\b|skelet"),
    ("Cephalopods", "Mollusca, Cephalopoda", r"octop|cephalopod|squid|cuttlefish|sepia|loligo|doryteuthis|nautilus|ammonite|decapodiform|teuthid|dosidicus"),
    ("Molluscs: other", "Mollusca", r"mollus|nudibranch|vermet|gastropod|snail|slug|polyplacophor|chiton|acanthopleura|rhyssoplax|cellana|limpet|patella|megathura|bivalv|mussel|mytilus|clam|scallop|pecten|oyster|abalone|haliotis|radula|nacre|aplysia|razor clam|\bensis\b|shipworm|teredo|cryptochiton|conch|cowrie|helix\b|lymnaea|byssus"),
    ("Insects", "Arthropoda, Insecta", r"insect|notodontid|maniola|nymphalid|apoidea|\bbees\b|coreus|shieldbug|sawyer|cerambyc|apis\b|honeybee|\bbee\b|lepidopter|coccinell|chrysomel|coleopter|beetle|carausius|mecynorhina|dermapter|earwig|harmonia|atta\b|formic|\bant\b|\bants\b|pachnoda|caterpillar|elaterid|ischnura|mantis|manduca|gastrophysa|oecophylla|phasmat|stick insect|hymenopter|wasp|odonat|dragonfl|damselfl|drosophila|\bfly\b|flies|dipter|culicid|mosquito|hippoboscid|geometrid|camponotus|cockroach|blattod|periplaneta|locust|grasshopper|orthopter|cricket|gryll|cicada|hemipter|aphid|\bbug\b|moth\b|butterfl|bombyx|silkworm|termite|isopter|flea|siphonapter|louse|lice|phthirapter|echinophthirius|weevil|curculion|scarab|maggot|thysanopter|thrips|neuropter|lacewing|trichopter|caddis|plecopter|ephemeropter|mayfl|bumblebee|bombus|hornet|vespa|katydid|tettigon|froghopper|planthopper|issus|leafhopper|treehopper|springtail|collembol|proleg|ovipositor|parasitoid|diachasmimorpha|tabanid|calliphor|musca|stag beetle|lucan|dynast|rhinoceros beetle|tenebrio|silverfish|bristletail|mantophasm|embiopter|webspinner|strepsipter|sawfl"),
    ("Arachnids", "Arthropoda, Arachnida", r"arachn|oribatid|\bmites\b|spider|aranea|salticid|scorpion|\bmite\b|\btick\b|acari|opilion|harvestm|solifug|theraphos|tarantula|cupiennius|pseudoscorp|amblypyg|uropyg"),
    ("Crustaceans", "Arthropoda, Crustacea", r"crustace|homarus|lobster|crab\b|crabs|necora|brachyur|shrimp|stomatopod|mantis shrimp|odontodactyl|barnacle|cirriped|isopod|woodlouse|armadillid|amphipod|krill|copepod|crayfish|decapoda|birgus|coconut crab|uca\b|fiddler|alpheus|pistol|daphnia|hermit"),
    ("Arthropods: other", "Arthropoda", r"arthropod|myriapod|centiped|milliped|chilopod|diplopod|trilobit|limulus|horseshoe crab|xiphosur|onychophor|velvet worm|tardigrad|exoskelet"),
    ("Echinoderms", "Echinodermata", r"echinoderm|sand dollar|scaphechinus|ophiuroid|brittle|holothur|sea cucumber|cucumaria|echinoid|urchin|paracentrotus|asterias|asteroid|starfish|sea star|crinoid|feather star|tube f|aristotle"),
    ("Annelids and other worms", "Annelida and others", r"annelid|lumbric|earthworm|oligochaet|polychaet|leech|hirud|nereis|worm|nematod|caenorhabd|nemert|platyhelminth|flatworm|planari|tapeworm|cestod|acanthocephal|sipuncul|priapul|chaetognath|peristal"),
    ("Cnidarians, sponges and other invertebrates", "Cnidaria, Porifera and others", r"cnidari|actiniari|anemone|jellyfish|medusa|\bhydra\b|coral|nematocyst|porifer|sponge|euplectella|ctenophor|comb jell|bryozo|brachiopod|tunicat|ascidian|rotifer|siphonophor|invertebrat|hydrostat"),
    ("Plants: carnivorous", "Plantae", r"dionaea|flytrap|utricularia|bladderwort|aldrovanda|drosera|sundew|nepenthes|pitcher plant|carnivorous|sarracenia|pinguicula|genlisea|cephalotus"),
    ("Plants: climbers, hooks and burrs", "Plantae", r"arctium|burdock|\bburr?\b|galium|cleavers|passiflora|climbing|twining|hedera|\bivy\b|tendril|phaseolus|\bvine\b|liana|cucurbit|bryonia|parthenocissus|creeper|ipomoea|convolvul|hop\b|humulus|wisteria|rattan|calamus|grapevine|vitis|clematis|cuscuta|dodder|uncaria|\bhook"),
    ("Plants: other", "Plantae", r"\bplants?\b|plantae|herbaceous|yucca|pollen|ambrosia|diaspore|mimosa|pinus|pine\b(?! sawyer)|wheat|awn|erodium|pelargonium|bamboo(?! shark)|poace|orchid|strelitzia|lilium|fern|moss|bryophyt|alga|kelp|cactus|cactac|succulent|palm\b|arecac|fabac|legum|xylem|phloem|stoma|pulvin|ficus|banyan|hornbeam|carpinus|fagus|beech|quercus|oak\b|acer\b|maple|samara|dandelion|taraxacum|pappus|impatiens|cardamine|ecballium|oxalis|rosa\b|lotus|nelumbo|salvinia|equisetum|horsetail|selaginella|ginkgo|cycad|conifer|angiosperm|monocot|dicot|arabidopsis|helianthus|sunflower|tulip|iris\b|delosperma|ice plant|banksia|hakea|bauhinia|morning glory|touch-me-not|squirting|venus|sphagnum|diatom|phytoplank|botan"),
    ("Fungi, bacteria and other microbes", "Fungi, Bacteria, protists", r"fung|mushroom|mycel|hypha|yeast|bacteri|flagell|\bcili|protist|protozo|amoeb|paramec|vorticell|virus|bacteriophag|slime mo|physarum|euglen|kinesin|myosin|actin\b|microtubul|\bcell\b|cytoskelet|\bdna\b|protein|\bspores?\b"),
]
FALLBACK = ("Plants: other", re.compile(r"\btrees?\b(?! frog)|\bleaf\b|leaves|flower|seed|\bcone\b|\bwood\b|\bstems?\b|\broots?\b|grass|\bpods?\b|fruit|petal|\bbuds?\b|\bbark\b|thorn|prickle|trichome", re.IGNORECASE))
# where each group hangs in the tree: kingdom, phylum, class (the group itself is the leaf)
PATHS = {
    "Mammals: humans": ("Animals", "Chordates", "Mammals"),
    "Mammals: other primates": ("Animals", "Chordates", "Mammals"),
    "Mammals: elephants": ("Animals", "Chordates", "Mammals"),
    "Mammals: other": ("Animals", "Chordates", "Mammals"),
    "Birds": ("Animals", "Chordates"),
    "Reptiles: snakes": ("Animals", "Chordates", "Reptiles"),
    "Reptiles: geckos": ("Animals", "Chordates", "Reptiles"),
    "Reptiles: chameleons": ("Animals", "Chordates", "Reptiles"),
    "Reptiles: other": ("Animals", "Chordates", "Reptiles"),
    "Amphibians": ("Animals", "Chordates"),
    "Fishes": ("Animals", "Chordates"),
    "Vertebrates (general)": ("Animals", "Chordates"),
    "Cephalopods": ("Animals", "Molluscs"),
    "Molluscs: other": ("Animals", "Molluscs"),
    "Insects": ("Animals", "Arthropods"),
    "Arachnids": ("Animals", "Arthropods"),
    "Crustaceans": ("Animals", "Arthropods"),
    "Arthropods: other": ("Animals", "Arthropods"),
    "Echinoderms": ("Animals",),
    "Annelids and other worms": ("Animals",),
    "Cnidarians, sponges and other invertebrates": ("Animals",),
    "Plants: carnivorous": ("Plants",),
    "Plants: climbers, hooks and burrs": ("Plants",),
    "Plants: other": ("Plants",),
    "Fungi, bacteria and other microbes": (),
    "Unclassified": (),
    "Engineered (no organism)": (),
}


def leaf_label(name):
    """The group's name without the parent it already hangs under."""
    return name.split(": ", 1)[1] if ": " in name and PATHS.get(name) else name


def tree(groups):
    """Nested dict: {"n": cards, "used": cards cited by a brick, "kids": {label: node}, "group": name or None}."""
    root = {"n": 0, "used": 0, "kids": {}, "group": None}
    for name in order(groups):
        cs = groups[name]
        used = sum(1 for c in cs if c.get("status") in ("promoted", "merged"))
        node = root
        node["n"] += len(cs)
        node["used"] += used
        for part in (*PATHS[name], leaf_label(name)):
            node = node["kids"].setdefault(part, {"n": 0, "used": 0, "kids": {}, "group": None})
            node["n"] += len(cs)
            node["used"] += used
        node["group"] = name
    return root


def tree_lines(node, depth=0):
    out = []
    for label, kid in node["kids"].items():
        text = f"[{label}](#{anchor(kid['group'])})" if kid["group"] else f"**{label}**"
        out.append(f"{'  ' * depth}- {text}: {kid['n']} cards, {kid['used']} used by a brick")
        out += tree_lines(kid, depth + 1)
    return out


ENGINEERED = re.compile(r"^\s*(none|no\b|not biological|not bio|n/a|engineered|null)", re.IGNORECASE)
RX = [(name, phylum, re.compile(rx, re.IGNORECASE)) for name, phylum, rx in GROUPS]
STATUSES = ["promoted", "merged", "parked", "rejected", "verified"]


def group_of(organism):
    text = str(organism or "")
    if not text.strip() or ENGINEERED.match(text):
        return "Engineered (no organism)"
    best = None
    for name, _phylum, rx in RX:
        m = rx.search(text)
        if m and (best is None or m.start() < best[0]):
            best = (m.start(), name)
    if best:
        return best[1]
    return FALLBACK[0] if FALLBACK[1].search(text) else "Unclassified"


def load(index="grammar/blocks/index.yaml"):
    with open(index) as handle:
        cards = yaml.safe_load(handle)
    groups = collections.defaultdict(list)
    for card in cards:
        groups[group_of(card.get("organism"))].append(card)
    return cards, groups


def order(groups):
    names = [g[0] for g in GROUPS if g[0] in groups]
    return names + [n for n in ("Unclassified", "Engineered (no organism)") if n in groups]


def write_md(cards, groups, out):
    phylum = {g[0]: g[1] for g in GROUPS}
    bio = sum(len(v) for k, v in groups.items() if k not in ("Engineered (no organism)", "Unclassified"))
    lines = [
        "# Bio-block cards by organism group", "",
        ("Generated by `scripts/block_taxonomy.py` from `grammar/blocks/index.yaml`; do not edit by hand. "
        "The grouping is a keyword match on each card's free-text `organism` field, not a curated "
        "classification: a card that names several organisms goes to the first one named, and a wrong "
        "keyword hit is possible. The list by status is `docs/kit/blocks.md`."), "",
        (f"Cards: {len(cards)}. {bio} in an organism group, "
        f"{len(groups.get('Unclassified', []))} unclassified, "
        f"{len(groups.get('Engineered (no organism)', []))} engineered (no organism)."), "",
        "## Tree", "",
        *tree_lines(tree(groups)), "",
        "## Counts", "",
        "| Group | Phylum or kingdom | Cards | " + " | ".join(STATUSES) + " |",
        "|---|---|---|" + "---|" * len(STATUSES),
    ]
    for name in order(groups):
        cs = groups[name]
        st = collections.Counter(c.get("status") for c in cs)
        lines.append(f"| [{name}](#{anchor(name)}) | {phylum.get(name, '')} | {len(cs)} | "
                     + " | ".join(str(st.get(s, 0)) for s in STATUSES) + " |")
    for name in order(groups):
        cs = sorted(groups[name], key=lambda c: (STATUSES.index(c.get("status")) if c.get("status") in STATUSES else 9, c["id"]))
        lines += ["", f"## {name}", "", "| Card | Name | Organism | Status |", "|---|---|---|---|"]
        for c in cs:
            if c.get("restricted"):
                lines.append(f"| `{c['id']}` | restricted | restricted | `{c.get('status')}` |")
                continue
            org = str(c.get("organism") or "").replace("|", "/").replace("\n", " ")
            org = org if len(org) <= 110 else org[:107] + "..."
            nm = str(c.get("name") or "").replace("|", "/")
            lines.append(f"| [`{c['id']}`](../../grammar/blocks/{c['id']}.md) | {nm} | {org} | `{c.get('status')}` |")
    with open(out, "w") as handle:
        handle.write("\n".join(lines) + "\n")


def anchor(name):
    return re.sub(r"[^a-z0-9 -]", "", name.lower()).replace(" ", "-")


def write_png(groups, png):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    root = tree(groups)
    leaves = []  # (y, node, label, depth)
    xs = [0.0, 1.35, 2.7, 4.05]  # depth to x for the branch points
    x_leaf, bar0, scale = 4.7, 8.5, 3.3 / max(len(v) for v in groups.values())
    fig, ax = plt.subplots(figsize=(13.5, 9.5))
    line = {"color": "#8a8a8a", "linewidth": 1.0, "solid_capstyle": "round"}

    def place(node, depth):
        """Draw the subtree; return the y of this node."""
        if not node["kids"]:
            y = -len(leaves)
            leaves.append((y, node))
            return y
        ys = []
        for label, kid in node["kids"].items():
            y = place(kid, depth + 1)
            ys.append(y)
            x1 = xs[depth + 1] if kid["kids"] else x_leaf
            ax.plot([xs[depth], x1], [y, y], **line)
            if kid["kids"]:
                ax.text(xs[depth + 1] - 0.06, y + 0.28, f"{label}  {kid['n']}", ha="right", va="bottom",
                        fontsize=10, fontweight="bold", color="#222222")
            else:
                ax.text(x_leaf + 0.08, y, label, ha="left", va="center", fontsize=9.5, color="#222222")
        ax.plot([xs[depth], xs[depth]], [min(ys), max(ys)], **line)
        return (min(ys) + max(ys)) / 2

    place(root, 0)
    for y, node in leaves:
        ax.barh(y, node["n"] * scale, left=bar0, height=0.6, color="#a9c4d8")
        ax.barh(y, node["used"] * scale, left=bar0, height=0.6, color="#1f5f8b")
        ax.text(bar0 + node["n"] * scale + 0.05, y, f"{node['n']}" + (f"  ({node['used']} used)" if node["used"] else ""),
                va="center", fontsize=9, color="#333333")
    ax.barh(1.4, 0.22, left=bar0, height=0.5, color="#1f5f8b")
    ax.text(bar0 + 0.28, 1.4, "used by a brick (promoted or merged)", va="center", fontsize=9)
    ax.barh(1.4, 0.22, left=bar0 + 3.1, height=0.5, color="#a9c4d8")
    ax.text(bar0 + 3.38, 1.4, "other cards", va="center", fontsize=9)
    ax.text(-0.1, 1.4, f"Bio-block cards by organism group: {root['n']} cards", fontsize=13, va="center")
    ax.set_xlim(-0.15, bar0 + 3.3 + 0.9)
    ax.set_ylim(-len(leaves) + 0.3, 2.1)
    ax.axis("off")
    fig.tight_layout()
    fig.savefig(png, dpi=150, facecolor="white")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="docs/kit/taxonomy.md")
    ap.add_argument("--png")
    ap.add_argument("--unmatched", action="store_true")
    args = ap.parse_args()
    cards, groups = load()
    if args.unmatched:
        for c in groups.get("Unclassified", []):
            print(str(c.get("organism"))[:150])
    else:
        write_md(cards, groups, args.out)
        if args.png:
            write_png(groups, args.png)
        for n in order(groups):
            print(f"{len(groups[n]):5d}  {n}")
