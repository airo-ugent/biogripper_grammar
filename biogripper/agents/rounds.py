"""Agent design rounds (plan Task 21, D5): folder, lead prompts, funnel files, selection, evaluation.

One round of the agent arm, `experiments/rounds/round-<nn>/`:
1. `new_round(n)`: `brief.md`, `agent-results.csv` (the arm's results so far), the agent arm's
   archive only (`archive.json`, `archive.png`), `last-round.json`, `state.json` and the
   design-lead's `directive-prompt.md`. The orchestrator saves the lead's answer as
   `directive.md` (this code never writes it).
2. `swarm.propose` -> `proposals.json`, `escalations.json`, `state.json`.
3. `run_funnel` -> `funnel.csv` (one row per proposal, a reason per drop), `candidates.json`,
   `candidates/<design_id>.json`, `funnel-stats.json`.
4. `select_prompt` -> `select-prompt.md`; the orchestrator saves the lead's answer as
   `selection.json` (`selected.json` is accepted too); `read_selection` checks it against the
   candidates.
5. `run_round` -> evaluates the selected K through `search.budget.Budget` (spec 8.1: proposals
   that never reach simulation are free; the funnel's drops are booked as free rejections, a
   DfM `fail` or a validator failure at evaluation is logged, not charged and replaced by the
   next candidate: the lead's optional `reserves` in its order, then `funnel_ranking`; each
   replacement is listed in `summary.json` `replacements`), inserts into the agent arm's archive
   (`experiments/archive/team/`), writes `results.csv`, `summary.json`, `archive-after.png`, and
   updates `experiments/rounds/{agent-results.csv, funnel.csv, qd.csv, designs/}`.

Isolation (spec 8.1, plan Task 24): only the agent arm's archive enters the round folder; every
prompt is checked against `FORBIDDEN` (the Task 24 audit pattern) before it is written, and
`new_round` refuses to run when `experiments/arms/` exists.
"""

from __future__ import annotations

import csv
import json
import pathlib
import re
import shutil
import string

from biogripper.grammar.schema import Design

from .swarm import (
    LEAD_WORKER,
    NOVELTY_MIN,
    Proposal,
    funnel,
    ingest,
    load_proposals,
    round_number,
    save_proposals,
)

REPO = pathlib.Path(__file__).resolve().parents[2]
ROUNDS_ROOT = REPO / "experiments" / "rounds"
ARCHIVE_ROOT = REPO / "experiments" / "archive" / "team"
BRIEF = REPO / "experiments" / "brief.md"
PROMPTS = REPO / "biogripper" / "agents" / "prompts"
FORBIDDEN = re.compile(r"blind-results|map_elites-results|workers-results|library-results|experiments/arms"
                       r"|archive/(blind|map_elites|workers|library)")
RESULT_COLS = ["round", "design_id", "parent", "agent", "worker", "score", "success", "quality", "damage", "cost",
               "effort", "b1", "b2", "b3", "cell", "target_cell", "archive_status", "dfm_status", "readiness",
               "rejection_reasons", "rationale", "lead_reason"]
FUNNEL_COLS = ["round", "proposed", "invalid", "duplicate", "near_copy", "dfm_fail", "survivors", "selected"]
QD_COLS = ["round", "simulated_total", "elites", "coverage", "qd_score", "best", "best_design_id", "dry_run"]
TOTAL_BUDGET, ROUNDS = 100, 10


class IsolationError(RuntimeError):
    pass


def check_isolation(text: str, where: str) -> None:
    m = FORBIDDEN.search(text)
    if m:
        raise IsolationError(f"{where} mentions {m.group(0)!r}: the agent arm must not see other arms (spec 8.1)")


# ----------------------------------------------------------------- small helpers


def _rel(p: pathlib.Path) -> str:
    try:
        return str(pathlib.Path(p).resolve().relative_to(REPO))
    except ValueError:
        return str(pathlib.Path(p).resolve())


def _abs(s: str) -> pathlib.Path:
    p = pathlib.Path(s)
    return p if p.is_absolute() else REPO / p


