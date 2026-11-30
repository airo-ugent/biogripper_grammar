"""Tree figure: organisms to bricks to grippers, with every public brick rendered at its defaults.

First made 2026-10-15 for Francis's meeting with biologists. Two steps, from the repo root:

    uv run --env-file ~/.config/biogripper/env python scripts/taxonomy.py --render   # thumbnails
    uv run python scripts/taxonomy.py --out scratchpad/render/taxonomy.png            # the tree

`--render` builds each public brick with a CAD template at its default parameters, exports an
STL and shades a thumbnail (matplotlib, print colours) into `scratchpad/render/bricks/`.
Restricted bricks are never built or drawn. Edit `TREE` when bricks are promoted. The images
on the right are the latest finger and gripper renders and photos (`IMAGES`).
"""

import argparse
import glob
import os
import textwrap

import matplotlib
import numpy as np
import yaml

matplotlib.use("Agg")
import matplotlib.image as mpimg
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

THUMBS = "scratchpad/render/bricks"
TREE = [
    ("Echinoderms: brittle star arm", [
        ("vertebra", "arm ossicle, the chain segment"), ("intervertebral", "boss-and-recess lock between ossicles"),
        ("palm", "central disc, the hub"), ("taper", "arm taper rule along the chain")]),
    ("Fish: fin ray", [("fin_ray", "lepidotrichia, bends toward a push")]),
    ("Fish: seahorse tail base", [("wrist", "tendon wrist, two or three segments")]),
    ("Cephalopods, elephants: hydrostats", [("log_spiral", "octopus arm, elephant trunk, log-spiral curl")]),
    ("Insects", [("pad_bristle", "grooming setae and combs"), ("pad_microspine", "caterpillar and cockroach leg spines")]),
    ("Reptiles: snake", [("pad_scales", "ventral scales, one-way friction")]),
    ("Birds", [("ratchet", "digital tendon-locking mechanism")]),
    ("Mammals and primates", [
        ("tip_nail_scoop", "primate fingernail, scooping edge"), ("pad_plain", "heel and foot pads, fingertip"),
        ("pad_core", "digital pulp and heel-pad septa, printed core"),
        ("rolling_contact", "human knee, rolling contact"), ("wrist_buckle_ring", "human wrist co-contraction, buckling ring")]),
    ("Vertebrate musculoskeletal pattern", [
        ("dxl_joint", "segmental muscle, servo at the joint"), ("dxl_wrist", "wrist joint, servo driven"),
        ("route", "muscle bands and tendon sheaths"), ("return_strip", "extensor ligaments, elastic return")]),
    ("Plants", [("tip_bistable", "Venus flytrap, snap-through leaf")]),
    ("Frogs and sharks", [("pad_tread", "toe-pad channels, riblets, friction-ridge knurl")]),
    ("Engineered (no organism)", [
        ("flexure", "living hinge in TPU"), ("jamming_string", "beaded jamming joint"),
        ("wrist_cross_flexure", "two-axis flexure pivot"), ("wrist_waterbomb", "origami waterbomb, force-limiting"),
        ("spool", "servo horn pulley"), ("pad_pocket", "sensor pocket"), ("finger_root", "finger base on the palm")]),
]
MOUNTS = ("Mount bricks (interfaces, no organism): iso50 and rm49 (UR5e flanges), rq85_finger (Robotiq 2F-85), "
          "dg2f_tip (Tesollo, drawing pending), host_jaw.")
IMAGES = [
    ("scratchpad/render/still_cfd08e0de7ef.png", (0.08, 0.98, 0.20, 0.78),
     ("First finger as compiled: 11 vertebrae on a root, a spool and a return strip (design cfd08e0de7ef, "
      "ray-traced). Both plates printed and confirmed 2026-10-15 and 2026-10-16; bench curl pending.")),
    ("scratchpad/prints/plate-pla-done-20261015-1422.jpg", (0.25, 0.85, 0.25, 0.80),
     "The first grammar-compiled parts off the H2D at 14:22: finger root and tendon spool (PLA)."),
    ("scratchpad/render/curl_cfd08e0de7ef_f0_t3.jpg", (0.0, 0.75, 0.2, 0.8),
     "The same finger in simulation, hanging in current mode at 30 % pull (bench reference: experiments/calibration/first-finger-sim-curl.md)."),
    ("scratchpad/render/grasp_a460bbd39fbb_ur5e_protocol_t3.jpg", (0.0, 1.0, 0.18, 0.82),
     ("Three vertebral fingers on a palm make the first gripper, here on the UR5e over the sponge of the "
      "trial set (design a460bbd39fbb); 19 of the 36 bricks also have per-brick MAP-Elites archives.")),
]
COLOURS = {"tpu95a": (0.2, 0.2, 0.22), "pla": (0.9, 0.9, 0.88), "petg": (0.55, 0.62, 0.72)}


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


