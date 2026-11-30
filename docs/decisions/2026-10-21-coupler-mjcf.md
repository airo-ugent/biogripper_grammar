# 2026-10-21: the `coupler` in the MJCF (one servo, the pull shared through the yoke)

Sim-engineer (Opus), orchestrator dispatch of 2026-10-21 (item 3), from
`2026-10-21-strip-tendon-mjcf.md` ("a `coupler` tendon in the MJCF gets the host-jaw force
(235 N)") and `2026-10-20-palm-fit.md` section 3 ("the MJCF builder does not model a coupler
actuator"). Code: `biogripper/compiler/mjcf/build_mjcf.py` (`_Builder.finger`). CPU only.

## Model

A tendon whose actuator is `coupler` gets f = stall / (r n): the coupler's servo stall torque at
its supply voltage over its `spool_radius_mm`, shared equally by the n coupled tendons of the
design (`effective.coupler_tendons`), as `CouplerCAD.pull_n`. Each coupled finger keeps its
`f{i}_act` motor (ctrl 0 to 1, gear -f) and the numeric `f{i}_act_speed_m_s` = w0 r (the yoke
moves at the spool's reel-in speed). The protocol drives all `f{i}_act` with the same ctrl,
which is the floating yoke's equal share. Not modelled: the yoke's tilt limit
(`CouplerCAD.equalise_mm`, 4.5 and 6 mm at the default 6 mm pitch radius), beyond which the yoke
pulls rigidly and the shares become unequal; and a position-mode coupler (`spool_mode="position"`
leaves the coupler a current-mode motor: per-finger position servos would hold each finger at its
own length, which a shared spool cannot).

## Numbers (old: 235 N per coupled tendon)

| Coupler | Inputs | Per tendon |
|---|---|---|
| XL330, r 10 mm (YAML default) | 3 / 2 | 17.3 N / 26.0 N |
| XL330, r 7 mm | 3 / 2 | 24.8 N / 37.1 N |
| XM430, r 15 mm | 3 / 2 | 91.1 N / 136.7 N |

These equal the palm-fit entry's table. Curl smoke (`curl_run`, 0.6 of full pull, 2 s): the
3-finger fixture coupled on the default XL330 coupler moves its tips 18.8 / 13.3 / 13.3 mm
(with three spool servos 126.7 / 87.4 / 110.4 mm); on an XM430 r 15 mm coupler 112.0 / 104.3 /
91.7 mm; `core_finger` coupled 25.4 / 8.8 mm (XM430 63.6 / 44.3 mm); all finite, no warnings.

## Which designs change

None on record: no `tests/fixtures/*.json`, no `experiments/bricks/` elite and no file in
`experiments/archive/` carries a `coupler` actuator (the brick is `template` and `derive` does not
draw it), and the only coupled design in the tests is built in `tests/cad/test_coupler.py`.
`build_mjcf` XML of the eight fixtures in the default, position and tension builds: 24 of 24
sha256 identical before and after. Only a coupled design's XML changes (235 N to the shares
above, plus the speed numeric).

## Open

- Readiness has no servo row for `hub_coupler_servo` (`SERVO_PART` does not match it), so a
  coupled design's servo margin is not checked; the row would be 0.6 x stall / r against the sum
  of the coupled tendons' forces.
- A yoke model (a floating body with a slide and tilt joints) would give unequal shares past the
  tilt limit; worth doing if the coupler enters the library (Task 26).

Tests: `tests/mjcf/test_coupler_mjcf.py` (9): gear stall / (r n) for 2 and 3 inputs on three
couplers, the speed numeric w0 r, a mixed design keeps its spool finger at 52 N, a coupled design
is a motor in both modes and curls with finite state.
