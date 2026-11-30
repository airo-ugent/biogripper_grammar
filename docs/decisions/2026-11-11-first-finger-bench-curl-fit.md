# 2026-11-11: first finger v3 bench curl, measured from the video and fitted

Design 13b4990c960c (chain, strip and root of ac1f4f7a1a4c). Sim-engineer (Opus) on the
orchestrator's dispatch of 2026-11-11, branch `bench-curl-fit`, 07:41 to 08:08 CET. CPU only, no
Qwen, no geometry code, `bench.yaml` and `hardware/calibration/params.yaml` unchanged. Record:
`experiments/calibration/first-finger-v3-bench-curl-2026-11-10/README.md` (section "Fit
2026-11-11"). Open to change by Francis.

## What

1. The bench curl of 2026-11-10 measured per step from the video, three runs, with uncertainties
   (`bench-curl-angles.csv`, `scripts/bench_curl_measure.py`).
2. The simulation's chain (the bench MJCF of `first-finger-v3-sim-curl.*`) fitted to that curve
   with five candidate mechanisms as parameters (`scripts/first_finger_curl_fit.py`,
   `biogripper/sim/curl_fit.py`).
3. No sim default changes. A static pull test on the existing finger is the next measurement.

## Why

The simulation (strip as spring) predicts 22 deg total curl at step 1, 109 deg at step 5 and
216 deg at step 10 of 1.96 mm each; the bench gave about 30 deg at step 10 (by eye). Run 1 started
taut, knot and bead held, no stall, and the run will not be repeated, so the cause has to come out
of the existing log and video.

## Measured curve

Method: OpenCV on the 30 fps video, white root block as reference (translation, roll, scale),
the finger as the dark component above it, the strip's tip-pin hole as the tip point (it sits in
the tip; the yoke above it can turn on the pin). Quantity: chord angle from the root's top centre
to the tip pin, change from each run's step 0, positive to the flexion side; per step the mean of
the last 0.6 s of the hold; uncertainty from the standard errors, the alignment (+-0.2 s), the base
point (+-10 px, 2.7 mm) and a 0.5 deg floor (the scatter of run 3 steps 1 to 5, horn inside the dead
band). Per-joint angles and the tip tangent are not resolved at about 3.7 px/mm.

Alignment: video = log + 6.76 / 6.98 / 6.93 s (runs 1 / 2 / 3), from the log's step intervals slid
over the chord trace. The by-eye alignment of the record (under 1 s) was about 6 s early; its
per-step strip shows steps 1 to 2 where it says 4 to 5.

| step | run 1 deg | run 2 deg | run 3 deg |
|---|---|---|---|
| 1 | 0.5 +- 0.9 | 0.1 +- 0.9 | 0.3 +- 0.5 |
| 2 | 1.4 +- 1.0 | -0.9 +- 0.8 | -0.2 +- 0.5 |
| 3 | 4.3 +- 0.9 | 0.3 +- 0.8 | 0.2 +- 0.5 |
| 4 | 5.2 +- 0.9 | 1.0 +- 0.8 | 0.3 +- 0.5 |
| 5 | 7.1 +- 0.9 | 2.4 +- 0.9 | 0.5 +- 0.5 |
| 6 | 7.0 +- 0.9 | 4.4 +- 1.0 | 2.0 +- 0.5 |
| 7 | 9.7 +- 1.0 | 5.7 +- 0.8 | 4.7 +- 0.5 |
| 8 | 11.6 +- 1.0 | 6.6 +- 0.9 | 6.5 +- 0.5 |
| 9 | 12.0 +- 1.0 | 9.9 +- 0.8 | 7.9 +- 0.5 |
| 10 | 13.9 +- 0.9 | 10.3 +- 0.8 | 9.6 +- 0.5 |

Also measured at step 10: chord length -4.3 +- 0.5 / -2.6 +- 0.5 / -2.1 +- 1.5 mm (runs 1 / 2 / 3;
run 3 is in the second camera view, where the length drifts by up to 1.9 mm with the finger
still); tilt of seg00 to seg02 5.6 +- 0.9 / 5.0 +- 0.9 deg (runs 1 / 2; run 3 has a dark background
there). The simulation's chord to the tip pin at step 10 is 133 deg (total curl 216 deg).

## Models

The bench MJCF below its 30 deg stops is a linear chain: theta_i = F r_i / K_i, tendon shortening
F sum(r_i^2 / K_i) = 1.132 mm/N, 13.6 deg of total curl per newton, servo 13.88 N/mm on the tendon
(`Chain.from_model` reads K_i, the flexor arms and kp from the MjModel; within 1 deg and 12 % of
the MuJoCo rows up to step 3). 94 % of each joint's stiffness is the strip's bending term. The
mechanisms enter as parameters: (a) dead band s0 per run and series compliance c; (b) axial
shortening of the chain, which adds to c in the curl and shortens the chord; (c) the strip's
bending share switched off (strip bowed, not bending with the chain); (d) flexor arms x rho, or
minus up to 0.68 mm (0.14 mm braid on the floor of the 1.5 mm channel); (e) root joint stiffness
x k0. Data: 30 points (steps 1 to 10, three runs), weighted by their uncertainties.

