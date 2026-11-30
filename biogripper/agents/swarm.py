"""Designer swarm and funnel of the agent arm (plan Task 21, spec sections 6.5 and 8.1, D5).

`propose(round_dir, workers, per_worker)` runs one `qwen-task` designer worker per slot
through `qwen_task.run_many` (model order `qwen3.8-flash-next`, then `qwen3.8-27b` on a 404,
handled by the launcher), each with one direction of the lead's `directive.md` and its target
cells. A worker returns `{candidates: [{design, rationale, target_cell, parent}], notes}`
(`schemas/designer-worker.json`); the launcher checks the schema, resumes once and returns
`QwenError(kind="schema")` on a second failure. Escalation (spec 8.1):
- a worker that failed its schema twice is written to `escalations.json` with the action
  "escalate to Opus"; the orchestrator acts on it (the lead proposes that worker's share into
  `lead-candidates.json`, which the next `propose` or the funnel ingests as worker `opus-lead`);
- when fewer than half of the requested worker candidates validate, `state.json` gets
  `next_round_proposer: "opus"` and `escalation.md` is written; `rounds.new_round` carries it
  into the next directive prompt. Workers that could not reach Qwen (`unavailable`) are left
  out of the denominator: that is "Qwen down", asked in `#request`, not a design failure.

`funnel(proposals, evaluated, reg)` filters in this order, one reason per drop:
invalid (schema or grammar validators, the library file when given) -> duplicate (design_id
already evaluated by the arm or proposed earlier in this round) -> near_copy (novelty under
`novelty_min`) -> dfm_fail (quick DfM: compile without the slicer and the mesh checks of the
DfM critic). Survivors carry the predicted b1, b2 (exact, from the tree), the placeholder b3
(`descriptors.b3_predicted`) and the state of their predicted archive slice.

Novelty distance (`tree_distance`, stated for the prereg): both trees are flattened into
typed slots: `mount`, `hub`, `wrist`, and per finger `root`, `taper`, `seg<i>`, `tip`,
`antagonist`, `lock@<after>` (a lock is keyed by the segment it follows, so moving it is a
delete plus an insert), `tendon<j>.actuator`, `tendon<j>.route`. Fingers are matched by the
permutation with the lowest cost. A slot present in both trees costs 1 when the brick types
differ, else the mean over the union of its parameters of the parameter distance:
|a - b| / (max - min) of the brick YAML range (relative difference when the YAML has no range),
clipped to 1, and 0 or 1 for categorical values (registry defaults fill missing parameters).
A slot present in one tree only costs 1. The distance is the total cost over the number of
slots present in either tree, in [0, 1]. A candidate's novelty is its minimum distance to the
arm's evaluated designs and to the designs this round already proposed (valid ones, kept or
dropped as duplicates or near copies).

Budget (spec 8.1): nothing in this module charges the budget; the funnel's drops are booked
as free rejections (`Budget.reject`) by `rounds.run_round`.
"""

from __future__ import annotations

import copy
import itertools
import json
import os
import pathlib
import re
import string
from collections.abc import Callable
from dataclasses import asdict, dataclass, field

import numpy as np

from biogripper.grammar.schema import Design

from .qwen import QwenError
from .qwen_task import QwenTaskSpec, run_many

REPO = pathlib.Path(__file__).resolve().parents[2]
PROMPT = REPO / "biogripper" / "agents" / "prompts" / "designer_worker.md"
SCHEMA = REPO / "biogripper" / "agents" / "schemas" / "designer-worker.json"
NOVELTY_MIN = 0.15
LEAD_WORKER = "opus-lead"

# ----------------------------------------------------------------- schema


