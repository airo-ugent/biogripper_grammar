# 2026-10-14: Simulation protocol details and two scene fixes (plan Task 20)

Written by the sim-engineer while implementing plan Task 20. Status: proposal. The task set,
the primitives, the pose set, the success criteria and the score weights freeze at `prereg-v1`;
the experiment-registrar decides what of this enters it. Code: `biogripper/sim/{tasks,backend,
protocol,runner,analysis}.py`, `biogripper/critics/task.py`; weights in
`experiments/prereg/score-weights.yaml` (not frozen).

## Inherited from the Task 5 decision (unchanged)

Integrator `discrete` for scenes with an elastic flex (pad, sponge); elliptic cones;
`impratio` 10 (1 for the cloth pairs M1, M2); pad as a 5 x 5 x 3 trilinear flex, vertex radius
0.5 mm, 200 kPa, Poisson 0.2, 2 g, friction 0.6 (spike values, `source: default`); flex contact
solref 0.002 1 and solimp 0.99 0.999 0.0001 0.5 2; damped least-squares IK (damping 1e-3, limits
minus 0.05 rad, one iteration per 1 ms step); admittance dz/dt = -0.004 m/(s N) x (5 N - F), F
filtered at 5 ms, at most 2 cm/s.

## Decided in code (each a proposal for prereg-v1)

1. Task registry in `sim/tasks.py` (Task 19 not started): twelve pairs as primitive MuJoCo
   geoms, each `fixture: placeholder until Task 19`. Patches that cannot be 20 x 20 cm: S2 bowl
   (24 cm rim, 18 cm sphere radius, tiled with 5 mm boxes) uses the 2 cm cells within 10 cm of
   the axis, lanes clipped to 10 cm; S3 pipe (63 mm) uses 20 cm along the axis by +-91 deg of arc,
   five lanes at 2 cm of arc (+-73 deg); S4 corner is 10 cm of floor plus 10 cm of wall, the
   commanded normal blending over +-2 cm at the crease. Force limits: surfaces 20 N, I1 30 N,
   I2 20 N, I3 60 N (spec), I4 100 N, M1 M2 M4 50 N, M3 30 N.
2. Poses: five per pair, yaw 0, +15, -15, +30, -30 deg about the approach axis relative to the
   design's reference finger, xy jitter within +-1 cm drawn once (seed 20261014) and written as
   data. Surfaces: the jitter shifts the fixture against the robot's belief (coverage counts on
   the actual patch). Instruments and media: the hand's offset from the object.
   `tasks.poses(pair_id)` gives them in the validator's `(pos, approach)` format.
3. Cloth grid 11 x 11 (2 cm) instead of the spike's 21 x 21: 1.4 ms against 12.6 ms per step on
   the table (`implicitfast`, elliptic; the cloth has no elasticity, so no `discrete`).
4. Pad tray: the pad lies flat on the table at (0.45, -0.27) m; every surface pair grasps it
   there, carries it at 20 cm/s via 20 cm over the table to 1 cm above the raster start and
   descends under the admittance. Grasping it on the fixture made hands close on the pipe.
