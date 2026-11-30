# 2026-10-23: the `wrist` archive with the real drive; `servo` searched

Dispatch: orchestrator, 2026-10-23 09:01 tick (bench v6 pass, Task C), after
`docs/decisions/2026-10-21-wrist-drive-sim.md` replaced the XL330-on-10-mm `tendon_drive` with
the drive of the brick's own `servo` and drum (`WristCAD.drive`) and left the re-run and the
servo question to this pass. Sim-engineer. CPU only (8 processes). No geometry, template, weight,
load or `params.yaml` change; the tips options and archives of bench.yaml are the other
sim-engineer's and are untouched.

## Is `servo` searched or held at the YAML default?

Rule (dispatch): a parameter whose only effect is the BOM row and the stall force is searched
only if the descriptors or the fitness can tell the servos apart.

What the record says the servo changes on the wrists bench:

- Fitness 0.7 margin + 0.3 (1 - cost) (D5, bench.yaml `groups.wrists.fitness`). The margin is
  min(1, available / needed); available = stall / drum radius x tendon arm, so it depends on the
  servo: XL330 0.672, XC330 1.202, XM430 3.227 N m on the vertebra wrist
  (`2026-10-21-wrist-servo.md`, `2026-10-21-wrist-tendon-sites.md`).
- d2 (bend reached against the load at full effort, 0 when the wrist sags): the XL330 sags on
  every wrist (d2 0), the XC330 lifts the vertebra wrist, the XM430 lifts it too.
- Cost: the print grams of the brick's parts only; the servo's mass and price are not in the bench
  fitness (the drum is not one of the bench parts either). The cost term does not see the servo.

So both the fitness (through the margin) and a descriptor (d2) separate the servos: `servo` is
searched (it stays out of `search.frozen`, as `dxl_wrist`'s servo always was). Held at the XL330,
the archive cannot contain a wrist that holds the D5 load, which is the Research Plan risk ("every
tendon wrist sags under the D5 wrist load") restated as an archive. Counter-run with
`search.frozen.wrist: [servo]` (scratch, same seed and budget, not written to the repository):
1 elite, coverage 0.016, QD 0.720, best 0.720, margin 0.739, 0 of 1 hold the load.

Consequence: nothing in the bench fitness charges the bigger servo, so the search drifts to the
XM430 (1,164 of 1,826 valid evaluations). The servo's 18 / 23 / 82 g and its bay enter at the
composition level (validator mass, readiness `wrist_drive_servo` row), not here.

## Re-run

`uv run --env-file ~/.config/biogripper/env biogripper bricks qd wrist --evals 2000 --seed 6001 --procs 8`
(2026-10-23, 125.4 s wall). Output `experiments/bricks/wrist/` (archive.parquet, elites.yaml,
evals.csv, heatmap.png).

| | Before (2026-10-14 run; XL330 on 10 mm) | After (2026-10-23, own servo, searched) |
|---|---|---|
| Evaluations / invalid | 2,000 / 94 | 2,000 / 174 |
| Elites (of 64 cells) | 1 | 5 |
| Coverage | 0.016 | 0.078 |
| QD score | 0.586 | 4.297 |
| Best fitness | 0.586 | 0.902 |
| Elites that hold the D5 load (margin 1) | 0 of 1 (margin 0.547) | 4 of 5 |

After, the elites (all vertebra family; d1 bin 7, 403 to 760 mm/N):

| Cell (d1, d2) | Segments x pitch mm | Servo | Margin | d2 deg | Fitness |
|---|---|---|---|---|---|
| (7, 1) | 2 x 4.0 | XC330 | 1.0 (0.909 needed, 1.202 available N m) | 39.7 | 0.902 |
| (7, 2) | 2 x 5.2 | XM430 | 1.0 | 45.0 | 0.900 |
| (7, 3) | 3 x 6.4 | XM430 | 1.0 | 67.6 | 0.891 |
| (7, 4) | 3 x 9.6 | XM430 | 1.0 | 90.1 | 0.885 |
| (7, 0) | 2 x 4.0 | XL330 | 0.739 | 0 (sags, tilt -39.7) | 0.720 |

Over the 1,826 valid evaluations, hold (d2 > 0) by servo: vertebra XL330 0 of 285.

Calibration coupons (three spread elites, `elites.yaml` `calibration_elites`): (7, 1) XC330,
(7, 4) XM430, (7, 2) XM430. Printing them needs an XC330 and an XM430 in the lab; the Dynamixel
inventory is item 6 of the hardware-integration brief (open).

Not resolved here: d1 sits in one bin (7) for every elite, so the compliance axis does not
separate tendon wrists; the tilt stiffness and damping are the default `wrist` values
(`2026-10-21-wrist-tendon-sites.md`, "changing them needs a wrist coupon fit, not a hand
value"). That is a Task 18 fit, not a bench change.

## Per-family wrist stiffness: load and margin rule

Checked in `bench.yaml` `groups.wrists`, `biogripper/sim/bench.py` (`bench_wrists`,
`_bench_passive_wrist`) and `hardware/calibration/params.yaml`:

- Stiffness: per family. `wrist_cross_flexure`, `wrist_waterbomb` and `wrist_buckle_ring` each
  have their own `joint_stiffness_law` in params.yaml (source: default; the 500 N mm/rad
  `PASSIVE_WRIST_K_NMM` is only the fallback with a warning); `dxl_wrist` is the servo's position
  gain and stall torque; the tendon `wrist` is the default `wrist` entry.
- D5 load: one shared setting, `payload_kg` 0.3, `tip_load_n` 5.0, `tcp_mm` 100 for every wrist
  family. The record says this is intended: D5 (`2026-10-14-ops-spec-and-brief-adoption.md`) gives
  one wrist bench, "wrist with a 300 g payload and a 5 N tip load"; `2026-10-14-brick-benches.md`
  "D5 load kept"; `2026-10-14-batch1-brick-benches.md` "The scene and the D5 load are the same as
  for the active wrists"; bench.yaml "Passive wrists ... the same scene and load".
- Margin rule: per kind, from each family's own model, against the shared load. Active: available
  moment (stall torque, or pull x tendon arm) over the needed moment. Passive: spring moment at the
  stop over the holding torque per tilt hinge, read from the model (`passive_moment`, so the buckle
  ring's knee counts). Fitness weights 0.7 / 0.3 shared (D5).

Nothing in the record says the load or the margin was meant per family, so no shared number is
changed. A comment in bench.yaml `groups.wrists` now says so.

## Files

- `experiments/bricks/wrist/` (re-run), `experiments/bricks/README.md` (wrist row and the drive
  text), `experiments/bricks/bench.yaml` (comment in `groups.wrists` only).
- Test: `tests/search/test_brick_qd.py::test_wrist_archive_searches_the_drive_servo` (servo not
  frozen and an enum of the ParamSpace; every elite of the archive carries its servo; margin 1
  exactly when d2 > 0; no XL330 elite holds).
