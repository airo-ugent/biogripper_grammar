You are the design-lead (Opus) of round $round of the agent arm. The funnel has run. Select
exactly $k candidates to simulate (all of them if fewer than $k survived; say so in a reason)
and write `$round_dir/selection.json` and nothing else:

```json
{"selected": [{"design_id": "<12 hex>", "target_cell": "(b1, b2, b3)", "reason": "<one line>"}]}
```

Rules: every `design_id` from the table below; no duplicates; a one-line reason per choice
(quality and the cell it fills); the K cover at least four different predicted (b1, b2) cells
when the candidates allow it; at least a third differ in tree structure (finger count, segment
family, lock placement, passive, tendon or servo actuation, mount, wrist) from your earlier
rounds; prefer candidates aimed at empty or weak cells and with a quick-DfM pass. Never pick a
design already in `agent-results.csv`.

Optionally add `"reserves": [{"design_id", "target_cell", "reason"}]` (other candidates, your
order of preference): a selected design that fails the full DfM or the validator at evaluation
is replaced by your first unused reserve, then by the funnel's ranking (empty slice, weak slice,
quick-DfM pass, novelty), so the round still simulates $k.

Funnel: $funnel_stats

Archive (your arm only): $elites elites, coverage $coverage, QD-score $qd_score.
Empty or weak (b1, b2) slices:
$gaps

Candidates ($n_candidates; the full design JSON in `$round_dir/candidates/<design_id>.json`,
all of them in `$round_dir/candidates.json`). Predicted b1 and b2 are exact from the tree; the
b3 shown is a geometric placeholder, the simulation measures it.

$table

Rationales:
$rationales
