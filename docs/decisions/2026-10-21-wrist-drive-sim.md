# 2026-10-21: the `wrist` drive in the bench, the MJCF and readiness

Sim-engineer (Opus), orchestrator dispatch of 2026-10-21 (item 1), from the open items of
`docs/decisions/2026-10-21-wrist-servo.md` ("the bench and the MJCF still drive the wrist with an
XL330 on a 10 mm spool and a fixed 30 N tendon force"; "the readiness servo-margin check ignores
wrist_drive_servo"). CPU only. No descriptor, bin, weight or archive change; the `wrist` archive
is not re-run (the bench.yaml version 6 pass waits for Francis).

## Model

The tendon pair's drive is the wrist's own `servo` on its drum, read from `WristCAD.drive(p)`:
drum radius per servo (7.0 mm on the XL330 and XC330 horn, 11.5 mm on the XM430), stall torque at
the supply voltage from `hardware/servos.yaml` through `CalibParams.servo` (a `params.yaml`
`servos:` override wins). Pull limit = stall / drum radius: XL330 74.3 N, XC330 132.9 N, XM430
356.5 N. `servos.yaml` carries the stall current (1.47, 1.80, 2.3 A) but no current limit, so no
current limit enters; the pull is the stall pull.

- Bench (`biogripper/sim/bench.py:wrist_tendon_drive`): servo, drum and arm from
  `WristCAD.drive` at the bench's 74 mm hub; record gains `drum_radius_mm`, `stall_torque_nm`,
  `supply_v`, and the wrists bench gains the metric `tilt_under_load_deg` (signed summed tilt at
  full effort under the D5 load, negative = sag; d2 stays its clip at 0). bench.yaml
  `groups.wrists.tendon_drive` (XL330 on 10 mm) is removed and noted under version 5.
- MJCF (`build_mjcf._Builder.wrist`): the gear of `w_act_a` and `w_act_b` is
  `CalibParams.wrist_tendon_force(servo, drum_radius_mm(servo))`. The `wrist_tendon_force_n`
  leaf (30 N, `source: default`, no derivation) is removed from `params.yaml`; a fitted entry
  there would override the drive's pull.
- Readiness (`biogripper/critics/readiness.py`): `wrist_drive_servo` is a servo row of kind
  `wrist_drive`: limit 0.6 x stall / drum radius (XL330 44.6 N, XC330 79.7 N, XM430 213.9 N);
  load from the simulation row `wrist_tendon_force_n` (pass or fail), else a static estimate
  (`pending`): ((whole design + I3 90 g) g + 5 N wiping force) at the TCP offset over the pair's
  arm. That is an upper bound (all mass at the TCP).

## What changes and what does not

- XL330 default, old numbers that were wrong: the drum is 7.0 mm, not 10 mm, so the bench's
  available moment on the vertebra wrist goes from 0.471 to 0.672 N m (x 10/7). The MJCF pull
  goes from 30 N to 74.3 N.
- Byte-identical (sha256 of `build_mjcf` XML in current, position and tension builds): the eight
  `tests/fixtures/*.json` (none has a tendon wrist) and the 3-finger fixture with a `dxl_wrist`,
  27 of 27. Bench results of `dxl_wrist`, `wrist_cross_flexure`, `wrist_waterbomb` and
  `wrist_buckle_ring` at their defaults: every number identical.
- Changed: every design with a `wrist` brick.

## Smoke: the wrist bench at the defaults per servo (D5 load: 300 g and 5 N at 100 mm)

| Family, size | Servo | Needed (N m) | Available (N m) | Margin | Tilt under load (deg) | Wrist entry table |
|---|---|---|---|---|---|---|
| vertebra 2 x 10 (default) | XL330 | 0.958 | 0.672 | 0.701 | -37.4 (sags) | 0.57 to 0.78, sags |
| vertebra 2 x 10 | XC330 | 0.958 | 1.202 | 1.000 | +39.0 | 1.01 to 1.40, holds |
| vertebra 2 x 10 | XM430 | 0.958 | 3.227 | 1.000 | +40.8 | 2.71 to 3.75, holds |
| vertebra 2 x 4 | XL330 / XC330 / XM430 | 0.860 | 0.672 / 1.202 / 3.227 | 0.781 / 1 / 1 | -14.7 / +14.9 / +15.4 | |
| vertebra 3 x 16 | XL330 / XC330 / XM430 | 1.189 | 0.672 / 1.202 / 3.227 | 0.566 / 1 / 1 | -43.0 / +90.5 / +90.7 | |

Every row agrees with the torque-margin table of the wrist entry: the XL330 sags on every wrist,
the XC330 holds the vertebra wrist (margin 1.01 at the 3 x 16 mm worst case), the XM430 holds
it too. MJCF curl smoke (`mjcf_smoke.curl_run`, 3-finger fixture with a default wrist, each
servo): all finite, no warnings.

Readiness static estimate on the 3-finger fixture with a vertebra wrist (2 x 10, 190 mm TCP):
XL330 164.8 N against 44.6 N (over), XC330 165.9 against 79.7 (over), XM430 178.4 against 213.9.

## Open

- Placing the MJCF tendon sites at `WristCAD.tendon_points` is a model change
  I propose for the next MJCF pass.
- The `wrist` ParamSpace now includes the `servo` enum; whether the seed-6002 re-run searches it
  or holds it at XL330 (`search.frozen`) belongs to the version-6 pass.
- No current limit and no tendon break load in the repo (XM430 356 N at stall).
- Tests: `tests/sim/test_wrist_drive.py` (13), `tests/critics/test_strip_strain_and_wrist_drive.py`
  (the wrist rows, 5).
