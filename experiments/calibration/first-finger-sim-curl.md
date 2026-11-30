# First finger cfd08e0de7ef: simulated bench curl

Sim-engineer, 2026-10-19 night (CPU, MuJoCo 3.15). The reference the bench video of plan Task 17
is read against; the bench side goes into `hardware/calibration/first-print.md`. Numbers come from
`scripts/first_finger_sim_curl.py`; rows in `experiments/calibration/first-finger-sim-curl.csv`.

Update 2026-10-20 (docs/research/2026-10-20-mjcf-masses.md): the bodies now carry the compiled
parts' masses (a fresh compile of cfd08e0de7ef under the 2026-10-20 mass model; the return strip
spread over the segments; no loops) instead of the box estimate, which left the segment bodies 18
to 42 % light; the code of 2026-10-20 (vertebra law on the web's solid fraction) is in as well.
Against the 2026-10-19 table: curl within 1.0 deg on every row (step 10 of (a) 212.2 -> 211.2
deg), tendon force within 0.5 N (step 10 of (a) 37.0 -> 37.5 N), (b) unchanged at 0 N and j0 at
the stall 20.9 -> 20.8 deg at 15 N. The conclusions below are unchanged; the numbers are
today's. `--box-mass` runs the box estimate.

## Configuration

Built to match the bench in `hardware/assembly/first-finger-cfd08e0de7ef.md`:

- Finger 0 of cfd08e0de7ef (the fixture with PLA roots), alone. The root is fixed to the world
  (the plate) and the finger points up. No palm and no loops. The 74 mm hub disc stays in the
  model as the plate surface.
- The XL330-M288-T at 5 V is a position servo on the tendon length (`spool_mode="position"`).
  Gains: kp = 1.197 N m/rad / r^2 = 11,970 N/m (params.yaml `servos.xl330_m288`, derived).
  kv = back-EMF damping / r^2 = 481 N s/m, which gives the no-load speed of 103 rpm. The force
  limit is 0.52 N m / 10 mm = 52 N (datasheet stall).
  The MJCF default drives the spool in current mode (`set_grip`). The bench runs in position
  mode, so the bench model does too.
- Full travel is the flexor tendon length with every joint straight minus its length with
  every joint at its upper stop: 94.25 - 71.59 = 22.66 mm of tendon. On the 10 mm spool that is
  129.9 deg (0.361 turn, 1,478 XL330 ticks at 4,096 per turn). A 10 % step is 13.0 deg of spool,
  148 ticks. The upper stops are half the 60 deg wedge, 30 deg per joint, 330 deg for 11 joints.
- Each step holds 1 s. The state at the end of the hold is the row. After 1 s every run in the
  table is still to within 0.01 deg/s (CSV `max_joint_speed_deg_s`).
- Extension stop is 0 deg on the bench model, because the dorsal end faces of neighbouring
  vertebrae abut in the straight pose (`compiler/cad/vertebra.py`). The MJCF default keeps
  -5 deg. With -5 deg, model (b) hyperextends the six distal joints to the stop (S-shape).
- Return strip, two models:
  - (a) `strip_model="bending"`, the MJCF default today. Each joint gets E w t^3 / (12 p) on top
    of the vertebra law: 26 MPa, w = the segment width (20 mm on seg00, not the 6 mm strip),
    t = 3.5 mm. That adds 137 N mm/rad on j0.
  - (b) `strip_model="tension"`, new. The strip is a tension-only spatial tendon on the dorsal
    faces (centre line t/2 outside each face), anchored at mid-root and mid-tip. Sites sit at the
    quarter points of each segment, so the strip spans each joint over half a pitch.
    k = E A / L = 26 MPa x 6 mm x 3.5 mm / 112.9 mm = 4,834 N/m. Pretension at the straight
    pose is 0 N (the bench's "just taut at rest", guide step 10) or 15 N (the design's
    `pretension_n`). Damping = 0.04 s x k, numerical, chosen to equal the spool's kv / kp.
- Tendon frictionloss: nylon 0.15 N, strip 0.30 N (params.yaml `tendon_friction`, source
  default). Joint stiffness comes from the vertebra law and damping is 2 N mm s/rad (params.yaml,
  default).

## Table (11 steps, end of each 1 s hold)

Tip position is in the root frame, mm from the root body origin: x points to the flexion
(palm) side, z runs along the straight finger. Torque is the tendon force x 10 mm; the fraction
is of the 0.52 N m stall torque. "Locks" lists the joints within 1 deg of their upper stop.

| step | spool deg | (a) curl deg | (a) tip x, z | (a) tendon N | (a) servo N m (of stall) | (a) locks | (b) 0 N curl deg | (b) 0 N tip x, z | (b) 0 N tendon N | (b) 0 N servo N m (of stall) | (b) 0 N strip N | (b) 0 N locks | (b) 15 N curl deg | (b) 15 N tendon N | (b) 15 N strip N |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.0 | 0.0 | 0.0, 127.9 | 0.0 | 0.000 (0.00) | none | 0.0 | 0.0, 127.9 | 0.0 | 0.000 (0.00) | 0.0 | none | -0.3 | 0.3 | 14.8 |
| 1 | 13.0 | 19.3 | 26.1, 124.2 | 1.0 | 0.010 (0.02) | none | 7.3 | 13.8, 127.0 | 12.7 | 0.127 (0.24) | 8.8 | none | 1.1 | 24.7 | 16.4 |
| 2 | 26.0 | 38.4 | 50.0, 113.6 | 2.1 | 0.021 (0.04) | none | 15.0 | 28.1, 124.2 | 24.4 | 0.244 (0.47) | 17.8 | none | 8.8 | 36.7 | 25.6 |
| 3 | 39.0 | 57.6 | 69.8, 97.1 | 3.1 | 0.031 (0.06) | none | 23.1 | 42.7, 119.1 | 35.0 | 0.351 (0.67) | 26.9 | none | 16.9 | 47.5 | 35.0 |
| 4 | 51.9 | 76.7 | 84.2, 76.0 | 4.2 | 0.042 (0.08) | none | 29.7 | 53.8, 113.5 | 49.0 | 0.490 (0.94) | 33.9 | j0 | 20.8 | 52.0 stall | 39.4 |
| 5 | 64.9 | 96.1 | 92.0, 52.2 | 5.3 | 0.053 (0.10) | none | 29.7 | 53.8, 113.5 | 52.0 stall | 0.520 (1.00) | 33.9 | j0 | 20.8 | 52.0 stall | 39.4 |
| 6 | 77.9 | 115.8 | 92.7, 27.5 | 6.6 | 0.066 (0.13) | none | 29.7 | 53.8, 113.5 | 52.0 stall | 0.520 (1.00) | 33.9 | j0 | 20.8 | 52.0 stall | 39.4 |
| 7 | 90.9 | 138.3 | 84.4, 3.5 | 8.5 | 0.085 (0.16) | j0 | 29.7 | 53.8, 113.5 | 52.0 stall | 0.520 (1.00) | 33.9 | j0 | 20.8 | 52.0 stall | 39.4 |
| 8 | 103.9 | 166.2 | 64.8, -15.6 | 11.9 | 0.119 (0.23) | j0 | 29.7 | 53.8, 113.5 | 52.0 stall | 0.520 (1.00) | 33.9 | j0 | 20.8 | 52.0 stall | 39.4 |
| 9 | 116.9 | 199.0 | 37.7, -23.2 | 17.2 | 0.172 (0.33) | j0 j1 j2 | 29.7 | 53.8, 113.5 | 52.0 stall | 0.520 (1.00) | 33.9 | j0 | 20.8 | 52.0 stall | 39.4 |
| 10 | 129.9 | 211.2 | 29.2, -22.5 | 37.5 | 0.375 (0.72) | j0 to j4 | 29.7 | 53.8, 113.5 | 52.0 stall | 0.520 (1.00) | 33.9 | j0 | 20.8 | 52.0 stall | 39.4 |

The per-joint angles of every row are in the CSV (`joint_deg`).

## What the bench should expect

The two strip models predict different outcomes, and the bench video tells them apart at step 3:

- If the strip acts as (a), the finger curls tip-inward and distributed over all joints. It
  reaches 96 deg at 50 % and 211 deg at 100 %, with the tip 22 mm below the root origin. The
  tendon force stays under 17 N up to step 9 and rises to 37.5 N at step 10, when five proximal
  joints are at their stops. That is 0.72 of stall: no stall in the sim, but over the readiness
  limit of 0.6 x stall (31.2 N).
- If the strip acts as (b), only the root joint j0 bends. The other ten joints stay straight,
  because their ratio of flexor moment arm to strip moment arm (0.63 on j1 down to 0.17 on
  j10, MJCF geometry) is below j0's 0.66. Once j0 flexes, the strip tension is about F x 0.66,
  which holds the distal joints shut. At 0 N pretension, j0 reaches its 30 deg stop at step 4
  and the servo stalls at step 5 (52 N, strip 34 N). At 15 N pretension the servo stalls at
  step 4 with j0 at 21 deg. From step 5 on, both (b) runs show a stalled servo holding a finger
  bent only at its root. The guide says not to hold that stall for more than a few seconds.
- The two models diverge from the first step: at 13 deg of spool, (a) shows 19 deg of curl on
  1 N and (b) shows 7 deg on 13 N.
- Mounting. In (a) the tip reaches the root's base plane at step 7 (z = 3.4 mm, x = 84 mm on the
  flexion side). By step 10 it is 22 mm below that plane: on the 74 mm model disc it wraps around
  the edge. On the bench plate, the root must sit at the plate edge with its flexion side facing
  over the edge. Otherwise the tip lands on the plate at about step 7, and from there the curl
  is limited by contact and is not comparable with this table.

