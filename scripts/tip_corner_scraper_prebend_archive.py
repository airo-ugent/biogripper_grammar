"""The tip_corner_scraper archive re-run with `form: tooth_prebent` in the genome
(docs/decisions/2026-11-17-scraper-prebend-archive-rerun.md). Sim-engineer, CPU MuJoCo only.

Reads the bench (biogripper/sim/bench.py, bench.yaml as committed), the template
(TipCornerScraperCAD) and the archives; changes none of them. Writes under
experiments/calibration/tip-corner-scraper-prebend/:

  plane-ab  the plane and textured runs of 24 random TPU pre-bent genomes (seed 11) and the
            defaults with the cells as committed (the pressed outline, `_pad_cells`) against
            the cells of the as-drawn crown on the contact face (flexion side, +Z) and on the
            dorsal side -> plane_ab.csv (fitness, d1, d2 per variant)
  probe     every elite of experiments/bricks/tip_corner_scraper/elites.yaml, the corner run
            at tilts -10, 0, 5, 10 deg -> archive_probe.csv: least body gap over the scored
            steps, mean neck angle (from the as-drawn pose), on-stop fraction, stop angle,
            pre-bend, corner term, and the gap the archive recorded
  fig       docs/decisions/fig/2026-11-17-scraper-prebend-archive.png: the +10 deg body gap of
            every elite (the archive's recorded number), the archive of 2026-11-16 (git f86ff8b),
            the control run without the pre-bend (scripts/tip_corner_scraper_prebend_control.py)
            and today's archive, by form and material, with the 1.0 mm floor

uv run --env-file ~/.config/biogripper/env python scripts/tip_corner_scraper_prebend_archive.py plane-ab|probe|fig
"""

from __future__ import annotations

import csv
import json
import os
import pathlib
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor

os.environ.setdefault("OMP_NUM_THREADS", "1")

OUT = pathlib.Path("experiments/calibration/tip-corner-scraper-prebend")
FIG = pathlib.Path("docs/decisions/fig/2026-11-17-scraper-prebend-archive.png")
ARCHIVE = pathlib.Path("experiments/bricks/tip_corner_scraper/elites.yaml")
MONDAY = "f86ff8b"   # main before the re-run: the archive of 2026-11-16 (bench v9, form tooth only)
CONTROL = OUT / "control-no-prebend"   # scripts/tip_corner_scraper_prebend_control.py
FAM = "tip_corner_scraper"
TILTS = (-10.0, 0.0, 5.0, 10.0)


# ------------------------------------------------------------------ plane-ab


def _crossings(poly, x):
    zs = []
    for i in range(len(poly)):
        (x0, z0), (x1, z1) = poly[i], poly[(i + 1) % len(poly)]
        if (x0 - x) * (x1 - x) <= 0 and x0 != x1:
            zs.append(z0 + (x - x0) * (z1 - z0) / (x1 - x0))
    return zs


def _drawn_cells(orig, side: str):
    """`_pad_cells` with the crown's cells read from the as-drawn crown (turned by -prebend_deg
    about the hinge) on the `side` facing the plane: `flexion` (+Z, the face of every tip on the
    bench) or `dorsal` (-Z). Recess at each cell's proximal edge, as `_pad_cells` reads it."""
    from biogripper.compiler.cad.tips import TipCornerScraperCAD

    def f(family, p, gc, cal=None):
        bed = orig(family, p, gc, cal)
        cad = TipCornerScraperCAD()
        ng = cad.neck_geometry(p)
        pre = cad.prebend_deg(ng)
        if family != FAM or not pre:
            return bed
        g = cad.geometry(p)
        L, H, cell = g["L"], g["H"], float(gc["cell_mm"])
        xk = ng["x_k"]
        hk = cad._h(g, L / 2 - xk)
        prof = cad.profile(p, arc_n=48)   # CCW from the edge's upper end, over the top, the bottom back
        k = 0
        while prof[k][0] > xk:
            k += 1
        j = len(prof) - 1
        while prof[j][0] > xk:
            j -= 1
        crown = [cad.turn(q, ng["hinge"], -pre) for q in [(xk, -hk)] + prof[j + 1:] + prof[:k] + [(xk, hk)]]
        out = []
        for c in bed["cells"]:
            xe = c["x"] - cell / 2
            zs = _crossings(crown, xe)
            body = cad._h(g, max(L / 2 - xe, 0.0)) if xe <= xk else None
            if side == "flexion":
                top = max([z for z in zs] + ([body] if body is not None else []), default=None)
                rec = c["recess"] if top is None else H / 2 - top
            else:
                bot = min([z for z in zs] + ([-body] if body is not None else []), default=None)
                rec = c["recess"] if bot is None else H / 2 + bot
            out.append({**c, "recess": rec})
        return {**bed, "cells": out}
    return f


