"""MAP-Elites arm, blind arm and library run (D5, spec sections 6.5 and 8.1) on one budget path.

Batch 0 is blind samples; later batches pick parents uniformly from the archive's elites,
apply `crossover` with probability 0.5 and `mutate` with probability 0.8 (always when no
crossover happened), keep only valid designs not evaluated before, and evaluate each child
once. The library run is the same loop seeded with the elites of earlier archives (`init`)
instead of a blind batch 0.

Budget (`search.budget.Budget`): by default (`count_dfm_failures=False`, spec 8.1) each batch
holds `batch_size` simulated candidates and a DfM failure is logged and replaced; with
`count_dfm_failures=True` every evaluated candidate counts (`batches * batch_size`
evaluations exactly, the rule before 2026-10-19). Validator failures and duplicates are redrawn
in both rules and logged. At most `retry_factor x budget` candidates are evaluated.
Every evaluation, a DfM failure included, is in the returned history; the run's counts are in
`hist.log` (a `BudgetLog`).

`evaluate(d) -> (composite_score, b3)` is the Task 20 simulation runner
(`sim.runner.SimEvaluator`); a score of None (DfM `fail`) is recorded with status `skipped` and
enters no archive. `toy_evaluator` stays for `--toy`: a geometric score and the placeholder
`b3_predicted`; its numbers mean nothing beyond exercising the search.
"""

from __future__ import annotations

from collections.abc import Callable

import numpy as np

from biogripper.grammar.rules import crossover, mutate
from biogripper.grammar.sampler import blind_stream, sample_blind
from biogripper.grammar.schema import Design, Provenance
from biogripper.grammar.validate import validate

from .budget import Budget, BudgetLog, EvalRecord
from .descriptors import b2_slenderness, b3_predicted

MAX_TRIES = 50
RETRY_FACTOR = 10

__all__ = ["EvalRecord", "History", "blind_arm", "map_elites", "toy_evaluator"]


class History(list):
    """The evaluation records of a run (a list of `EvalRecord`) with its `BudgetLog` as `.log`."""

    log: BudgetLog


def _history(budget: Budget, archive) -> History:
    archive.save()
    h = History(budget.hist)
    h.log = budget.log
    return h


def _child(rng, reg, elites: list[Design], seen: set[str], library, on_reject=None) -> tuple[Design, str | None] | None:
    for _ in range(MAX_TRIES):
        a = elites[int(rng.integers(len(elites)))]
        c = a
        if rng.random() < 0.5 and len(elites) > 1:
            c = crossover(a, elites[int(rng.integers(len(elites)))], rng)
        if rng.random() < 0.8 or c is a or c.design_id == a.design_id:
            c = mutate(c, rng, reg)
        if c.design_id in seen:
            if on_reject is not None:
                on_reject("duplicate")
            continue
        if validate(c, reg, library=library).ok:
            return c, a.design_id
        if on_reject is not None:
            on_reject("validation")
    return None


def map_elites(evaluate: Callable[[Design], tuple[float, float]], batches: int, batch_size: int, seed: int,
               reg, archive, library: set[str] | None = None, mounts=("iso50", "rq85_finger"), *,
               count_dfm_failures: bool = False, retry_factor: int = RETRY_FACTOR,
               init: list[tuple[Design, float, float]] | None = None, agent: str = "map_elites") -> History:
    """`batches x batch_size` budget units (see the module docstring for the two rules).

    `init` (library run): (design, score, b3) triples inserted into the archive without an
    evaluation and without cost; batch 0 then breeds from them instead of sampling blind."""
    rng = np.random.default_rng(seed)
    budget = Budget(evaluate, archive, batches * batch_size, count_dfm_failures=count_dfm_failures,
                    retry_factor=retry_factor)
    seen = budget.seen
    for d, score, b3 in init or []:
        archive.try_insert(d, score, b3)
        seen.add(d.design_id)
    budget.log.extra["seeded_elites"] = len(archive) if init else 0
    stream = None if init else blind_stream(seed, reg, mounts, library, max_draws=2000 * max(batch_size, 1),
                                            on_reject=budget.reject, seen=set(seen))
    for b in range(batches):
        target = (b + 1) * batch_size
        elites = archive.elites()
        while budget.log.charged < target and not budget.done:
            if stream is not None and b == 0:
                c, parent = next(stream), None
            else:
                got = _child(rng, reg, elites, seen, library, budget.reject) if elites else None
                if got is None:  # operators stuck: a fresh blind sample keeps the batch full
                    fresh = [x for x in sample_blind(batch_size, int(rng.integers(2**31)), reg, mounts=mounts,
                                                     library=library) if x.design_id not in seen]
                    c, parent = fresh[0], None
                else:
                    c, parent = got
            c.provenance = Provenance(agent=agent, round=b, parent=parent)
            budget.offer(c, b)
        if budget.log.stopped_at_cap:
            break
    return _history(budget, archive)


def toy_evaluator(reg) -> Callable[[Design], tuple[float, float]]:
    """Stand-in for the Task 20 runner: a geometric score in [0, 1] and the placeholder b3."""
    def evaluate(d: Design) -> tuple[float, float]:
        r = validate(d, reg)
        slender = min(b2_slenderness(d, reg) / 12.0, 1.0)
        light = max(0.0, 1.0 - r.mass_total_g / 1000.0)
        parts = max(0.0, 1.0 - r.part_count / 60.0)
        return round(0.5 * slender + 0.3 * light + 0.2 * parts, 4), b3_predicted(d, reg)
    return evaluate


def blind_arm(evaluate: Callable[[Design], tuple[float, float]], n: int, seed: int, reg, archive,
              library: set[str] | None = None, mounts=("iso50", "rq85_finger"), *,
              count_dfm_failures: bool = False, retry_factor: int = RETRY_FACTOR) -> History:
    """The blind arm: blind samples, each evaluated once and offered to its own archive, until
    `n` budget units are spent (by default `n` simulated candidates; DfM failures replaced)."""
    budget = Budget(evaluate, archive, n, count_dfm_failures=count_dfm_failures, retry_factor=retry_factor)
    stream = blind_stream(seed, reg, mounts, library, max_draws=2000 * max(n, 1) * retry_factor,
                          on_reject=budget.reject)
    while not budget.done:
        d = next(stream)
        if budget.offer(d, 0) is None:
            break
    return _history(budget, archive)