| model | k | RMSE deg | chi2 | parameters | F at run 1 step 10 |
|---|---|---|---|---|---|
| sim defaults (MuJoCo rows) | 0 | 83.0 | 447,427 | | 26.1 N (cap) |
| (a) dead band per run | 3 | 5.22 | 1,399 | 16.9, 17.3, 17.5 mm | 2.2 N |
| (a/b/e) series compliance | 1 | 2.46 | 336 | 19.7 mm/N | 0.9 N |
| **(a/b/e) dead band per run + series** | 4 | **0.54** | **15.1** | 2.2, 6.9, 8.6 mm; 9.5 mm/N | 1.6 N |
| same + load reading | 5 | 0.54 | 15.1 | 2.2, 6.9, 8.6 mm; 1.63 mm/N; joints x 5.6 | 9.1 N |
| (c) strip off + dead band | 3 | 5.38 | 1,509 | | 0.2 N |
| (c) strip off + dead band + series | 4 | 0.54 | 15.1 | 131 mm/N | 0.1 N |
| (d) arm factor | 1 | 4.34 | 1,042 | rho 0.017 | 26.1 N |
| (d) arm factor + dead band | 4 | 2.63 | 358 | rho 0.031 | 26.1 N |
| (d) arms - 0.68 mm + dead band | 3 | 5.47 | 1,567 | | 2.7 N |
| (e) root softer + dead band | 4 | 5.22 | 1,399 | k0 x 1.0 (bound) | 2.2 N |

Load reading: AX-12A Present Load -64 / 1023 at the hold ends of run 1 steps 8 to 10 (8.2 N on the
11.5 mm drum), 0 at all other hold ends; used as 8.2 +- 4.1 N on those three rows only.

## Fit results

- The curve needs both a dead band per run and a series compliance; the sim's chain alone is off by
  83 deg RMSE. Best: dead band 2.2 / 6.9 / 8.6 mm and 9.5 mm/N (joints as simulated) or 1.63 mm/N
  with the joints 5.6 times stiffer (load-anchored). Reduced chi2 0.58: the uncertainties are, if
  anything, generous.
- Travel budget, run 1 step 10 (19.54 mm of take-up), load-anchored fit: dead band 2.2 mm, curl
  1.8 mm, servo compliance 0.7 mm, series compliance 14.8 mm. Of the series part, the chord-length
  change gives 5.1 +- 0.5 mm of axial shortening of the chain and root interface (measured -4.3 mm
  against +0.85 mm from the curl alone); run 2 3.3 +- 0.5 mm, run 3 2.8 +- 1.5 mm. That is about
  3.0 mm/N (k x 1 fit, all three runs) of the 9.5 mm/N: a third. The other two thirds are outside the
  chord (braid stretch, drum layers, braid cutting into the TPU at the joint edges, root exit).
- Elastic stretch of the braid is a small part of it: Corastrong 0.14 mm, 72 N, ESTIMATE about 3.5 %
  elongation at break, EA about 2,000 N; over about 0.3 m that is 0.15 mm/N, against 1.63 to 9.5 mm/N.
- The dead band grows: +4.7 mm after run 1, +1.7 mm after run 2, and the rest chord sits 1.2 deg
  higher before run 2. A permanent lengthening of the tendon path between runs (bedding on the drum
  or cuts in the TPU), the slack line in Raman's photo after the runs.
- (d) needs effective arms of 2 to 3 % of the CAD's, which would put the braid inside the bridges;
  the channel allows 0.68 mm less, which fits at 5.5 deg RMSE. (e) cannot lower the curl per
  take-up (all curl at the 6.3 mm root arm still gives 178 deg); its fit sits at k0 x 1.0. Neither
  explains the bench.
- MuJoCo check: the load-anchored fit re-run in `BenchV3` (actuator kp in series with 1.63 mm/N,
  target minus the dead band, joint stiffness x 5.6) is within 0.25 deg of the linear model at every
  step of run 1; the k x 1 fit within 0.9 deg (at 0.1 to 1.6 N gravity on the chain and the 3 s
  settle matter).

## What the data cannot tell apart

- From the curl alone: tendon-path compliance (a), axial shortening (b) and a softer chain with the
  strip not bending (c) give the same curve; only the product of joint stiffness and series
  compliance is identified. The chord length separates (b) (a third). The load reading favours
  stiffer joints (x 5.6) over (c) (strip off: 0.1 N at step 10 against 8.2 N), but it is one
  insensitive reading.
