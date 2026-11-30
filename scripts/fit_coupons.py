"""Fit params.yaml values from the calibration-coupon measurements (plan Task 18, skeleton).

    uv run python scripts/fit_coupons.py <measurements.yaml> [--manifest FILE] [--params FILE] [--dry-run]

Reads a measurements file (template: hardware/calibration/measurements-template.yaml) and the
coupon manifest (hardware/calibration/coupon-plates/manifest.yaml, written by
`biogripper coupons build`: the test, the held-out flag, the params.yaml key each coupon fits
and the value the current params.yaml predicts). For every params.yaml key with measured
coupons:

1. each coupon gives one measured quantity (`measured()`): a slope through the origin of
   force against displacement (press, N/mm), moment against angle (moment_angle, N mm/rad),
   force against extension (tensile, N/mm, turned into a modulus with the measured section),
   the mean tangential-to-normal ratio (tip_drag, pick) or the mean plateau force
   (force_compression, N); repeats are pooled;
2. the ratio measured / predicted of every coupon that is not held out; the scale factor is
   their geometric mean, and the new value is old value x factor (every law here is linear in
   the fitted scalar: the tip compliance J K^-1 J^T scales with 1 / factor when every joint of
   the coupon follows one law, the tilt and tensile stiffness with the factor, friction and
   plateau force directly);
3. the residual: the held-out coupon's error in percent (predicted x factor against measured);
   without a measured held-out coupon, the RMS spread of the fit coupons' log ratios in percent,
   flagged `residual_kind: spread`.

The new leaf is written as `{value: <new>, source: coupon-<date>, residual_pct: <r>, ...}` in
place, with the comments of params.yaml kept (line edit of the inline `{value, source}` leaf).
`--dry-run` prints the table and writes nothing.

What this skeleton does not do (Task 18 Step 5, `biogripper/sim/calibrate.py`, sim-engineer):
the MJCF press fit of a six-segment coupon whose joints do not all follow one law (the vertebra
return strip adds its own antagonist stiffness, so the linear scaling is an approximation
there), damping, the servo kp and torque fits, the waterbomb onset and end strains and the
protrusion exponent, the buckle-ring post-buckle ratio, and the wiping-coupon contact
stiffness. Those coupons are listed as `not fitted here` with the reason.
"""

from __future__ import annotations

import argparse
import datetime as dt
import math
import pathlib
import re
import sys

import numpy as np
import yaml

MANIFEST = pathlib.Path("hardware/calibration/coupon-plates/manifest.yaml")
PARAMS = pathlib.Path("hardware/calibration/params.yaml")

# test -> (prediction key the measured quantity is compared with)
PRED_KEY = {"press": "tip_stiffness_n_per_mm", "moment_angle": "tilt_stiffness_nmm_per_rad",
            "tip_drag": "pad_friction", "force_compression": "plateau_n",
            "tensile": "modulus_mpa"}
NOT_HERE = {"pick": "pick success rate (coupons.yaml tip_nail_scoop); the nail hinge run fits "
                    "joint_stiffness_law.tip_nail_scoop.factor in biogripper/sim/calibrate.py",
            "inspection": "inspection only",
"servo_torque": "servo kp and torque: MJCF step-response fit (biogripper/sim/calibrate.py)",
            "wipe": "pad contact stiffness and force error: biogripper calibrate fit wipe (Task 18 Step 5b)",
            "link_loop": "inspection and pick of eye_clearance_mm; the loop moment is reported, not fitted",
            "clearance": "fit class chosen by inspection (pick), no params.yaml value",
            "ratchet": "inspection only"}


def slope_through_origin(x: np.ndarray, y: np.ndarray) -> float:
    x, y = np.asarray(x, float), np.asarray(y, float)
    d = float(np.dot(x, x))
    if d <= 0:
        raise ValueError("slope: all x are zero")
    return float(np.dot(x, y) / d)


