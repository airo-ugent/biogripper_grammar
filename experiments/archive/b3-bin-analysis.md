# b3 bin 0: analysis and options (2026-10-19)

For prereg-v1 draft question 9 (`experiments/prereg/prereg-v1-draft.md`, section 5 finding 1 and
section 16). The grid in `experiments/archive/descriptors.yaml` is unchanged; the switch is
Francis's.

## The arithmetic

- Probe (`biogripper/sim/protocol.py` `_probe`): 5 N along the flange x, then y, 0.5 s each;
  each displacement clipped to 0.01 mm and the cap `PROBE_CAP_MM` = 50 mm; b3 = 5 N / mean of
  the two displacements.
- Floor: 5 / 50 = 0.1 N/mm. A cylinder lost on both axes gets exactly the floor; lost on one
  axis, b3 lies in (0.1, 0.2] (mean displacement 25 to 50 mm).
- First inner edge: 0.1 N/mm; `cell_index` bins with `side="right"`, so 0.1 lands in bin 1.
- Bin 0 (0.03 to 0.1 N/mm) is empty by construction: 6 x 1 x 5 = 30 of the 150 cells can never
  fill.

## Measured values

Every b3 measured so far. Archived records (`grep probe_disp_mm` over the `sim.json`-style
records in `experiments/sim/`; no `sim.json` exists under `experiments/` or `build/`): 20
records, two designs. Re-measured today with the committed code for those two and the first 40
blind samples of seed 1001 (`scripts/b3_probe_survey.py`, raw output with unclipped
displacements in `experiments/archive/b3-probe-2026-10-19.json`, 0.9 s per design). The
displacements below are unclipped.

| Design | Role | g* | x, y displacement (mm) | b3 at 50 mm (N/mm) | b3 at 100 mm (N/mm) |
|---|---|---|---|---|---|
| `a460bbd39fbb` | fixture (`tests/fixtures/vertebral_3finger.json`) | 0.547 | 27,522, 31,316 (lost, lost) | 0.100 | 0.050 |
| `ee87183ac012` | control (`tests/sim/data/rq85_pinch_control.json`) | 0.141 | 1.77, 19,135 (held, lost) | 0.193 | 0.098 |
| 40 blind, seed 1001 | 14 finger sets, 9 two-finger (4 with a wrist), 17 three-finger (6 with a wrist) | 1.0 for 36 of 40 | 27,107 to 32,844 on every axis (all lost) | 0.100 for all 40 | 0.050 for all 40 |

The archived records agree with the re-measurement (fixture 0.1, control 0.19316 in all 20).
The 2026-10-14 blind smoke (`docs/decisions/2026-10-14-task-20-protocol.md`, 4 cells) left no
per-design b3; its 4 cells are consistent with every design at the floor. Its designs differ from
today's seed-1001 draws because the registry has grown since.

So 41 of 42 designs lose the 20 g cylinder on both axes under 5 N (it flies off: 27 to 33 m of
free flight under 5 N), and the one that holds on one axis is the parallel-pinch control. 36 of
the 40 blind designs never reach the 10 N grip target (g* = 1.0). Whatever the bins, b3 today
separates "held" from "lost", not stiffness. That is a probe finding for the sim-engineer
(cylinder size against the fingertip gap, the grip at g*), separate from the edge question.

## Options

Cell of each of the 42 designs under each option (bins 0 to 4):

| Option | What changes | Floor, lost value | Bin 0 means | Today's 42 designs | Reachable cells |
|---|---|---|---|---|---|
| Current | nothing | 0.1 | unreachable | 42 in bin 1 | 120 |
| A. Cap 100 mm | `PROBE_CAP_MM` 50 to 100 (protocol constant) | 0.05 | lost on at least one axis, or a mean displacement of 50 to 100 mm | 42 in bin 0 (control 0.098) | 150 |
| B. First edge to the cap | `descriptors.yaml` b3 edges: bin 0 takes b3 <= 0.1 (edge just above 0.1, or `side="left"` for this edge) | 0.1 | lost on both axes, exactly | 41 in bin 0, control in bin 1 | 150 |
| C. Lost sentinel | a probe axis at the cap gives b3 a sentinel outside the grid; the candidate is simulated and scored but enters no cell | n/a | still unreachable (needs A or B as well) | 42 outside the grid, archives empty | 120 |

- A: with a 100 mm cap, one axis at the cap forces the mean to at least 50 mm, so any loss gives
  b3 below 0.1 (at most 0.09999) and any grasp that holds on both axes with under 50 mm of
  travel stays above 0.1. Bins 1 to 4 then hold only grasps that kept the cylinder, with the
  values they have today; the descriptors.yaml edges stay as written. Cost: none (the cap is
  post-processing of the same simulation).
- B: changes the grid file that freezes in prereg-v1, gives bin 0 a single value, and leaves the
  one-axis losses (0.1 to 0.2 N/mm) in bin 1 with genuinely compliant grasps (16.7 to 50 mm).
- C: on today's designs every arm archive would stay empty (no design holds on both axes), and
  bin 0 is still unreachable.

## Recommendation

Option A: raise the cap to 100 mm. It keeps the frozen edges, makes all 150 cells reachable,
and gives bin 0 a clean meaning (the grasp loses the cylinder on at least one axis) while bins 1
to 4 hold only measured stiffnesses. Implemented behind a parameter with the current behaviour
as default: `protocol.PROBE_CAP_MM = 50.0`, the option `PROBE_CAP_OPTION_MM = 100.0`;
`cap_mm` on `probe_compliance`, `probe_cap_mm` on `design_calibration`, `evaluate_design` and
`SimEvaluator`, and `--probe-cap-mm` on `biogripper sim` and the `arm` commands. Every record now
carries `probe_disp_raw_mm`, `probe_lost_axes` and `probe_cap_mm`, so a lost-axis flag
exists for analysis under any option. Test: `tests/sim/test_protocol.py::test_probe_cap_option_opens_b3_bin_zero`
(fixture and control: bin 1 at 50 mm, bin 0 at 100 mm, same raw displacements).

With A as well as today, the b3 axis carries one bit until designs hold the probe cylinder; the
coverage denominator (question 8) should be read with that in mind.