def render_thumbnails():
    import trimesh
    from build123d import export_stl
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection

    from biogripper.compiler.cad.base import load_cad
    from biogripper.grammar.bricks import load_registry

    os.makedirs(THUMBS, exist_ok=True)
    light = np.array([0.4, -0.6, 0.7])
    light /= np.linalg.norm(light)
    for name, spec in sorted(load_registry().items()):
        if spec.restricted or not spec.cad:
            continue
        try:
            params = {k: ps.default for k, ps in spec.params.items() if ps.default is not None}
            part = load_cad(spec).build(params)
            stl = f"{THUMBS}/{name}.stl"
            export_stl(part, stl)
        except Exception as exc:  # noqa: BLE001  (a template that needs more than defaults, e.g. dg2f_tip)
            print(f"skip {name}: {type(exc).__name__}: {str(exc)[:80]}")
            continue
        material = params.get("material") or ("petg" if name == "finger_root" else "pla")
        m = trimesh.load(stl, force="mesh")
        if m.faces.shape[0] > 60000:
            m = m.simplify_quadric_decimation(60000)
        m.apply_translation(-m.bounds.mean(0))
        fig = plt.figure(figsize=(3, 3), dpi=100)
        ax = fig.add_subplot(111, projection="3d")
        shade = 0.35 + 0.65 * np.clip(m.face_normals @ light, 0, 1)
        base = np.array(COLOURS.get(material, (0.6, 0.6, 0.6)))
        lift = 0.12 if material == "tpu95a" else 0.0
        fc = np.clip(base[None, :] * shade[:, None] + lift * shade[:, None], 0, 1)
        ax.add_collection3d(Poly3DCollection(m.vertices[m.faces], facecolors=fc, edgecolors="none"))
        r = m.extents.max() / 2 * 1.05
        ax.set_xlim(-r, r)
        ax.set_ylim(-r, r)
        ax.set_zlim(-r, r)
        ax.set_box_aspect((1, 1, 1))
        ax.view_init(elev=28, azim=-55)
        ax.set_axis_off()
        fig.subplots_adjust(0, 0, 1, 1)
        fig.savefig(f"{THUMBS}/{name}.png", transparent=True)
        plt.close(fig)
        print("ok", name, material)


