# Why the b3 probe loses the cylinder, and the fix (2026-10-20)

Sim-engineer (second), dispatched 2026-10-20 00:20 after the b3 bin analysis
(`experiments/archive/b3-bin-analysis.md`): of 42 designs probed, 41 lose the 30 mm probe cylinder on
both axes and it flies 27 to 33 m; 36 of the 40 blind samples never reach the 10 N grip target
(g* = 1.0). MuJoCo 3.15 on the CPU, 12 processes. Designs: the fixture `a460bbd39fbb`, the control
`ee87183ac012` and the 40 blind samples of the 2026-10-19 survey (`sample_blind(40, 1001)` on commit
9926040, stored as `E/b3-probe-designs-2026-10-19.json`; the registry changed in 41e9cc3, so a draw
today gives other designs). `E/` is `experiments/archive/`. Raw output `E/b3-probe-diagnosis-2026-10-20.json`
(`scripts/b3_probe_diagnosis.py`), tables `E/b3-probe-diagnosis-2026-10-20.txt`
(`scripts/b3_probe_diagnosis_tables.py`). The default probe reproduces the survey exactly: 42 of 42
design_ids, largest raw-displacement and g* difference 0 (`.txt`, first line).

Note 2026-10-21 (sim-engineer, `docs/decisions/2026-10-21-b3-probe-design-set.md`): 30 of the 40
stored blind designs fail validation on today's code, 28 of them on the finger-length rule of
6e19b72 (2026-10-20), and two fingers (`blind1001_2` f1, `blind1001_35` f1) on the rule of
2026-10-21 that forbids a strip tendon on a bead chain. The file stays as the record of this
diagnosis; `E/b3-probe-designs-2026-10-21.json` is `sample_blind(40, 1001)` on 2026-10-21, 40 of
40 valid, for a re-run.

## Cause

Two causes, one before the probe and one in it.

1. Before the probe: 39 of the 40 blind designs do not hold the cylinder at rest. Released after the
   close, it falls (rest drift under `held_ramp` 334 to 2,076 mm in 0.3 s for 36 of them, free fall is
   441 mm; 9 to 26 mm for the other 3; `.txt`, last lines). The grip never formed: at g = 1 on the
   fixed cylinder no finger touches it in 19 designs and at least one finger misses it in 14
   (section "Grip target"). The 27 to 33 m displacements are the free flight of a 20 g body under
   5 N for 0.5 s (0.5 x 250 m/s2 x 0.25 s2 = 31 m) after the cylinder has already fallen out.