def worker_schema() -> dict:
    """The designer-worker output schema, generated from `Design` (provenance optional: the
    package sets it on ingest)."""
    ds = Design.model_json_schema()
    defs = dict(ds.pop("$defs", {}))
    ds["required"] = [r for r in ds.get("required", []) if r != "provenance"]
    defs["Design"] = ds
    cell = {"type": "object", "additionalProperties": False, "required": ["b1"],
            "properties": {"b1": {"type": "integer", "minimum": 0, "maximum": 5},
                           "b2": {"type": ["integer", "null"], "minimum": 0, "maximum": 4},
                           "b3": {"type": ["integer", "null"], "minimum": 0, "maximum": 4}}}
    return {"$schema": "https://json-schema.org/draft/2020-12/schema", "title": "designer-worker",
            "type": "object", "additionalProperties": False, "required": ["candidates"],
            "properties": {
                "candidates": {"type": "array", "maxItems": 10, "items": {
                    "type": "object", "additionalProperties": False,
                    "required": ["design", "rationale", "target_cell"],
                    "properties": {"design": {"$ref": "#/$defs/Design"},
                                   "rationale": {"type": "string", "minLength": 20, "maxLength": 1500},
                                   "target_cell": cell,
                                   "parent": {"type": ["string", "null"],
                                              "description": "design_id of the archive elite it starts from"}}}},
                "notes": {"type": "string"}},
            "$defs": defs}


def write_schema(path: pathlib.Path = SCHEMA) -> None:
    path.write_text(json.dumps(worker_schema(), indent=2) + "\n")


# ----------------------------------------------------------------- proposals


@dataclass
class Proposal:
    design: Design | None
    rationale: str
    worker: str
    valid: bool
    reasons: list[str] = field(default_factory=list)
    target_cell: dict | None = None
    parent: str | None = None
    predicted: dict = field(default_factory=dict)
    novelty: float | None = None
    nearest: str | None = None
    dfm: str | None = None
    drop: str | None = None     # funnel drop kind, None for a survivor
    drop_reason: str = ""
    raw: dict | None = None     # the worker's design object when it did not parse

    @property
    def design_id(self) -> str | None:
        return None if self.design is None else self.design.design_id

    def to_dict(self) -> dict:
        d = asdict(self)
        d["design"] = None if self.design is None else self.design.model_dump(mode="json")
        d["design_id"] = self.design_id
        return d

    @classmethod
    def from_dict(cls, d: dict) -> Proposal:
        d = dict(d)
        d.pop("design_id", None)
        des = d.pop("design")
        return cls(design=None if des is None else Design.model_validate(des), **d)


def save_proposals(props: list[Proposal], path: pathlib.Path) -> None:
    path.write_text(json.dumps([p.to_dict() for p in props], indent=1) + "\n")


def load_proposals(path: pathlib.Path) -> list[Proposal]:
    return [Proposal.from_dict(x) for x in json.loads(path.read_text())]


def ingest(obj: dict, worker: str, round_n: int, reg, library: set[str] | None = None,
           limit: int | None = None) -> list[Proposal]:
    """Worker output -> proposals with forced provenance (agent team, round, worker) and the
    grammar validators run; a design that does not parse is an invalid proposal."""
    from biogripper.grammar.validate import validate

    out = []
    cands = list(obj.get("candidates", []))
    for i, c in enumerate(cands):
        if limit is not None and i >= limit:
            break
        raw = copy.deepcopy(c.get("design") or {})
        parent = c.get("parent")
        raw["provenance"] = {"agent": "team", "worker": worker, "round": int(round_n), "parent": parent}
        base = {"rationale": str(c.get("rationale", "")), "worker": worker,
                "target_cell": c.get("target_cell"), "parent": parent}
        try:
            d = Design.model_validate(raw)
        except Exception as e:  # noqa: BLE001  pydantic ValidationError and friends
            out.append(Proposal(None, valid=False, reasons=[f"schema: {str(e)[:300]}"], raw=raw, **base))
            continue
        try:
            r = validate(d, reg, library=library)
            ok, errs = r.ok, list(r.errors)
        except Exception as e:  # noqa: BLE001  a validator crash is a rejection, not a crash
            ok, errs = False, [f"validator error: {e.__class__.__name__}: {str(e)[:200]}"]
        out.append(Proposal(d, valid=ok, reasons=errs, **base))
    return out


