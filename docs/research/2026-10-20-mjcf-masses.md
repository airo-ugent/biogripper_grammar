# MJCF body masses from the compiled parts

Sim-engineer, 2026-10-20, dispatched by the orchestrator at 11:00. CPU only (at most 12
processes). Branch `worktree-agent-a97f90e58a5fb0eb9`, not merged. Follows
`docs/research/2026-10-20-mass-model.md`, which left the MJCF segment bodies 31 to 38 % under
the compiled parts on f0_seg00 to f0_seg03 because the box geoms are smaller than the solids.

## Change

- `build_mjcf(..., part_masses=)`: a primitive geom whose body is in the map gets `mass=` (the
  compiled mass) instead of `density=`; MuJoCo computes the box inertia for that mass, so the
  inertia scales with the mass ratio (the box shape is unchanged). Without the map the XML is
  byte-identical to before.
- `body_masses(parts)` maps compiled part names to bodies: `mount`, `hub` (plus the spools),
  `f{i}_root`, `f{i}_seg{j}` (every piece of the segment: jamming beads and collars, dxl_joint
  housing, fork, crank and link), rolling_contact `prox` and `dist` on their blocks with the
  bands halved, `f{i}_tip` and the nail on `f{i}_tip_nail`. Finger parts without a body (return
  strip, link loops, lock parts) are spread over the segments in proportion to their pitch. A
  dxl_joint body is the servo plus its compiled frame. Wrist parts are not mapped (box
  estimate); brass inserts and the spool servos are not on any body (the fixture: 10 inserts,
  3.0 g; three XL330s).
- Where the compiled masses are used: the runner (`evaluate_design`, after the compile; row key
  `mjcf_mass` "compiled" or "box" with `--no-cad`), `biogripper mjcf --mesh-dir <compile folder>`
  (reads its compile.json; `--box-mass` to switch off), `MujocoBackend(part_masses=)` and
  `with_part_masses(design_id, masses)`, carried into the protocol's trial processes, and
  `scripts/first_finger_sim_curl.py` (default; `--box-mass` for the old table).
- Benches: `bench.bench_masses` gives the brick under test the mass of its own CAD pieces at
  the evaluated parameters, through the same mass model (volume x density x fill from volume and
  area). No fitted law is needed: the quick DfM and the print cost already build every piece's
  solid before the scene runs (`cad_part`, cached), so the lookup costs 0.04 to 0.26 ms per
  evaluation (median per family). bench.yaml `body_mass: box | compiled`, set to `box`
  (the archives on disk); segments bench: the six segment bodies, tips bench: the pad body,
  scoop scene: pad and nail.

## Mass errors

Fixture a460bbd39fbb finger 0, fresh compile on this branch, body mass in g:

| Body | box | compiled part | box error | with part masses |
|---|---|---|---|---|
| f0_root (PETG) | 2.899 | 4.516 | -35.8 % | 4.516 |
| f0_seg0 | 2.228 | 3.222 | -30.8 % | 3.815 (+ 0.593 strip and loops) |
| f0_seg3 | 1.055 | 1.702 | -38.0 % | 2.138 |
| f0_seg6 | 0.342 | 0.585 | -41.5 % | 0.847 |
| f0_seg10 | 0.191 | 0.235 | -18.5 % | 0.453 |
| f0_tip | 0.718 | 0.868 | -17.3 % | 0.868 |
| hub | 15.999 | 28.737 + 3 spools 7.410 | -55.7 % | 36.147 |
| mount | 15.462 | 12.574 | +23.0 % | 12.574 |
| gripper | 69.2 | 117.7 (120.7 with inserts) | -41.2 % | 117.7 |

Control ee87183ac012 (rq85_finger): f0_seg0 1.055 against 1.666 g (-36.7 %), f0_tip 1.977
against 2.518 g (-21.5 %), f0_root 2.899 against 3.342 g (-13.3 %).