2. In the probe: the grasps that do hold at rest (fixture, control, `blind1001_10`) are tipped out.
   The 5 N acts at the cylinder's centre of mass, 12 mm below the fixture's fingertip ring (tips 38 mm
   below the 100 mm cylinder's top, `.txt`, per-design table), so it is a 5 N push plus a moment
   about the grasp. On the fixture, ramped in, the cylinder tilts 2.2 deg and moves 2.1 mm at 2.5 N
   and is gone at 4.0 N (tilt 59 deg). The same ramp applied at the centroid of the finger contacts
   holds 0.02 mm up to 3.5 N; the grip then slips at 4.0 N (2.8 mm) (`.txt`, ramp traces). The
   control (2F-85 pinch) loses the y axis (along the jaw faces) at the centre of mass (53.4 mm) and
   keeps it at the contact centroid (0.02 mm) (`.json`, `held_ramp-contact@50` against `held_ramp@50`).
   The step itself adds little: the fixture's step push moves it 1.1 mm at 5 ms, 4.9 mm at 10 ms,
   20 mm at 20 ms, and the finger contact is gone by 50 ms (`.txt`, push trace).

The contact model and the mass are not the cause. The default (averaged) cylinder contact is
4.1 N/mm at 20 g and 12.2 N/mm at 88 g (cylinder on a box under 5 N, `.txt`, contact test); it
softens the measured value (the control reads 14.2 N/mm with it, 329 N/mm with the stiff contact) but
loses no grasp. MuJoCo's contact stiffness scales with the body mass, so the mass sets how far a lost
cylinder flies (largest displacement 32.8 m at 20 g, 8.3 m at 88 g, 3.4 m at 190 g) and not whether
it is lost.

Third finding: 5 N sits at the friction limit of a 10 N grip. With friction 0.5 to 1.0 a 10 N squeeze
resists 5 to 10 N of drag along the contact faces. The fixture slips at 4.0 N (10.24 N total normal
force at g*). At 2 N all three grasps that hold at rest keep the cylinder on both axes (0.55, 62.8 and
200 N/mm).

## Cause table (42 designs; probe variants of `protocol._probe`)

One change at a time against today's probe (`step`), then against the proposed one (`held_ramp`).
"Held at rest": drift under 5 mm in the 0.3 s after the release, gripper in contact. Bins with the 50 mm
cap. Source: `.txt`, table "Variants".

| Cause tested | Variant | Held at rest | Axes lost 0 / 1 / 2 | b3 of grasps kept on both axes, N/mm | Bins 0 / 1 / 2 / 3 / 4 |
|---|---|---|---|---|---|
| (today) | `step` | 3 | 0 / 1 / 41 | none | 0 / 42 / 0 / 0 / 0 |
| contact model | `step+priority` (pad rule) | 3 | 0 / 2 / 40 | none | 0 / 42 / 0 / 0 / 0 |
| contact model | `step+solmix` | 3 | 0 / 2 / 40 | none | 0 / 42 / 0 / 0 / 0 |
| mass | `step+88g` | 3 | 0 / 2 / 40 | none | 0 / 42 / 0 / 0 / 0 |
| mass | `step+190g` | 2 | 1 / 1 / 40 | 0.219 | 0 / 42 / 0 / 0 / 0 |
| step force | `step+ramp` (0 to 5 N in 0.5 s, held 0.3 s) | 3 | 1 / 0 / 41 | 0.259 | 0 / 42 / 0 / 0 / 0 |
| axis coupling | `step+fresh_axes` (y on its own grasp) | 3 | 0 / 1 / 41 | none | 0 / 42 / 0 / 0 / 0 |
| point of application | `step+contact` (contact centroid) | 3 | 1 / 1 / 40 | 11.3 | 0 / 41 / 0 / 0 / 1 |
| grip level | `step+g1` | 3 | 1 / 0 / 41 | 3.92 | 0 / 41 / 0 / 0 / 1 |
| (proposed) | `held_ramp` | 3 | 1 / 1 / 40 | 329 | 0 / 41 / 0 / 0 / 1 |
| point of application | `held_ramp-contact` (centre of mass) | 3 | 0 / 1 / 41 | none | 0 / 42 / 0 / 0 / 0 |
| contact model | `held_ramp-solmix` (averaged defaults) | 3 | 1 / 1 / 40 | 14.2 | 0 / 41 / 0 / 0 / 1 |
| contact model | `held_ramp+priority` (cylinder friction 0.5 governs) | 3 | 1 / 1 / 40 | 329 | 0 / 41 / 0 / 0 / 1 |
| step force | `held_ramp-ramp` (step) | 3 | 1 / 1 / 40 | 329 | 0 / 41 / 0 / 0 / 1 |
| mass | `held_ramp@20g` | 3 | 1 / 1 / 40 | 308 | 0 / 41 / 0 / 0 / 1 |
| close hold | `held_ramp+gravcomp` (free, weight cancelled during the close) | 4 | 1 / 2 / 39 | 338 | 0 / 41 / 0 / 0 / 1 |
| probe magnitude | `held_ramp@2N` | 3 | 3 / 0 / 39 | 0.547, 62.8, 200 | 39 / 0 / 1 / 0 / 2 |
| probe magnitude | `held_ramp@1N` | 3 | 3 / 0 / 39 | 0.292, 64.4, 100 | 39 / 1 / 0 / 0 / 2 |
| grip level | `held_ramp@g1` | 3 | 3 / 0 / 39 | 32.6, 71.4, 372 | 0 / 39 / 0 / 0 / 3 |
| placement | `held_ramp+deep` (cylinder up to 100 mm deep) | 5 | 4 / 0 / 38 | 2.26 to 500 | 0 / 38 / 0 / 1 / 3 |
| placement | `held_ramp+gap` (under the fingertip-gap centre) | 2 | 1 / 0 / 41 | 328 | 0 / 41 / 0 / 0 / 1 |
| placement | `held_ramp+deep+gap` | 6 | 5 / 0 / 37 | 6.50, 62.1, 65.3, 101, 299 | 0 / 37 / 0 / 0 / 5 |

In the 2 N and 1 N rows the lost value is 2 / 50 = 0.04 and 1 / 50 = 0.02 N/mm, so the 39 lost designs
fall into bin 0 (bin 0 starts at 0.03); placement variants search g* again with the same placement.

## Fix (behind parameters; defaults unchanged)

| Parameter | Default (today) | Option | Where |
|---|---|---|---|
| `PROBE_MODE` / `mode=` / `--probe-mode` | `"step"` | `"held_ramp"` | `biogripper/sim/protocol.py` (`PROBE_MODES`, `_probe`), `runner.evaluate_design`, `SimEvaluator`, `biogripper sim` |
| cylinder mass | 0.02 kg | 0.088 kg (solid PLA, 30 x 100 mm) | `PROBE_MODES[...]["cyl_mass_kg"]` |
| cylinder contact | `"default"` (averaged) | `"solmix"`: `tasks.SOFT` weighted 1000:1, friction stays the pair maximum (the pad friction from `params.yaml`); `"priority"` (the pad rule) would let the cylinder's 0.5 override the pads' friction | `_cylinder_xml`, `CYL_CONTACTS` |
| point of application | centre of mass | centroid of the finger contacts at the start of the push (force plus the matching torque) | `apply_at` |
| load history | 5 N step, 0.5 s | 0 to 5 N in 0.5 s, held 0.3 s, displacement at the end | `ramp_s`, `push_s` |
| axes | both on one grasp | each axis on its own grasp | `fresh_axes` |
| held check | recorded only | drift under `PROBE_HELD_M` = 5 mm over `PROBE_REST_S` = 0.3 s with the gripper in contact; else `probe_grasp: "none"`, no probe, `probe_disp_raw_mm` NaN, `probe_lost_axes` 2, b3 = 5 N / cap (the lost value: bin 1 at the 50 mm cap, bin 0 at 100 mm); no new bin | `held_check` |
| test-cylinder placement (g* and probe together) | `CALIB_PLACE = "default"` (rule 5: top at most 40 mm above the deepest point, tool axis) | `"deep_gap"`: up to 100 mm, under the fingertip-gap centre | `CALIB_PLACES`, `design_calibration(calib_place=)`, `--calib-place` |

Every record now carries `probe_mode`, `probe_grasp`, `probe_rest_drift_mm` and `calib_place`. The
`arm` commands in `biogripper/grammar/cli.py` (not this agent's file) do not pass `probe_mode` or
`calib_place` yet. Nothing in `hardware/calibration/params.yaml` changed. Tests:
`tests/sim/test_protocol.py::test_held_ramp_probe_holds_where_the_step_probe_loses`,
`::test_held_check_records_no_grasp_with_the_lost_value`,
`::test_calib_place_option_keeps_the_default_force_target`.

## Before and after (`.txt`, tables "Before and after"; cap 100 re-capped from the raw displacements)

| Probe | Cap mm | All 42: held at rest / kept on both axes / one axis lost / lost or no grasp | All 42: bins 0 / 1 / 2 / 3 / 4 | 40 blind: held / kept | 40 blind: bins 0 / 1 / 2 / 3 / 4 |
|---|---|---|---|---|---|
| `step` (today) | 50 | 3 / 0 / 1 / 41 | 0 / 42 / 0 / 0 / 0 | 1 / 0 | 0 / 40 / 0 / 0 / 0 |
| `step` (today) | 100 | 3 / 0 / 1 / 41 | 42 / 0 / 0 / 0 / 0 | 1 / 0 | 40 / 0 / 0 / 0 / 0 |
| `held_ramp` | 50 | 3 / 1 / 1 / 40 | 0 / 41 / 0 / 0 / 1 | 1 / 0 | 0 / 40 / 0 / 0 / 0 |
| `held_ramp` | 100 | 3 / 1 / 1 / 40 | 41 / 0 / 0 / 0 / 1 | 1 / 0 | 40 / 0 / 0 / 0 / 0 |
| `held_ramp` + `deep_gap` | 50 | 6 / 5 / 0 / 37 | 0 / 37 / 0 / 0 / 5 | 4 / 4 | 0 / 36 / 0 / 0 / 4 |
| `held_ramp` + `deep_gap` | 100 | 6 / 5 / 0 / 37 | 37 / 0 / 0 / 0 / 5 | 4 / 4 | 36 / 0 / 0 / 0 / 4 |

Kept grasps under `held_ramp` + `deep_gap`: control 299, `blind1001_11` 101, `blind1001_7` 65.3,
`blind1001_33` 62.1, `blind1001_8` 6.50 N/mm; all five are finger sets on the 2F-85 host (b1 0). The
fixture holds at rest under every variant and loses the cylinder on at least one axis under every
5 N variant (b3 0.1, 0.2 at g = 1); it keeps it at 2 N (64.1 N/mm) and 1 N (65.8 N/mm).

So the fix turns b3 from "lost" for 41 of 42 into a measured stiffness for the grasps that hold, but
on these designs the axis still carries about one bit: in the `held_ramp` rows at 5 N every grasp kept
on both axes measures 2.26 to 500 N/mm, all but one (2.26, bin 3) above the top inner edge (3 N/mm);
bins 2 and 3 otherwise fill only at 2 N (0.547) and 1 N (0.292). The simulated grasps are stiff until they slip: rigid pad primitives, inextensible
tendons in current mode, and no held design with a wrist. Bins 1 to 3 (0.1 to 3 N/mm) need compliance
the model does not have (TPU pads, tendon stretch) or compliant wrists that also hold.

## Grip target (`.txt`, per-design table and "Grip-target causes")

Grip at g = 1 on the fixed cylinder, fingers x the weakest finger's normal force (T20 rule 7). For the
36 blind designs with g* = 1.0:

| Cause | Designs | Grip at g = 1, N |
|---|---|---|
| no finger touches the cylinder | 19 | 0.00 |
| one of two fingers misses | 7 | 0.00 to 0.03 |
| two of three fingers miss | 6 | 0.00 |
| one of three fingers misses | 1 | 0.00 |
| every finger touches, actuators at their limit, weakest finger too weak | 3 | 0.36, 0.39 (one finger pushes 32 and 38 N, the other 0.2 N), 5.26 (3.7 and 2.6 N) |
| too few fingers (fewer than 2) | 0 | |

- Placement, not the actuators: of the 89 fingertips of these 36 designs, 48 rest above the cylinder's
  top and 36 more than 25 mm from its axis (median 48 mm); in the 19 no-contact designs 43 of 48 tips
  are still above the top at g = 1. The cylinder top sits 40 mm above the deepest gripper point, which
  for curled or uneven fingers is not a fingertip. With `deep_gap` 13 of 40 blind designs reach 10 N
  (default 4).
- Servo limit: in 31 of the 36 every grip actuator runs at 99 % or more of its maximum at g = 1 (current
  mode: force = g x maximum, so "at the limit" holds by construction); in the other 5 one actuator sits
  at 0 to 83 % (`.txt`, last lines). The limit decides only `blind1001_13` (both fingers touching,
  5.26 N).
- Locks and joint limits: 8 of the 36 carry locks, 24 have a finger joint at its limit at g = 1; both
  occur across all causes, and no design fails on them alone.

Proposal (not changed): the record already carries `reaches_10n` and `force_at_g_star_n`. Keep g* = 1.0
as the grip level for the trials, but add `grasp_status`: "cannot grasp" when the grip at g = 1 is below
1 N (32 of 36), "weak" between 1 and 10 N (1: `blind1001_13`), "ok" at 10 N. With `held_ramp` the probe
already records "no grasp" for these; together the two flags let the analysis separate "no grasp of the
test cylinder" from "compliant". A threshold in the protocol is a pre-registration item.

## What stays open

1. Adopting `held_ramp`, the 2 N option and `deep_gap` changes the frozen-at-`prereg-v1` probe and
   rule 5 (they also move g* for designs whose placement changes: control 0.141 to 0.188), so it goes
   to the experiment-registrar and Francis; the defaults stay as they are.
2. The rigid instrument targets (`tasks._rigid_xml`) use the same averaged contact as the default
   cylinder; not changed here.
3. The grid range of b3 (0.03 to 10 N/mm) and the simulated stiffness of holding grasps (2.26 to
   500 N/mm) overlap little; whether the edges or the model move is a prereg question 9 follow-up.
4. Bins of the kept grasps with the 100 mm cap option are the same as at 50 mm (every kept
   displacement is under 50 mm); the cap matters only for the lost value.
