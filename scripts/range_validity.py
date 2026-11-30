"""Range validity: how often draws from the brick parameter ranges pass the validators.

Usage:
    uv run python scripts/range_validity.py [--n 400] [--blind 2000] [--seed 1001]
        [--out experiments/archive/range-validity-2026-10-20.md] [--json out.json] [--label x]
    uv run python scripts/range_validity.py --bricks tip_nail_scoop --n 2000 --out <file.md>
        (named bricks of any status only: standalone and on the brick's bench, 2026-10-20)

Measurements (docs/decisions/2026-10-20-parameter-ranges.md):

1. Per segment family: `--n` designs derived (`rules.derive`, the blind sampler's derivation)
   with that family as the only usable segment family, validated. Reported: the share of
   fingers whose chain fails the family's own `check()` (validator `brick_geometry`), the
   design validity, the first failing check and, per check message, the parameters that
   separate failing from passing segments (median over failing vs passing).
2. Per non-segment brick with a template `check()`: `--n` draws uniform in the YAML ranges
   (`rules.sample_params`), checked standalone as the validator checks them ("YAML uniform"),
   and the same brick as `derive` draws it inside the blind designs of 3 ("as derived").
3. Blind overall: `--blind` derivations as `sampler.blind_stream` draws them (class, mount,
   derive), validated; the validity rate and the first error of each rejected design.

Numbers in messages are replaced by `#` so the same check groups together.
"""

from __future__ import annotations

import argparse
import collections
import json
import pathlib
import re
import statistics

import numpy as np

from biogripper.grammar.bricks import load_registry
from biogripper.grammar.effective import segment_context
from biogripper.grammar.rules import USABLE, derive, sample_params, segment_families
from biogripper.grammar.sampler import classes_for
from biogripper.grammar.schema import Brick, Provenance
from biogripper.grammar.validate import (
    _bricks,
    _checker,
    _geometry_is_warning,
    brick_geometry,
    validate,
)

NUM = re.compile(r"-?\d+(\.\d+)?")
MOUNTS = ("iso50", "rq85_finger")


def norm(msg: str) -> str:
    return NUM.sub("#", msg)


def geometry_errors(b, spec, ctx=None) -> list[str]:
    return [e for e in brick_geometry(b, spec, ctx) if not _geometry_is_warning(e)]


def _class_mount(rng, classes):
    _, ms, k = classes[int(rng.integers(len(classes)))]
    return ms[int(rng.integers(len(ms)))], k


def separating(fail_p: dict[str, list[dict]], pass_p: list[dict], top: int = 3) -> dict[str, str]:
    """Per failing message, the numeric parameters whose medians differ most (relative to the
    passing draws' spread) between failing and passing draws."""
    out = {}
    for msg, fps in fail_p.items():
        keys = [k for k in fps[0] if isinstance(fps[0][k], (int, float)) and not isinstance(fps[0][k], bool)]
        rows = []
        for k in keys:
            fv = [float(p[k]) for p in fps if k in p]
            pv = [float(p[k]) for p in pass_p if k in p]
            if len(fv) < 3:
                continue
            ref = pv if len(pv) >= 3 else fv
            spread = (max(ref) - min(ref)) or 1.0
            mf = statistics.median(fv)
            mp = statistics.median(pv) if pv else float("nan")
            rows.append((abs(mf - mp) / spread if pv else 0.0, k, mf, mp))
        rows.sort(reverse=True)
        out[msg] = ", ".join(f"{k} {mf:.3g} (pass {mp:.3g})" for _, k, mf, mp in rows[:top])
    return out


