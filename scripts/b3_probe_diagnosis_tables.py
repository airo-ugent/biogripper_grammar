"""Tables of docs/research/2026-10-20-probe-diagnosis.md from the diagnosis output.

    uv run python scripts/b3_probe_diagnosis_tables.py experiments/archive/b3-probe-diagnosis-2026-10-20.json \\
        > experiments/archive/b3-probe-diagnosis-2026-10-20.txt
"""
import json
import math
import sys
from collections import Counter

import numpy as np

from biogripper.search.descriptors import cell_index, load_config

EDGES = load_config()["b3"]["edges"]
CONTACT_N = 0.05     # a finger "touches" the fixed cylinder above this mean normal force at g = 1
SAT = 0.99           # an actuator "at its limit" above this fraction of its maximum


def grip_cause(r: dict) -> str:
    """Why the grip at g = 1 on the fixed cylinder stays below 10 N (None: it reaches 10 N)."""
    if r["reaches_10n"]:
        return "reaches 10 N"
    g = r["grip_g1"]
    per = g["per_finger_n"]
    touching = sum(f > CONTACT_N for f in per)
    acts = [a for a in g["actuators"] if a["kind"] != "wrist"]
    if not acts:
        return "no grip actuator"
    if touching == 0:
        return "no finger touches the cylinder"
    if touching < len(per):
        return f"{len(per) - touching} of {len(per)} fingers miss the cylinder"
    lim = sum(g["limits_active"])
    if all(a["frac"] >= SAT for a in acts):
        return "every finger touches, actuators at their limit" + (" with joint limits active" if lim else "")
    return "every finger touches, actuators below their limit"


def summary(D: dict, key: str) -> dict:
    rows = [r["probe"][key] for r in D["designs"] if key in r["probe"]]
    held_rest = sum(p["probe_grasp"] == "held" for p in rows)
    lost = Counter(p["probe_lost_axes"] for p in rows)
    kept = [p for p in rows if p["probe_grasp"] == "held" and p["probe_lost_axes"] == 0]
    b3 = [p["lateral_stiffness_n_per_mm"] for p in kept]
    bins = Counter(cell_index(p["lateral_stiffness_n_per_mm"], EDGES) for p in rows)
    fin = [abs(x) for p in rows for x in p["probe_disp_raw_mm"] if math.isfinite(x)]
    return {"n": len(rows), "held_at_rest": held_rest, "lost0": lost[0], "lost1": lost[1], "lost2": lost[2],
            "kept_b3": b3, "bins": [bins[i] for i in range(5)], "max_raw": max(fin) if fin else float("nan")}


def b3_at(p: dict, cap: float) -> float:
    """b3 of one probe record re-capped at `cap` mm (the cap is post-processing of the raw
    displacements; a "none" grasp takes the lost value)."""
    f = p["lateral_stiffness_n_per_mm"] * float(np.mean(p["probe_disp_mm"]))   # the probe force
    if p["probe_grasp"] == "none" and not all(math.isfinite(x) for x in p["probe_disp_raw_mm"]):
        return f / cap
    return f / float(np.mean([float(np.clip(x, 0.01, cap)) for x in p["probe_disp_raw_mm"]]))


def before_after(D: dict, keys, who: str) -> None:
    rows = [r for r in D["designs"] if who == "all" or r["label"].startswith("blind")]
    print("| probe | cap mm | held at rest | both axes kept | one axis lost | both lost or no grasp | bins 0 / 1 / 2 / 3 / 4 | b3 of the kept grasps, N/mm |")
    print("|---|---|---|---|---|---|---|---|")
    for k in keys:
        for cap in (50.0, 100.0):
            ps = [r["probe"][k + "@50"] for r in rows]
            lost = [sum(math.isfinite(x) and x >= cap for x in p["probe_disp_raw_mm"]) if p["probe_grasp"] != "none"
                    or all(math.isfinite(x) for x in p["probe_disp_raw_mm"]) else 2 for p in ps]
            b3 = [b3_at(p, cap) for p in ps]
            bins = Counter(cell_index(v, EDGES) for v in b3)
            kept = sorted(round(v, 3) for v, n in zip(b3, lost, strict=True) if n == 0)
            print(f"| {k} | {int(cap)} | {sum(p['probe_grasp'] == 'held' for p in ps)} | {lost.count(0)} | {lost.count(1)} | "
                  f"{lost.count(2)} | {' / '.join(str(bins[i]) for i in range(5))} | {kept} |")


def fmt_b3(v: list) -> str:
    if not v:
        return "none"
    return f"{min(v):.3g} / {float(np.median(v)):.3g} / {max(v):.3g}"