# ----------------------------------------------------------------- tree distance


def _slots(d: Design) -> tuple[dict, list[dict]]:
    top = {"mount": d.mount, "hub": d.hub, "wrist": d.wrist}
    fingers = []
    for f in d.fingers:
        s = {"root": f.root, "taper": f.taper, "tip": f.tip, "antagonist": f.antagonist}
        for i, seg in enumerate(f.segments):
            s[f"seg{i}"] = seg
        for lk in f.locks:
            s[f"lock@{lk.after}"] = lk
        for j, t in enumerate(f.tendons):
            s[f"tendon{j}.actuator"] = t.actuator
            s[f"tendon{j}.route"] = t.route
        fingers.append(s)
    return top, fingers


def _params(b, reg) -> dict:
    p = dict(b.params)
    spec = reg.get(b.type) if reg else None
    if spec is not None:
        for k, ps in spec.params.items():
            if k not in p and ps.default is not None:
                p[k] = ps.default
    return p


def _num(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def node_cost(a, b, reg=None) -> float:
    """Cost of one slot: 1 for a missing node or a type change, else the mean parameter distance."""
    if a is None and b is None:
        return 0.0
    if a is None or b is None or a.type != b.type:
        return 1.0
    pa, pb = _params(a, reg), _params(b, reg)
    keys = set(pa) | set(pb)
    if not keys:
        return 0.0
    spec = reg.get(a.type) if reg else None
    tot = 0.0
    for k in keys:
        va, vb = pa.get(k), pb.get(k)
        if _num(va) and _num(vb):
            ps = spec.params.get(k) if spec is not None else None
            if ps is not None and ps.min is not None and ps.max is not None and ps.max > ps.min:
                span = float(ps.max - ps.min)
            else:
                span = max(abs(float(va)), abs(float(vb)), 1e-9)
            tot += min(1.0, abs(float(va) - float(vb)) / span)
        else:
            tot += 0.0 if va == vb else 1.0
    return tot / len(keys)


def _dict_cost(a: dict, b: dict, reg) -> tuple[float, int]:
    cost, n = 0.0, 0
    for k in set(a) | set(b):
        x, y = a.get(k), b.get(k)
        if x is None and y is None:
            continue
        n += 1
        cost += node_cost(x, y, reg)
    return cost, n


def _present(s: dict) -> int:
    return sum(v is not None for v in s.values())


def tree_distance(a: Design, b: Design, reg=None) -> float:
    """Normalised typed-tree edit distance in [0, 1] (module docstring)."""
    ta, fa = _slots(a)
    tb, fb = _slots(b)
    cost, n = _dict_cost(ta, tb, reg)
    small, big = (fa, fb) if len(fa) <= len(fb) else (fb, fa)
    best = None
    for perm in itertools.permutations(range(len(big)), len(small)):
        c, m = 0.0, 0
        for i, j in enumerate(perm):
            ci, mi = _dict_cost(small[i], big[j], reg)
            c, m = c + ci, m + mi
        for j in set(range(len(big))) - set(perm):   # unmatched finger: every node is an insert
            k = _present(big[j])
            c, m = c + k, m + k
        if best is None or c < best[0]:
            best = (c, m)
    cost, n = cost + best[0], n + best[1]
    return 0.0 if n == 0 else round(cost / n, 6)


# ----------------------------------------------------------------- directions


DIRECTION = re.compile(r"^#{2,4}\s*Direction\b[^\n]*$", re.IGNORECASE | re.MULTILINE)
CELLS = re.compile(r"^\s*[-*]?\s*\**target cells?\**\s*:\s*(.+)$", re.IGNORECASE | re.MULTILINE)


def parse_directions(directive: str) -> list[dict]:
    """`### Direction <n>: <title>` blocks of directive.md with their `Target cells:` line; the
    whole directive is one direction when it has no such heading."""
    heads = list(DIRECTION.finditer(directive))
    if not heads:
        m = CELLS.search(directive)
        return [{"title": "the directive", "text": directive.strip(), "cells": m.group(1).strip() if m else "any"}]
    out = []
    for i, h in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(directive)
        text = directive[h.start():end]
        # a trailing non-direction section (constraints, diversity) stays shared, not per direction
        nxt = re.search(r"^#{1,3}\s+(?!Direction)", text[1:], re.MULTILINE)
        if nxt:
            text = text[: nxt.start() + 1]
        m = CELLS.search(text)
        out.append({"title": h.group(0).lstrip("#").strip(), "text": text.strip(),
                    "cells": m.group(1).strip() if m else "any"})
    return out


# ----------------------------------------------------------------- worker specs


def _exe() -> str:
    exe = REPO / ".venv" / "bin" / "biogripper"
    return str(exe) if exe.exists() else "uv run biogripper"


def library_summary(reg, library: set[str] | None = None) -> list[dict]:
    from biogripper.grammar.bricks import is_rule

    rows = []
    for b in reg.values():
        if library is not None and b.name not in library:
            continue
        if b.status in ("unavailable", "pending_drawing"):
            continue
        params = {k: ({"min": p.min, "max": p.max} if p.min is not None else {"enum": p.enum} if p.enum else {})
                  | ({"default": p.default} if p.default is not None else {}) for k, p in b.params.items()}
        rows.append({"name": b.name, "family": b.family, "status": b.status, "rule": is_rule(b),
                     "biology": (b.biology or "")[:200], "params": params})
    return rows


def _tools(mode: str, round_dir: pathlib.Path) -> str:
    if mode != "write":
        return ("You run read-only and have no shell. Check every parameter against the library ranges "
                "yourself; the package validates your output and drops invalid designs.")
    exe = _exe()
    scratch = round_dir / "workers" / "scratch"
    return ("Tools (shell commands; run no others):\n"
            f"- write a candidate to `{scratch}/<name>.json` (a full Design JSON with a provenance "
            '`{"agent": "team"}`), then `' + exe + " validate <file>`: the validator report; fix every error "
            "(each names the bound to respect) and validate again.\n"
            f"- `{exe} compile <file> --root {scratch}/build` then `{exe} dfm <build>/<design_id>/compile.json "
            "--quick`: the quick DfM (walls, overhang, watertight); a `fail` names the part to change.\n"
            f"- `cat {REPO}/grammar/bricks/<name>.yaml` and `ls {REPO}/experiments/bricks/<name>/`: a brick's "
            "ranges and its per-brick archive (elites may seed the parameters).\n"
            f"Read `{REPO}/tests/fixtures/vertebral_3finger.json` for a valid example tree.")


def worker_spec(round_dir: pathlib.Path, i: int, direction: dict, directive: str, per_worker: int, reg, *,
                library: set[str] | None = None, mode: str = "write", time_budget: str = "20m",
                round_n: int = 0) -> QwenTaskSpec:
    round_dir = pathlib.Path(round_dir).resolve()
    from biogripper.critics.task import load_weights

    weights = load_weights()
    prompt = string.Template(PROMPT.read_text()).safe_substitute(
        worker=f"w{i:02d}", round=f"{round_n:02d}", per_worker=per_worker, direction=direction["text"],
        target_cells=direction["cells"], directive=directive.strip(),
        library=json.dumps(library_summary(reg, library), separators=(",", ":")),
        weights=json.dumps(weights), tools=_tools(mode, round_dir))
    return QwenTaskSpec(role="designer-worker", prompt_file=None, prompt=prompt,
                        out_file=str(round_dir / "workers" / f"w{i:02d}.json"), schema=worker_schema(),
                        dir=str(REPO), time=time_budget, mode=mode,
                        worktree=f"round-{round_n:02d}-w{i:02d}" if mode == "write" else None,
                        phase=os.environ.get("BIOGRIPPER_PHASE", f"round-{round_n:02d}"))


# ----------------------------------------------------------------- fake proposer (tests, --fake)


def fake_runner(reg, per_worker: int, seed: int = 0, *, invalid_every: int = 0, schema_fail=(), unavailable=(),
                mounts=("iso50", "rq85_finger")) -> Callable:
    """A stand-in for `run_many`: worker i returns `per_worker` blind-sampler designs (written to
    its out file like a real worker), except workers in `schema_fail` (QwenError schema) and
    `unavailable`; with `invalid_every` = k every k-th candidate gets an unknown parameter."""
    from biogripper.grammar.sampler import sample_blind

    def run(specs: list[QwenTaskSpec], parallel: int | None = None):
        out, n = [], 0
        for i, s in enumerate(specs):
            if i in schema_fail:
                out.append(QwenError(kind="schema", raw="fake: schema failed twice"))
                continue
            if i in unavailable:
                out.append(QwenError(kind="unavailable", raw="fake: no Qwen model served"))
                continue
            cands = []
            for d in sample_blind(per_worker, seed * 1000 + i, reg, mounts=mounts):
                n += 1
                obj = d.model_dump(mode="json")
                obj.pop("provenance")
                if invalid_every and n % invalid_every == 0:
                    obj["fingers"][0]["segments"][0]["params"]["bogus_mm"] = 1.0
                from biogripper.search.descriptors import b1_class
                cands.append({"design": obj, "rationale": f"fake worker {i}: a blind sample from the grammar",
                              "target_cell": {"b1": b1_class(d), "b2": None, "b3": None}, "parent": None})
            obj = {"candidates": cands, "notes": "fake proposer"}
            p = pathlib.Path(s.out_file)
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(json.dumps(obj, indent=1))
            out.append(obj)
        return out

    return run


# ----------------------------------------------------------------- propose


def _read_json(p: pathlib.Path, default):
    return json.loads(p.read_text()) if p.exists() else default


def round_number(round_dir: pathlib.Path) -> int:
    m = re.search(r"round-(\d+)", pathlib.Path(round_dir).name)
    return int(m.group(1)) if m else 0


def propose(round_dir, workers: int = 8, per_worker: int = 5, *, reg=None, library: set[str] | None = None,
            runner=run_many, mode: str = "write", time_budget: str = "20m") -> list[Proposal]:
    """Run the designer workers on `round_dir/directive.md`; writes `proposals.json`,
    `escalations.json`, updates `state.json` (and `escalation.md` when the half rule fires)."""
    from biogripper.grammar.bricks import load_registry

    rd = pathlib.Path(round_dir)
    reg = reg if reg is not None else load_registry()
    n = round_number(rd)
    directive_p = rd / "directive.md"
    if not directive_p.exists():
        raise FileNotFoundError(f"{directive_p}: the design-lead's directive is missing (dispatch it with "
                                "directive-prompt.md first)")
    directive = directive_p.read_text()
    directions = parse_directions(directive)
    specs = [worker_spec(rd, i, directions[i % len(directions)], directive, per_worker, reg, library=library,
                         mode=mode, time_budget=time_budget, round_n=n) for i in range(workers)]
    (rd / "workers").mkdir(parents=True, exist_ok=True)
    results = runner(specs, parallel=workers) if specs else []
    props: list[Proposal] = []
    escalations, per = [], []
    for i, res in enumerate(results):
        wid = f"w{i:02d}"
        if isinstance(res, QwenError):
            action = ("escalate to Opus: the lead proposes this worker's candidates into lead-candidates.json"
                      if res.kind == "schema" else
                      "ask in #request whether Qwen is down" if res.kind == "unavailable" else "rerun the worker")
            escalations.append({"worker": wid, "kind": res.kind, "detail": (res.raw or "")[:300],
                                "direction": directions[i % len(directions)]["title"], "per_worker": per_worker,
                                "action": action})
            per.append({"worker": wid, "status": res.kind, "candidates": 0, "valid": 0})
            continue
        got = ingest(res, wid, n, reg, library, limit=per_worker)
        props += got
        per.append({"worker": wid, "status": "ok", "candidates": len(got), "valid": sum(p.valid for p in got)})
    lead_p = rd / "lead-candidates.json"
    lead = []
    if lead_p.exists():
        obj = json.loads(lead_p.read_text())
        obj = {"candidates": obj} if isinstance(obj, list) else obj
        for c in obj.get("candidates", []):
            c.setdefault("target_cell", None)
        lead = ingest(obj, LEAD_WORKER, n, reg, library)
        props += lead
    save_proposals(props, rd / "proposals.json")
    (rd / "escalations.json").write_text(json.dumps(escalations, indent=2) + "\n")
    down = sum(e["kind"] == "unavailable" for e in escalations)
    requested = per_worker * (workers - down)
    worker_props = [p for p in props if p.worker != LEAD_WORKER]
    valid = sum(p.valid for p in worker_props)
    frac = None if requested == 0 else valid / requested
    fired = frac is not None and frac < 0.5
    state = _read_json(rd / "state.json", {"round": n})
    state["propose"] = {"workers": workers, "per_worker": per_worker, "requested": requested,
                        "worker_candidates": len(worker_props), "valid": valid,
                        "valid_fraction": None if frac is None else round(frac, 3),
                        "lead_candidates": len(lead), "schema_escalations": sum(e["kind"] == "schema" for e in escalations),
                        "unavailable_workers": down, "mode": mode, "per_worker_status": per}
    state["next_round_proposer"] = "opus" if fired else "qwen"
    if requested == 0:
        state["qwen_down"] = True
    (rd / "state.json").write_text(json.dumps(state, indent=2) + "\n")
    if fired:
        (rd / "escalation.md").write_text(
            f"# Escalation after round {n:02d}\n\n{valid} of {requested} requested worker candidates validated "
            f"({frac:.0%}), fewer than half (spec 8.1). The next round's proposing moves to Opus: the "
            "design-lead writes up to 40 candidates into lead-candidates.json.\n")
    elif (rd / "escalation.md").exists():
        (rd / "escalation.md").unlink()
    return props


# ----------------------------------------------------------------- quick DfM


def quick_dfm_factory(reg, root: pathlib.Path) -> Callable[[Design], tuple[str, str]]:
    """Compile without the slicer, then the DfM critic's mesh checks with 100 thickness samples.
    Returns (status, reason); a compile error or no parts is a `fail`."""
    from biogripper.compiler.slice.slice_sh import SliceResult
    from biogripper.critics.dfm import dfm_raw, dfm_report
    from biogripper.sim.runner import _compile

    def run(d: Design) -> tuple[str, str]:
        res, _, err = _compile(d, reg, root, True)
        if err or not res.parts:
            return "fail", err or "no compiled parts"
        rep = dfm_report(dfm_raw(res, SliceResult("unavailable", reason="quick DfM: no slicer"), reg, samples=100))
        return rep["status"], "; ".join(rep.get("reasons", []))[:300]

    return run


# ----------------------------------------------------------------- funnel


FUNNEL_KEYS = ("proposed", "invalid", "duplicate", "near_copy", "dfm_fail", "survivors")


def _cell_state(archive, cell_b1: int, cell_b2: int) -> dict:
    """State of the archive's (b1, b2) slice: empty, weak (best elite in the lowest third of the
    filled cells' scores) or filled."""
    if archive is None:
        return {"slice": "unknown", "slice_elites": 0, "slice_best": None}
    rows = archive.elite_rows()
    here = [r for r in rows if r["cell"][0] == cell_b1 and r["cell"][1] == cell_b2]
    if not here:
        return {"slice": "empty", "slice_elites": 0, "slice_best": None}
    best = max(r["score"] for r in here)
    q = float(np.quantile([r["score"] for r in rows], 1 / 3)) if len(rows) >= 3 else -np.inf
    return {"slice": "weak" if best <= q else "filled", "slice_elites": len(here), "slice_best": round(best, 4)}


def funnel(proposals: list[Proposal], evaluated, reg, novelty_min: float = NOVELTY_MIN,
           quick_dfm: Callable | None = None, archive=None) -> tuple[list[Proposal], dict]:
    """Survivors and the funnel statistics (module docstring). `evaluated`: the arm's evaluated
    designs (list of Design, or dict design_id -> Design; ids alone dedupe but give no novelty).
    `quick_dfm(design)` returns a status or (status, reason); None skips the step."""
    from biogripper.search.descriptors import b1_class, b2_slenderness, b3_predicted

    if isinstance(evaluated, dict):
        ev_ids, ref = set(evaluated), [d for d in evaluated.values() if d is not None]
    else:
        ev = list(evaluated or [])
        ev_ids = {x if isinstance(x, str) else x.design_id for x in ev}
        ref = [x for x in ev if not isinstance(x, str)]
    stats = dict.fromkeys(FUNNEL_KEYS, 0)
    seen: set[str] = set()
    survivors = []
    edges = None
    if archive is not None:
        edges = archive.cfg["b2"]["edges"]
    for p in proposals:
        stats["proposed"] += 1
        p.drop, p.drop_reason = None, ""
        if p.design is None or not p.valid:
            p.drop, p.drop_reason = "invalid", "; ".join(p.reasons)[:300] or "invalid"
            stats["invalid"] += 1
            continue
        did = p.design_id
        if did in ev_ids or did in seen:
            p.drop = "duplicate"
            p.drop_reason = f"design_id {did} " + ("already evaluated by the arm" if did in ev_ids
                                                     else "proposed earlier in this round")
            stats["duplicate"] += 1
            continue
        seen.add(did)
        dists = [(tree_distance(p.design, r, reg), r.design_id) for r in ref]
        nov, near = min(dists) if dists else (1.0, None)
        p.novelty, p.nearest = round(nov, 4), near
        ref.append(p.design)
        if nov < novelty_min:
            p.drop = "near_copy"
            p.drop_reason = f"tree distance {nov:.3f} to {near} under novelty_min {novelty_min}"
            stats["near_copy"] += 1
            continue
        if quick_dfm is not None:
            r = quick_dfm(p.design)
            status, why = (r, "") if isinstance(r, str) else r
            p.dfm = status
            if status == "fail":
                p.drop, p.drop_reason = "dfm_fail", f"quick DfM fail: {why}"[:300]
                stats["dfm_fail"] += 1
                continue
        b1, b2 = b1_class(p.design), b2_slenderness(p.design, reg)
        b3 = b3_predicted(p.design, reg)
        from biogripper.search.descriptors import cell_index
        c2 = cell_index(b2, edges) if edges is not None else None
        p.predicted = {"b1": b1, "b2": round(b2, 3), "b3_placeholder": round(b3, 4), "cell_b2": c2,
                       **(_cell_state(archive, b1, c2) if c2 is not None else {})}
        survivors.append(p)
    stats["survivors"] = len(survivors)
    return survivors, stats


__all__ = ["NOVELTY_MIN", "Proposal", "fake_runner", "funnel", "ingest", "load_proposals", "node_cost",
           "parse_directions", "propose", "quick_dfm_factory", "save_proposals", "tree_distance",
           "worker_schema", "worker_spec"]
