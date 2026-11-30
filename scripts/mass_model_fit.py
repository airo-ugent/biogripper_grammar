"""Fit of the compile mass model (`biogripper.grammar.effective.fill_fraction`) to the slicer.

    uv run python scripts/mass_model_fit.py gather [--build <repo>/build] [--out CSV]
    uv run python scripts/mass_model_fit.py fit [--csv CSV]

`gather` reads every `build/**/slice.json` whose per-part `.gcode.3mf` files exist and writes
one row per part: the mesh as sliced (volume and surface area from `3D/Objects/object_1.model`,
areas split by facet normal on the bed), the process values the part was sliced with
(`Metadata/model_settings.config`, else `project_settings.config`), the slicer's reported grams
and the target: the plastic volume of the part's own features in the G-code (net extrusion per
`; FEATURE:` block, support, brim, prime tower and custom start code excluded) times the 1.75 mm
filament section. `fit` fits `SHELL_SCALE` and `INFILL_SCALE` by least squares on the log
ratio, prints the error distribution before (fixed 0.35 shell share) and after, the worst
parts, a coupon-only fit tested on the printed fingers and a 5-fold cross-validation.
docs/research/2026-10-20-mass-model.md reports one run.
"""

from __future__ import annotations

import argparse
import collections
import csv
import glob
import json
import math
import os
import pathlib
import re
import zipfile
from multiprocessing import Pool

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
CSV_DEFAULT = ROOT / "experiments/mass-model/slicer-parts-2026-10-20.csv"
FIL_SECTION_MM2 = math.pi * 0.875 ** 2
NOT_PART = {"Support", "Support interface", "Support transition", "Brim", "Prime tower", "Skirt",
            "Custom", "start"}
KEYS = ["sparse_infill_density", "wall_loops", "layer_height"]


def gcode_features(z: zipfile.ZipFile) -> dict[str, float]:
    """Net filament length (mm) per `; FEATURE:` block of the plate's G-code."""
    acc: dict[str, float] = collections.Counter()
    feat, rel, last = "start", True, 0.0
    for line in z.read("Metadata/plate_1.gcode").decode().splitlines():
        if line.startswith("; FEATURE:"):
            feat = line[10:].strip()
            continue
        if line.startswith("M83"):
            rel = True
        elif line.startswith("M82"):
            rel = False
        if line.startswith(("G1", "G0", "G2", "G3")) and " E" in line:
            e = float(re.search(r" E(-?[\d.]+)", line).group(1))
            if rel:
                acc[feat] += e
            else:
                acc[feat] += e - last
                last = e
        elif line.startswith("G92") and " E" in line:
            last = float(re.search(r" E(-?[\d.]+)", line).group(1))
    return dict(acc)


def mesh_numbers(z: zipfile.ZipFile) -> dict[str, float]:
    s = z.read("3D/Objects/object_1.model").decode()
    v = np.array(re.findall(r'<vertex x="([^"]+)" y="([^"]+)" z="([^"]+)"', s), float)
    t = np.array(re.findall(r'<triangle v1="(\d+)" v2="(\d+)" v3="(\d+)"', s), int)
    a, b, c = v[t[:, 0]], v[t[:, 1]], v[t[:, 2]]
    cr = np.cross(b - a, c - a)
    ar = np.linalg.norm(cr, axis=1) / 2
    nz = cr[:, 2] / np.maximum(2 * ar, 1e-12)
    vol = abs(np.einsum("ij,ij->i", a, np.cross(b, c)).sum() / 6)
    return {"volume_mm3": vol, "area_mm2": ar.sum(), "area_up_mm2": ar[nz > 0.7].sum(),
            "area_down_mm2": ar[nz < -0.7].sum(), "area_side_mm2": ar[abs(nz) <= 0.7].sum()}


def _setting(z: zipfile.ZipFile, key: str) -> str:
    m = re.search(r'key="' + re.escape(key) + r'" value="([^"]*)"', z.read("Metadata/model_settings.config").decode())
    if m:
        return m.group(1)
    v = json.loads(z.read("Metadata/project_settings.config")).get(key)
    return v[0] if isinstance(v, list) else v


def _row(job: tuple[str, str, dict]) -> dict:
    root, src, pp = job
    path = os.path.join(root, pp["gcode_3mf"])
    z = zipfile.ZipFile(path)
    fe = gcode_features(z)
    dens = float(json.loads(z.read("Metadata/project_settings.config"))["filament_density"][0])
    r = {"src": src, "part": pp["part"], "material": pp["material"],
         "infill_pct": float(_setting(z, "sparse_infill_density").rstrip("%")),
         "wall_loops": int(_setting(z, "wall_loops")), "layer_height": float(_setting(z, "layer_height")),
         **{k: round(v, 3) for k, v in mesh_numbers(z).items()},
         "target_mm3": round(sum(v for k, v in fe.items() if k not in NOT_PART) * FIL_SECTION_MM2, 3),
         "support_mm3": round(sum(v for k, v in fe.items() if k.startswith("Support")) * FIL_SECTION_MM2, 3),
         "slicer_grams": pp["grams"], "slicer_density_g_cm3": dens}
    return r


