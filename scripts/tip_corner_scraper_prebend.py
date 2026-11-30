"""The corner scraper lip drawn pre-bent (`form: tooth_prebent`) against the tooth as drawn
(`form: tooth`) and the wedge (docs/decisions/2026-11-17-scraper-lip-prebend.md).

Reads the bench (biogripper/sim/bench.py corner_model, _corner: bench.yaml as committed) and the
template (TipCornerScraperCAD); changes neither. CPU MuJoCo only. Writes under
experiments/calibration/tip-corner-scraper-prebend/:

  probe   the default TPU lip (csl_tpu_default: 40 deg, neck 1.2 mm) and calibration elite e3
          ([3,1], TPU, 51 deg, neck 1.185 mm) as tooth, tooth_prebent and wedge (no form), at
          tilts -10, -5, 0, 5, 10 deg -> probe.csv: the bench's own corner numbers per run
          (least body gap over the scored steps, neck angle, on-stop fraction, corner term) and
          TipCornerScraperCAD.corner_gap at the measured mean neck angle
  fig     docs/decisions/fig/2026-11-17-scraper-lip-prebend.png: the default lip's mid-plane
          section as drawn and pressed onto its stop (the built part, sectioned), with the wedge
          outline, and the corner gap against tilt from probe.csv

uv run --env-file ~/.config/biogripper/env python scripts/tip_corner_scraper_prebend.py probe|fig
"""

from __future__ import annotations

import csv
import os
import pathlib
import sys
from concurrent.futures import ProcessPoolExecutor

os.environ.setdefault("OMP_NUM_THREADS", "1")

OUT = pathlib.Path("experiments/calibration/tip-corner-scraper-prebend")
FIG = pathlib.Path("docs/decisions/fig/2026-11-17-scraper-lip-prebend.png")
FAM = "tip_corner_scraper"
TILTS = (-10.0, -5.0, 0.0, 5.0, 10.0)
FORMS = ("tooth", "tooth_prebent", None)
DESIGNS = {
    "csl_tpu_default": {"length_mm": 18.0, "lip_width_mm": 16.0, "lip_mm": 1.2, "wedge_deg": 40,
                        "lip_radius_mm": 0.6, "material": "tpu95a", "neck_mm": 1.2},
    "e3 [3,1]": {"length_mm": 29.937, "lip_width_mm": 14.139, "lip_mm": 2.901, "wedge_deg": 51,
                 "lip_radius_mm": 0.402, "material": "tpu95a", "neck_mm": 1.185},
}


def run_one(args) -> dict:
    name, form, tilt = args
    from biogripper.compiler.cad.tips import TipCornerScraperCAD
    from biogripper.compiler.mjcf.calibration import CalibParams
    from biogripper.grammar.bricks import load_registry
    from biogripper.sim import bench as B

    reg, cal, cfg = load_registry(), CalibParams.load(), B.load_bench_config()
    params = dict(DESIGNS[name])
    if form:
        params["form"] = form
    m, info = B.corner_model(FAM, params, reg, cal, cfg, tilt)
    r = B._corner(m, info, cfg["groups"]["tips"])
    row = {"design": name, "form": form or "wedge", "tilt_deg": tilt}
    if isinstance(r, str):
        return {**row, "error": r}
    p = B.bench_parts(FAM, params, reg, cfg)[0]
    cad = TipCornerScraperCAD()
    ng = cad.neck_geometry(p)
    neck = r.get("neck_deg", 0.0)
    return {**row, "body_gap_mm": round(r["body_gap_mm"], 4), "neck_deg": round(neck, 3),
            "neck_on_stop_fraction": r.get("neck_on_stop_fraction"), "corner_term": round(r["corner"], 4),
            "touch_fraction": r["touch_fraction"],
            "theta_stop_deg": round(ng["theta_stop_deg"], 3) if ng else None,
            "prebend_deg": round(cad.prebend_deg(ng), 3),
            "cad_gap_at_neck_mm": round(cad.corner_gap(p, tilt, neck), 4),
            "cad_gap_on_stop_mm": round(cad.corner_gap(p, tilt, ng["theta_stop_deg"]), 4) if ng else None,
            "cad_gap_as_drawn_mm": round(cad.corner_gap(p, tilt, 0.0), 4)}