def segment_family(reg, fam: str, n: int, seed: int) -> dict:
    """`n` designs whose only usable segment family is `fam`."""
    sub = {k: (v.model_copy(update={"status": "template"})
               if v.family == "segment" and k != fam else v) for k, v in reg.items()}
    rng = np.random.default_rng(seed)
    classes = classes_for(MOUNTS)
    fingers = fails = valid = 0
    first = collections.Counter()
    design_first = collections.Counter()
    fail_p: dict[str, list[dict]] = collections.defaultdict(list)
    pass_p: list[dict] = []
    for _ in range(n):
        mount, k = _class_mount(rng, classes)
        d = derive(rng, sub, mount, Provenance(agent="blind"), finger_count=k)
        rep = validate(d, sub)
        valid += rep.ok
        if not rep.ok:
            design_first[norm(rep.errors[0].split(": ", 1)[-1])] += 1
        for f in d.fingers:
            fingers += 1
            msgs = []
            for s, p in zip(f.segments, segment_context(f, sub), strict=True):
                errs = geometry_errors(s, sub[s.type], p)
                if errs:
                    msgs.append(errs[0])
                    fail_p[norm(errs[0])].append(p)
                else:
                    pass_p.append(p)
            if msgs:
                fails += 1
                first[norm(msgs[0])] += 1
    return {"brick": fam, "kind": "segment", "draws": fingers, "fail": fails,
            "valid_designs": valid, "designs": n, "first": first.most_common(4),
            "design_first": design_first.most_common(4),
            "params": separating(fail_p, pass_p)}


def standalone(reg, name: str, n: int, seed: int, bench: bool = False) -> dict:
    """With `bench`, each draw is also validated on its per-brick bench design
    (`sim.bench.brick_errors`, the context the per-brick archive validates in; a tip sits on the
    bench's vertebra chain) and the row carries `bench_fail` and `bench_first`."""
    spec = reg[name]
    rng = np.random.default_rng(seed)
    fails = bfails = 0
    first = collections.Counter()
    bfirst = collections.Counter()
    fail_p: dict[str, list[dict]] = collections.defaultdict(list)
    pass_p: list[dict] = []
    if bench:
        from biogripper.sim.bench import brick_errors, load_bench_config
        cfg = load_bench_config()
    for _ in range(n):
        b = Brick(type=name, params=sample_params(rng, spec))
        errs = geometry_errors(b, spec)
        p = {**{k: ps.default for k, ps in spec.params.items() if ps.default is not None}, **b.params}
        if errs:
            fails += 1
            first[norm(errs[0])] += 1
            fail_p[norm(errs[0])].append(p)
        else:
            pass_p.append(p)
        if bench:
            berrs = brick_errors(name, dict(b.params), reg, cfg)
            if berrs:
                bfails += 1
                bfirst[norm(re.sub(r"^.*?brick_geometry: ", "", berrs[0]))] += 1
    row = {"brick": name, "kind": spec.family, "draws": n, "fail": fails,
           "first": first.most_common(4), "params": separating(fail_p, pass_p)}
    if bench:
        row.update(bench_fail=bfails, bench_first=bfirst.most_common(4))
    return row


def blind(reg, n: int, seed: int) -> dict:
    """Blind derivations; also each non-segment brick's own check as `derive` draws it."""
    rng = np.random.default_rng(seed)
    classes = classes_for(MOUNTS)
    valid = 0
    first = collections.Counter()
    inst = collections.Counter()
    inst_fail = collections.Counter()
    for _ in range(n):
        mount, k = _class_mount(rng, classes)
        d = derive(rng, reg, mount, Provenance(agent="blind"), finger_count=k)
        rep = validate(d, reg)
        valid += rep.ok
        if not rep.ok:
            first[norm(re.sub(r"^finger # (segment # |tip |lock )?", "", norm(rep.errors[0])))] += 1
        for _, b in _bricks(d):
            if b.type in reg and reg[b.type].family != "segment":
                inst[b.type] += 1
                inst_fail[b.type] += bool(geometry_errors(b, reg[b.type]))
    return {"draws": n, "valid": valid, "first": first.most_common(10),
            "derived": {k: [inst[k], inst_fail[k]] for k in inst}}