def _read_json(p: pathlib.Path, default=None):
    return json.loads(p.read_text()) if p.exists() else default


def _write_json(p: pathlib.Path, obj) -> None:
    p.write_text(json.dumps(obj, indent=2, default=str) + "\n")


def read_csv(p: pathlib.Path) -> list[dict]:
    if not p.exists():
        return []
    with p.open(newline="") as f:
        return list(csv.DictReader(f))


def write_csv(p: pathlib.Path, rows: list[dict], cols: list[str]) -> None:
    with p.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def _upsert(p: pathlib.Path, row: dict, cols: list[str], key: str = "round") -> None:
    rows = [r for r in read_csv(p) if str(r.get(key)) != str(row[key])] + [row]
    rows.sort(key=lambda r: int(r[key]))
    write_csv(p, rows, cols)


def load_archive(root: pathlib.Path, reg=None):
    from biogripper.search.archive import CompositionArchive

    root = pathlib.Path(root)
    if (root / "archive.parquet").exists():
        return CompositionArchive.load(root, reg=reg)
    return CompositionArchive(root, reg=reg)


def state(round_dir: pathlib.Path) -> dict:
    s = _read_json(pathlib.Path(round_dir) / "state.json")
    if s is None:
        raise FileNotFoundError(f"{round_dir}/state.json missing: create the round with `biogripper round --n`")
    return s


def _roots(round_dir: pathlib.Path) -> tuple[pathlib.Path, pathlib.Path]:
    s = state(round_dir)
    return _abs(s["rounds_root"]), _abs(s["archive_root"])


def evaluated_designs(rounds_root: pathlib.Path) -> dict[str, Design]:
    """Every design the agent arm has evaluated, from `rounds_root/designs/`."""
    out = {}
    for p in sorted((pathlib.Path(rounds_root) / "designs").glob("*.json")):
        d = Design.model_validate_json(p.read_text())
        out[d.design_id] = d
    for r in read_csv(pathlib.Path(rounds_root) / "agent-results.csv"):   # ids without a tree still dedupe
        out.setdefault(r["design_id"], None)
    return out


# ----------------------------------------------------------------- archive text


def archive_doc(arc) -> dict:
    from biogripper.search.descriptors import B1_LABELS

    rows = arc.elite_rows()
    cells = [{"cell": list(r["cell"]), "b1_label": B1_LABELS[r["cell"][0]], "design_id": r["design_id"],
              "score": round(r["score"], 4), "b1": r["b1"], "b2": round(r["b2"], 3), "b3": round(r["b3"], 4)}
             for r in sorted(rows, key=lambda r: r["cell"])]
    return {"arm": "team", **arc.summary(), "n_cells": arc.n_cells, "dims": arc.dims, "cells": cells,
            "gaps": gaps(arc)}


def grid_text(arc) -> str:
    from biogripper.search.descriptors import B1_LABELS

    n1, n2, n3 = arc.dims
    best = {tuple(r["cell"]): r["score"] for r in arc.elite_rows()}
    out = []
    for c1 in range(n1):
        out.append(f"b1 = {c1} ({B1_LABELS[c1]}); columns b3 bin 0..{n3 - 1}")
        for c2 in range(n2):
            cells = [f"{best[(c1, c2, c3)]:5.2f}" if (c1, c2, c3) in best else "    ." for c3 in range(n3)]
            out.append(f"  b2 bin {c2}: " + " ".join(cells))
    return "\n".join(out)


def gaps(arc) -> list[dict]:
    """(b1, b2) slices, empty first, then weak (best elite in the lowest third of the filled scores)."""
    import numpy as np

    from biogripper.search.descriptors import B1_LABELS

    rows = arc.elite_rows()
    q = float(np.quantile([r["score"] for r in rows], 1 / 3)) if len(rows) >= 3 else None
    out = []
    for c1 in range(arc.dims[0]):
        for c2 in range(arc.dims[1]):
            here = [r for r in rows if r["cell"][0] == c1 and r["cell"][1] == c2]
            if not here:
                out.append({"b1": c1, "b2": c2, "label": B1_LABELS[c1], "state": "empty"})
            elif q is not None and max(r["score"] for r in here) <= q:
                out.append({"b1": c1, "b2": c2, "label": B1_LABELS[c1], "state": "weak",
                            "best": round(max(r["score"] for r in here), 4), "filled_b3": len(here)})
    out.sort(key=lambda g: (g["state"] != "empty", g["b1"], g["b2"]))
    return out


