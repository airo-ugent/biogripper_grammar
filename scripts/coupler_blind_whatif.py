"""What-if for prereg item 20, docs/decisions/2026-10-23-coupler-in-blind-draws.md. Writes nothing.

    uv run --env-file ~/.config/biogripper/env python scripts/coupler_blind_whatif.py [--variant nylon_only|force_nylon|strip_too|all_palms|none]

What-if (no registry or rules change): the coupler `available` in memory, and derive joining
the palm's nylon_0_7 spool tendons on one coupler where there are at least two (the validator's
coupler rules: palm, >= 2 tendons, same parameters, inputs = count, nylon_0_7 only).
Variant "force_nylon" also sets every palm route's tendon to nylon_0_7 (one servo per gripper
everywhere), to show what the nylon-only rule costs.

Item 28 (a), 2026-11-04 (docs/decisions/2026-11-04-coupler-strip-tendons.md): "strip_too" joins
a palm's spool tendons on one coupler where they are at least two and of one kind (all nylon_0_7
or all tpu_strip); a palm mixing the two keeps its spools. "all_palms" couples every palm with
at least two spool tendons, mixed or not, so the validator's one-kind rule rejects the mixed
ones and the sampler draws again. A strip yoke whose drawn `pitch_radius_mm` is under
`CouplerCAD.min_pitch_radius_mm` takes the affine map of [4, floor) onto [floor, 10] (no random
number). "none" is the baseline (no wrapper). `--mixing` prints, on the baseline palms, the
stretch difference a mixed coupler would have to absorb against the yoke's tilt travel."""
import argparse
import collections
import hashlib
import math

import numpy as np

import biogripper.grammar.rules as R
import biogripper.grammar.sampler as S
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.effective import coupler_tendons, spool_count
from biogripper.grammar.schema import Brick
from biogripper.search.descriptors import (
    b1_class,
    b2_slenderness,
    cell_index,
    load_config,
    quantile_edges,
)

ap = argparse.ArgumentParser()
ap.add_argument("--variant", choices=["nylon_only", "force_nylon", "strip_too", "all_palms", "none"],
                default="nylon_only")
ap.add_argument("--mixing", action="store_true")
a = ap.parse_args()

reg = load_registry()
reg["coupler"] = reg["coupler"].model_copy(update={"status": "available"})
orig = R.derive


def coupler_params(rng):
    from biogripper.compiler.cad.kit import servo
    spec = reg["coupler"]
    p = R.sample_params(rng, spec.model_copy(update={"params": {
        k: v for k, v in spec.params.items() if k not in ("inputs", "servo")}}))
    p["servo"] = "xl330_m288"           # decided item 20: XL330 for G1
    s = servo("xl330_m288")
    r_min = float(s["horn_bolt_circle_mm"]) / 2 + (2 * float(s["horn_screw_d_mm"]) + 0.4) / 2 + 0.8
    lo, hi = R._range(spec, "spool_radius_mm")
    p["spool_radius_mm"] = R._uniform(rng, max(lo, r_min + R.MARGIN_MM), hi)
    return p


def derive(rng, reg_, mount, prov, finger_count=None):
    d = orig(rng, reg_, mount, prov, finger_count=finger_count)
    if d.hub is None:
        return d
    ts = [t for f in d.fingers for t in f.tendons if t.actuator.type == "spool"]
    if a.variant == "force_nylon":
        for t in ts:
            t.route.params["tendon"] = "nylon_0_7"
    kinds = [str(R.with_defaults(t.route, reg_["route"]).get("tendon", "nylon_0_7")) for t in ts]
    if a.variant in ("nylon_only", "force_nylon"):
        ts = [t for t, k in zip(ts, kinds, strict=True) if k == "nylon_0_7"]
    elif a.variant == "strip_too" and len(set(kinds)) > 1:
        return d
    if len(ts) < 2:
        return d
    p = coupler_params(rng)
    p["inputs"] = len(ts)
    for t in ts:
        t.actuator = Brick(type="coupler", params=dict(p))
    if "tpu_strip" in kinds and len(set(kinds)) == 1:
        _strip_pitch_floor(d, reg_, ts)
    return d


def _strip_pitch_floor(d, reg_, ts):
    from biogripper.compiler.cad.actuator import CouplerCAD
    from biogripper.grammar.effective import coupler_context, with_context

    cp = with_context(ts[0].actuator, reg_, coupler_context(d, reg_))
    floor = CouplerCAD().min_pitch_radius_mm(cp)
    R0 = float(cp["pitch_radius_mm"])
    if floor is None or R0 >= floor:
        return
    lo, hi = R._range(reg_["coupler"], "pitch_radius_mm")
    R1 = round(floor + (R0 - lo) / (floor - lo) * (hi - floor), 4)
    for t in ts:
        t.actuator.params["pitch_radius_mm"] = R1


if a.variant != "none":
    S.derive = derive
fails = collections.Counter()