def main(path: str) -> None:
    with open(path) as fh:
        D = json.load(fh)
    try:
        with open("experiments/archive/b3-probe-2026-10-19.json") as fh:
            old = {r["design_id"]: r for r in json.load(fh)}
        same = [r for r in D["designs"] if r["design_id"] in old]
        dev = max(abs(a - b) for r in same for a, b in zip(r["probe"]["step@50"]["probe_disp_raw_mm"],
                                                            old[r["design_id"]]["raw_mm"], strict=True))
        dg = max(abs(r["g_star"] - old[r["design_id"]]["g_star"]) for r in same)
        print(f"# Reproduction of the 2026-10-19 survey: {len(same)} of {len(D['designs'])} designs matched by design_id; "
              f"largest |raw displacement difference| {dev:.3g} mm, largest |g* difference| {dg:.3g}")
        print()
    except FileNotFoundError:
        pass
    print("# Contact test: 30 mm cylinder on a box, weight + 5 N down (contact_test)")
    print("| cylinder contact | mass kg | penetration at weight, mm | at weight + 5 N, mm | k, N/mm | contact friction (box 1.0, cylinder 0.5) |")
    print("|---|---|---|---|---|---|")
    ct = D["contact_test"]
    for a, b in zip(ct[0::2], ct[1::2], strict=True):
        print(f"| {a['priority']} | {a['mass_kg']} | {a['penetration_mm']:.4f} | {b['penetration_mm']:.4f} | {b['k_n_per_mm']:.3g} | {b['contact_friction']:.2g} |")
    print()
    print("# Variants: 42 designs each (probe key -> counts)")
    print("| variant | held at rest | 0 / 1 / 2 axes lost | b3 of the grasps kept on both axes, min / median / max (N/mm) | bins 0-4 | largest raw displacement, mm |")
    print("|---|---|---|---|---|---|")
    keys = list(D["designs"][0]["probe"])
    for k in keys:
        s = summary(D, k)
        print(f"| {k} | {s['held_at_rest']} | {s['lost0']} / {s['lost1']} / {s['lost2']} | {fmt_b3(s['kept_b3'])} | "
              f"{' '.join(map(str, s['bins']))} | {s['max_raw']:.4g} |")
    print()
    for who in ("all", "blind"):
        print(f"# Before and after ({who}: {'42' if who == 'all' else '40 blind'} designs; cap 100 re-capped from the raw displacements)")
        before_after(D, ["step", "held_ramp", "held_ramp+deep+gap"], who)
        print()
    print("# Placement variants: designs that reach 10 N on the fixed cylinder with that placement (all 42 / blind 40)")
    print("| placement | reach 10 N | blind reach 10 N | held at rest (held_ramp) | kept on both axes at 5 N |")
    print("|---|---|---|---|---|")
    base = [r["reaches_10n"] for r in D["designs"]]
    blind_b = [r["reaches_10n"] for r in D["designs"] if r["label"].startswith("blind")]
    s0 = summary(D, "held_ramp@50")
    print(f"| default (engage 40 mm, tool axis) | {sum(base)} | {sum(blind_b)} | {s0['held_at_rest']} | {s0['lost0']} |")
    for name in D["designs"][0]["force_target_by_place"]:
        ft = [r["force_target_by_place"][name]["reaches_10n"] for r in D["designs"]]
        fb = [r["force_target_by_place"][name]["reaches_10n"] for r in D["designs"] if r["label"].startswith("blind")]
        sv = summary(D, name + "@50")
        print(f"| {name} | {sum(ft)} | {sum(fb)} | {sv['held_at_rest']} | {sv['lost0']} |")
    print()
    print("# Fixture and control: step push trace (ms, x mm, gripper-cylinder normal N)")
    for r in D["designs"]:
        if "push_trace_step" in r:
            print(r["label"], r["design_id"], [[t, round(x, 2), round(f, 2)] for t, x, f in r["push_trace_step"]])
    print()
    print("# Ramp traces, x axis, held_ramp at g* (force N, x mm, tilt deg, contact N), designs held at rest")
    for r in D["designs"]:
        if r["probe"]["held_ramp@50"]["probe_grasp"] != "held":
            continue
        for k, tr in r["ramp_trace"].items():
            brk = next((f for f, x, _, _ in tr if abs(x) > 1.0), None)
            print(r["label"], r["design_id"], k, "breakaway (first 0.5 N step with |x| > 1 mm):", brk,
                  [[round(v, 2) for v in t] for t in tr])
    print()
    print("# Per design")
    print("| label | design_id | b1 | fingers | mount | locks | g* | F at g* N | grip cause | per-finger N at g=1 | joint limits active | actuator frac | rest tips (r mm, depth below top mm) | step@50 raw x, y mm | rest drift step mm | held_ramp@50 grasp, b3 | deep+gap: g*, grasp, b3 |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in D["designs"]:
        g = r["grip_g1"]
        st, hr, dg = r["probe"]["step@50"], r["probe"]["held_ramp@50"], r["probe"]["held_ramp+deep+gap@50"]
        print(f"| {r['label']} | {r['design_id']} | {r['b1']} | {r['fingers']} | {r['mount']} | {r['locks']} | "
              f"{r['g_star']:.3g} | {r['force_at_g_star_n']:.2f} | {grip_cause(r)} | "
              f"{[round(x, 2) for x in g['per_finger_n']]} | {g['limits_active']}/{g['finger_joints']} | "
              f"{[round(a['frac'], 2) for a in g['actuators']]} | {[[round(x) for x in t] for t in r['rest_tips_mm']]} | "
              f"{[round(x, 1) for x in st['probe_disp_raw_mm']]} | {st['probe_rest_drift_mm']:.1f} | "
              f"{hr['probe_grasp']}, {hr['lateral_stiffness_n_per_mm']:.3g} | "
              f"{r['force_target_by_place']['held_ramp+deep+gap']['g_star']:.3g}, {dg['probe_grasp']}, "
              f"{dg['lateral_stiffness_n_per_mm']:.3g} |")
    print()
    print("# Grip-target causes (designs that do not reach 10 N)")
    c = Counter(grip_cause(r) for r in D["designs"])
    for k, v in c.most_common():
        print(f"| {k} | {v} |")
    blind = [r for r in D["designs"] if r["label"].startswith("blind")]
    print("blind:", Counter(grip_cause(r) for r in blind).most_common())
    print("blind with g* = 1.0:", sum(r["g_star"] == 1.0 for r in blind), "of", len(blind))
    print("blind held at rest (step, held_ramp):", sum(r["probe"]["step@50"]["probe_grasp"] == "held" for r in blind),
          sum(r["probe"]["held_ramp@50"]["probe_grasp"] == "held" for r in blind))
    print("blind held at rest, by reaches_10n:",
          Counter((r["reaches_10n"], r["probe"]["held_ramp@50"]["probe_grasp"]) for r in blind))
    print("blind grip at g=1 (N) for g* = 1.0:", sorted(round(r["force_at_g_star_n"], 2) for r in blind if not r["reaches_10n"]))
    no = [r for r in blind if not r["reaches_10n"]]

    def tip_class(t):
        rad, depth = t
        if depth < 0:
            return "above the top"
        if depth > 100:
            return "below the bottom"
        return "beside (r > 25 mm)" if rad > 25 else "at the cylinder"

    rest = [t for r in no for t in r["rest_tips_mm"]]
    print(f"blind g* = 1.0, fingertips at rest: {len(rest)}, {dict(Counter(tip_class(t) for t in rest))}, "
          f"median radius {float(np.median([t[0] for t in rest])):.0f} mm")
    nc = [r for r in no if grip_cause(r) == "no finger touches the cylinder"]
    g1 = [t for r in nc for t in r["grip_g1"]["tips_mm"]]
    print(f"no-contact designs, fingertips at g = 1: {len(g1)}, {dict(Counter(tip_class(t) for t in g1))}")
    allsat = sum(all(a["frac"] >= SAT for a in r["grip_g1"]["actuators"] if a["kind"] != "wrist") for r in no)
    print(f"blind g* = 1.0 with every grip actuator at >= {SAT:.0%} of its maximum at g = 1: {allsat} of {len(no)}; "
          f"below: {[(r['label'], [round(a['frac'], 2) for a in r['grip_g1']['actuators']]) for r in no if not all(a['frac'] >= SAT for a in r['grip_g1']['actuators'] if a['kind'] != 'wrist')]}")
    print(f"blind g* = 1.0 with locks: {sum(r['locks'] > 0 for r in no)}; with a finger joint at its limit at g = 1: "
          f"{sum(sum(r['grip_g1']['limits_active']) > 0 for r in no)}")
    dr = sorted(r["probe"]["held_ramp@50"]["probe_rest_drift_mm"] for r in blind if r["probe"]["held_ramp@50"]["probe_grasp"] == "none")
    print(f"blind 'none' under held_ramp: {len(dr)}, rest drift mm {[round(x) for x in dr]}")
    dp = Counter(r["force_target_by_place"]["held_ramp+deep+gap"]["reaches_10n"] for r in blind)
    print(f"blind reaching 10 N with deep+gap placement: {dp[True]} of {len(blind)}")


if __name__ == "__main__":
    main(sys.argv[1])