def gaps_text(arc, limit: int = 40) -> str:
    gs = gaps(arc)
    if not gs:
        return "none"
    lines = [f"- (b1 {g['b1']} {g['label']}, b2 bin {g['b2']}): {g['state']}"
             + (f", best {g['best']}, {g['filled_b3']} b3 cells filled" if g["state"] == "weak" else "")
             for g in gs[:limit]]
    if len(gs) > limit:
        lines.append(f"- ... {len(gs) - limit} more in archive.json")
    return "\n".join(lines)


def _heatmap(arc, path: pathlib.Path) -> list[str]:
    from biogripper.sim.analysis import archive_heatmap

    return archive_heatmap(arc, path)


# ----------------------------------------------------------------- 1. new round


def new_round(n: int, root=ROUNDS_ROOT, *, archive_root=ARCHIVE_ROOT, brief=BRIEF, k: int = 10, workers: int = 8,
              per_worker: int = 5, total: int = TOTAL_BUDGET, rounds: int = ROUNDS, reg=None) -> pathlib.Path:
    """Create `round-<nn>/` and write `directive-prompt.md`; returns the folder."""
    root, archive_root = pathlib.Path(root), pathlib.Path(archive_root)
    if (root.parent / "arms").exists():
        raise IsolationError(f"{root.parent / 'arms'} exists: the other arms run only after round {rounds} (plan Task 24)")
    check_isolation(_rel(archive_root), "the archive path")
    rd = root / f"round-{n:02d}"
    rd.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(brief, rd / "brief.md")
    results = read_csv(root / "agent-results.csv")
    write_csv(rd / "agent-results.csv", results, RESULT_COLS)
    arc = load_archive(archive_root, reg)
    _write_json(rd / "archive.json", archive_doc(arc))
    restricted = _heatmap(arc, rd / "archive.png")
    prev = root / f"round-{n - 1:02d}"
    prev_summary = _read_json(prev / "summary.json") if n > 1 else None
    prev_state = _read_json(prev / "state.json", {}) if n > 1 else {}
    _write_json(rd / "last-round.json", prev_summary or {"round": n - 1, "note": "no earlier round"})
    escalated = prev_state.get("next_round_proposer") == "opus"
    old = _read_json(rd / "state.json", {})
    st = {**old, "round": n, "rounds_root": _rel(root), "archive_root": _rel(archive_root), "k": k,
          "workers": workers, "per_worker": per_worker, "proposer": "opus" if escalated else "qwen",
          "restricted_elites_in_heatmap": restricted}
    _write_json(rd / "state.json", st)
    simulated = sum(1 for r in results if r.get("archive_status") in ("new", "improved", "not_better"))
    if prev_summary:
        last = (f"round {prev_summary['round']}: {prev_summary['simulated']} simulated of {prev_summary['selected']} "
                f"selected from {prev_summary['proposed']} proposals; {prev_summary['cells_filled']} new cells, "
                f"QD-score delta {prev_summary['qd_delta']}; best {prev_summary.get('best_score_round')}; "
                "the per-design rows are the last round's lines of agent-results.csv")
    else:
        last = "none (first round)"
    esc = ""
    if escalated:
        esc = ("\nEscalation (spec 8.1): fewer than half of last round's worker candidates validated "
               f"({prev_state.get('propose', {}).get('valid_fraction')}). This round you also propose: write up "
               f"to 40 candidates to `{rd.resolve()}/lead-candidates.json` (`{{\"candidates\": [{{design, rationale, "
               "target_cell, parent}]}`, each checked with `uv run biogripper validate`); the funnel runs on them.\n")
    s = arc.summary()
    prompt = string.Template((PROMPTS / "lead_directive.md").read_text()).substitute(
        round=f"{n:02d}", round_dir=str(rd.resolve()), evaluated=len(results), prev=f"{n - 1:02d}",
        prev_note="none, this is the first round" if n == 1 else f"round {n - 1:02d}",
        elites=s["elites"], coverage=s["coverage"], qd_score=s["qd_score"], best=s["best_score"],
        grid=grid_text(arc), gaps=gaps_text(arc), last_round=last, k=k, simulated=simulated, total=total,
        rounds_left=max(0, rounds - n), workers=workers, per_worker=per_worker, novelty_min=NOVELTY_MIN,
        escalation=esc)
    check_isolation(prompt, "directive-prompt.md")
    (rd / "directive-prompt.md").write_text(prompt)
    return rd


