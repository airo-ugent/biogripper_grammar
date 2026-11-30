# 2026-10-21: `wrist` servo parameter (the tendon pair's drive)

Brick: `wrist` (`grammar/bricks/wrist.yaml`, `biogripper/compiler/cad/wrist.py:WristCAD`).
Change: a `servo` parameter, a drive emitted with the wrist (drum part, servo in the BOM), the
drive's bay and mount pocket in the template; no change to any part of the stack. Reason: the
Research Plan follow-up "Tendon wrist: with the XL330 drive every tendon wrist sags under the
D5 wrist load; give the `wrist` brick a servo parameter" (`wrist` archive: one elite, load
margin 0.55, `docs/decisions/2026-10-14-brick-benches.md`). Decided by the cad-engineer (Opus)
on the orchestrator's dispatch of 2026-10-21 (item 1); open to change by Francis and the
orchestrator, and the drive's placement by Remko (Task 26). No Qwen code.

## What the wrist had

No drive geometry: the pair "continues through holes in the palm to the bay", the palm's bay
exists only with finger spools and is sized as "one XL330" (30 x 24 x 20 mm, smaller than the
XL330's 20 x 34 x 26 mm envelope), no servo row in the BOM and no servo mass in the validator.
The bench took the drive from the spool brick's defaults (bench.yaml `tendon_drive`: XL330 on a
10 mm spool, 52 N).

## Change

- YAML: `servo: {enum: [xl330_m288, xc330_m288, xm430_w350], default: xl330_m288}` (the
  `dxl_joint` models from `hardware/servos.yaml`) and `mass_servo_g` (18, 23, 82 g). No other
  range changes: the load does not argue for one (see the table: no pitch or segment count
  turns a sagging servo into a holding one).
- `WristCAD.drive(p)`, through `kit.servo` (the helper of `dxl_joint` and `dxl_wrist`): drum
  radius = the smallest spool whose horn-screw counterbores fit (`SpoolCAD` rule, bolt circle /
  2 + counterbore / 2 + 0.8 mm): 7.0 mm on the XL330 and XC330 horn, 11.5 mm on the XM430;
  mount pocket = envelope + 0.3 mm fit clearance (`FIT_CLEARANCE_MM`, until the Task 18 fit
  classes) = 20.6 x 26.6 x 34.3 mm (XL330, XC330) and 29.1 x 34.6 x 46.8 mm (XM430); bay =
  pocket + 1.6 mm walls and floor = 23.8 x 29.8 x 35.9 and 32.3 x 37.8 x 48.4 mm; stall torque
  at the supply voltage (`CalibParams.servo`), pull limit and the moment at the pair's arm.
- `WristCAD.drum_params(p)` and `drum(p)`: the drum is a round `spool` part on the servo's horn
  (both tendons of the pair knotted through its diametral anchor hole, wound in opposite
  senses). The compiler emits it as `wrist_drum` (brick `spool`) and adds a BOM row
  `wrist_drive_servo` with the servo's mass (named so the readiness cable rule for servo wrists,
  which reads `wrist_servo`, does not apply to a tendon wrist).
- `WristCAD.bay(p)`: the bay with its mount pocket, horn U-slot, two case screws and a cable
  exit under the connectors. Not emitted: in the layout tried between mount and ring (drum on the
  pair's plane, servo beside it) one kit hub screw (202.5 degrees) lands under the servo and the drum blocks the 8 mm central cable passage; in the
  palm it competes with the finger spools' bay. Where it bolts is the servo placement of Task
  26 (Remko), as for the finger spools.
- `bricks.wrist_kind`: a `tendon_in` port now decides before a `servo` parameter, so the
  tendon wrist stays `tendon` (MJCF, descriptors, validator).
- `effective.part_count` counts the drum (`wrist_drive_parts`); the validator adds the servo
  mass and the drum's printed mass. `rules._wrist_reserve` is unchanged (5, the template's
  parts): with 6 the finger allowances (60 - top) // k are the same for k = 2 and 3, so no chain
  draw changes; `_fit_parts` holds the cap with the drum counted.

## Consequence for `wrist_buckle_ring` (derive coupling, no range or geometry change)

The shifted stream put `tests/grammar/test_couplings.py` (seed 7) on a buckle ring whose 12
modules leave 2.7 mm per module at the apex (`WristBuckleRingCAD.check`). Uniform draws fail
that clause in 7 of 4,000 (11 or 12 modules, large tilt on a small ring); `_wrist` never
coupled it. `rules._couple_buckle_modules` now keeps the most modules, down to the YAML minimum
8, that pass; no random draw, so only such draws change (0 of 4,000 fail after).

