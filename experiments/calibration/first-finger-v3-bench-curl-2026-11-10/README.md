# First finger v3, bench curl 1 (2026-11-10)

Design 13b4990c960c (chain, strip and root shared with ac1f4f7a1a4c). Assembled and run by Raman
Talwar, reported in `#request` (removal thread 1794248822.441419) on 2026-11-10 17:57 CET.

## Protocol (orchestrator's instruction, same thread, 16:10)
AX-12A in position mode, Torque Limit 205, Moving Speed 50, P0 = 99 (finger straight, strip just
taut, set by hand). Ten steps of about 33 units to 433 (132, 166, 199, 233, 266, 299, 333, 366,
400, 433), 1 s holds, return to P0, three runs. Log: `ax12_protocol_1745.csv` (goal, present
position, load, about every 50 to 130 ms). Video: `biogripper.mp4` in the Slack thread (21 MB, not in
the repo; to the AIRO OneDrive with the trial media).

## Raman's reading of the log
No stall in any run; never more than 4 units behind the goal; every run returned to 98. Load 0
throughout except run 1 steps 8 to 10 (-64).

## Orchestrator's reading of the video (2026-11-10 17:58)
- Curl at step 10: about 30 degrees (25 to 35, from frames; no scale in view), toward the tendon
  side, spread over several joints; runs 2 and 3 match run 1. `curl-rest-vs-step10.png`: frame at
  1.5 s (P0) and 23.5 s (run 1, step 10 hold).
- Against `first-finger-v3-sim-curl.md`: model (a) spring strip, 22 degrees per step, 216 degrees at step
  10; model (b) tight band, stall at step 2. Neither: the finger reaches at step 10 what (a)
  reaches near step 1 to 2, without a stall.
- Spool take-up 97.8 degrees x 11.5 mm = 19.6 mm; by the MJCF geometry (19.63 mm for 216 degrees) 30 degrees
  needs about 3 mm. With the load near 0 the tendon is barely loaded, so the travel is lost before
  the tip (slack, knot slip at the spool, bead pulled into the drilled tip channel, routing), not
  taken by joint stiffness. To check (asked 17:59): marker on the tendon below the root over one
  run; bead seated; knot and drum turns.
- The return strip bows at step 10: it is in compression between its pins, which neither model
  includes.

## Follow-up 2026-11-10 18:02 to 18:06
- Raman: the bead is still on the tip, nothing slipped (bead and knot hold).
- Raman's photo `spool-after-run-20261110_180428.jpg` (18:04): the line is slack between the plate and
  the spool after the runs, and the drum carries a whole bobbin of green braided line in many layers
  (the guide: 40 cm of 0.7 mm nylon, two turns). Likely cause of the lost travel: the slack at P0 and the
  outer turns bedding into the layers below. Asked: cut to about two turns, pretension at P0, re-run the
  three runs; which line and diameter.
- Raman 18:08: the tendon is Cormoran Corastrong braided line, 0.14 mm, 7.4 kg (about 72 N) breaking
  load, not the guide's 0.7 mm nylon monofilament. Strength is about 2.8 times the 26 N servo cap.
  Advised: 2 to 3 turns side by side on the drum, a clinch (6 to 7 turns) or palomar knot at the spool.
  The guide's tendon line should name the line actually in use once the re-run confirms it.