# ----------------------------------------------------------------- 3. funnel files


def run_funnel(round_dir, reg=None, *, library: set[str] | None = None, novelty_min: float = NOVELTY_MIN,
               quick_dfm=None) -> tuple[list[Proposal], dict]:
    from biogripper.grammar.bricks import load_registry

    rd = pathlib.Path(round_dir)
    reg = reg if reg is not None else load_registry()
    rounds_root, archive_root = _roots(rd)
    n = round_number(rd)
    if (rd / "proposals.json").exists():
        props = load_proposals(rd / "proposals.json")
    elif (rd / "lead-candidates.json").exists():   # an Opus-only round (escalation)
        obj = json.loads((rd / "lead-candidates.json").read_text())
        obj = {"candidates": obj} if isinstance(obj, list) else obj
        props = ingest(obj, LEAD_WORKER, n, reg, library)
        save_proposals(props, rd / "proposals.json")
    else:
        raise FileNotFoundError(f"{rd}: no proposals.json (run `biogripper swarm propose`) and no lead-candidates.json")
    if library is not None:   # the frozen library: re-check every proposal against it
        from biogripper.grammar.validate import validate
        for p in props:
            if p.design is not None and p.valid:
                r = validate(p.design, reg, library=library)
                if not r.ok:
                    p.valid, p.reasons = False, list(r.errors)
    arc = load_archive(archive_root, reg)
    survivors, stats = funnel(props, evaluated_designs(rounds_root), reg, novelty_min=novelty_min,
                              quick_dfm=quick_dfm, archive=arc)
    rows = [{"worker": p.worker, "design_id": p.design_id or "", "valid": p.valid,
             "kept": p.drop is None, "drop": p.drop or "", "reason": p.drop_reason,
             "novelty": "" if p.novelty is None else p.novelty, "nearest": p.nearest or "", "dfm": p.dfm or "",
             "pred_b1": p.predicted.get("b1", ""), "pred_b2": p.predicted.get("b2", ""),
             "pred_cell_b2": p.predicted.get("cell_b2", ""), "slice": p.predicted.get("slice", ""),
             "target_cell": json.dumps(p.target_cell) if p.target_cell else ""} for p in props]
    write_csv(rd / "funnel.csv", rows, list(rows[0]) if rows else ["worker", "design_id", "drop", "reason"])
    save_proposals(survivors, rd / "candidates.json")
    (rd / "candidates").mkdir(exist_ok=True)
    for p in survivors:
        (rd / "candidates" / f"{p.design_id}.json").write_text(p.design.model_dump_json(indent=2) + "\n")
    stats = {"round": n, **stats, "novelty_min": novelty_min, "quick_dfm": quick_dfm is not None,
             "library": sorted(library) if library is not None else None}
    _write_json(rd / "funnel-stats.json", stats)
    return survivors, stats


# ----------------------------------------------------------------- 4. selection