def draw(out, date):
    reg = registry()
    archives = set(os.listdir("experiments/bricks"))
    drawn = {n for _, items in TREE for n, _ in items}
    bad = [n for n in drawn if n not in reg or reg[n].get("restricted")]
    if bad:
        raise SystemExit(f"TREE names bricks that are missing or restricted: {bad}")
    leaves = sum(len(b) for _, b in TREE)
    H = 0.55 * leaves + 0.35 * len(TREE) + 2.2
    fig = plt.figure(figsize=(19, H), dpi=140)
    fig.patch.set_facecolor("white")
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 19)
    ax.set_ylim(0, H)
    ax.axis("off")
    ax.text(0.4, H - 0.45, "biogripper grammar: from organisms to bricks to grippers", fontsize=19, weight="bold", va="top")
    sub = (f"State on {date}. Each brick is a parametric 3D-printed template, rendered at its default size in print colours "
           "(black TPU 95A, white PLA, grey-blue PETG). Green: template and MAP-Elites archive. Blue: template. "
           "Orange: promoted from the literature this week, template pending.")
    ax.text(0.4, H - 0.95, "\n".join(textwrap.wrap(sub, 175)), fontsize=9.5, va="top", color="#333", linespacing=1.4)
    X0, X1, X2 = 0.8, 2.6, 6.2
    y = H - 1.8
    centres = []
    for gname, bricks in TREE:
        ys = []
        for n, mech in bricks:
            yc = y - 0.28
            ys.append(yc)
            lab, colr = status(reg[n], archives)
            png = f"{THUMBS}/{n}.png"
            if os.path.exists(png):
                a = fig.add_axes([(X2 - 0.5) / 19, (yc - 0.26) / H, 0.52 / 19, 0.52 / H])
                a.imshow(mpimg.imread(png))
                a.axis("off")
            else:
                ax.add_patch(FancyBboxPatch((X2 - 0.5, yc - 0.24), 0.5, 0.48, boxstyle="round,pad=0.02",
                                            fc="#fff3e0", ec="#ef6c00", lw=1, ls="--"))
                ax.text(X2 - 0.25, yc, "pending", fontsize=6.5, ha="center", va="center", color="#ef6c00")
            ax.text(X2 + 0.12, yc + 0.11, n, fontsize=10.5, weight="bold", family="monospace", va="center")
            ax.text(X2 + 0.12, yc - 0.13, mech, fontsize=8.8, va="center", color="#222")
            ax.text(X2 + 4.3, yc + 0.11, lab, fontsize=7.6, va="center", ha="right", color=colr)
            nsrc = len(reg[n].get("sources") or [])
            ax.text(X2 + 4.3, yc - 0.13, f"{nsrc} source card{'s' if nsrc != 1 else ''}", fontsize=7.6,
                    va="center", ha="right", color="#777")
            y -= 0.55
        gc = sum(ys) / len(ys)
        centres.append(gc)
        ax.add_patch(FancyBboxPatch((X1 - 0.1, gc - 0.2), 2.9, 0.4, boxstyle="round,pad=0.05,rounding_size=0.1",
                                    fc="#eceff1", ec="#90a4ae", lw=0.8))
        ax.text(X1 + 1.35, gc, gname, fontsize=8.6, ha="center", va="center", weight="bold", color="#263238")
        for yc, (n, _) in zip(ys, bricks):
            _, colr = status(reg[n], archives)
            ax.plot([X1 + 2.8, X2 - 0.9, X2 - 0.9, X2 - 0.55], [gc, gc, yc, yc], color=colr, lw=1.2, solid_capstyle="round")
        y -= 0.35
    rc = sum(centres) / len(centres)
    ax.add_patch(FancyBboxPatch((X0 - 0.6, rc - 0.35), 1.6, 0.7, boxstyle="round,pad=0.05,rounding_size=0.15", fc="#263238", ec="none"))
    ax.text(X0 + 0.2, rc, "brick\nlibrary", fontsize=10.5, ha="center", va="center", color="white", weight="bold")
    for gc in centres:
        ax.plot([X0 + 1.0, X1 - 0.45, X1 - 0.45, X1 - 0.1], [rc, rc, gc, gc], color="#90a4ae", lw=1.2)
    ax.text(X2 - 0.5, 0.45, MOUNTS, fontsize=8.2, color="#555", va="center")
    RX = 11.3
    ax.text(RX, H - 1.8, "Bricks compose into fingers and grippers", fontsize=12.5, weight="bold", va="top")
    top = H - 2.3
    ih = (H - 3.9) / len(IMAGES) - 0.62
    for path, (r0, r1, c0, c1), cap in IMAGES:
        if not os.path.exists(path):
            continue
        im = mpimg.imread(path)
        h, w = im.shape[:2]
        im = im[int(h * r0):int(h * r1), int(w * c0):int(w * c1)]
        a = fig.add_axes([RX / 19, (top - ih) / H, 7.2 / 19, ih / H])
        a.imshow(im)
        a.axis("off")
        ax.text(RX, top - ih - 0.12, "\n".join(textwrap.wrap(cap, 105)), fontsize=8.4, va="top", color="#222")
        top -= ih + 0.68
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    fig.savefig(out, facecolor="white")
    fig.savefig(os.path.splitext(out)[0] + ".pdf", facecolor="white")
    print(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--render", action="store_true", help="build the bricks at defaults and render thumbnails")
    ap.add_argument("--out", default="scratchpad/render/taxonomy.png")
    ap.add_argument("--date", default=None)
    args = ap.parse_args()
    if args.render:
        render_thumbnails()
        return
    import datetime
    draw(args.out, args.date or datetime.date.today().isoformat())


if __name__ == "__main__":
    main()
