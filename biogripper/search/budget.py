"""Evaluation budget of a search arm (spec section 8.1, prereg-v1 draft question 3).

One code path for the blind arm, the MAP-Elites arm and the library run: the arm proposes,
`Budget.offer` evaluates and books. Two accounting rules:

- `"simulated"` (default, spec 8.1: "proposals that never reach simulation are free in every
  arm"): the budget counts simulated candidates. A DfM failure (the evaluator returns score
  None and runs no trials) is logged and replaced by the next proposal.
- `"proposed"` (`count_dfm_failures=True`, the code's rule before 2026-10-19): every evaluated
  candidate counts, a DfM failure included.

Validator failures and duplicates never reach the evaluator in either rule: the samplers and
operators redraw them and report each through `reject(kind)`. The retry cap stops a run whose
proposals keep failing DfM: at most `retry_factor x budget` candidates go to the evaluator,
after which the arm stops short and the log says so (`stopped_at_cap`).
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import asdict, dataclass, field

from biogripper.grammar.schema import Design

DEFAULT_RULE = "simulated"   # recorded by sim.protocol.protocol_settings() as BUDGET_RULE
RULES = {
    "simulated": "budget counts simulated candidates; DfM and validator failures are logged and "
                 "replaced (spec 8.1)",
    "proposed": "budget counts every evaluated candidate, DfM failures included; validator failures "
                "are replaced (prereg question 3 alternative)",
}


@dataclass
class EvalRecord:
    design: Design
    score: float
    b3: float
    status: str  # archive insert status, or "skipped" for a DfM fail
    batch: int
    charged: bool = True   # counted against the budget


@dataclass
class BudgetLog:
    budget: int
    rule: str
    rule_text: str
    max_evaluated: int
    proposed: int = 0            # every candidate the arm produced (valid or not)
    failed_validation: int = 0   # redrawn before evaluation
    duplicates: int = 0          # redrawn before evaluation
    evaluated: int = 0           # sent to the evaluator
    failed_dfm: int = 0          # evaluated, no trials
    simulated: int = 0           # reached the trials
    charged: int = 0             # counted against the budget
    stopped_at_cap: bool = False
    extra: dict = field(default_factory=dict)

    def to_dict(self) -> dict:
        d = asdict(self)
        d.update(d.pop("extra"))
        return d


class Budget:
    def __init__(self, evaluate: Callable[[Design], tuple[float | None, float]], archive, budget: int, *,
                 count_dfm_failures: bool = False, retry_factor: int = 10):
        rule = "proposed" if count_dfm_failures else "simulated"
        self.evaluate, self.archive = evaluate, archive
        self.count_dfm = count_dfm_failures
        self.log = BudgetLog(budget=int(budget), rule=rule, rule_text=RULES[rule],
                             max_evaluated=int(retry_factor * budget))
        self.hist: list[EvalRecord] = []
        self.seen: set[str] = set()

    @property
    def done(self) -> bool:
        return self.log.charged >= self.log.budget or self.log.stopped_at_cap

    def reject(self, kind: str) -> None:
        """A proposal dropped before evaluation, free in both rules: kind "validation" or
        "duplicate" (the samplers' redraws), or any other funnel kind of the agent arm
        ("near_copy", "quick_dfm", "not_selected"), counted in `extra["rejected_<kind>"]`."""
        self.log.proposed += 1
        if kind == "validation":
            self.log.failed_validation += 1
        elif kind == "duplicate":
            self.log.duplicates += 1
        else:
            key = f"rejected_{kind}"
            self.log.extra[key] = self.log.extra.get(key, 0) + 1

    def offer(self, d: Design, batch: int) -> EvalRecord | None:
        """Evaluate one valid, unseen candidate and book it; None when the budget is spent or the cap hit."""
        if self.done:
            return None
        if self.log.evaluated >= self.log.max_evaluated:
            self.log.stopped_at_cap = True
            return None
        self.log.proposed += 1
        self.log.evaluated += 1
        score, b3 = self.evaluate(d)
        self.seen.add(d.design_id)
        if score is None:   # DfM fail: evaluated, no trials, enters no archive
            self.log.failed_dfm += 1
            rec = EvalRecord(d, 0.0, float(b3), "skipped", batch, charged=self.count_dfm)
        else:
            self.log.simulated += 1
            rec = EvalRecord(d, float(score), float(b3), self.archive.try_insert(d, score, b3).status, batch)
        self.log.charged += int(rec.charged)
        self.hist.append(rec)
        return rec