def gather(build: pathlib.Path, out: pathlib.Path, procs: int = 8) -> None:
    root = str(build.parent)
    jobs = []
    for sj in sorted(glob.glob(str(build / "**/slice.json"), recursive=True)):
        for pp in json.loads(pathlib.Path(sj).read_text())["per_part"]:
            if pp.get("status") == "ok" and pp.get("gcode_3mf") and os.path.exists(os.path.join(root, pp["gcode_3mf"])):
                jobs.append((root, os.path.relpath(sj, root), pp))
    with Pool(procs) as p:
        rows = p.map(_row, jobs)
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} parts -> {out}")


def load(path: pathlib.Path) -> dict[str, np.ndarray]:
    rows = list(csv.DictReader(pathlib.Path(path).read_text().splitlines()))
    out = {k: np.array([r[k] for r in rows]) for k in rows[0]}
    for k in rows[0]:
        try:
            out[k] = out[k].astype(float)
        except ValueError:
            pass
    return out


def wall_mm(n: np.ndarray, h: np.ndarray) -> np.ndarray:
    from biogripper.grammar.effective import LINE_W_INNER_MM, LINE_W_OUTER_MM, _loop_mm

    return _loop_mm(LINE_W_OUTER_MM, h) + (n - 1) * _loop_mm(LINE_W_INNER_MM, h)


def predict(d: dict, shell_scale: float, infill_scale: float) -> np.ndarray:
    V, A = d["volume_mm3"], d["area_mm2"]
    s = np.minimum(1.0, shell_scale * A * wall_mm(d["wall_loops"], d["layer_height"]) / V)
    return V * (s + (1 - s) * np.minimum(1.0, infill_scale * d["infill_pct"] / 100))


def fit_scales(d: dict, mask: np.ndarray | None = None) -> np.ndarray:
    from scipy.optimize import least_squares

    m = np.ones(len(d["part"]), bool) if mask is None else mask
    return least_squares(lambda p: np.log(predict(d, *p)[m] / d["target_mm3"][m]), [1.0, 1.0]).x


def stats(e: np.ndarray) -> str:
    a = np.abs(e)
    return (f"n {len(e)}  median {np.median(e):+.3f}  |e| median {np.median(a):.3f}  "
            f"p90 {np.percentile(a, 90):.3f}  max {a.max():.3f}")


def report(path: pathlib.Path) -> dict:
    d = load(path)
    old = d["volume_mm3"] * (0.35 + 0.65 * d["infill_pct"] / 100)
    p = fit_scales(d)
    new = predict(d, *p)
    t = d["target_mm3"]
    res = {"shell_scale": float(p[0]), "infill_scale": float(p[1]),
           "old": old / t - 1, "new": new / t - 1}
    print(f"fit: SHELL_SCALE {p[0]:.3f}  INFILL_SCALE {p[1]:.3f}")
    print("old rule (0.35 shell share)  ", stats(res["old"]))
    print("shell-area model             ", stats(res["new"]))
    for mat in sorted(set(d["material"])):
        m = d["material"] == mat
        print(f"  {mat:7s} old {stats(res['old'][m])}\n          new {stats(res['new'][m])}")
    g = d["slicer_grams"] / d["slicer_density_g_cm3"] * 1000
    print("against the reported grams   ", stats(new / g - 1), " (old", stats(old / g - 1) + ")")
    coupons = np.array(["coupons" in s for s in d["src"]])
    pc = fit_scales(d, coupons)
    print(f"coupon-only fit {pc.round(3)} on the fingers:", stats((predict(d, *pc) / t - 1)[~coupons]))
    fold = np.random.default_rng(0).integers(0, 5, len(t))
    cv = np.zeros(len(t))
    for k in range(5):
        pk = fit_scales(d, fold != k)
        cv[fold == k] = (predict(d, *pk) / t - 1)[fold == k]
    print("5-fold cross-validation      ", stats(cv))
    print("worst parts (new):")
    for i in np.argsort(-np.abs(res["new"]))[:10]:
        print(f"  {d['part'][i]:36s} {d['material'][i]:6s} V {d['volume_mm3'][i]:8.0f} mm3  A/V "
              f"{d['area_mm2'][i] / d['volume_mm3'][i]:.2f}/mm  new {res['new'][i]:+.2f}  old {res['old'][i]:+.2f}")
    return res


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["gather", "fit"])
    ap.add_argument("--build", default=str(ROOT / "build"))
    ap.add_argument("--csv", default=str(CSV_DEFAULT))
    ap.add_argument("--procs", type=int, default=8)
    a = ap.parse_args()
    if a.mode == "gather":
        gather(pathlib.Path(a.build), pathlib.Path(a.csv), a.procs)
    else:
        report(pathlib.Path(a.csv))


if __name__ == "__main__":
    main()