The bench-side measure that separates them most simply is which joints bend at steps 2 to 4:
all of them, or only the root joint.

### Sensitivity of (b) to the strip modulus (0 N pretension)

26 MPa is `materials.tpu95a.modulus_mpa`, source `default`, not measured on our TPU. A softer
strip lets more joints follow before the stall:

| strip E | curl at stall | stall step | strip N at stall |
|---|---|---|---|
| 26 MPa | 29.7 deg | 5 | 33.9 |
| 13 MPa | 57.0 deg | 6 | 31.8 |
| 6.5 MPa | 103.4 deg | 9 | 27.0 |

The strip tension at stall does not depend on E (about 52 N x 0.66 at j0). E only sets how much
curl that tension allows.

### Known differences between the MJCF and the printed chain (not corrected here)

- Hinge position. The MJCF hinges sit on the segment centre line. The CAD joint axis is the
  notch apex, closer to the flexion side. Flexor moment arms in the MJCF are 9.25 mm on j0 down
  to 1.0 mm distally; the CAD gives 6.29 mm down to 1.25 mm (`VertebraCAD.geometry`
  `moment_arm_mm`). The strip's distance from the axis is 14.0 mm on j0 in the MJCF and 18.0 mm
  in the CAD. On the printed chain the j0 ratio is therefore 0.35, not 0.66. A tension strip on
  the real finger would stall at a lower strip tension (about 18 N) and a smaller j0 angle (about
  12 deg) than (b) shows.