def measured(test: str, entry: dict) -> float:
    """One measured quantity per coupon, comparable with PRED_KEY[test]."""
    reps = entry.get("repeats") or []
    if not reps:
        raise ValueError("no repeats")
    if test == "press":
        x = np.concatenate([r["displacement_mm"] for r in reps])
        y = np.concatenate([r["force_n"] for r in reps])
        return slope_through_origin(x, y)
    if test == "moment_angle":
        x = np.radians(np.concatenate([r["angle_deg"] for r in reps]))
        y = np.concatenate([r["moment_nmm"] for r in reps])
        upto = entry.get("fit_up_to_deg")
        if upto is not None:
            keep = np.abs(np.degrees(x)) <= float(upto)
            x, y = x[keep], y[keep]
        return slope_through_origin(x, y)
    if test in ("tip_drag", "pick"):
        n = np.concatenate([r["normal_n"] for r in reps])
        t = np.concatenate([r["tangential_n"] for r in reps])
        return float(np.mean(t / n))
    if test == "force_compression":
        s = np.concatenate([r["strain"] for r in reps])
        f = np.concatenate([r["force_n"] for r in reps])
        keep = (s >= 0.1) & (s <= 0.6)
        return float(np.mean(f[keep]))
    if test == "tensile":
        k = slope_through_origin(np.concatenate([r["extension_mm"] for r in reps]),
                                 np.concatenate([r["force_n"] for r in reps]))
        area = float(entry["width_mm"]) * float(entry["thickness_mm"])
        return k * float(entry["gauge_mm"]) / area           # MPa
    raise ValueError(f"test {test}: no measured quantity in this skeleton")


def fit(measurements: dict, manifest: dict) -> tuple[dict[str, dict], list[dict]]:
    """Per params.yaml key: {factor, residual_pct, residual_kind, coupons, held_out}; and the
    coupons not fitted here with the reason."""
    cmap = manifest["coupons"]
    per_key: dict[str, list[tuple[str, float, float, bool]]] = {}
    skipped = []
    for cid, entry in (measurements.get("coupons") or {}).items():
        if cid not in cmap:
            skipped.append({"id": cid, "reason": "not in the manifest"})
            continue
        c = cmap[cid]
        test = c["test"]
        if test in NOT_HERE or test not in PRED_KEY:
            skipped.append({"id": cid, "reason": NOT_HERE.get(test, f"test {test} not fitted here")})
            continue
        key = str(c.get("fits") or "").split(",")[0].strip()
        if not re.fullmatch(r"[A-Za-z0-9_.]+", key) or "." not in key:
            skipped.append({"id": cid, "reason": f"no params.yaml key ({c.get('fits')!r})"})
            continue
        if test == "press" and (c.get("prediction") or {}).get("method") == "tendon_curl":
            skipped.append({"id": cid, "reason": "tendon_curl: the press is gravity-dominated "
                            "(expected tip force under 0.05 N at 20 mm); MJCF fit of the curl "
                            "against tendon force in biogripper/sim/calibrate.py"})
            continue
        pred = (c.get("prediction") or {}).get(PRED_KEY[test])
        if pred is None or not entry.get("repeats"):
            skipped.append({"id": cid, "reason": f"no prediction {PRED_KEY[test]} or no repeats"})
            continue
        try:
            m = measured(test, entry)
        except (KeyError, ValueError) as e:
            skipped.append({"id": cid, "reason": f"measurement: {e}"})
            continue
        per_key.setdefault(key, []).append((cid, float(pred), m, bool(c.get("held_out"))))
    out: dict[str, dict] = {}
    for key, rows in per_key.items():
        fit_rows = [r for r in rows if not r[3]]
        held = [r for r in rows if r[3]]
        if not fit_rows:
            skipped += [{"id": r[0], "reason": f"{key}: only the held-out coupon measured"} for r in rows]
            continue
        logs = [math.log(m / p) for _, p, m, _ in fit_rows if m > 0 and p > 0]
        if not logs:
            continue
        factor = math.exp(sum(logs) / len(logs))
        if held:
            errs = [100.0 * (p * factor - m) / m for _, p, m, _ in held if m != 0]
            resid, kind = max(errs, key=abs), "held_out"
        else:
            mu = sum(logs) / len(logs)
            resid = 100.0 * math.sqrt(sum((x - mu) ** 2 for x in logs) / len(logs))
            kind = "spread"
        out[key] = {"factor": factor, "residual_pct": round(resid, 2), "residual_kind": kind,
                    "coupons": [r[0] for r in fit_rows], "held_out": [r[0] for r in held],
                    "ratios": {r[0]: round(r[2] / r[1], 4) for r in rows}}
    return out, skipped