def _cand_table(cands: list[Proposal]) -> str:
    head = "| design_id | worker | target cell | predicted b1 | predicted b2 (bin) | slice | b3 placeholder | novelty | quick DfM | mount | fingers | segments | wrist |"
    lines = [head, "|" + "---|" * 13]
    for p in cands:
        d, pr = p.design, p.predicted
        tc = p.target_cell or {}
        tcs = f"({tc.get('b1', '*')}, {tc.get('b2') if tc.get('b2') is not None else '*'}, " \
              f"{tc.get('b3') if tc.get('b3') is not None else '*'})" if tc else "-"
        segs = ",".join(sorted({s.type for f in d.fingers for s in f.segments}))
        lines.append(f"| {p.design_id} | {p.worker} | {tcs} | {pr.get('b1')} | {pr.get('b2')} ({pr.get('cell_b2')}) | "
                     f"{pr.get('slice', '')} | {pr.get('b3_placeholder')} | {p.novelty} | {p.dfm or 'not run'} | "
                     f"{d.mount.type} | {len(d.fingers)} | {segs} | {d.wrist.type if d.wrist else '-'} |")
    return "\n".join(lines)


def select_prompt(round_dir, k: int | None = None, reg=None) -> pathlib.Path:
    rd = pathlib.Path(round_dir)
    st = state(rd)
    k = int(k or st.get("k", 10))
    _, archive_root = _roots(rd)
    cands = load_proposals(rd / "candidates.json")
    stats = _read_json(rd / "funnel-stats.json", {})
    arc = load_archive(archive_root, reg)
    s = arc.summary()
    rats = "\n".join(f"- {p.design_id} ({p.worker}): {' '.join(p.rationale.split())[:600]}" for p in cands) or "none"
    prompt = string.Template((PROMPTS / "lead_select.md").read_text()).substitute(
        round=f"{round_number(rd):02d}", round_dir=str(rd.resolve()), k=k,
        funnel_stats=json.dumps({x: stats.get(x) for x in ("proposed", "invalid", "duplicate", "near_copy",
                                                            "dfm_fail", "survivors", "novelty_min")}),
        elites=s["elites"], coverage=s["coverage"], qd_score=s["qd_score"], gaps=gaps_text(arc),
        n_candidates=len(cands), table=_cand_table(cands) if cands else "none", rationales=rats)
    check_isolation(prompt, "select-prompt.md")
    out = rd / "select-prompt.md"
    out.write_text(prompt)
    return out


def read_selection(round_dir, k: int | None = None) -> tuple[list[dict], list[str], list[str]]:
    """(entries, errors, warnings) of the lead's `selection.json` (or `selected.json`)."""
    rd = pathlib.Path(round_dir)
    st = state(rd)
    k = int(k or st.get("k", 10))
    path = next((rd / f for f in ("selection.json", "selected.json") if (rd / f).exists()), None)
    if path is None:
        return [], [f"{rd}/selection.json missing: dispatch the design-lead with select-prompt.md"], []
    obj = json.loads(path.read_text())
    entries = obj.get("selected", obj.get("selection")) if isinstance(obj, dict) else obj
    errors, warnings = [], []
    if not isinstance(entries, list):
        return [], [f"{path.name}: expected a list or {{\"selected\": [...]}}"], []
    cands = {p.design_id: p for p in load_proposals(rd / "candidates.json")}
    rounds_root, _ = _roots(rd)
    done = set(evaluated_designs(rounds_root))
    seen = set()
    for i, e in enumerate(entries):
        did = e.get("design_id") if isinstance(e, dict) else None
        if not did:
            errors.append(f"entry {i}: no design_id")
            continue
        if did not in cands:
            errors.append(f"entry {i}: {did} is not a funnel candidate")
        if did in seen:
            errors.append(f"entry {i}: {did} selected twice")
        if did in done:
            errors.append(f"entry {i}: {did} was already evaluated by the arm")
        if not str(e.get("reason", "")).strip():
            errors.append(f"entry {i}: {did} has no reason")
        seen.add(did)
    need = min(k, len(cands))
    if len(entries) > k:
        errors.append(f"{len(entries)} selected, K is {k}")
    elif len(entries) < need:
        errors.append(f"{len(entries)} selected, expected {need} (K = {k}, {len(cands)} candidates)")
    picked = [cands[e["design_id"]] for e in entries if isinstance(e, dict) and e.get("design_id") in cands]
    cells = {(p.predicted.get("b1"), p.predicted.get("cell_b2")) for p in picked}
    avail = {(p.predicted.get("b1"), p.predicted.get("cell_b2")) for p in cands.values()}
    if len(cells) < min(4, len(avail)):
        warnings.append(f"the selection covers {len(cells)} predicted (b1, b2) cells; the directive asks for at "
                        f"least {min(4, len(avail))}")
    return entries, errors, warnings