Benches, 20 random parameter sets per family that pass the bench constraints (seed 6100,
`scripts/mjcf_mass_errors.py`, `experiments/sim/2026-10-20-mjcf-masses/bench-mass-errors.csv`).
Error = model / compiled - 1 of the brick's total mass; compiled as `assemble._mass`
(density from `compiler/cad/base.DENSITY`); dxl_joint without the servo; tips: `f0_tip` and
`f0_tip_nail` of `build_mjcf` (the protocol's and the scoop scene's tip) and, separately, the
tips bench's own pad body (rho L W H / 2):

| Family | box: median | box: median abs | box: max abs | part masses: max abs | tips bench pad: median, max abs |
|---|---|---|---|---|---|
| vertebra | +0.092 | 0.103 | 0.237 | 0.008 | |
| fin_ray | -0.732 | 0.732 | 0.903 | 0.008 | |
| flexure | -0.197 | 0.217 | 0.474 | 0.008 | |
| log_spiral | -0.238 | 0.238 | 0.468 | 0.008 | |
| jamming_string | -0.782 | 0.782 | 0.892 | 0.008 | |
| dxl_joint (frame) | -0.692 | 0.692 | 0.772 | 0.000 | |
| rolling_contact | -0.372 | 0.372 | 0.476 | 0.002 | |
| pad_plain | +0.707 | 0.707 | 0.803 | 0.008 | +0.091, 0.154 |
| pad_scales | +0.588 | 0.588 | 0.783 | 0.008 | +0.030, 0.142 |
| pad_pocket | +0.796 | 0.796 | 0.806 | 0.008 | +0.150, 0.156 |
| pad_bristle | +0.223 | 0.223 | 0.648 | 0.008 | -0.059, 0.502 |
| tip_bistable | +0.569 | 0.569 | 0.589 | 0.008 | +0.205, 0.221 |
| tip_nail_scoop | +0.080 | 0.080 | 0.274 | 0.007 | -0.201, 0.290 |
| pad_microspine | +0.283 | 0.283 | 0.429 | 0.008 | -0.081, 0.240 |
| pad_tread | +0.363 | 0.363 | 0.486 | 0.008 | -0.024, 0.254 |
| pad_core | -0.053 | 0.084 | 0.173 | 0.008 | -0.302, 0.407 |

The remaining 0.8 % is the TPU 95A density: 1,220 kg/m3 in params.yaml (the benches and the
MJCF) against 1.21 g/cm3 in `compiler/cad/base.DENSITY` (the compiled `mass_g`). The vertebra
on the bench (taper 1.0, random sections) is +9 % rather than the fixture's -31 to -42 %: the
box error depends on the section and pitch, which is why no single correction factor would do.

## Protocol, before and after

`scripts/mjcf_mass_protocol.py`, S1 and I1, 5 poses, own g* per state, fresh compiles
(`experiments/sim/2026-10-20-mjcf-masses/protocol.json`):

| Design | mass | g* | F at g* (N) | b3 (N/mm) | S1 success | S1 coverage mean | S1 peak (N) | I1 success | I1 peak (N) |
|---|---|---|---|---|---|---|---|---|---|
| a460bbd39fbb | box | 0.5625 | 10.30 | 0.100 | 0 / 5 | 0.000 | 7.5 to 10.0 | 0 / 5 | 10.7 to 13.2 |
| a460bbd39fbb | compiled | 0.5469 | 10.05 | 0.100 | 0 / 5 | 0.000 | 8.8 to 10.1 | 0 / 5 | 10.4 to 11.3 |
| ee87183ac012 | box | 0.1406 | 10.51 | 0.193 | 5 / 5 | 0.968 | 17.2 to 19.0 | 0 / 5 | 28.7 to 29.8 |
| ee87183ac012 | compiled | 0.1406 | 10.41 | 0.193 | 5 / 5 | 0.972 | 16.9 to 18.9 | 0 / 5 | 28.9 to 30.0 |

No outcome changes. The fixture's force target drops one bisection step (0.5625 to 0.5469);
peaks move by at most 2.1 N (fixture S1 pose 0), coverage of the control by at most 0.03 per pose.

## First finger curl reference