- A dead band followed by a linear spring against a stiffening series spring in run 1 (the curve
  bends at step 2 to 3 either way).
- Where the remaining two thirds of the series compliance sit (drum, braid in the TPU, exit edge).
- The distribution over the joints: the measured proximal tilt in run 1 (4.3 deg at step 3, then
  +1.3 deg to step 10 while the chord adds 9.7 deg) is below the model's 7.9 deg at step 10; after
  step 3 the curl goes distal on the bench, not proportionally as in the linear chain.

## Chosen sim defaults

None changed. A single video curve with the stiffness and compliance split unidentified is not a
calibration; `params.yaml` values change only through `biogripper calibrate fit` on a measurement
CSV in `hardware/calibration/measurements/`. The strip-as-spring bench prediction of
`first-finger-v3-sim-curl.md` stays as the "sim defaults" reference and is off by 83 deg RMSE on this
build.

## Recommendations (not template changes)

- Next measurement, no re-run: static pull on this finger off the servo. Tendon at the root exit
  on a spring scale at 2, 5 and 10 N; callipers on root top to tip pin and on the tendon travel at
  the root exit; one side photo per load with a scale. Gives the chain's axial compliance (whether
  the eleven 0.5 mm print gaps, 5.5 mm in all, close; 5.1 mm measured at step 10 of run 1), the joint
  stiffness against a known force (the x 5.6 or not), and the in-chain tendon loss. A CSV of it goes
  to `hardware/calibration/measurements/` for a proper fit.
- Then, also without the servo: look at the channel mouths at the joint gaps (flexion side) for
  cuts by the braid; measure the tendon length from the tip bead to the root exit at rest; unwind the
  drum and record turns and layers.
- Next build: two to three turns side by side on the drum, pretension at P0 (as advised on
  2026-11-10); a tendon that does not cut the 1.5 mm TPU channel (the guide's 0.7 mm nylon, or a
  liner); the AX-12A's Present Load logged at each hold end with a known-weight check of its
  reading. If the pull test shows the print gaps closing, the cad-engineer decides on the chain
  (ventral stops at the gaps), with a decision entry.
- Sim: for bench predictions of this chain before the pull test, report the band between the two
  fitted variants (series 1.63 mm/N with joints x 5.6, and 9.5 mm/N with joints as simulated), with
  a dead band of 2 to 9 mm, beside the strip-as-spring default.

## Alternatives considered

- Fitting the MuJoCo model directly per parameter set: the linear chain matches it within 1 deg
  below the stops and makes the 11 fits with multi-start least squares a matter of seconds; the best
  fits were re-run in MuJoCo as a check.
- Manual points on frames: the automatic pin and block detection is repeatable and gives a
  per-frame trace for the time alignment; manual reading was used only to check the detection on
  the contact sheet.
- Total curl as the fitted quantity: not measurable here (the tip outline is covered by the yoke);
  the chord to the pin is fitted and the model reports the total curl (22.0 / 16.2 / 14.0 deg at
  step 10, runs 1 / 2 / 3).

## Open points

- The load reading's scale and offset (one value, -64, at the resolution seen).
- The run 1 distribution (proximal tilt flat after step 3).
- The second camera view's length drift (run 3 lengths carry 1.5 mm).

## Files

- `scripts/bench_curl_measure.py`, `experiments/calibration/first-finger-v3-bench-curl-2026-11-10/bench-curl-angles.csv`, `bench-curl-contact-sheet.png`
- `biogripper/sim/curl_fit.py`, `tests/sim/test_curl_fit.py`
- `scripts/first_finger_curl_fit.py`, `experiments/calibration/first-finger-v3-curl-fit.csv`, `experiments/calibration/first-finger-v3-curl-fit-steps.csv`
- `docs/decisions/fig/2026-11-11-first-finger-bench-curl-fit.png` (fits),
  `docs/decisions/fig/2026-11-11-first-finger-bench-curl-vs-sim.png` (measured vs simulated per step)
- Video: Slack inbox `1794329820.448389-biogripper.mp4` (not in the repo)

## Correction, 2026-11-14 (Raman, `#request`)

- The tendon did not cut the TPU. "Braid cutting into the TPU at the joint edges" above was a
  candidate the orchestrator derived from the fit, never an observation; it is withdrawn. The
  series compliance outside the chord is unexplained (braid stretch is small, drum layers and the
  root exit remain as candidates).
- Raman's reading of the bench runs: the finger was not really curling, it bent a little. That
  matches the 10 to 14 deg measured. The orchestrator's `#request` post of 2026-11-11 called this
  "curls on the bench"; that wording overstated it.