- Travel. The CAD path difference at 30 deg per joint is 15.5 mm, against the MJCF's 22.66 mm.
  The bench should run the spool angles in the table (13.0 deg per step) so that sim and bench
  are compared at equal spool angle. The real finger then needs less spool for the same curl.
- Lock angle. The CAD notch closes at the full wedge (60 deg). The MJCF stop is half the
  wedge (30 deg, `_range_deg`). In (a) the stop decides the locks column. On the bench a joint
  may pass 30 deg.
- The bending model (a) uses the segment width (20 mm on seg00) for the strip's I, not the
  6 mm strip.

## The three curl numbers in circulation

| Number | Source | Configuration | Reproduced tonight |
|---|---|---|---|
| "about 180 degrees per finger" | Research Plan line 29, Task 14 (commit 6e1ecbc, 2026-10-14) | `mjcf_smoke.curl_run` on the 3-finger fixture a460bbd39fbb (PETG roots), hand hanging, every spool in current mode ramped to 0.6 x 52 N, 2 s, strip as bending stiffness (a), -5 deg extension stop, the params of 2026-10-14 | the same run on today's code and params: 192.9 deg mean per finger (2026-10-20, after the fitted mass model; 210 on 2026-10-19). The fingers hit each other and the hub, so the mean is not one finger's curl |
| "190 degrees at 30 % pull" | `scratchpad/render/curl_cfd08e0de7ef_f0.mp4` and `.json`, cited in assembly guide step 11 and Research Plan line 60 | `rollout.curl` on finger 0 of cfd08e0de7ef, hand hanging tool-down on the free-floating mount, current mode ramped to 0.3 x 52 N = 15.6 N, model (a) | 188.7 deg at the end of the hold (2026-10-20, after the fitted mass model; 191.3 on 2026-10-19) |
| 359.5 degrees at 20 N | Task 5 spike, `docs/research/2026-10-14-sim-backend-spike.md` scene 1 | the spike's hand-written 11-segment chain (`scripts/spike/common.py`: heights 15 to 5 mm, stop 0.55 rad = 31.5 deg per joint, 346.5 deg in all, no return strip), motor on the tendon ramped to 20 N | not rerun; not the compiled design |

