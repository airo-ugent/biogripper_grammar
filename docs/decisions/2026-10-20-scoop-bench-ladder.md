# 2026-10-20 10:38: scoop bench measures the lift over a press ladder at half push speed

Decided by the orchestrator on the sim-engineer's diagnosis (`docs/research/2026-10-20-mass-model.md`,
section 3): the single 1 N press of the `tip_nail_scoop` scoop run sat exactly on the threshold
between "the nail rides onto the cloth edge" and "the nail goes under" (1 to 1.5 N), so a 0.25 g
change in pad mass flipped the result; 9 of 18 nearby geometries flipped with pad infill. The
scoop run now presses at 0.5, 1.0, 1.5 and 2.0 N and averages the lift fraction, with the push at
10 mm/s (push_steps 1400): 0 of 18 geometries flip. Fitness weights, descriptors and the other
tips runs are unchanged (`experiments/bricks/bench.yaml`, group tips, scoop). The tip_nail_scoop
archive is re-run on this setting; the candidate comparison is in
`experiments/bricks/_candidates/tip_nail_scoop-robust/` (20 elites, QD 13.60, against 19 and 12.79).
This is a measurement-robustness change before `prereg-v1`; the registrar records it.