- Raman 18:09: the knot did not slip, run 1 started taut, no re-run (three runs are the record). So
  slack below the root does not explain run 1; the missing travel is taken inside the finger or its
  tendon path (candidates: axial shortening of the chain, the 0.14 mm braid cutting into the TPU at the
  joint edges, a shorter flexor moment arm than the CAD's, compliance at the root).
- Per-step frames of run 1 (`run1-steps-0-to-10.png`, video time aligned to the log by eye, offset
  under about 1 s): no visible curl through step 4 to 5, then the curl grows to about 30 degrees by step 10.
  A dead band over the first half of the travel and then about 5 to 6 degrees per step; model (a)
  gives 22 degrees per step from step 1. Next: a sim-engineer pass that fits the curl model to this
  (tendon path compliance or dead band, strip in compression), with angles measured from the video.

## Fit 2026-11-11 (sim-engineer, 07:41 to 08:08 CET)

Decision entry: `docs/decisions/2026-11-11-first-finger-bench-curl-fit.md`. CPU only, no Qwen,
nothing re-run on the bench.

**Measurement.** `scripts/bench_curl_measure.py <video>` (OpenCV, no manual points): the white
root block is the reference (translation, roll, scale), the finger is the dark component above
it, the tip point is the strip's tip-pin hole (it sits in the tip). Measured quantity: the chord
angle from the root's top centre to the tip pin, change from each run's step 0 (`d_chord_pin_deg`),
positive to the flexion side; plus the chord length change and, in view 1, the tilt of the
flexion-side edge of seg00 to seg02. Mean of the last 0.6 s of each hold (18 frames);
uncertainty = standard errors, alignment +-0.2 s, base point +-10 px, 0.5 deg floor. Per-joint
angles and the tip tangent are not resolved (about 3.7 px/mm, focus on the background, the yoke
covers the tip outline). Values: `bench-curl-angles.csv`; frames: `bench-curl-contact-sheet.png`
(steps 0, 2, ..., 10 of each run, chord in red).

**Alignment.** Video time = log time + 6.76 s (run 1), 6.98 s (run 2), 6.93 s (run 3), from the
step intervals of the log slid over the chord trace (the servo moves in the unlogged 0.7 s gap
before each `move` row). The by-eye offset above (under 1 s) was about 6 s early: the frames of
`run1-steps-0-to-10.png` labelled s4 to s5 show steps 1 to 2, and the s10 frame (23.5 s) shows
the hold of step 8. Run 1 has no dead band of 4 to 5 steps; its curl starts at step 2 to 3.

**Measured curve** (chord angle to the tip pin, deg, change from the run's step 0):

| step | run 1 | run 2 | run 3 (view 2) |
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

Chord length at step 10: -4.3 +- 0.5 mm (run 1), -2.6 +- 0.5 mm (run 2), -2.1 +- 1.5 mm (run 3);
the curl alone lengthens it by 0.7 to 0.9 mm (model). Proximal tilt (seg00 to seg02) at step 10:
5.6 +- 0.9 deg (run 1), 5.0 +- 0.9 deg (run 2); in run 1 it reaches 4.3 deg at step 3 and adds
1.3 deg after that while the chord adds 9.7 deg. Rest chord before run 2: +1.2 deg against run 1.
The total curl (sum of the joints) is not measured; the fitted chain gives 22.0 deg (run 1),
16.2 deg (run 2) and 14.0 deg (run 3) at step 10, against the by-eye 25 to 35 deg.

**Fit.** `scripts/first_finger_curl_fit.py`: the bench MJCF of `first-finger-v3-sim-curl.*`
(`v3_model`, strip as spring) read as a linear chain (`biogripper/sim/curl_fit.py`); mechanisms
as parameters, 30 data points (steps 1 to 10, three runs). Table:
`experiments/calibration/first-finger-v3-curl-fit.csv`, per step
`experiments/calibration/first-finger-v3-curl-fit-steps.csv`, figure
`docs/decisions/fig/2026-11-11-first-finger-bench-curl-fit.png`.

| model | k | RMSE deg | chi2 | parameters |
|---|---|---|---|---|
| sim defaults (MuJoCo rows) | 0 | 83.0 | 447,427 | |
| (a) dead band per run | 3 | 5.22 | 1,399 | 16.9, 17.3, 17.5 mm |
| (a/b/e) series compliance | 1 | 2.46 | 336 | 19.7 mm/N |
| (a/b/e) dead band per run + series compliance | 4 | **0.54** | **15.1** | 2.2, 6.9, 8.6 mm; 9.5 mm/N |
| same + AX-12A load reading (8.2 +- 4.1 N, run 1 steps 8 to 10) | 5 | 0.54 | 15.1 | 2.2, 6.9, 8.6 mm; 1.63 mm/N; joints x 5.6 |
| (c) strip bending off + dead band | 3 | 5.38 | 1,509 | |
| (c) strip bending off + dead band + series | 4 | 0.54 | 15.1 | 131 mm/N |
| (d) arm factor | 1 | 4.34 | 1,042 | rho 0.017 |
| (d) arm factor + dead band | 4 | 2.63 | 358 | rho 0.031 |
| (d) arms minus 0.68 mm (braid at the channel floor) + dead band | 3 | 5.47 | 1,567 | |
| (e) root joint softer + dead band | 4 | 5.22 | 1,399 | k0 x 1.0 (at its bound) |

The curl curve fixes the dead band of each run and the product of joint stiffness and series
compliance; it does not tell (a) tendon-path compliance, (b) axial shortening and (c) a softer
chain apart. The chord-length change does: 5.1 +- 0.5 mm of axial shortening (chain and root
interface) in run 1, 3.3 +- 0.5 mm in run 2, 2.8 +- 1.5 mm in run 3, about 3 mm per newton of the
k x 1 fit in all three runs, a third of the series compliance. The other two thirds lie outside the
chord: braid stretch, drum layers, braid cutting into the TPU at the joint edges. (d) needs arms of
2 to 3 % of the CAD's (rho 0.017 to 0.031; the channel allows 0.68 mm less, which fits at 5.5 deg)
and (e) cannot lower the curl per take-up: neither fits. The dead band grows from run to run
(+4.7 mm after run 1, +1.7 mm after run 2), the slack line in Raman's photo. MuJoCo re-run of the
load-anchored fit (actuator kp in series with 1.63 mm/N, target minus the dead band, joints x 5.6):
within 0.25 deg of the linear model at every step of run 1.

**Next check (no re-run of this experiment).** Static pull on this finger off the servo: tendon
at the root exit on a spring scale at 2, 5 and 10 N, callipers on root top to tip pin and on the
tendon's travel at the root exit, a side photo per load. It gives the chain's axial compliance
(whether the eleven 0.5 mm print gaps, 5.5 mm in all, close), the joint stiffness against the load
(the x 5.6 of the load reading or not) and the in-chain tendon loss. Then: the channel at the joint
gaps for cuts, the line length on the drum.

## Correction, 2026-11-14 (Raman, `#request`)

- The tendon did not cut the TPU. "Braid cutting into the TPU at the joint edges" above was a
  candidate the orchestrator derived from the fit, never an observation; it is withdrawn. The
  series compliance outside the chord is unexplained (braid stretch is small, drum layers and the
  root exit remain as candidates).
- Raman's reading of the bench runs: the finger was not really curling, it bent a little. That
  matches the 10 to 14 deg measured. The orchestrator's `#request` post of 2026-11-11 called this
  "curls on the bench"; that wording overstated it.
