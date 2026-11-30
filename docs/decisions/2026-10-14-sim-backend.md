# 2026-10-14: Simulation back end: MuJoCo only (plan Task 5)

Decided by the orchestrator on 2026-10-14 from the sim-engineer's spike report
`docs/research/2026-10-14-sim-backend-spike.md`. Francis is asked separately whether he wants
the Genesis GPU runs later for throughput figures only; they cannot change this decision.

## Decision

MuJoCo 3.15.x is the only simulation back end. Genesis is not used for any scene type.
`biogripper/sim/backend.py` (Task 20) implements `SimBackend` for MuJoCo only; no
`GenesisBackend` is written, and the paper's tools paragraph names MuJoCo alone. The GPU night
for the Genesis spike is not booked. Platform top and task surface stay at 0.75 m (D6; fixed
per family at G1).

## Rule applied

Spec section 5 and plan Task 5 step 4: MuJoCo stays the inner loop; Genesis is used for a
named scene type only if it passes the three engine scenes and the arm scene and is at least
three times faster per candidate, counting the night-only GPU window and the Qwen downtime.
Genesis 1.4.4 fails scene 3 (cloth hold) on the physics: its rigid-PBD coupling carries no
friction (`genesis/engine/couplers/legacy_coupler.py` line 844, "we don't consider friction for
now"), so rigid fingers cannot drag, bunch or pinch a PBD cloth. The GPU backend runs the same
coupling code, so no GPU measurement can turn the fail into a pass, and speed is not reached
under the rule.

## Four scenes, both engines

Genesis physics was measured in full-length single-environment runs on its CPU backend
(8 threads); its CPU times are functional, not a speed reference. Pass: protocol completed
without NaN or solver warnings and, in scenes 2 to 4, the pad kept (slip below half the pad
side) or the cloth held.

| Scene | Measure | MuJoCo 3.15.0 | Genesis 1.4.4, CPU backend | Genesis, GPU |
|---|---|---|---|---|
| 1 tendon chain (11 segments, ramp to 20 N) | outcome | pass | pass (torque emulation) | not run: decision reached on the CPU results |
| | curl at 20 N | 359.5 deg | 356.4 deg | not run: decision reached on the CPU results |
| | tip error against the MuJoCo tendon, RMSE (max) | 0.029 mm (0.039 mm), emulation inside MuJoCo | 0.94 mm, 1.06 % of length (1.88 mm) | not run: decision reached on the CPU results |
| | time per 1,000 steps | 6.6 ms | 755 ms | not run: decision reached on the CPU results |
| 2 pad wipe, 5 N admittance, no arm | outcome | pass | pass, after two coupling settings | not run: decision reached on the CPU results |
| | force RMSE | 0.22 N (contact forces) | 0.11 N (actuator estimate) | not run: decision reached on the CPU results |
| | coverage, 2 cm / 2 mm cells | 100 % / 97.8 % | 100 % / 97.6 % | not run: decision reached on the CPU results |
| | stability at 1 kHz | no warnings, pad slip 4.6 mm | no NaN, pad slip 5.9 mm | not run: decision reached on the CPU results |
| | time per raster | 11.8 s | 57 min | not run: decision reached on the CPU results |
| 3 cloth grasp, lift 10 cm, hold 1 s | outcome | pass | fail | not run: decision reached on the CPU results |
| | held | yes (top at 0.117 m) | no (never lifted) | not run: decision reached on the CPU results |
| | penetration, table / fingers (vertex radius 1 mm) | 2.17 / 0.78 mm | 0.61 / 0.55 mm | not run: decision reached on the CPU results |
| | time per episode | 49.7 s | 128 s | not run: decision reached on the CPU results |
| 4 scene-2 raster on the UR5e | outcome | pass | pass, same settings as scene 2 | not run: decision reached on the CPU results |
| | force RMSE | 0.36 N | 0.27 N (actuator estimate) | not run: decision reached on the CPU results |
| | joint-limit hits | 0 steps | 0 joints at the end | not run: decision reached on the CPU results |
| | time per raster | 18.2 s (1.54 times scene 2) | 60 min | not run: decision reached on the CPU results |

## Per-candidate cost (sizes Tasks 20 and 24)

`scripts/spike/bench.py`, 100 candidates with random pad sizes (sides 15 to 30 mm, thickness 3
to 8 mm, seed 5), one wiping raster each, MuJoCo on 16 processes; all 200 runs stable
(`scripts/spike/results/bench_mujoco.json`):

| | Without arm (scene 2) | With UR5e (scene 4) | Ratio |
|---|---|---|---|
| Wall-clock per candidate, 16 processes | 0.87 s | 1.32 s | 1.52 |
| Single candidate on one core, mean (p90) | 12.5 s (13.1 s) | 18.9 s (20.1 s) | 1.51 |
| 2,000 evaluations on 16 processes | 29 min | 44 min | |

The arm factor (1.52) applies to the task scenes (composition level, Task 24); per-brick bench
scenes (Task 14b) keep a fixed root without the arm. A full task-set evaluation multiplies the
per-raster figures by the number of task runs per candidate. The Python IK on the arm costs
18 us per 1 ms step.

## Gaps found

MuJoCo 3.15: flex elasticity needs `integrator="discrete"` (load error under `implicit` and
`implicitfast`); the flex contact attribute `internal` is gone; a full-node 3D flex pad held by
friction is ill-conditioned (4,400 warnings, 53 mm slip per raster); light flex vertices (27 mg)
sink 2 mm under the default contact impedance; soft friction creeps 6.6 mm per 20 cm lane at
`impratio` 1; cloth edge constraints at the default equality impedance allow 4.1 mm
penetration; joint limits overshoot by up to 0.06 rad under the 20 N tendon; a jointless body
under a moving parent is welded to the world, so the base block collides with segment 0 unless
excluded; MJCF reads angles in degrees unless the compiler element says radian.

Genesis 1.4.4: no tendon element (the importer drops spatial tendons); rigid-PBD coupling
without friction; SAP rigid-FEM coupling needs 64-bit precision and the implicit FEM solver, uses
a coupling friction that defaults to 0.1 (pair coefficient sqrt(mu_FEM x mu_coupling)), and
sizes its contact buffer without an option (overflow aborts the run); no FEM contact-force
readout; the importer ignores `gravcomp` and sites; a batch shares one geometry, so a search over
sizes needs one build per size.

## What Task 20 inherits

- Integrator `discrete` for every scene with a flex; elliptic friction cones; `impratio` 10 in
  scenes with a held pad (1 is enough for the cloth, which holds either way at 77 % of the cost).
- Compliant pad (the folded cloth used for wiping): a 3D flex grid with `dof="trilinear"`
  (5 x 5 x 3 vertices, 24 DoF), vertex radius 0.5 mm, linear elasticity; Young's modulus,
  Poisson ratio, pad friction and mass come from `hardware/calibration/params.yaml` (the spike
  used 200 kPa, 0.2, 0.6 and 2 g as spike values, not measured); the pad top bears on the palm,
  the fingers pinch the upper 60 % of its sides.
- Cloth (media family): a 2D flex grid with full vertices, edge equality constraints at the
  contact impedance (`<edge equality="true">` with solref 0.002 1, solimp 0.99 0.999 0.0001),
  vertex radius 1 mm; 2D elasticity is not used (2.5 times the cost, cloth not held).
- Contacts with flex vertices: solref `0.002 1` (2 dt) and solimp `0.99 0.999 0.0001 0.5 2` on
  both sides of every pad and cloth contact.
- Joints: armature 2e-6 kg m^2 on mg-scale segments for stability at 1 kHz; compiler
  `angle="radian"` set explicitly; an `<exclude>` between the finger base and segment 0.
- Arm scenes: MjSpec composition (UR5e attached unchanged at a frame on the platform top, the
  holder attached at `attachment_site` with a 180 deg flip about x), damped least-squares IK
  (damping 1e-3, joint limits minus 0.05 rad) on a kinematics-only copy, one iteration per step;
  force from the pad-surface contact normal forces; admittance dz/dt = -0.004 m/(s N) x
  (5 N - F) with F filtered at 5 ms.

Code: `scripts/spike/` (spike only, not package code). Results:
`scripts/spike/results/*.json`.

## Confirmation (added 2026-10-14, evening)

Raman Talwar in `#request` (request 9): MuJoCo is confirmed as the back end; no Genesis GPU
night. Any long GPU use (batched rendering, training, anything beyond a quick offscreen render
for a picture) is scheduled at night after a request in `#request` (D8); the simulation runs
on the CPUs.