5. Grasp placement (all pairs): fingertips 40 mm below the object top, raised until no finger
   sample lies over the object's footprint (0.5 mm clearance) and the lowest finger point stays
   above the support by 2 mm (pad, 0.4 x thickness, the decision's upper-60 % pinch), 3 mm
   (rigid objects, sponge) or 1 mm (cloth); descent at 10 cm/s, 1 N contact guard, 0.2 s for the
   arm to arrive, close over 0.3 s, hold 0.3 s. The geometry is sampled after the gripper settles
   0.5 s at rest (springs with a rest curl change it).
6. Gripper command g in [0, 1]: tendon spools in current mode (ctrl = g) with a reel-in speed
   governor at `f{i}_act_speed_m_s`; Dynamixel joints, passive jaw and Robotiq 2F-85 in
   current-limited position control (target fully closed, force range g x maximum).
7. Force target: g* where the grip on a fixed 30 mm cylinder, placed by rule 5, reaches 10 N;
   grip = number of fingers x the smallest per-finger normal force (one finger pushing on the
   fixed cylinder counted 10 N at g = 0.016 before this rule).
8. Wipe force: the wrist sensor's reading, the normal-force vector of pad and gripper on the
   fixture and table along the commanded normal (regulating only pad-on-surface contacts gave
   peaks of 690 N when fingertips or the pipe block took the load). Protective stop at 3 x the
   pair's force limit.
9. b3 probe: the hand closes at g* on a 30 mm, 20 g cylinder held in place during the close,
   then 5 N along the flange x and y axes for 0.5 s each; b3 = 5 N over the mean displacement
   relative to the flange, displacements clipped to 0.01 to 50 mm (floor 0.1 N/mm when the
   cylinder is lost).
10. Effort = time mean of the summed |actuator force| / maximum over the gripper's actuators
    (10 = ten actuators at full force), so the plan's effort / 10 term spans [0, 1].
11. Arm: `gravcomp` on the UR5e bodies (the robot's controller compensates gravity); IK seed
    panned to the target and solutions with the elbow less than 10 cm above the base rejected
    (an unseeded solve put the shoulder at -3.54 rad and the links 12 kN into the table).

## Scene fixes in `compiler/mjcf/scene.py`

- `rq85_finger` roots: `build_mjcf` writes them with `euler`, which MjSpec kept over the
  assigned `PAD_QUAT`; fingers sat 180 deg (finger 0) and 0 deg (finger 1) off, bending along
  the closing line. Fixed by switching the root's orientation to `quat`.
- Two-finger `rq85_finger` designs with tendons failed to compile ("incompatible id in numeric
  array"): each attach copied the gripper spec's tendons, actuators and numerics again. 11 of 12
  such designs in a 40-design blind sample failed. Each finger now attaches from its own parse.

## Cost per candidate (2026-10-14, MuJoCo 3.15.0, 24 processes, box shared with scouting)

The full protocol is 60 trials (12 pairs x 5 poses), 765 to 903 s of simulated time per design,
against one 13 s raster in the spike's 1.32 s-per-candidate figure.

| Design | Compile, slice, DfM | Trials, wall | Trials, CPU (sum) | Total wall |
|---|---|---|---|---|
| fixture `db19a0192534` (3 x 11 vertebrae) | 12.7 s | 28.8 s | 439 s | 42.8 s |
| blind arm, 7 simulated `rq85_finger` designs | 1.4 to 3.3 s | 19.6 to 23.7 s | 249 to 313 s | 22.1 to 26.7 s |
| blind arm, 3 DfM fails (not simulated) | 2.1 to 3.9 s | 0 | 0 | 2.5 to 4.5 s |

At 22 to 43 s per simulated candidate an arm of 100 candidates takes 40 to 70 min and the
2,000-evaluation library run 12 to 24 h on this box.

## Findings for the team

- The fixture `tests/fixtures/vertebral_3finger.json` takes the return strip's default
  `rest_curl_deg: 20`; at rest its fingertips meet on the axis, so it grasps none of the objects
  and never lifts the wipe pad. Its full-protocol score is 0.178, with 0 successes in 60 trials.
- Among about 40 blind and hand-made designs, none wiped with the pad (coverage 0 on S1 for the
  26 two-finger blind designs, one of which held the pad), and the instrument and media pairs
  succeeded in 3 of 156 trials of that screen (M3 twice, I2 once) and 4 of 420 trials of the
  10-candidate blind arm (M3 three times, M2 once). Long compliant fingers bend around a 20 x 20 x 5 mm pad
  held at the fingertips, so the tips, not the pad, touch the surface; curling fingers lift
  their tips over a pad lying on the table. Until designs succeed, the composite separates
  designs through damage, effort, cost and partial quality; the pad size and the grasp rule are
  candidates for review before prereg-v1.
- The blind sampler draws mostly one-finger `rq85_finger` designs, which cannot grasp.

## Follow-up (orchestrator decisions on the four questions, same day)

1. Fixture rests open: `rest_curl_deg: 0` on the three return strips of
   `tests/fixtures/vertebral_3finger.json` (new design_id `a460bbd39fbb`). Full protocol: g* 0.547
   (10.0 N), score 0.202, success rate 0.017 (M2 one of five), readiness `warn` (tendon 28.4 N),
   b3 0.1 N/mm (probe cylinder lost under 5 N). Its fingertips (32 mm gap) do not straddle the
   jittered 30 mm tube, so the instruments are not touched. The 70 mm-spacing variant stays as
   `tests/sim/data/vertebral_3finger_wide.json` for the two-design runner test.
2. Validator rule `finger_count`: a finger set on a host gripper has exactly 2 fingers (one per
   jaw), a complete gripper 2 or 3, and the palm's `finger_count` matches the list. `derive`
   puts 2 fingers on a host; `sample_blind` draws the b1 morphology class (finger set,
   complete two-finger, complete three-finger) uniformly and redraws inside the class until
   valid, so rejections do not skew the mix. Blind smoke, seed 1001, 10 candidates: 5 finger
   sets, 1 two-finger, 4 three-finger (one with a wrist); 6 DfM fails (walls 0.58 to 0.75 mm
   under 0.8 mm); 7 successes in 240 trials (I4 1, M2 6); QD-score 4.814, coverage 0.027 (4
   cells), best 0.220 (`029d8e5813e6`); 24.7 to 30.9 s wall per simulated candidate.
3. `media:` block in `hardware/calibration/params.yaml`, every value `source: default`;
   `sim/tasks.py` reads it (`media_param`), the copies in `MEDIA_DEFAULTS` are the fallback.
4. Pad size, surface pairs S1 to S4, 5 poses each, 20 x 20 x 5 mm against 40 x 40 x 10 mm
   (mass scaled with the volume, 2 g to 16 g), designs `a460bbd39fbb`, `029d8e5813e6`,
   `22f24504abfb`: success 0 and coverage 0 in all 60 trials of each size; no
   design kept the pad after the pickup from the tray. Protective stops (peak over 60 N): 8 of
   20 against 10 of 20 (fixture), 5 against 5 (`029d8e5813e6`), 14 against 14 (`22f24504abfb`).
   The default pad stays 20 x 20 x 5 mm.

## Two protocol changes (orchestrator, 2026-10-14; proposed, not frozen)

Both go to the pre-registration as proposals; the orchestrator confirms the first with Francis.

1. Surface pairs S1 to S4 start with the pad in the grasp. The pad is spawned 15 cm over the
   tray place (`tasks.PAD_SPAWN_Z_M`), the hand around it at the planned depth of the grasp
   rule (fingertips 0.4 x the pad thickness above its bottom, so they pinch its upper 60 %),
   the pad held still while the grip closes to g* (0.3 s, hold 0.3 s), then 0.5 s under
   gravity before the carry and the wipe. Picking media up from the table stays in the media
   pairs only. In the trials the runner places the pad in the gripper as the start state.
   With this, the wipe's wrist-sensor reading is what the environment and the pad push on the
   gripper (a pad lying loose on the table no longer adds its weight).
2. Instrument pairs I1 to I4: the pose jitter moves the object (and the spatula's supports),
   and the policy centres the fingertip gap (centre of the fingertip sites at rest, flange
   frame) on the object's actual axis; the fingers start open (grip 0: tendons slack, servos
   and jaws held open). A gap smaller than the object fails the pair. Media keep the jitter as
   a hand offset.

Results with both changes (20 x 20 x 5 mm pad):

- Fixture `a460bbd39fbb`, all twelve pairs x 5 poses: score 0.198, success rate 0.017 (M2 one
  of five), quality 0, readiness `warn`; I1 is now gripped (11.5 N peak, the tube centred and
  lifted) and lost in the brush phase (3 N at 2 Hz at the tube's far end, a 0.17 N m moment on
  a 40 mm fingertip grasp of a 15 g tube); I2 to I4 untouched (the 32 mm gap is narrower than
  the 90 mm dish, the 60 mm bottle and the fingers over the 12 mm spatula blade's footprint).
- Surfaces S1 to S4, 5 poses, designs `a460bbd39fbb`, `029d8e5813e6`, `22f24504abfb`:
  success 0 and coverage 0 in all 60 trials; no design keeps the spawned pad
  through the 0.5 s settle. The fixture's curled fingertip faces press the pad downward out of
  the pinch; the `029d8e5813e6` flexure jaw ejects it sideways under a 7 to 13 N squeeze.
  Holding the pad gravity-compensated during the close, or refining the pad's collision grid
  from 5 x 5 x 3 to 9 x 9 x 5 vertices, did not keep it either (tested on `029d8e5813e6`, not
  adopted).
- The force-tracking test uses the 70 mm-spacing variant (0.12 to 0.20 N RMS over the S1
  raster); the fixture's 1.63 N comes from a lane change where its unloaded tendon fingers curl
  up and the hand descends 46 mm at the 2 cm/s limit before touching again.