`scripts/first_finger_sim_curl.py`, cfd08e0de7ef finger 0 with the compiled masses (no loops,
the strip spread), against the box masses on today's code and against the 2026-10-19 table:
curl within 1.0 deg on every row (model (a) step 10: 212.2 deg on 2026-10-19, 212.2 box today,
211.2 compiled), tendon force within 0.5 N (37.0, 37.1, 37.5 N), model (b) 0 N unchanged, (b)
15 N j0 20.9, 20.7, 20.8 deg. `experiments/calibration/first-finger-sim-curl.md` and `.csv` are
updated to the compiled masses with a note; the conclusions stand. The two helper numbers in that
file's "three curl numbers" table (`mjcf_smoke` on the fixture and `rollout.curl`) still run with
the box masses; on today's code they give 192.9 deg mean (241.0, 128.9, 168.3) and 188.7 deg,
against 210 and 191.3 in the file: that drift predates this branch (it is the same with
`--box-mass`) and is not corrected here.

## Effect on the stored archives

Stored elites re-scored with `body_mass` box and compiled in one process, nothing written
(`scripts/rescore_mass_elites.py`, `experiments/sim/2026-10-20-mjcf-masses/elite-rescore.csv`):

| Family | elites | fitness change mean (min, max) | max abs d2 change | cells changed |
|---|---|---|---|---|
| vertebra | 21 | -0.020 (-0.109, +0.029) | 28.8 deg | 6 |
| fin_ray | 30 | -0.057 (-0.329, +0.001) | 48.4 deg | 13 |
| flexure | 33 | -0.016 (-0.140, +0.049) | 3.3 deg | 0 |
| log_spiral | 15 | -0.018 (-0.298, +0.184) | 0.6 deg | 0 |
| jamming_string | 8 | -0.087 (-0.459, +0.001) | 10.3 deg | 1 |
| dxl_joint | 18 | -0.010 (-0.033, 0.000) | 6.5 deg | 0 |
| rolling_contact | 4 | -0.095 (-0.280, +0.003) | 25.5 deg | 2 |
| pad_plain | 8 | -0.001 (-0.008, +0.006) | 0.03 | 1 |
| pad_scales | 14 | +0.001 (-0.003, +0.008) | 0.25 | 7 |
| pad_pocket | 6 | -0.011 (-0.034, 0.000) | 0.02 | 0 |
| pad_bristle | 19 | -0.001 (-0.010, +0.006) | 11.7 | 9 |
| tip_bistable | 2 | -0.001 (-0.001, 0.000) | 0.03 | 0 |
| tip_nail_scoop | 20 | +0.000 (-0.004, +0.005) | 0.24 | 11 |
| pad_microspine | 21 | -0.000 (-0.009, +0.000) | 0.59 | 2 |
| pad_tread | 18 | -0.003 (-0.013, +0.001) | 1.70 | 12 |
| pad_core | 11 | -0.020 (-0.070, 0.000) | 0.04 | 2 |

Segments: d1 (the tip stiffness at q = 0) does not change; d2 (the curl with the finger
hanging under gravity) and the fitness do, mostly downward. Tips: the tips bench runs without
gravity, so the pad mass acts only through the dynamics of the drag, and still the patch area
moves by up to 16 % (pad_core) and 11 of 20 nail-scoop elites change cell: the tip descriptors
depend on the pad's inertia while it chatters.

Proposal: `body_mass: compiled` for the 6002 re-run of every segment and tip family (vertebra
and fin_ray need a re-run after the mass-model branch anyway). Not switched here; the decision
is the orchestrator's.

## Files

`biogripper/compiler/mjcf/{build_mjcf,scene,cli}.py`, `biogripper/sim/{backend,protocol,runner,bench}.py`,
`experiments/bricks/bench.yaml` (`body_mass: box`), `scripts/{mjcf_mass_protocol,mjcf_mass_errors,rescore_mass_elites}.py`,
`scripts/first_finger_sim_curl.py`, `experiments/calibration/first-finger-sim-curl.{md,csv}`,
`experiments/sim/2026-10-20-mjcf-masses/`, `tests/mjcf/test_part_masses.py`,
`tests/sim/test_part_masses_sim.py`.
