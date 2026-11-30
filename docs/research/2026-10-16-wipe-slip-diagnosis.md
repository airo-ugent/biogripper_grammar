# Why the wipe pad leaves the grasp, and the fix (2026-10-16)

Sim-engineer, dispatched 2026-10-16 14:20 after request 10
(`docs/decisions/2026-10-16-wiping-loose-pad.md`: the gripper first grasps a loose 20 x 20 x 5 mm
pad, then wipes with it). Fixture `a460bbd39fbb` (`tests/fixtures/vertebral_3finger.json`, three
11-vertebra tendon fingers on a palm, UR5e on the 0.75 m platform). MuJoCo 3.15 on the CPU, at
most 16 processes x 1 thread. All data in `experiments/sim/2026-10-16-wipe-slip/` (below: `E/`).

## Cause

The pad's contacts with the gripper were not governed by the pad's contact model. The gripper
geoms carry MuJoCo's defaults (solref 0.02 s, solimp 0.9 0.95; `E/lift-probe.txt`, header lines),
the pad flex the Task 5 values (solref 0.002 s, solimp 0.99 0.999). At equal priority MuJoCo
averages the two, so every fingertip-pad contact ran at about an 11 ms time constant. MuJoCo's
contact stiffness is an acceleration (it scales with the effective mass), and the pad weighs 2 g
(0.25 g per trilinear node), so a squeeze of a few newtons pushed the fingertips 1.9 to 4.4 mm
into a pad that is 5 mm thick and pinched over its upper 3 mm. At that depth the shortest way out
of the contact is along the tool axis: the contact normal turns axial and the squeeze ejects the
pad. Measured:

- Protocol as dispatched (pad held still in the closing hand, then released): the tip sites end
  2.7 to 5.5 mm from the centre of the pad (half side 10 mm), 2.9 to 3.2 mm above its bottom,
  2.6 mm deep in its elements, with 38 % of the 4.4 N finger-on-pad force along the tool axis;
  the pad falls along the tool axis at 0.50 m/s and is 2 cm out of its grasp frame 91 ms after
  the release (`E/diagnosis-after.txt`, row `before_fix`; the same in all four pairs,
  `E/diagnosis-before.txt`, row `base`).
- None of eight pad-model variants changes this: friction 1.0, 8 g, 4 ms time constant, 2 MPa,
  9 x 9 x 5 grid, one element layer, 1 mm margin, 1 mm vertex radius all lose the pad 76 to 106 ms
  after the release (`E/diagnosis-before.txt`, group `contact`).
- The same happens without the held start. Picked up loose from the tray, the fixture's pad
  carries 77 % of the finger force along the tool axis, 1.9 mm penetration, and falls 0.24 s
  into the lift (`E/diagnosis-after.txt`, row `no_priority`).
- A near-rigid parallel pinch drops it too. The control design `ee87183ac012`
  (`E/control_rq85_pinch.json`: the Robotiq 2F-85 host with one vertebra and a `pad_plain` tip per
  jaw) squeezes the tray-picked pad with 15.5 N, 4.4 mm deep, and drops it 0.21 to 0.23 s into the
  lift in all 8 trials (`E/diagnosis-control.txt`, row `no_priority`). A rigid 2 g box in the same
  jaws (7.3 N per jaw) creeps down them until the box-box contact normal turns axial at step 858
  of the 1,000-step lift, and falls (`E/lift-probe.txt`).
- With the pad's own contact model (priority 1) the penetration drops to 0.05 to 0.07 mm and the
  axial share to 0.07 (control) and 0.32 (fixture); both grippers hold the pad through a 10 cm
  lift and 1 s hold (control 0.1 mm, fixture 0.7 mm shift; `E/lift-probe.txt`).

Two secondary findings:

1. The held start was an artefact of its own. Resetting the pad's pose every step while the hand
   closes lets the tips tunnel into it. With priority 1 it gets worse: 21.7 N stored in the frozen
   pad ejects it 20 ms after the release (`E/diagnosis-after.txt`, row `hand_spawn`).
2. Descending tips stall on the table. The 2F-85 tips travel 13.3 mm down while closing from open
   (`E/free-close-tips-ee87183ac012.txt`), so a close planned from the open geometry (tips 2 mm
   over the table) drives them into the table, where the jaws stall before they reach the pad.
   The hand now yields to the table during the close (`K_YIELD` below); the fixture's tips rise
   instead (`E/free-close-tips-a460bbd39fbb.txt`), so the yield does not act on it.

The finger kinematics matter only for a pad that cannot be indented. On a rigid box the fixture's
fingers roll up 127, 163 and 207 deg over their 11 joints, the tips pass over the 5 mm edge and
end 56 to 113 mm above the table, with no contact (`E/lift-probe.txt`, `--pad box`). On the flex
pad with priority 1 the curl is -12 to -14 deg and the pad is held.

## Fix (protocol, behind parameters; proposed for prereg-v1)