SLICE_RANK = {"empty": 0, "weak": 1, "filled": 2}


def funnel_ranking(cands: list[Proposal]) -> list[Proposal]:
    """The funnel's ranking of its survivors, used to replace a selected design that fails at
    evaluation: aimed at an empty slice first, then a weak one, then a filled one (predicted b1
    and b2 against the arm's archive); a quick-DfM pass before an unchecked candidate; higher
    novelty first; ties keep the order of `candidates.json` (the workers' proposal order)."""
    order = {id(p): i for i, p in enumerate(cands)}
    return sorted(cands, key=lambda p: (SLICE_RANK.get(p.predicted.get("slice"), 3), p.dfm != "pass",
                                        -(p.novelty if p.novelty is not None else 0.0), order[id(p)]))


def read_reserves(round_dir, entries: list[dict]) -> list[dict]:
    """The lead's optional `reserves` in `selection.json` (`{"selected": [...], "reserves":
    [{design_id, target_cell, reason}]}`), in the lead's order, keeping only funnel candidates
    that are neither selected nor already evaluated by the arm."""
    rd = pathlib.Path(round_dir)
    path = next((rd / f for f in ("selection.json", "selected.json") if (rd / f).exists()), None)
    obj = json.loads(path.read_text()) if path is not None else None
    res = obj.get("reserves", []) if isinstance(obj, dict) else []
    cands = {p.design_id for p in load_proposals(rd / "candidates.json")}
    rounds_root, _ = _roots(rd)
    taken = {e["design_id"] for e in entries} | set(evaluated_designs(rounds_root))
    out = []
    for e in res if isinstance(res, list) else []:
        did = e.get("design_id") if isinstance(e, dict) else None
        if did and did in cands and did not in taken:
            out.append(e)
            taken.add(did)
    return out


# ----------------------------------------------------------------- 5. evaluation


class DryRunEvaluator:
    """`--dry-run`: no compile, slicer or protocol; the toy score of `search.map_elites` and the
    placeholder b3. Its numbers exercise the machinery only."""

    def __init__(self, reg):
        from biogripper.search.descriptors import b1_class, b2_slenderness
        from biogripper.search.map_elites import toy_evaluator

        self.reg, self.toy, self.rows = reg, toy_evaluator(reg), []
        self._b1, self._b2 = b1_class, b2_slenderness

    def __call__(self, d):
        score, b3 = self.toy(d)
        self.rows.append({"design_id": d.design_id, "score": score, "b1": self._b1(d), "b2": self._b2(d, self.reg),
                          "b3": b3, "dfm_status": "dry-run", "readiness": "pending",
                          "readiness_failing": "dry run: no compile, slice or protocol", "skip_reason": ""})
        return score, b3


def _row(n: int, p: Proposal, sel: dict, rec, er: dict | None, rejection: str = "") -> dict:
    d = p.design
    er = er or {}
    reasons = "; ".join(x for x in (rejection, er.get("skip_reason", ""), er.get("readiness_failing", "")) if x)
    return {"round": n, "design_id": d.design_id, "parent": d.provenance.parent or "", "agent": d.provenance.agent,
            "worker": d.provenance.worker or p.worker,
            "score": "" if rec is None else rec.score, "success": er.get("success_rate", ""),
            "quality": er.get("quality", ""), "damage": er.get("damage_proxy", ""), "cost": er.get("cost_term", ""),
            "effort": er.get("effort", ""), "b1": er.get("b1", p.predicted.get("b1", "")),
            "b2": er.get("b2", p.predicted.get("b2", "")), "b3": "" if rec is None else rec.b3,
            "cell": "", "target_cell": sel.get("target_cell", ""),
            "archive_status": "rejected" if rec is None else rec.status,
            "dfm_status": er.get("dfm_status", ""), "readiness": er.get("readiness", ""),
            "rejection_reasons": reasons[:500], "rationale": " ".join(p.rationale.split())[:1000],
            "lead_reason": str(sel.get("reason", ""))}


