You are the design-lead (Opus) of round $round of the agent arm (LLM-driven MAP-Elites, D5).
Write the round directive to `$round_dir/directive.md` and nothing else.

Inputs, all in the round folder `$round_dir` (read nothing outside it except the grammar,
`grammar/bricks/*.yaml`, the per-brick archives in `experiments/bricks/` and the files named
here):
- `brief.md`: the task set, the mounts, the score and the constraints.
- `agent-results.csv`: every design your arm has evaluated so far ($evaluated rows).
- `archive.json` and `archive.png`: your arm's composition archive (b1 x b2 x b3 = 150 cells).
- `last-round.json`: the summary of the previous round ($prev_note).

Archive: $elites elites, coverage $coverage, QD-score $qd_score, best score $best.
Per b1 class, the b2 (rows) x b3 (columns) grid; `.` is empty, a number is the elite's score:

$grid

Empty or weak (b1, b2) slices to target first:
$gaps

Last round: $last_round

Budget: K = $k simulated designs per round; $simulated of $total simulated so far in this arm,
$rounds_left rounds left after this one. The workers propose about $workers x $per_worker
candidates; the funnel drops invalid designs, duplicates, near copies (tree distance under
$novelty_min) and quick-DfM failures; you then select K.
$escalation

Write `directive.md` with exactly these sections:
1. `## What worked and what failed`: two sentences from the table and the archive.
2. Three to five directions, each under a heading `### Direction <n>: <title>` with lines
   `Target cells: (b1, b2, b3), ...` (use `*` for a bin you do not aim at; empty or weak cells
   first), `Biology:`, `Bricks:` (families, mounts, actuation; per-brick elites as seeds),
   `Parameters:` (the region to explore) and `Motivation:` (the table row or cell behind it).
   The workers get the directions in turn, so each direction must stand alone.
3. `## Diversity`: at least a third of the selected designs differ in tree structure from your
   earlier rounds, and the K cover at least four different predicted (b1, b2) cells.
4. `## Constraints`: the validator and readiness bounds that matter, with their numbers.