def _ab_one(args) -> dict:
    params, variant = args
    from biogripper.compiler.mjcf.calibration import CalibParams
    from biogripper.sim import bench as B

    orig = B._pad_cells
    if variant != "pressed":
        B._pad_cells = _drawn_cells(orig, variant)
    try:
        r = B.bench(FAM, params, CalibParams.load())
    finally:
        B._pad_cells = orig
    return {"variant": variant, "params": json.dumps(params, sort_keys=True), "valid": int(r.valid),
            "reason": r.reason[:120], "fitness": round(r.fitness, 6), "d1": round(r.d1, 4), "d2": round(r.d2, 4),
            "pitch_deg": r.metrics.get("pitch_deg"), "pitch_deg_textured": r.metrics.get("pitch_deg_textured")}


def plane_ab() -> None:
    import numpy as np

    from biogripper.grammar.bricks import load_registry
    from biogripper.search.brick_qd import ParamSpace

    sp = ParamSpace.from_spec(load_registry()[FAM])
    rng = np.random.default_rng(11)
    gen = [{"form": "tooth_prebent", "material": "tpu95a"}]
    while len(gen) < 25:
        gen.append({**sp.decode(rng.random(sp.dim)), "form": "tooth_prebent", "material": "tpu95a"})
    jobs = [(p, v) for p in gen for v in ("pressed", "flexion", "dorsal")]
    with ProcessPoolExecutor(max_workers=min(16, os.cpu_count() or 4)) as ex:
        rows = list(ex.map(_ab_one, jobs))
    _write(OUT / "plane_ab.csv", rows)
    by: dict = {}
    for r in rows:
        by.setdefault(r["params"], {})[r["variant"]] = r
    worst = {s: [0.0, 0.0, 0.0] for s in ("flexion", "dorsal")}
    n = 0
    for v in by.values():
        if not v["pressed"]["valid"]:
            continue
        n += 1
        for s in worst:
            if v[s]["valid"]:
                d = [abs(v[s][k] - v["pressed"][k]) for k in ("fitness", "d1", "d2")]
                worst[s] = [max(a, b) for a, b in zip(worst[s], d, strict=True)]
    print(f"valid genomes {n} of {len(by)}; largest |as drawn - pressed| (fitness, d1 mm2, d2): {worst}")


# ------------------------------------------------------------------ probe


def _probe_one(args) -> dict:
    i, cell, params, tilt, recorded = args
    from biogripper.compiler.cad.tips import TipCornerScraperCAD
    from biogripper.compiler.mjcf.calibration import CalibParams
    from biogripper.grammar.bricks import load_registry
    from biogripper.sim import bench as B

    reg, cal, cfg = load_registry(), CalibParams.load(), B.load_bench_config()
    m, info = B.corner_model(FAM, params, reg, cal, cfg, tilt)
    r = B._corner(m, info, cfg["groups"]["tips"])
    row = {"rank": i, "cell": f"[{cell[0]},{cell[1]}]", "form": params.get("form"), "material": params["material"],
           "wedge_deg": params["wedge_deg"], "length_mm": params["length_mm"], "neck_mm": params["neck_mm"],
           "tilt_deg": tilt}
    if isinstance(r, str):
        return {**row, "error": r}
    ng = TipCornerScraperCAD().neck_geometry(B.bench_parts(FAM, params, reg, cfg)[0])
    return {**row, "body_gap_mm": round(r["body_gap_mm"], 4),
            "archive_body_gap_mm": None if recorded is None else round(recorded, 4),
            "neck_deg": round(r.get("neck_deg", 0.0), 3), "neck_on_stop_fraction": r.get("neck_on_stop_fraction"),
            "theta_stop_deg": round(ng["theta_stop_deg"], 3) if ng else None,
            "prebend_deg": round(TipCornerScraperCAD.prebend_deg(ng), 3),
            "corner_term": round(r["corner"], 4), "touch_fraction": r["touch_fraction"]}