| Parameter | Default | Where | What |
|---|---|---|---|
| `PAD_CONTACT_PRIORITY` | 1 | `biogripper/sim/tasks.py` (`pad_xml`) | the pad's friction, solref and solimp govern its contacts |
| `PAD_START` | `"tray"` | `biogripper/sim/tasks.py` | the pad lies loose on the tray, the policy picks it up; `"hand"` keeps the 2026-10-14 start |
| `K_YIELD` | 0.01 m/(s N) | `biogripper/sim/protocol.py` (`_grasp(..., yield_to=)`) | during the tray close the hand rises while the gripper presses on the table with more than 1 N, at most 10 cm/s |
| `PAD_REGRIP_G` | None | `biogripper/sim/protocol.py` | optional grip level after the lift (tested, not adopted) |

No value in `hardware/calibration/params.yaml` changed. Pad friction stays 0.6 (`source:
default`). A microfibre pad on PLA or TPU is about 0.6 to 1.0; friction 1.0 gave no consistent
change before or after the fix (`E/diagnosis-before.txt`, `E/diagnosis-after.txt`, rows `mu_1.0`).
The grip level stays g* (10 N on the 30 mm test cylinder). The pad is not glued: the policy closes
on it where it lies.

## Before and after, full protocol (S1 to S4, 5 poses)

| Design | State | Score | Successes | Pad within 2 cm after the wipe | Protective stops | Coverage S1 / S2 |
|---|---|---|---|---|---|---|
| `a460bbd39fbb` fixture | before | 0.117 | 0 / 20 | 0 / 20 | 6 | 0 / 0 |
| `a460bbd39fbb` fixture | after | 0.102 | 0 / 20 | 0 / 20 | 12 | 0 to 0.02 / 0 to 0.03 |
| `ee87183ac012` control | after | 0.223 | 0 / 20 | 15 / 20 | 10 | 0.40 to 0.87 / 0.55 to 0.84 |