def run_round(round_dir, reg=None, evaluate=None, *, k: int | None = None, library: set[str] | None = None,
              dry_run: bool = False) -> dict:
    """Evaluate the lead's selection; returns the round summary (also `summary.json`)."""
    from biogripper.grammar.bricks import load_registry
    from biogripper.grammar.validate import validate
    from biogripper.search.budget import Budget

    rd = pathlib.Path(round_dir)
    reg = reg if reg is not None else load_registry()
    st = state(rd)
    k = int(k or st.get("k", 10))
    n = round_number(rd)
    rounds_root, archive_root = _roots(rd)
    entries, errors, warnings = read_selection(rd, k)
    if errors:
        raise ValueError("selection rejected: " + "; ".join(errors))
    cands = {p.design_id: p for p in load_proposals(rd / "candidates.json")}
    stats = _read_json(rd / "funnel-stats.json", {})
    if evaluate is None:
        evaluate = DryRunEvaluator(reg) if dry_run else None
    if evaluate is None:
        raise ValueError("no evaluator: pass one (the CLI builds sim.runner.SimEvaluator) or dry_run=True")
    arc = load_archive(archive_root, reg)
    before = arc.summary()
    budget = Budget(evaluate, arc, k)
    for kind, key in (("validation", "invalid"), ("duplicate", "duplicate"), ("near_copy", "near_copy"),
                      ("quick_dfm", "dfm_fail")):
        for _ in range(int(stats.get(key, 0))):
            budget.reject(kind)          # free: never reached simulation (spec 8.1)
    # Replacement (spec 8.1, prereg-v1 draft section 13, 2026-10-20): a selected design that never
    # reaches simulation (validator or full-DfM failure at evaluation) is free and is replaced by
    # the next candidate: the lead's reserves in the lead's order, then the funnel's ranking.
    selected_ids = {e["design_id"] for e in entries}
    pool = [(e, "reserve") for e in read_reserves(rd, entries)]
    reserve_ids = {e["design_id"] for e, _ in pool}
    pool += [({"design_id": p.design_id, "target_cell": json.dumps(p.target_cell) if p.target_cell else "",
               "reason": ""}, "funnel_rank")
             for p in funnel_ranking(list(cands.values()))
             if p.design_id not in selected_ids and p.design_id not in reserve_ids]
    queue = list(entries)
    offered: set[str] = set()
    rows, rejected, replacements = [], [], []

    def _replace(failed: str, why: str) -> None:
        while pool:
            e, source = pool.pop(0)
            if e["design_id"] in offered:
                continue
            rank = len(replacements) + 1
            note = f"replacement {rank} for {failed} ({why}), from the {source.replace('_', ' ')}"
            sel = {**e, "reason": f"{note}; {e['reason']}" if e.get("reason") else note}
            replacements.append({"replaced": failed, "by": e["design_id"], "why": why, "source": source})
            queue.append(sel)
            return
        replacements.append({"replaced": failed, "by": None, "why": why, "source": "none left"})

    (rounds_root / "designs").mkdir(parents=True, exist_ok=True)
    while queue and not budget.done:
        sel = queue.pop(0)
        p = cands[sel["design_id"]]
        d = p.design
        offered.add(d.design_id)
        r = validate(d, reg, library=library)
        if not r.ok:
            budget.reject("validation")
            reason = "; ".join(r.errors)[:500]
            rejected.append({"design_id": d.design_id, "reason": reason})
            rows.append(_row(n, p, sel, None, None, rejection="validation: " + reason))
            _replace(d.design_id, "validation")
            continue
        n_rows = len(getattr(evaluate, "rows", []))
        rec = budget.offer(d, n)
        er = evaluate.rows[-1] if len(getattr(evaluate, "rows", [])) > n_rows else None
        if rec is None:   # the retry cap (Budget.max_evaluated)
            offered.discard(d.design_id)
            break
        (rounds_root / "designs" / f"{d.design_id}.json").write_text(d.model_dump_json(indent=2) + "\n")
        row = _row(n, p, sel, rec, er)
        if rec.status != "skipped":
            row["cell"] = json.dumps(list(arc.cell(*arc.descriptors(d, rec.b3))))
        rows.append(row)
        if rec.status == "skipped" and not rec.charged:
            _replace(d.design_id, "dfm_fail")
    for _ in range(max(0, len(cands) - len(offered))):
        budget.reject("not_selected")
    arc.save()
    _heatmap(arc, archive_root / "heatmap.png")
    restricted = _heatmap(arc, rd / "archive-after.png")
    after = arc.summary()
    write_csv(rd / "results.csv", sorted(rows, key=lambda r: -(r["score"] if r["score"] != "" else -1)), RESULT_COLS)
    if rejected:
        write_csv(rd / "rejected.csv", rejected, ["design_id", "reason"])
    allres = [r for r in read_csv(rounds_root / "agent-results.csv") if str(r["round"]) != str(n)] + rows
    write_csv(rounds_root / "agent-results.csv", allres, RESULT_COLS)
    log = budget.log.to_dict()
    statuses = [r["archive_status"] for r in rows]
    scores = [r["score"] for r in rows if r["score"] != "" and r["archive_status"] != "skipped"]
    summary = {
        "round": n, "dry_run": bool(dry_run), "proposed": stats.get("proposed", 0),
        "valid": stats.get("proposed", 0) - stats.get("invalid", 0),
        "novel": stats.get("proposed", 0) - stats.get("invalid", 0) - stats.get("duplicate", 0) - stats.get("near_copy", 0),
        "survivors": stats.get("survivors", len(cands)), "selected": len(entries),
        "rejected_at_eval": len(rejected), "dfm_fail_at_eval": log["failed_dfm"], "simulated": log["simulated"],
        "replacements": replacements, "offered": len(offered),
        "charged": log["charged"], "cells_filled": statuses.count("new"), "cells_improved": statuses.count("improved"),
        "not_better": statuses.count("not_better"),
        "qd_before": before["qd_score"], "qd_after": after["qd_score"],
        "qd_delta": round(after["qd_score"] - before["qd_score"], 4),
        "coverage_before": before["coverage"], "coverage_after": after["coverage"],
        "best_score": after["best_score"], "best_design_id": after["best_design_id"],
        "best_score_round": max(scores) if scores else None,
        "selection_warnings": warnings, "budget": log,
        "next_round_proposer": st.get("next_round_proposer", "qwen"),
    }
    if restricted:
        summary["restricted_elites"] = restricted
    _write_json(rd / "summary.json", summary)
    _upsert(rounds_root / "funnel.csv", {**{c: stats.get(c, "") for c in FUNNEL_COLS}, "round": n,
                                         "selected": len(entries)}, FUNNEL_COLS)
    sim_total = sum(1 for r in allres if r["archive_status"] in ("new", "improved", "not_better"))
    _upsert(rounds_root / "qd.csv", {"round": n, "simulated_total": sim_total, "elites": after["elites"],
                                     "coverage": after["coverage"], "qd_score": after["qd_score"],
                                     "best": after["best_score"], "best_design_id": after["best_design_id"],
                                     "dry_run": bool(dry_run)}, QD_COLS)
    return summary


__all__ = ["ARCHIVE_ROOT", "BRIEF", "FORBIDDEN", "ROUNDS_ROOT", "DryRunEvaluator", "IsolationError",
           "check_isolation", "funnel_ranking", "new_round", "read_reserves", "read_selection", "run_funnel",
           "run_round", "select_prompt"]
