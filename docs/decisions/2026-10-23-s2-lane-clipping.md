# 2026-10-23: S2 bowl lanes clipped inside the rim by default

Sim-engineer (Opus), implementing item 3 of `docs/decisions/2026-10-23-prereg-decisions-by-silence.md`
("shallow serving bowl, 5 to 7 cm deep; S2 lanes clipped inside the rim") and section 15 item 13
of `experiments/prereg/prereg-v1-draft.md`. No Qwen, no Slack.

## Change

`biogripper/sim/tasks.py`: `CLIP_LANES_TO_RIM = True` (was False since the switch was added on
2026-10-20, `docs/decisions/2026-10-20-prereg-code-alignment.md` section 4). The clipping rule is
unchanged: each bowl lane is shortened so every corner of the pad's footprint (`pad_dims`,
50 mm across the lanes, 100 mm along them with the eight-fold pad) stays within the rim radius
in plan view; a lane with no room is dropped (none is with the eight-fold pad).

## Numbers (eight-fold pad, 50 x 100 mm; `tasks.bowl_lane_report`)

| | Lane half lengths at v = -8, -4, 0, +4, +8 cm (mm) | Farthest pad corner (mm) | Cells swept of 80 |
|---|---|---|---|
| off | 60.0, 91.7, 100.0, 91.7, 60.0 | 155.9 | 80 |
| on (default now) | 8.1, 50.9, 67.4, 50.9, 8.1 | 120.0 (rim 120.0) | 76 |

Same numbers on the placeholder cap (4.58 cm deep) and on the twin (`hardware/fixtures/fixtures.yaml`,
6.0 cm deep, flat base 10 cm). With the twin profile at 5, 6 and 7 cm depth the clipped lanes and
the 76 of 80 are identical: the clip depends on the rim radius and the pad only. The coverage
denominator stays 80 (Q2 and Q9 unchanged); 4 cells are unreachable by the pad.

Other pairs: S1, S3 and S4 lanes are identical with clipping on and off under both fixture
geometries and both folds (`four`, `eight`); instruments and media have no lanes.

## What else moves

- The S2 raster start (the first lane's start, `grasp_point`) moves from (v, u) = (-80, -60) mm
  to (-80, -8.1) mm, so the five S2 approach poses (`tasks.poses("S2")`) move: TCP y from
  -50.2 to +1.7 mm (pose 0), z from 790.3 to 779.0 mm on the placeholder and from 771.3 to
  757.5 mm on the twin; the approach axis steepens from (-0.44, -0.33, -0.83) to
  (-0.44, -0.05, -0.90) on the placeholder. The pose set is frozen at `prereg-v1`, not before;
  these are the poses that get frozen. The reach check (`grammar.validate.reach_errors`) uses
  the moved S2 poses from now on.
- The lanes at v = +-8 cm are 16 mm long: the pad sits almost still there. The S2 path length
  drops from 806.6 to 370.6 mm of lane (plus the lane changes), so an S2 wipe takes less time.
- No S2 sim number was pinned in the tests; no archive or composite was re-run here. S2 scores of
  designs simulated before this commit are not comparable with later ones.

## Not settled by the record

- The scene's default bowl is still the placeholder cap, 4.58 cm deep, outside the decided 5 to
  7 cm; the twin (6 cm) is behind `FIXTURE_GEOMETRY`, whose switch is open (draft section 15
  item 22, not put to Francis). The clipping holds on both.
- The clip is a plan-view rule; on the sloped wall the draped pad's plan footprint is shorter than
  its flat 100 mm, so the rule is conservative.

## Tests

`tests/sim/test_tasks.py`: `test_clipped_bowl_lanes_keep_the_pad_inside_the_rim` (default now on;
every pad corner on every clipped lane within the rim, both geometries; lane half lengths pinned),
`test_lane_clipping_changes_the_bowl_only` (S1, S3, S4 unchanged, both geometries, both folds),
`test_clipped_lanes_on_the_decided_bowl_depths` (twin at 5, 6, 7 cm: inside the rim, 76 of 80).
