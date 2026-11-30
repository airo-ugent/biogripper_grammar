# Pre-registration

This folder holds the pre-registration of the biogripper_grammar experiments: the hypotheses,
the task set, the policy, the composite score weights (`score-weights.yaml`, read by
`biogripper/critics/task.py`), the descriptors and budgets of the quality-diversity search,
the shortlist and trial-block rules and the analysis plan. `prereg-v1-draft.md` is the working
draft (plan Task 23; first written 2026-10-19, revised 2026-10-20); at gate G1 (2026-11-30) it
becomes `prereg-v1.md`, Francis signs it and the commit is tagged `prereg-v1`, which also freezes
`score-weights.yaml`, `experiments/archive/descriptors.yaml`, `experiments/bricks/bench.yaml`, the
protocol constants of `biogripper/sim/protocol.py` and `biogripper/sim/tasks.py` at that commit,
and `hardware/fixtures/fixtures.yaml` if the twin geometry is adopted.

Before the tag, decisions amend the draft in place: an answer by Francis, or the recommendation
of a question he left unanswered past its stated date ("decided by silence"), is written into the
draft with the date and the `#request` thread. After the tag no frozen file is edited in place:
every change is a new file `amendment-<n>.md` in this folder with the date, what changed, why and
who decided. A change to the score weights, the descriptors, the task set or the protocol needs
Francis's word, asked by the orchestrator in `#request`, and the amendment names his answer and
the thread.