None of the three is the bench. All three are force-controlled. None has a glued strip, and
two have no plate. The bench should be compared with this file's table at equal spool angle
(position mode), not with a force level. If the strip behaves like a bending spring, the
expected bench curl is the (a) column: 96 deg at 50 % and 211 deg at 100 %, at 37.5 N tendon
force. If it behaves like the glued tension member the assembly guide describes, the expected
curl is the (b) column: about 30 deg, only at the root joint, with a stall from 40 to 50 %
of the travel. The 190 deg at 30 % in guide step 11 refers to a different load case (15.6 N
in current mode) and should not be read against the video.

## Proposal for Task 18 (default not changed)

The MJCF default stays `strip_model="bending"`. Proposal: make `"tension"` the default for a
return strip anchored at both ends, which is how the bench glues it and how the kit's yoke strip
fixes it to the root and tip pins (`docs/decisions/2026-10-16-chain-joint-links.md`). Reasons:

1. A strip anchored at both ends, offset 14 to 18 mm from the joint axes, is loaded in tension
   when the finger flexes. Its stiffness about j0 is k s^2 = 4,834 N/m x (14 mm)^2 = 947 N mm/rad,
   coupled across every joint, against 137 N mm/rad of bending in (a).
2. Under (a), designs with a stiff glued strip score as if they curl, while the printed part may
   not curl at all.

Condition: the bench decides. If the printed finger bends only at the root and stalls at 40 to
50 % of the travel, the switch goes into Task 18 together with:

- a strip-modulus fit from a tensile coupon of the 6 x 3.5 mm strip;
- the CAD hinge positions (apex);
- a 0 deg extension stop for `vertebra`;
- the full-wedge lock angle.

All four change scores, so they need a decision entry before `prereg-v1`. If the finger curls
distributed over all joints, (a) stays and the strip is shown to slide or buckle rather than
stretch. That would be a finding to record.

## Files

- `scripts/first_finger_sim_curl.py` (runs, reconciliation, sensitivity; `--video` for the render)
- `experiments/calibration/first-finger-sim-curl.csv`: 33 rows, models `a_bending`,
  `b_tension_0N` and `b_tension_15N`
- `biogripper/compiler/mjcf/build_mjcf.py`: `strip_model`, `strip_pretension_n`, `spool_mode`,
  `planar_path_length`
- `tests/mjcf/test_strip_model.py`
- Video of model (b) at 0 N, 2x, side view, step overlay (scratchpad, not committed):
  `scratchpad/render/curl_bench_cfd08e0de7ef.mp4`, with `_50pct.jpg` and `_100pct.jpg` and a
  `.json` sidecar
