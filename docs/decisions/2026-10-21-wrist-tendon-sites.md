# 2026-10-21: the tendon `wrist` in the MJCF follows the compiled stack

Sim-engineer (Opus), orchestrator dispatch of 2026-10-21 (item 1), from the open item of
`2026-10-21-wrist-drive-sim.md` ("The MJCF wrist uses one 30 mm section with a 12 mm tendon arm
... I propose placing the tendon sites at `WristCAD.tendon_points`"). Code:
`biogripper/compiler/mjcf/build_mjcf.py` (`_Builder.wrist`, tendon branch). CPU only.

## Model

`WristCAD().geometry(p)` with the compiler's hub diameter (the palm's `diameter_mm`, else 74 mm,
as `assemble.py` passes it) gives every number:

- Section s = min(22 mm, 0.4 x hub) (was 30 mm).
- Tendon sites at `tendon_points`, CAD (y, z) to body (y, x).
- Length: `w_seg0` starts past the 8 mm ring (ring rigid on `mount`, entry sites 1 mm inside
  it), one body per pitch, the hub seat past the 6 mm plate on the last segment: mount face to hub
  = 8 + n x pitch + 6 mm, the CAD stack (was n x pitch).
- Joint range: vertebra 30 deg per joint (V notches of 15 deg on both block faces).
- Unchanged: n hinges about y, stiffness and damping from params.yaml `wrist` / `tpu95a`
  (default), the drive's pull (stall / drum radius), the armature rule,
  masses (`_wrist_body`).

## D5 load (bench, 300 g and 5 N at 100 mm, tool axis horizontal): before / after

"Task scene" is the raw MJCF at full effort on the lifting tendon (no gear rescale); the bench
rescales the gear to pull x template arm, so before the change the two disagreed.

| Wrist | Servo | Needed N m | Margin | Bench tilt deg | Task-scene arm mm, moment N m | Task-scene tilt deg |
|---|---|---|---|---|---|---|
| vertebra 2 x 10 | XL330 | 0.958 / 1.007 | 0.701 / 0.668 | -37.4 / -45.8 | 12.0, 0.891 / 9.05, 0.672 | -9.8 / -45.8 |
| vertebra 2 x 10 | XC330 | 0.958 / 1.007 | 1 / 1 | +39.0 / +60.2 | 12.0, 1.594 / 9.05, 1.202 | +40.1 / +60.2 |
| vertebra 2 x 10 | XM430 | 0.958 / 1.007 | 1 / 1 | +40.8 / +60.4 | 12.0, 4.278 / 9.05, 3.227 | +41.8 / +60.4 |
| vertebra 3 x 16 | XL330 | 1.189 / 1.236 | 0.566 / 0.544 | -43.0 / -44.7 | 12.0, 0.891 / 9.05, 0.672 | -30.1 / -44.7 |
| vertebra 3 x 16 | XC330 | 1.189 / 1.236 | 1 / 0.973 | +90.5 / +90.7 | 12.0, 1.594 / 9.05, 1.202 | +90.7 / +90.7 |
| vertebra 3 x 16 | XM430 | 1.189 / 1.236 | 1 / 1 | +90.6 / +90.9 | 12.0, 4.278 / 9.05, 3.227 | +90.9 / +90.9 |

Mount face to hub: 2 x 10 20 to 34 mm, 3 x 16 48 to 62 mm (plus the 8 mm mount disc). Bench
fitness: vertebra 2 x 10 XL330 0.685 to 0.661, 3 x 16 XC330 0.870 to 0.851.

## Cross-check against the wrist-drive entry

- Available moments: the task scene now carries the bench's 0.672 / 1.202 / 3.227 N m (vertebra),
  and task-scene tilt equals bench tilt in every row (`tests/mjcf/test_wrist_tendon_sites.py`).
- Hold or sag: the bench tilt signs are unchanged in every row.
- Margin under 1: vertebra 3 x 16 on the XC330 now has margin 0.973 (the wrist-servo entry's
  table gave 1.01 on a stack without the 6 mm plate): the plate lengthens the lever of every
  joint by 6 mm. The full-effort run still lifts (+90.7 deg), because the needed torque is the
  straight pose's and the gravity moment falls as the wrist lifts.
- The old bench tilts of +39 to +41 deg (2 x 10, holding servos) were not the joint stops: the
  30 mm box of `w_seg1` touched the mount disc (contacts `mount_geom`/`w_seg1_geom` and
  `mount_geom`/`hub_geom` at q = 24.2, 19.3 deg on the XC330).

## Byte identity

`build_mjcf` XML (default, `spool_mode="position"`, `strip_model="tension"`) of the eight
`tests/fixtures/*.json` and of `vertebral_3finger` with `dxl_wrist`, `wrist_cross_flexure`,
`wrist_waterbomb` and `wrist_buckle_ring`: 36 of 36 sha256 identical before and after. Every
design with a `wrist` brick changes.

## Not modelled, open

- Ring and plate have length and mass (on `mount` and the last segment) but no collision geom.
- Lumped hinges: the vertebra stack has n + 1 notch gaps (15 deg at ring and plate) and is
  n hinges at ring + j x pitch.
- Stiffness and damping are the default `wrist` values; changing them needs a wrist coupon fit,
  not a hand value.
- The `wrist` archive re-run (version-6 pass) will see the new needed torques, margins and
  d2 = max(0, tilt); not re-run here.

Tests: `tests/mjcf/test_wrist_tendon_sites.py` (11).