def probe() -> None:
    jobs = [(n, f, t) for n in DESIGNS for f in FORMS for t in TILTS]
    with ProcessPoolExecutor(max_workers=min(16, os.cpu_count() or 4)) as ex:
        rows = list(ex.map(run_one, jobs))
    OUT.mkdir(parents=True, exist_ok=True)
    keys = list(dict.fromkeys(k for r in rows for k in r))
    with (OUT / "probe.csv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, keys)
        w.writeheader()
        w.writerows(rows)
    for r in rows:
        print(r)


def _section(part, y: float = 0.0):
    """Mid-plane section edges of a part (x, z polylines)."""
    from build123d import Plane

    sec = part.intersect(Plane.XZ.offset(-y))
    out = []
    for e in sec.edges():
        pts = [e.position_at(t / 40) for t in range(41)]
        out.append(([q.X for q in pts], [q.Z for q in pts]))
    return out


def fig() -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from build123d import Axis

    from biogripper.compiler.cad.tips import TipCornerScraperCAD
    from biogripper.grammar.bricks import load_registry, with_defaults
    from biogripper.grammar.schema import Brick

    reg = load_registry()
    cad = TipCornerScraperCAD()
    p = {**with_defaults(Brick(type=FAM, params={"form": "tooth_prebent"}), reg[FAM]), "height_mm": 10.0}
    ng = cad.neck_geometry(p)
    part = cad.build(p)
    fig, ax = plt.subplots(1, 3, figsize=(16, 5.2), gridspec_kw={"width_ratios": [1.15, 1.15, 1]})
    wedge = cad.profile(p, arc_n=24)
    wx, wz = zip(*(wedge + wedge[:1]), strict=True)
    hx, hz = ng["hinge"]
    # pressed: the as-drawn crown (distal of the split line, turned with it) turned back by
    # prebend_deg; drawn from the built part
    from build123d import BuildPart, BuildSketch, Plane, Polygon, extrude

    distal, _ = cad.split_regions(p, ng)
    with BuildPart() as b:
        with BuildSketch(Plane.XZ):
            Polygon(*[cad.turn(q, ng["hinge"], -ng["prebend_deg"]) for q in distal], align=None)
        extrude(amount=20, both=True)
    crown = part & b.part
    body = part - b.part
    crown_p = crown.rotate(Axis((hx, 0, hz), (0, 1, 0)), -ng["prebend_deg"])
    for k, (title, parts) in enumerate((
            (f"As drawn (rest): crown pre-bent {ng['prebend_deg']:.1f} deg dorsally", [part]),
            (f"Pressed onto the stop (+{ng['theta_stop_deg']:.1f} deg): slit closed at its top", [body, crown_p]))):
        a = ax[k]
        a.plot(wx, wz, color="0.6", lw=2.5, ls="--", label="wedge outline (profile())")
        for pp in parts:
            for xx, zz in _section(pp):
                a.plot(xx, zz, color="C0", lw=1.2)
        a.plot([hx], [hz], "o", color="C3", ms=4, label="hinge")
        a.axvline(p["length_mm"] / 2, color="0.3", lw=0.6, ls=":")
        a.set_title(title, fontsize=10)
        a.set_aspect("equal")
        a.set_xlim(-1.5, 10.0)
        a.set_ylim(-5.5, 5.5)
        a.set_xlabel("x (mm, distal)")
        a.set_ylabel("z (mm, + flexion side)")
        a.legend(loc="lower left", fontsize=8)
    rows = list(csv.DictReader((OUT / "probe.csv").open()))
    a = ax[2]
    styles = {"tooth": ("C1", "tooth (2026-11-14)"), "tooth_prebent": ("C0", "tooth_prebent"),
              "wedge": ("0.5", "wedge (no form)")}
    for name, ls in (("csl_tpu_default", "-"), ("e3 [3,1]", "--")):
        for form, (c, lab) in styles.items():
            rr = sorted((r for r in rows if r["design"] == name and r["form"] == form), key=lambda r: float(r["tilt_deg"]))
            a.plot([float(r["tilt_deg"]) for r in rr], [float(r["body_gap_mm"]) for r in rr], ls, color=c, marker="o",
                   ms=3, label=f"{name}: {lab}")
    a.axhline(1.0, color="k", lw=0.8)
    a.text(-10, 1.03, "min_gap_mm 1.0", fontsize=8)
    a.set_xlabel("tilt toward the stop side (deg)")
    a.set_ylabel("least body gap in the corner run (mm)")
    a.set_title("Corner run, 5 N, 2 cloth layers (bench v9)", fontsize=10)
    a.legend(fontsize=7)
    fig.suptitle("tip_corner_scraper form tooth_prebent at the defaults (18 x 16 x 10 mm, 40 deg, neck 1.2 mm), "
                 "mid-plane section of the built part", fontsize=11)
    fig.tight_layout()
    FIG.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG, dpi=130)
    print(FIG)


if __name__ == "__main__":
    {"probe": probe, "fig": fig}[sys.argv[1]]()