## D5 load and margin per servo

Load (bench.yaml `groups.wrists`): tool axis horizontal, 300 g payload and 5 N at the TCP
100 mm past the hub seat. Moment needed to hold the wrist straight (largest joint torque,
`bench_wrists`, today's bench): 0.860 Nm (2 segments x 4 mm) to 1.189 Nm (3 x 16 mm).
Available = stall torque / drum radius x arm; arm 9.05 mm (vertebra).

| Servo | Stall (Nm) | Drum (mm) | Pull (N) | Vertebra (Nm), margin |
|---|---|---|---|---|
| XL330-M288 | 0.52 at 5 V | 7.0 | 74.3 | 0.672, 0.57 to 0.78: sags |
| XC330-M288 | 0.93 at 5 V | 7.0 | 132.9 | 1.202, 1.01 to 1.40: holds |
| XM430-W350 | 4.1 at 12 V | 11.5 | 356.5 | 3.227, 2.71 to 3.75: holds |

(margin = available / needed over the needed range; today's bench, XL330 on 10 mm: 0.471 Nm.)
The XC330 holds the vertebra wrist only with the 7 mm drum (on 10 mm: 0.842 Nm, margin 0.71 to
0.98) and only with the full 22 mm section: on a hub under 55 mm the section and the arm
shrink (50 mm hub: arm 8.05 mm, 1.070 Nm, margin 0.90 against the 1.189 Nm of the 74 mm bench). XL330 stays the default as the
dispatch asks; it never holds.

## Random stream and validity (seed 1001, 2,000 draws, `range_validity.blind`)

`sample_params` draws `servo` as the last wrist enum, so every tendon wrist consumes one more
number and every later draw shifts. The first blind design carries a tendon wrist, so 2,000 of
2,000 design_ids change (palm fix of `2026-10-21-palm-deep-roots.md` in place on both sides).
Validity 2,000 of 2,000 before and after; 345 tendon wrists in both streams, after: XL330 111,
XC330 122, XM430 112; 164 of 345 hold the D5 load by the table. From main 7ffd202 to this
branch: 1,973 to 2,000 valid.

## Byte identity

The STLs do not depend on the servo. Every existing STL of the eight `tests/fixtures/*.json`
and of four tendon-wrist variants of `vertebral_3finger` (2 x 10, 3 x 16, 2 x 4 mm, 3 x 7 mm on
a 60 mm palm), compiled at 7ffd202 and on this branch with the default and with `servo:
xl330_m288` written out: 487 of 487 sha256 identical. New files: one `wrist_drum.stl` per
tendon-wrist design (1.5 g PLA for the XL330). Design_ids without `servo` written are
unchanged; writing it changes the JSON and so the id.

## Tests

`tests/cad/test_wrist_servo.py` (10): enum and masses as `dxl_joint`; drum radius per servo and
the spool check; pocket and bay from the envelope (bounding box within 0.3 mm, valid solids);
moment per servo against the needed range; the stack's STLs equal for all three servos;
compile emits `wrist_drum` and the BOM row, part count as `effective.part_count`.
`tests/grammar/test_wrist_servo_grammar.py` (6): `wrist_kind` stays `tendon`; `derive` and
the `wrist` mutation draw all three servos; part count and validator mass (XM430 against XL330:
64 to 70 g); the reserve and the finger allowances unchanged.

## Open

- Bench and MJCF (sim-engineer): `bench.wrist_tendon_drive` still reads bench.yaml
  `tendon_drive` (XL330, 10 mm) and the MJCF tendon force is the fixed 30 N of
  `CalibParams.wrist_tendon_force`; both should read `WristCAD.drive(p)` (servo, drum radius,
  pull) before the `wrist` archive is re-run. The readiness servo margin does not read
  `wrist_drive_servo`.
- The XM430 pulls 356 N at stall on the 11.5 mm drum; no tendon break load is in the repo, so a
  current limit or a rated line is a Task 26 item.
- Bay placement (Task 26, Remko): between mount and ring (wrist 36 to 48 mm longer, one hub
  screw set under the servo, a side cable exit) or a servo hub.

Orchestrator, 2026-10-21: the drum and its BOM row stay for every tendon wrist including the
XL330 (the part was missing, not optional); the bench, MJCF and readiness follow-ups go to a
separate sim-engineer dispatch after the merge.
