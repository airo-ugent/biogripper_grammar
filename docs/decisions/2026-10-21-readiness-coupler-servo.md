# 2026-10-21: readiness `servo` row for `hub_coupler_servo`

Sim-engineer (Opus), orchestrator dispatch of 2026-10-21 (item 2), from the open item of
`2026-10-21-coupler-mjcf.md` ("Readiness has no servo row for `hub_coupler_servo`"). Code:
`biogripper/critics/readiness.py` (`SERVO_PART`, `_servo_rows`, `_coupler_drive`,
`_coupler_rule`). No descriptor, bin, weight or archive change.

## Before

`SERVO_PART` did not match `hub_coupler_servo`, so a design whose tendons all run to the coupler
had no servo row: `rule_servo` returned `pass` "no servo in the build (host-driven)", and the
budget line's `servo_mass_g` left out the coupler's servo (18 g XL330, 82 g XM430; the BOM's
`total_mass_g` already counted it).

## Rule

Kind `coupler`. One servo and one spool pull every coupled tendon through the floating yoke, so
the limit per tendon is 0.6 x stall / (r n): stall torque at the supply voltage
(`hardware/servos.yaml`), r the coupler's `spool_radius_mm` and n the coupled tendons, both as
the compiler emits the coupler (the first coupled tendon's parameters, `inputs` = n), which is
the MJCF's per-tendon gear stall / (r n) at the 0.6 margin. Load: the simulation row's
`tendon_force_n`, the largest over the coupled fingers (a scalar as given), `pass` under the
limit, else `fail`. Without it, as `wrist_drive_servo`: the static estimate is reported and the
row stays `pending`; the estimate is the spool rule's (10 N force target / fingers at the tip of a
straight finger over the tendon moment arm of segment 0), the largest over the coupled fingers.
Without a design: the coupler YAML defaults (r 10 mm, 3 inputs), `pending`, said in the detail.
A spool finger in a mixed design keeps its own `f{i}_servo0` row.

## Numbers on the coupled fixtures (`tests/mjcf/test_coupler_mjcf.py`'s `coupled`)

| Design | Coupler | Limit per tendon (N) | Static estimate (N) | Row |
|---|---|---|---|---|
| `vertebral_3finger`, 3 coupled | XL330, r 10 mm | 10.4 | 32.4 (f0: 3.33 N at 90 mm, arm 9.25 mm) | pending, over |
| `vertebral_3finger`, 3 coupled | XL330, r 7 mm | 14.9 | 32.4 | pending, over |
| `vertebral_3finger`, 3 coupled | XM430, r 15 mm | 54.7 | 32.4 | pending, under |
| `core_finger`, 2 coupled | XL330, r 10 / 7 mm | 15.6 / 22.3 | 82.5 (5 N at 66 mm, arm 4.00 mm) | pending, over |
| `core_finger`, 2 coupled | XM430, r 15 mm | 82.0 | 82.5 | pending, over |

No coupled design has a simulation row on record (the coupler is `template`, not drawn by
`derive`), so every row today is `pending`; the pass and fail branches are tested on given rows.

## Open

- The limit assumes the yoke's equal share; past its tilt limit (`CouplerCAD.equalise_mm`) one
  tendon can carry more than 1/n of the pull, which neither the MJCF nor this row models.

Tests: `tests/critics/test_coupler_servo.py` (11): limit 0.6 x stall / (r n) on three couplers
and two designs with pass and fail from the simulated force, the largest coupled finger decides,
a mixed design's spool row stays separate, the static estimate is `pending` (over on the XL330,
under on the XM430), YAML defaults without a design.