# first error of every rejected derivation
orig_validate = S.validate


def val(d, reg_, library=None):
    r = orig_validate(d, reg_, library=library)
    if not r.ok:
        fails[r.errors[0][:90]] += 1
    return r


S.validate = val
ds = S.sample_blind(2000, 1001, reg)
print("variant", a.variant, "n", len(ds), "rejected", S.sample_blind.rejected,
      "validity_per_derivation", round(len(ds) / (len(ds) + S.sample_blind.rejected), 4))
print("first rejection errors", fails.most_common(8))
ids = [d.design_id for d in ds]
print("sha", hashlib.sha256("\n".join(ids).encode()).hexdigest()[:16], "first", ids[0], "last", ids[-1])
palms = [d for d in ds if d.hub is not None]
cpl = [d for d in palms if coupler_tendons(d)]
print("palms", len(palms), "with coupler", len(cpl),
      "inputs", dict(collections.Counter(len(coupler_tendons(d)) for d in cpl)),
      "bay servos", dict(sorted(collections.Counter(spool_count(d) for d in palms).items())))
cfg = load_config()
b2 = np.array([b2_slenderness(d, reg) for d in ds])
q = quantile_edges(b2, int(cfg["b2"]["bins"]))
print(f"b2 min {b2.min():.2f} median {np.median(b2):.2f} mean {b2.mean():.2f} max {b2.max():.2f}")
print("quantile edges", q)
for name, e in (("yaml", cfg["b2"]["edges"]), ("quantile", q)):
    print(name, e, np.bincount([cell_index(v, e) for v in b2], minlength=5).tolist())
tab = np.zeros((6, 5), int)
for d, v in zip(ds, b2, strict=True):
    tab[b1_class(d), cell_index(v, q)] += 1
print("b1 x b2", tab.tolist())
print("re-validated invalid", sum(not orig_validate(d, reg).ok for d in ds))
if a.variant == "none":
    from biogripper.grammar.bricks import load_registry as _lr

    base = S.sample_blind(2000, 1001, _lr())
    print("baseline with the registry as is: sha",
          hashlib.sha256("\n".join(x.design_id for x in base).encode()).hexdigest()[:16])
if a.mixing:
    # stretch a coupled tendon takes at the readiness load (0.6 stall / (r n), XL330 at the
    # coupler YAML default r 10 mm), straight path from the yoke to the anchor estimated as the
    # chain to the anchor segment + the root (20 mm) + the palm and bay drum (30.3 mm)
    from biogripper.compiler.cad.actuator import CouplerCAD
    from biogripper.grammar.effective import strip_section_mm
    from biogripper.grammar.validate import chain_lengths_mm

    E_TPU, E_NYLON = 26.0, 2500.0          # MPa: params.yaml default; nylon 6 monofilament ESTIMATE
    A_NYLON = math.pi * 0.35 ** 2
    stall = 0.52
    rows = collections.Counter()
    excess = []
    for d in palms:
        ts = [(f, t) for f in d.fingers for t in f.tendons if t.actuator.type in ("spool", "coupler")]
        if len(ts) < 2:
            continue
        n = len(ts)
        F = 0.6 * stall / 0.010 / n
        st = []
        for f, t in ts:
            rp = R.with_defaults(t.route, reg["route"])
            L = sum(chain_lengths_mm(f, reg)[: t.anchor_segment + 1]) + 20.0 + 30.3
            if str(rp.get("tendon", "nylon_0_7")) == "tpu_strip":
                w, th = strip_section_mm(float(rp["channel_mm"]))
                st.append(("s", F * L / (E_TPU * w * th)))
            else:
                st.append(("n", F * L / (E_NYLON * A_NYLON)))
        kinds = "".join(sorted(k for k, _ in st))
        dl = max(v for _, v in st) - min(v for _, v in st)
        eq = CouplerCAD().equalise_mm({"inputs": n, "pitch_radius_mm": 6.0})
        eq10 = CouplerCAD().equalise_mm({"inputs": n, "pitch_radius_mm": 10.0})
        cls = "mixed" if len(set(kinds)) > 1 else ("strip" if kinds[0] == "s" else "nylon")
        rows[(cls, "n")] += 1
        rows[(cls, "over_R6")] += dl > eq
        rows[(cls, "over_R10")] += dl > eq10
        excess.append((cls, dl))
    print("mixing (palm class: palms, stretch difference over the tilt travel at R 6 / R 10)",
          {c: (rows[(c, "n")], rows[(c, "over_R6")], rows[(c, "over_R10")]) for c in ("nylon", "strip", "mixed")})
    for c in ("nylon", "strip", "mixed"):
        v = np.array([x for k, x in excess if k == c])
        if len(v):
            print(c, "stretch difference mm: median", round(float(np.median(v)), 2),
                  "p10", round(float(np.percentile(v, 10)), 2), "p90", round(float(np.percentile(v, 90)), 2))
