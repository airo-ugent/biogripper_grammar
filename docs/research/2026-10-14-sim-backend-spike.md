# Simulation back-end spike: Genesis against MuJoCo (plan Task 5)

Sim-engineer, 2026-10-14. Status: MuJoCo halves measured on the CPUs. Genesis physics
outcomes measured on Genesis's CPU backend (same solvers as on the GPU). Genesis GPU timings
were not run: the decision (MuJoCo only) was reached on the CPU results and is recorded in
`docs/decisions/2026-10-14-sim-backend.md`. "Pending GPU night" below means the GPU runs that
remain optional, for throughput figures only.

## Setup

| Item | Value |
|---|---|
| Machine | Mammoet, AMD Ryzen Threadripper 9970X (32 cores, 64 threads), 251 GB RAM; GPUs not used |
| MuJoCo | 3.15.0, project venv (`uv.lock` unchanged) |
| Genesis | 1.4.4 with torch 2.14.1+cu130, quadrants 1.3.3 and its own mujoco 3.16.0, in the throwaway venv `build/venv-genesis` (`scripts/spike/setup_genesis_venv.sh`), kept out of `uv.lock` |
| Scenes | hand-written MJCF (Task 14's `build_mjcf` does not exist yet), `scripts/spike/` |
| Rate | 1 kHz (dt = 1 ms) in every scene and engine |
| Arm | UR5e from `assets/arms/menagerie/universal_robots_ur5e/ur5e.xml` (unchanged), attached by MjSpec onto a 0.4 x 0.4 m platform box with its top at 0.75 m; the holder attaches at `attachment_site` |
| Results | JSON per run in `scripts/spike/results/` |

Parameters (`scripts/spike/common.py`, `PARAMS`). `hardware/calibration/params.yaml` does not
exist yet (Task 14 writes it), so the spike uses the plan's Task 14 defaults where there is one
and marks the rest as spike values. No physical parameter was changed to make a scene pass;
the numerical and coupling settings that had to change are listed with their effect under
Gaps.

| Parameter | Value | Source |
|---|---|---|
| Joint stiffness (vertebra, TPU 95A) | 0.040 N m/rad | default, plan Task 14 (40 N mm/rad) |
| Joint damping | 0.002 N m s/rad | default, plan Task 14 (2.0 N mm s/rad) |
| Joint armature | 2e-6 kg m^2 | spike: regularisation so that mg-scale tip segments are stable at 1 kHz |
| Tendon friction | 0 | spike: off in both engines so that scene 1 compares the tendon model alone |
| Pad friction (pad on surface) | 0.6 | default, plan Task 14 (`pad_plain`) |
| Finger grip friction | 1.0 | spike, not calibrated |
| Pad Young's modulus, Poisson | 200 kPa, 0.2 | spike, not measured (wiping coupon, Task 18): 5 N compresses the 5 mm pad by about 0.3 mm |
| Pad mass, cloth mass | 2 g, 12 g | spike (20 x 20 x 5 mm folded microfibre; 300 g/m^2 microfibre, 20 x 20 cm) |

The fixture finger is the plan Task 6 fixture as far as scene 1 needs it: 11 segments with
pitches 13.6, 12.3, 11.5, 10, 9, 7, 6, 5.5, 5, 4.5, 4 mm, width 20 to 6.4 mm, height 15 to
5 mm, dorsal hinges, joint range -0.05 to 0.55 rad, tendon through two palmar sites per segment.

## Results by scene and engine

Genesis physics columns come from full-length single-environment runs on the CPU backend
(8 threads); its time columns on the CPU are functional, not a speed reference. "Pending GPU
night" marks what only the GPU runs can give. Pass means the scene completed its protocol
without NaN or solver warnings and, in scenes 2 to 4, kept the pad (slip below half the pad
side) or held the cloth; the plan sets no numeric thresholds, so the numbers stand next to the
verdict.

| Scene | Measure | MuJoCo 3.15.0 | Genesis 1.4.4, CPU backend | Genesis, GPU |
|---|---|---|---|---|
| 1 tendon chain | outcome | pass | pass (torque emulation) | pending GPU night |
| | curl at 20 N | 359.5 deg | 356.4 deg | |
| | tip error against the MuJoCo tendon, RMSE (max) | emulation inside MuJoCo 0.029 mm (0.039 mm) | 0.94 mm, 1.06 % of length (1.88 mm) | |
| | time per 1,000 steps | 6.6 ms | 755 ms | pending GPU night |
| 2 pad wipe, no arm | outcome | pass | pass, after two coupling settings (below) | pending GPU night |
| | force RMSE at 5 N | 0.22 N (contact forces) | 0.11 N (actuator estimate) | |
| | coverage, 2 cm / 2 mm cells | 100 % / 97.8 % | 100 % / 97.6 % | |
| | stability at 1 kHz | no warnings, no NaN, pad slip 4.6 mm | no NaN, pad slip 5.9 mm | |
| | time per raster | 11.8 s (864 us per step) | 57 min (243 ms per step) | pending GPU night |
| 3 cloth hold | outcome | pass | fail | pending GPU night (same coupling code) |
| | sheet held after lift and 1 s hold | yes (top at 0.117 m) | no (never lifted) | |
| | penetration, table / fingers (vertex radius 1 mm) | 2.17 / 0.78 mm | 0.61 / 0.55 mm | |
| | time per episode | 49.7 s (11.1 ms per step) | 128 s (28.7 ms per step) | pending GPU night |
| 4 UR5e arm wipe | outcome | pass | pass, same settings as scene 2 | pending GPU night |
| | force RMSE at 5 N | 0.36 N | 0.27 N (actuator estimate) | |
| | joint-limit hits | 0 steps | 0 joints at the end | |
| | time per raster, against scene 2 | 18.2 s, 1.54 times | 60 min | pending GPU night |
| Bench, 100 candidates | wall-clock per candidate without / with arm | 0.87 s / 1.32 s (16 processes) | not run on the CPU | pending GPU night (one batch of 100) |

### Scene 1: tendon chain, ramp to 20 N in 2 s, hold 1 s

MuJoCo's spatial tendon curls the finger to 359.5 degrees (sum of joint angles), 8 of 11 joints
at the upper limit, with 6.6 ms per 1,000 steps. The emulation (joint torques
tau_j = F r_j(q), the moment arms computed analytically from the joint angles every step) run
inside MuJoCo matches the MuJoCo tendon to 0.029 mm tip RMSE (0.03 % of the 88.4 mm finger
length), so the emulation is exact for a site-to-site tendon; the 0.1 mm moment-arm mismatch
against MuJoCo's tendon Jacobian is the 0.01 mm rounding of the site positions in the XML.
Genesis with the same emulation curls to 356.4 degrees; tip RMSE against the MuJoCo tendon
0.94 mm (1.06 % of the length), maximum 1.88 mm, final curl -3.1 degrees. The emulation is
exact only while the tendon path is a straight segment between sites on adjacent bodies; with
wrapping geometry (spec section 5) it needs the wrap computed per step as well.

### Scene 2: pad wipe on a stage, 5 N admittance, raster of three 20 cm lanes at 5 cm/s

The holder (iso50 disc, palm, two 4 mm finger plates on position-controlled slides squeezing
1 mm into the pad, 10 N force limit) rides a three-slide-joint stage. The pad top bears on the
palm; the fingers cover the upper 60 % of the pad's sides. Sequence: grip in the air 0.3 s,
approach under the admittance (dz/dt = -0.004 m/(s N) x (5 N - F), F filtered at 5 ms,
approach speed capped at 20 mm/s), settle 0.5 s after the force first exceeds 2.5 N, then the
raster (three 20 cm lanes 2 cm apart, 64 cm at 5 cm/s). Coverage counts 2 cm and 2 mm cells
of the 22 x 6 cm patch swept by the contact patch (bounding box of the pad's contact points,
sampled every 5 ms).

MuJoCo (trilinear flex pad, `discrete` integrator, elliptic cones, `impratio` 10):
completed and stable, 13,704 steps, force RMSE 0.22 N (4.4 % of 5 N), maximum error 1.32 N,
100 % of the raster in contact, coverage 100 % (2 cm) and 97.8 % (2 mm), maximum pad slip
against the tool point 4.6 mm, no warnings, 11.8 s per raster (864 us per step).

Genesis (FEM elastic box of 112 vertices and 284 tetrahedra, implicit FEM, SAP coupler, 64-bit,
the task surface is the FEM floor): completed, no NaN, 14,101 steps, force RMSE 0.11 N
(2.1 %), 100 % in contact, coverage 100 % (2 cm) and 97.6 % (2 mm), maximum pad slip 5.9 mm.
The Genesis force is the actuator-force estimate the admittance loop itself uses (tared in the
air), not a contact-force readout as in MuJoCo, so the two RMSE figures are not the same
measurement; the Genesis figure is a tracking error of the estimate. Contact is decided by
FEM surface vertices within 0.3 mm of the floor. Episode lengths differ (Genesis settles a
fixed 1.0 s), so engines are compared per step. CPU backend: 243 ms per step, 57 min per
raster; GPU time pending GPU night.

Getting there took two coupling settings, each a finding. (1) The rigid geoms' coupling
friction defaults to 0.1 and SAP takes sqrt(mu_FEM x mu_coupling), so the holder-pad pair had
0.24 and the pad stayed behind (201 mm slip, 6 % of the raster in contact); with the coupling
friction set to 1/0.6 the pair has MuJoCo's 1.0. (2) SAP's rigid-FEM contact buffer
overflowed ("Overflowed In Contact Query: RigidFemTriTetContactHandler max contact pairs: 284,
using 285") once the pad was both pinched and pressed, which aborts the run; a static
5,120-face sphere 5 m away raises the buffer size. The pad also slides 1.6 mm down between the
fingers during the grip and ends up bearing on the palm.

### Scene 3: cloth grasp from a table, lift 10 cm, hold 1 s

Grasp: two vertical finger plates (4 x 20 x 40 mm) press their tips 0.5 mm into the cloth
4 cm apart, close at 2 cm/s with a 5 N force limit so the cloth buckles between them, lift
10 cm at 5 cm/s and hold 1 s (4,475 steps). Held means at least one cloth vertex between the
plates at the end and the cloth's highest point above 9 cm.

MuJoCo, 21 x 21 flex grid (441 vertices, 1 mm radius), inextensible edges at the contact
impedance, `impratio` 1: held, cloth top at 0.117 m, 49.7 s per episode (11.1 ms per step).
Penetration into the table: maximum 2.17 mm, 99th percentile 1.99 mm (vertex radius 1 mm; the
maximum occurs while the fold is pressed during closing); into the fingers 0.78 mm. Variants
(`results/scene3_cloth_hold_mujoco_*.json`): edges at the default equality impedance, held,
79.3 s (`impratio` 1) and 103.1 s (`impratio` 10), table penetration 4.1 and 3.9 mm; 2D
elasticity, not held, 254.1 s.

Genesis, PBD cloth from the same 21 x 21 grid (particle radius 1 mm), rigid plates from the
same MJCF, legacy coupler: not held. The plates press 0.6 mm into the cloth and close 19.5 mm
each, while the cloth's x-extent stays at -0.100 to 0.100 m: nothing is dragged, the cloth never
buckles and stays at 1.0 mm height through lift and hold. This is the frictionless rigid-PBD
coupling (Gaps). Penetration 0.61 mm (table) and 0.55 mm (fingers). 128 s per episode on the
CPU backend (28.7 ms per step); GPU time pending GPU night. The outcome does not depend on the
backend: the GPU runs the same coupling code.

### Scene 4: the scene-2 raster on the UR5e (D6)

The UR5e stands on the platform (top 0.75 m); the task table's top is also at 0.75 m and the
raster runs along world y at x = 0.45 m with the tool vertical. Differential IK (damped least
squares, damping 1e-3, joint limits minus 0.05 rad) on a kinematics-only copy of the model,
one iteration per 1 ms step, feeds the Menagerie position servos; the start pose comes from the
same IK (residual below 1e-4). Same holder, pad and admittance as scene 2; the force is the
sum of the pad-table contact normal forces.

MuJoCo: completed and stable, 13,601 steps, force RMSE 0.36 N (7.2 %), maximum error 1.76 N,
100 % in contact, coverage 97.0 % (2 cm) and 84.5 % (2 mm), maximum pad slip 6.2 mm,
0 joint-limit hits (no joint within 0.02 rad of its limit), 0 steps with an arm actuator at
98 % of its force range, IK position error at most 0.05 mm, 18.2 s per raster, 1.54 times
scene 2. The Python IK costs 18 us per step.

Genesis: the UR5e loads from the same composed MJCF (absolute mesh paths), same FEM pad and
coupling settings as scene 2, the FEM floor at 0.75 m, IK linearised about the measured state
with Genesis's batched Jacobian (same damping and limits), normal force estimated from the
joint-torque change projected on the tool's vertical Jacobian row (tared after 1 s in the air,
starting 8 mm above the table because the arm sags 4 mm on its servos). Completed, no NaN,
14,801 steps, force RMSE 0.27 N (5.4 %), 100 % in contact, coverage 97.0 % (2 cm) and 90.2 %
(2 mm), maximum pad slip 4.1 mm, no joint within 0.02 rad of a limit at the end (checked at the
end only, MuJoCo checks every step). The torque projection assumes a vertical contact wrench, so
the in-plane friction force leaks into the estimate. CPU backend: 243 ms per step, 60 min per
raster; GPU time pending GPU night.

## Throughput (step 2): per-candidate cost with and without the arm

MuJoCo, `bench.py`, 100 candidates with pad sides drawn from 15 to 30 mm and thicknesses
from 3 to 8 mm (seed 5), 16 processes, one raster per candidate:

| | Without arm (scene 2) | With arm (scene 4) | Ratio |
|---|---|---|---|
| Batch of 100 on 16 processes | 87.0 s | 132.0 s | 1.52 |
| Wall-clock per candidate (batch / 100) | 0.87 s | 1.32 s | 1.52 |
| Single candidate, mean (p90) | 12.5 s (13.1 s) | 18.9 s (20.1 s) | 1.51 |
| Stable | 100 / 100 | 100 / 100 | |
| Force RMSE, median (max) | 0.23 N (0.28 N) | 0.36 N (0.49 N) | |

For the search budgets (Tasks 14b and 24): one wiping raster with the arm costs 18.9 s of one
CPU core; 2,000 such evaluations take 44 min on 16 processes (29 min without the arm). The
per-brick bench scenes of Task 14b use a fixed root without the arm (spec section 5), so the
1.52 factor applies to the composition level only. A full task-set evaluation multiplies these
figures by the number of task runs per candidate.

Genesis, one batched call of 100 environments per scene: pending GPU night. Genesis batches
share one geometry, so the bench uses the nominal 20 x 20 x 5 mm pad in all 100 environments;
a search over pad sizes would need one batch per size. To pass the spec rule it has to reach
0.29 s per candidate without the arm and 0.44 s with it (one third of MuJoCo's), before the
night-only window and the Qwen downtime are counted.

## Gaps found

MuJoCo 3.15:
- Flex elasticity is no longer integrated implicitly under `implicit` and `implicitfast`; the
  model fails to load with "flex elasticity is no longer integrated implicitly ... set
  integrator='discrete'". Every flex scene therefore runs the `discrete` integrator. The flex
  contact attribute `internal` is gone (schema error). This is the flex-API churn the spec
  expects; Task 14 has to pin these choices.
- A full-node 3D flex pad (75 nodes of 27 mg) held by friction is ill-conditioned: 4,400
  "flex stiffness ... ill-conditioned" warnings and 53 mm pad slip in one raster. The trilinear
  flex (`dof="trilinear"`, 8 control nodes, 24 DoF) runs without warnings and is the pad model
  of scenes 2 and 4.
- MuJoCo's default soft-contact compliance scales with 1/mass, so 27 mg flex vertices sank 2 mm
  into the floor at 0.2 N. All pad and cloth contacts use solref 2 ms (2 dt) and solimp 0.99.
- Soft friction creeps: with the default `impratio` 1 the held pad crept 6.6 mm along the
  fingers per 20 cm lane; `impratio` 10 brings it to 2.5 mm and costs 58 % more time per
  raster (7.4 s to 11.7 s).
- Cloth with edge equality constraints at the default equality impedance (20 ms) lets vertices
  of a 1 mm radius penetrate the table by up to 4.1 mm; at the contact impedance (2 ms) 2.2 mm.
  2D flex elasticity (`elastic2d="both"`) costs 2.5 times the edge model at the same
  `impratio` (254 s against 103 s per episode) and the cloth slips out of the pinch.
- Joint limits are soft: under the 20 N tendon, joints overshoot the 0.55 rad limit by up to
  0.06 rad.
- A body without joints under a moving parent is welded to the world, so the parent-child
  contact filter does not apply: the finger's base block jammed segment 0 until an explicit
  `<exclude>` was added. Task 14 needs the same exclude.
- MJCF reads angles in degrees unless `<compiler angle="radian">` is set. The first scene-1
  runs had it missing (joint limit 0.0096 rad instead of 0.55 rad) and were discarded; the
  generator of Task 14 should set the compiler element explicitly.

Genesis 1.4.4:
- No tendon element; the MJCF importer drops the spatial tendon. The torque emulation works
  (1.06 % tip error on scene 1) but every tendon routing needs its own moment-arm code.
- Rigid-PBD coupling has no friction: `genesis/engine/couplers/legacy_coupler.py` line 844,
  "we don't consider friction for now". Rigid fingers cannot drag, bunch or pinch a PBD cloth;
  scene 3 fails for this reason, not for a tuning one. Frictional cloth contact exists only in
  the IPC coupler with FEM cloth, which needs `libuipc` (CUDA only, not installed, not tested).
- The SAP coupler (rigid-FEM contact with friction) needs 64-bit precision and the implicit FEM
  solver, cannot use primitive planes for rigid contact, and takes the FEM floor as the task
  surface. It exposes no FEM contact force: the normal force is estimated from actuator
  forces, tared in the air, which on the UR5e needs a 1 s settle because the arm sags 4 mm on
  its position servos.
- The MJCF importer ignores `gravcomp`, sites and the tendon; MjSpec's `to_xml` drops an
  absolute `meshdir`, so composed scenes need absolute mesh paths.
- A batch shares one geometry: 100 environments are 100 copies of one pad size. Random pad
  sizes (a search) need one batch, one build and one kernel compile per size.
- The CPU backend runs one thread by default (`QD_NUM_THREADS`); it is a functional check, not a
  speed reference.

## GPU booking (D8)

CPU dry run (`genesis_dryrun.py`, `results/genesis_cpu_dryrun.json`): all four Genesis
scripts build and step with 1 and 10 environments on the CPU backend, no NaN. Memory after the
build (max RSS) minus the Genesis import baseline (1.27 GB), slope per environment scaled to
100, plus 1 GB for the CUDA context, quadrants runtime and torch, times a 1.5 margin:

| Scene | Per environment | 100 environments | With 1.5 margin |
|---|---|---|---|
| 1 tendon chain | 0.3 MB | 1.3 GB | 2.0 GB |
| 2 wipe (FEM pad, SAP) | 9.9 MB | 2.3 GB | 3.5 GB |
| 3 cloth (PBD) | 24.0 MB | 3.7 GB | 5.5 GB |
| 4 arm wipe (FEM pad, SAP) | 16.9 MB | 3.4 GB | 5.1 GB |

The CPU figure includes the LLVM-compiled kernels and host-side data, so it is an upper bound
for the device memory; quadrants allocates dense fields on demand on the CUDA pool driver.
The night script records each process's real VRAM from `nvidia-smi` (read-only).

Booking data for the orchestrator's `#request` message (Task 4b template):
- Job: Genesis spike, Task 5 (`scripts/spike/genesis_night.sh`), sequential runs on one card.
- VRAM: 8 GB on one RTX PRO 6000 (largest process 5.5 GB with margin). The script refuses to
  start with less than 10 GB free on the chosen card, which with Qwen running (about 7.4 GB
  free per card on 2026-10-14) means Qwen must be stopped on that card.
- Duration: expected about 1 h, bounded at 2 h 55 min by the per-run timeouts; ask for a 3 h
  slot inside 20:00 to 07:00 (for example 21:00 to 00:00), then the Qwen restart.
- Command (repository root, after a human has confirmed in `#request` that Qwen is stopped):
  `scripts/spike/genesis_night.sh --qwen-stopped --gpu 0`. It refuses outside 20:00 to 07:00,
  without the flag, or with too little free VRAM; it never touches Qwen. The Genesis venv is
  `build/venv-genesis` (ignored by version control); in a fresh checkout the script creates it
  through `setup_genesis_venv.sh` (needs network).
- During the window no scouting batch, design round or Qwen job runs (D8).

## Reading against spec section 5

Rule (spec section 5, plan Task 5 step 4): MuJoCo stays the inner loop; Genesis is used for a
named scene type only if it passed the three engine scenes and the arm scene and is at least
three times faster per candidate, counting the night-only GPU window and the Qwen downtime it
costs.

Provisional reading: Genesis 1.4.4 does not meet the pass condition. It fails scene 3: rigid
fingers cannot grasp a PBD cloth because the rigid-PBD coupling carries no friction, a property
of the coupling code that the GPU backend shares with the CPU backend on which it was measured.
It passes scenes 2 and 4 on the CPU backend once the coupling friction and the contact buffer
are set by hand (above), with force tracking measured on its own actuator-force estimate. Its
tendon emulation is usable (scene 1, 1.06 % tip error), but every tendon routing would need
its own moment-arm code. The GPU night therefore cannot change the
outcome under the rule; it would only add the throughput figures for the record. Provisional
decision: MuJoCo only, with the arm in every task scene at the measured 1.52 times the
arm-free cost.

Decided 2026-10-14 by the orchestrator: MuJoCo only, GPU night not booked (Francis may still
ask for it, for throughput figures only). Decision, tables, per-candidate cost and what Task 20
inherits: `docs/decisions/2026-10-14-sim-backend.md`.

## Files

- Scenes: `scripts/spike/common.py`, `scene_tendon_chain.py` (both engines), `scene_wipe.py`,
  `scene_cloth_hold.py`, `scene_arm_wipe.py` (MuJoCo), `genesis_scenes.py` (Genesis halves of
  scenes 2 to 4).
- Bench and Genesis tooling: `scripts/spike/bench.py`, `genesis_dryrun.py`,
  `genesis_night.sh`, `setup_genesis_venv.sh`.
- Results: `scripts/spike/results/*.json` (one file per run; `*_dryrun.json` are 20-step
  functional runs; `genesis_cpu_dryrun.json` holds the VRAM estimate).