def main(argv=None) -> dict:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--n", type=int, default=400)
    ap.add_argument("--blind", type=int, default=2000)
    ap.add_argument("--seed", type=int, default=1001)
    ap.add_argument("--out", default="experiments/archive/range-validity-2026-10-20.md")
    ap.add_argument("--json", default=None)
    ap.add_argument("--label", default="")
    ap.add_argument("--bricks", default=None,
                    help="comma-separated non-segment bricks, any status: YAML-uniform draws "
                         "checked standalone and on the brick's bench; no segment or blind runs")
    a = ap.parse_args(argv)
    reg = load_registry()
    if a.bricks:
        rows = [standalone(reg, k, a.n, a.seed, bench=True) for k in a.bricks.split(",")]
        res = {"label": a.label, "seed": a.seed, "n": a.n, "rows": rows}
        if a.json:
            pathlib.Path(a.json).write_text(json.dumps(res, indent=1))
        txt = render_bricks(res)
        if a.out:
            pathlib.Path(a.out).write_text(txt)
        print(txt)
        return res
    rows = [segment_family(reg, fam, a.n, a.seed) for fam in segment_families(reg)]
    others = sorted(k for k, s in reg.items() if s.family != "segment" and s.status in USABLE
                    and s.cad and _checker(s) is not None)
    rows += [standalone(reg, k, a.n, a.seed) for k in others]
    bl = blind(reg, a.blind, a.seed)
    res = {"label": a.label, "seed": a.seed, "n": a.n, "rows": rows, "blind": bl}
    if a.json:
        pathlib.Path(a.json).write_text(json.dumps(res, indent=1))
    if a.out:
        pathlib.Path(a.out).write_text(render(res))
    print(render(res))
    return res


def _pct(a: int, b: int) -> str:
    return f"{100.0 * a / b:.1f} %" if b else "n/a"


def render_bricks(res: dict) -> str:
    """`--bricks`: standalone (the template's default section) and on the brick's bench."""
    L = [f"## Range validity {res['label']}".rstrip(), "",
         (f"Seed {res['seed']}; {res['n']} YAML-uniform draws per brick, checked standalone and "
          f"on the brick's bench design (`sim.bench.brick_errors`)."), "",
         "| Brick | Draws | Standalone fails | On the bench fails | First failing check on the bench (count) |",
         "|---|---|---|---|---|"]
    for r in res["rows"]:
        fc = "; ".join(f"{m} ({c})" for m, c in r["bench_first"]) or "none"
        L.append(f"| {r['brick']} | {r['draws']} | {_pct(r['fail'], r['draws'])} | "
                 f"{_pct(r['bench_fail'], r['draws'])} | {fc} |")
    return "\n".join(L) + "\n"


def render(res: dict) -> str:
    b = res["blind"]
    head = (f"Seed {res['seed']}; {res['n']} draws per brick (segment families: designs with that "
            f"family only, counted per finger); blind: {b['draws']} derivations.")
    L = [f"## Range validity {res['label']}".rstrip(), "", head, "",
         "| Brick | Kind | Draws | Own check fails | As derived (instances, fails) | Valid designs | First failing check (count) |",
         "|---|---|---|---|---|---|---|"]
    for r in res["rows"]:
        vd = _pct(r["valid_designs"], r["designs"]) if "designs" in r else "n/a"
        der = b.get("derived", {}).get(r["brick"])
        dcol = f"{der[0]}, {_pct(der[1], der[0])}" if der else ("as in Own check" if r["kind"] == "segment" else "not drawn")
        fc = "; ".join(f"{m} ({c})" for m, c in r["first"][:2]) or "none"
        L.append(f"| {r['brick']} | {r['kind']} | {r['draws']} | {_pct(r['fail'], r['draws'])} | {dcol} | {vd} | {fc} |")
    L += ["", f"Blind overall: {b['valid']} of {b['draws']} valid ({100.0 * b['valid'] / b['draws']:.2f} %).", "",
          "First error of the rejected blind designs:", "", "| Error | Count |", "|---|---|"]
    L += [f"| {m} | {c} |" for m, c in b["first"]]
    L += ["", "Parameters behind each failing check (median over failing segments or draws, passing in brackets):", ""]
    for r in res["rows"]:
        for m, s in r["params"].items():
            L.append(f"- {r['brick']}: {m}: {s}")
    L += ["", "First validator error per segment-family run (design level):", ""]
    for r in res["rows"]:
        if "design_first" in r:
            L.append(f"- {r['brick']}: " + ("; ".join(f"{m} ({c})" for m, c in r["design_first"]) or "none"))
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    main()