Files: `E/protocol-before-a460bbd39fbb.json`, `E/protocol-after-a460bbd39fbb.json`,
`E/protocol-after-ee87183ac012.json` (the runner's `sim.json`, with `trial_results`). The control
was not run through the full protocol before the fix. In the diagnosis rows it held the
hand-spawned pad mid-finger, with its tips 14.8 mm below the pad and on the surface (coverage 0
in 8 of 8, `E/diagnosis-control.txt`, row `before_fix`), and dropped the tray-picked pad in 8 of 8
(row `no_priority`).

## Diagnosis table, before and after (pose 0, S1)

`scripts/wipe_slip_diagnosis.py` runs the protocol's `run_trial` with one change at a time and
tracks the pad in the flange frame. Full tables: `E/diagnosis-before.txt` (the protocol as
dispatched; its tray rows predate the yield), `E/diagnosis-after.txt` (with the fix; every
variant is relative to the new defaults), `E/diagnosis-control.txt`, `E/diagnosis-regrip.txt`
(3 poses). "Held" = pad within 2 cm of its grasp frame from the end of the close to the end of
the wipe.

| Variant | Before: steps held, lost at | After: steps held, lost at | After: axial share, penetration mm |
|---|---|---|---|
| protocol default | 91, settle | 4,838, wipe +1.2 s | 0.32, 0.07 |
| friction 1.0 | 106, settle | 243, carry | 1.00, 0.06 |
| one element layer | 83, settle | 9,250, wipe +5.7 s | 0.23, 0.07 |
| g 0.25 | 117, settle | 8,796, wipe +5.2 s | 0.23, 0.05 |
| g 1.0 | 87, settle | 731, carry | 0.42, 0.08 |
| tips at the pad bottom | 223, settle | 9,172, wipe +5.6 s | 0.23, 0.05 |
| two fingers (g* 0.81) | 95, settle | 8,813, wipe +5.1 s | 0.25, 0.05 |
| grasp at g 0.04, regrip to g* after the lift | (not run) | 20,220, wipe +15.9 s | 0.03, 0.01 |
| control, protocol default (S1, S2, 2 poses) | 210 to 227, carry (tray, no priority) | 24,775 to 28,370, held | 0.07, 0.05 |

In the 48 trials of `E/diagnosis-regrip.txt` (protocol default and three combinations, four pairs,
three poses) the fixture keeps the pad to the end in 2, both without success. Over the same three
poses and four pairs the protocol default holds 1,791 to 4,838 steps, against 91 before.

## What stays open

1. The fixture still drops the pad. In 9 of 12 default trials it goes in the 20 cm/s carry after
   1.8 to 3.0 s (`E/diagnosis-regrip.txt`, rows `base`); at 10 and 5 cm/s it still goes in the
   carry in 7 of 8 (3,768 to 5,633 steps, `E/diagnosis-after.txt`, rows `transit_*`), so the loss
   is not set by the carry's accelerations. In the other 3 it is pushed out sideways 1.2 to 1.3 s into the raster,
   where about 3 N of drag (0.6 x 5 N) acts on a grasp whose lateral probe already gives the floor
   value b3 = 0.1 N/mm (Task 20 decision). With a curled fingertip grasp, 32 % of the 7.3 N squeeze
   pushes along the tool axis. The data point to the design, not the protocol; a policy change
   that only this design needs would be tuning.
2. The control keeps the pad but does not succeed: coverage 0.40 to 0.87 (needs 0.9), peaks 17 to
   28 N over the 20 N limit on S1 and S2, 839 to 1,227 N impacts on the S3 pipe, protective stops
   on S4 (`E/protocol-after-ee87183ac012.json`). Its jaws compress the 200 kPa pad from 20 to
   6.5 mm (`E/diagnosis-control.txt`, `pad_extent_mm`). The pad's Young's modulus is a spike value
   (`source: default`); the wiping coupon (Task 18) fits it.
3. The fixture's protective stops rose from 6 to 12 and the S3 filtered peaks from 29 to 67 N to
   246 to 315 N, because the hand meets the pipe after the pad has dropped and the contacts are
   now stiffer. Its score fell from 0.117 to 0.102 through the damage term.
4. The sponge (M3) and the cloth (M1, M2) use the same flex contact string at priority 0, so their
   contacts with the fingers are averaged with the gripper's defaults in the same way. They are
   left unchanged here; the media fidelity is reported separately.
5. The gripper geoms' own contact parameters (MuJoCo defaults) are not in `params.yaml` and have
   no `source:`. They set the contact compliance for the rigid instruments too. Task 18 decides
   whether TPU pads get fitted values.
6. No render. `biogripper render sim` replays `curl` and `grasp` only (`biogripper/viz/rollout.py`),
   not the protocol wipe, and the only gripper that keeps the pad through the wipe is a diagnostic
   control, not a library design.
7. Archive file corrected 2026-10-17 (sim-engineer). The committed
   `E/protocol-after-a460bbd39fbb.json` did not reproduce on the committed code (S1 trial 0:
   coverage 0.00, peak 10.0 N, 31.51 s simulated, score 0.114, 8 protective stops, against 0.02,
   33.4 N, 29.17 s, score 0.102, 12 stops). It reproduces exactly with `PAD_CONTACT_PRIORITY = 0`
   and `PAD_START = "tray"` (S1 trial 0: 0.00, 10.0 N, 31.51 s; S3 trial 0: 525.9 N in both), so
   it was written from the working tree during the diagnosis with the tray pick but before the
   priority fix, not from the committed fix. It is kept as
   `E/protocol-tray-no-priority-a460bbd39fbb.json`; `E/protocol-after-a460bbd39fbb.json` is now
   the run on commit 7c5611e (20 x 20 x 5 mm pad), which gives the "after" row of the table above
   (score 0.102, 12 protective stops, S3 peaks 246 to 315 N). Check:
   `uv run biogripper sim tests/fixtures/vertebral_3finger.json --tasks surface --jobs 16 --pad-fold spike`.
8. Pad size (2026-10-17). Every number in this report is for the 20 x 20 x 5 mm, 2 g pad of the
   Task 5 spike. From 2026-10-17 the protocol pad is the folded cloth, 100 x 100 x 2.8 mm, 12 g
   (`tasks.PAD_FOLD` "four"; the old pad is `PAD_FOLD` "spike"):
   `docs/research/2026-10-17-pad-size.md`.

## For prereg-v1 (experiment-registrar)

The four parameters above with their defaults, and the rule text "the gripper picks the pad up
from the tray where it lies loose; the pad's contact model governs its contacts". Changing them
after `prereg-v1` takes an amendment file.

## Reproduce

```
uv run python scripts/wipe_slip_diagnosis.py --variants all --pairs S1,S2,S3,S4 --poses 1 --jobs 16 --out E/diagnosis-after.json
uv run python scripts/wipe_slip_diagnosis.py --design E/control_rq85_pinch.json --variants base,before_fix,no_priority,hand_spawn --pairs S1,S2,S3,S4 --poses 2 --out E/diagnosis-control.json
uv run python scripts/wipe_slip_lift_probe.py --design <design.json> --pad flex|box --priority 0|1 [--g 0.04]
uv run python scripts/wipe_slip_free_close.py <g> <design.json>
uv run python scripts/wipe_slip_grip_curve.py tests/fixtures/vertebral_3finger.json 0.02,0.04,0.1,0.546875
uv run biogripper sim tests/fixtures/vertebral_3finger.json --tasks surface --jobs 16
```

The grip curve (`E/grip-force-vs-g.txt`) relates the grip levels above to the force target: g 0.04
is 0.67 N, g 0.10 is 1.74 N, g 0.25 lies between 3.54 N (0.2) and 5.35 N (0.3), g* 0.547 is
10.0 N on the test cylinder. Regression test: `tests/sim/test_protocol.py::
test_parallel_pinch_keeps_the_loose_pad_through_the_wipe` (fails with `PAD_CONTACT_PRIORITY = 0`:
pad not retained, coverage 0.0).