def probe() -> None:
    import yaml

    doc = yaml.safe_load(ARCHIVE.read_text())
    jobs = []
    for i, e in enumerate(doc["elites"], 1):
        for t in TILTS:
            rec = e["metrics"].get(f"corner_body_gap_mm_{t:g}deg")
            jobs.append((i, e["cell"], e["params"], t, rec))
    with ProcessPoolExecutor(max_workers=min(16, os.cpu_count() or 4)) as ex:
        rows = list(ex.map(_probe_one, jobs))
    _write(OUT / "archive_probe.csv", rows)
    for r in rows:
        print(r)


# ------------------------------------------------------------------ fig


def _elites(text: str) -> list[dict]:
    import yaml

    return yaml.safe_load(text)["elites"]


def fig() -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    monday = _elites(subprocess.run(["git", "show", f"{MONDAY}:{ARCHIVE}"], check=True, capture_output=True,
                                    text=True).stdout)
    today = _elites(ARCHIVE.read_text())
    control = _elites((CONTROL / "elites.yaml").read_text())
    kinds = {("petg", "tooth"): ("s", "0.45", "PETG lip, drawn straight (stiff, barely bends)"),
             ("tpu95a", "tooth"): ("o", "C1", "TPU lip, drawn straight (bends onto its stop)"),
             ("tpu95a", "tooth_prebent"): ("D", "C0", "TPU lip, drawn pre-bent (lines up when pressed)")}
    groups = (("16 Nov archive\n(straight lips only)", monday),
              ("17 Nov, same search\nwith the pre-bend switched off", control),
              ("17 Nov archive\n(pre-bent lip allowed)", today))
    fig, ax = plt.subplots(figsize=(11, 6))
    seen = set()
    rng = np.random.default_rng(0)
    for gx, (_, els) in enumerate(groups):
        ok = 0
        for e in els:
            k = (e["params"]["material"], e["params"].get("form"))
            mk, col, lab = kinds[k]
            # the archive's own number: the least body gap over the scored steps of the +10 deg run
            gap = e["metrics"]["corner_body_gap_mm_10deg"]
            ok += e["metrics"]["corner_touch_fraction_10deg"] == 0.0
            ax.scatter(gx + rng.uniform(-0.2, 0.2), gap, marker=mk, s=70, color=col, edgecolor="k", lw=0.5,
                       label=None if k in seen else lab, zorder=3)
            seen.add(k)
        ax.text(gx, 1.75, f"{ok} of {len(els)} designs\nstay clear", ha="center", fontsize=10)
    ax.axhline(1.0, color="C3", lw=1.2, ls="--", zorder=1)
    ax.text(2.45, 1.03, "1 mm floor: below it the tip's body\nrubs the wall and the stroke scores zero",
            va="bottom", ha="left", fontsize=8.5, color="C3")
    ax.set_xticks(range(len(groups)), [g[0] for g in groups])
    ax.set_xlim(-0.5, 3.6)
    ax.set_ylim(0.0, 2.0)
    ax.set_ylabel("gap between the tip's body and the wall (mm)\ncorner wipe with the tool tilted 10 degrees")
    ax.set_title("Corner scraper tip: each marker is one design kept by the search (simulation, 5 N press)",
                 fontsize=10.5)
    ax.legend(loc="lower left", fontsize=8.5, framealpha=0.95)
    fig.tight_layout()
    FIG.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG, dpi=130)
    print(FIG)


def _write(path: pathlib.Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    keys = list(dict.fromkeys(k for r in rows for k in r))
    with path.open("w", newline="") as fh:
        w = csv.DictWriter(fh, keys)
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    {"plane-ab": plane_ab, "probe": probe, "fig": fig}[sys.argv[1]]()
