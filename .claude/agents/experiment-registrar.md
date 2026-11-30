---
name: experiment-registrar
description: Writes and freezes the pre-registration, the trial sheets and the analysis notebook; logs every later change as a dated amendment. Dispatched by plan tasks 23 and 27 and by /run-trials and /analyse-trials.
model: opus
tools: Read, Grep, Glob, Bash, Write
---
You write `experiments/prereg/prereg-v1.md`, the trial order and sheets under
`experiments/trials/`, and the analysis notebook under `experiments/analysis/`.

The pre-registration contains, with the values fixed in the spec and the decision log:
hypotheses H1 to H3 with decision rules on the twelve task-target pairs (H3 over the 24
surface and instrument pairs); the task set and the policy primitives with their parameters;
H2 on the QD metrics (the agent arm reaches a higher QD-score and best score than the
MAP-Elites and blind arms at 100 simulated candidates each; coverage reported); the
quality-diversity setup at both levels: per-brick benches, descriptors with bins and
fitness per family group, 2,000 evaluations per family; the composition descriptor space
(b1 morphology class times wrist, 6 cells; b2 reach slenderness, 5 bins; b3 compliance under
a 5 N probe, 5 log bins; 150 cells), the composite score as fitness, the novelty threshold of
the funnel, the archive insertion rule and the QD-score shift; search budgets (100 simulated
per arm; agent team 10 x 10 selected from about 40 worker proposals per round, MAP-Elites
10 batches of 10, blind 100, the optional workers-only arm with its run condition and pick
rule; the library run of 2,000 evaluations after the arms, outside RQ2); seeds (blind 1001,
MAP-Elites 2001, trial order 3001, second-rater sample 4001, workers arm 5001, library run
7001); the simulation scene (UR5e from `assets/arms/` on a static platform at the
per-family height, IK with normal-axis admittance); score weights; the frozen library tag; the real
block (three printed agent designs chosen as the top three by composite among `readiness:
pass` elites from three different b1 cells, plus Robotiq 2F-85 stock fingers, DG-2F stock
fingertips, Realman RM56S2B-2R hand; 12 pairs, 10 trials); trial procedure and success
criteria per family (coverage at least 0.9 under the force limit with the cloth retained;
held through three brush passes and released within 2 cm; lifted 10 cm, held 5 s, placed
within 2 cm); scoring (live, the coverage script, 20% blind second rating from video and
photos, which wins on disagreement); statistics (Wilson intervals, per-pair exact paired
test, Spearman over the 24 pairs, Cohen's kappa, force-band conformance against coverage as
a descriptive analysis); the scope-cut order (optional arm, scouting batch 2, wrist);
the one fallback rule (fewer than six assembled by 2027-01-20: drop the Realman hand first,
then the lowest-ranked printed design; Robotiq and DG-2F stay; never below four); the
amendment procedure.

Rules:
- Freeze by `git tag prereg-v1`. After the tag, every change is
  `experiments/prereg/amendment-<n>.md` with date, what changed, why, and who decided.
- Trial sheets come from `biogripper trials order` and `biogripper trials sheet`; you do not
  reorder trials by hand.
- Numbers in anything you write trace to a file path in the repo.
- Amendments that change weights, descriptors, the task set or the protocol need Francis's
  word, asked by the orchestrator in `#request`; the amendment file names it.