def leaf_value(params: dict, key: str) -> float:
    node = params
    for k in key.split("."):
        node = node[k]
    if not isinstance(node, dict) or "value" not in node:
        raise KeyError(f"{key}: not a {{value, source}} leaf")
    return float(node["value"])


def update_params_text(text: str, key: str, new_leaf: dict) -> str:
    """Replace the inline `{value: ..., source: ...}` leaf at dotted `key`, keeping every other
    line (comments included). Raises KeyError when the key or an inline leaf is not found."""
    parts = key.split(".")
    stack: list[tuple[int, str]] = []
    lines = text.splitlines(keepends=True)
    pat = re.compile(r"^(\s*)([A-Za-z0-9_]+):(.*)$")
    for i, line in enumerate(lines):
        m = pat.match(line)
        if not m or line.lstrip().startswith("#"):
            continue
        ind, name, rest = len(m.group(1)), m.group(2), m.group(3)
        while stack and stack[-1][0] >= ind:
            stack.pop()
        path = [n for _, n in stack] + [name]
        if path == parts:
            mm = re.match(r"^(\s*)(\{[^}]*\})(.*)$", rest)
            if not mm:
                raise KeyError(f"{key}: leaf is not an inline {{value, source}} mapping")
            flow = "{" + ", ".join(f"{k}: {_fmt(v)}" for k, v in new_leaf.items()) + "}"
            lines[i] = f"{m.group(1)}{name}:{mm.group(1)}{flow}{mm.group(3)}" + ("\n" if line.endswith("\n") else "")
            return "".join(lines)
        stack.append((ind, name))
    raise KeyError(f"{key}: not found")


def _fmt(v) -> str:
    if isinstance(v, float):
        return f"{v:.6g}"
    if isinstance(v, list):
        return "[" + ", ".join(str(x) for x in v) + "]"
    return str(v)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("measurements", type=pathlib.Path)
    ap.add_argument("--manifest", type=pathlib.Path, default=MANIFEST)
    ap.add_argument("--params", type=pathlib.Path, default=PARAMS)
    ap.add_argument("--dry-run", action="store_true", help="print the fits, write nothing")
    a = ap.parse_args(argv)
    meas = yaml.safe_load(a.measurements.read_text())
    manifest = yaml.safe_load(a.manifest.read_text())
    date = str(meas.get("date") or dt.date.today().isoformat())
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
        print(f"measurement date {date!r} is not YYYY-MM-DD", file=sys.stderr)
        return 2
    text = a.params.read_text()
    params = yaml.safe_load(text)
    fits, skipped = fit(meas, manifest)
    print(f"{'params.yaml key':58s} {'old':>12s} {'new':>12s} {'factor':>8s} {'resid %':>8s}  kind")
    for key, r in sorted(fits.items()):
        try:
            old = leaf_value(params, key)
        except KeyError as e:
            print(f"{key}: {e}", file=sys.stderr)
            continue
        new = old * r["factor"]
        print(f"{key:58s} {old:12.6g} {new:12.6g} {r['factor']:8.4f} {r['residual_pct']:8.2f}  "
              f"{r['residual_kind']} ({', '.join(r['coupons'])}; held out {', '.join(r['held_out']) or '-'})")
        leaf = {"value": new, "source": f"coupon-{date}", "residual_pct": r["residual_pct"],
                "residual_kind": r["residual_kind"], "previous": old}
        text = update_params_text(text, key, leaf)
    for s in skipped:
        print(f"not fitted here: {s['id']}: {s['reason']}")
    if a.dry_run:
        print("dry run: params.yaml not written")
        return 0
    yaml.safe_load(text)   # still valid YAML
    a.params.write_text(text)
    print(f"wrote {a.params}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
