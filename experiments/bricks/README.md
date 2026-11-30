# Per-brick archives (plan Task 14b, decision D5)

Each segment, tip and wrist family is evaluated on its own bench before it is printed. A
MAP-Elites run over the brick's YAML parameter ranges fills an 8 x 8 grid over two behaviour
descriptors; three elites spread over that grid become the family's calibration coupons
(Task 18). After the fits the archives are re-run with the fitted `params.yaml` (seed 6002)
and the change is reported per family.

Numbers of every bench, descriptor range and fitness weight: `bench.yaml` (frozen in
`prereg-v1`). Code: `biogripper/sim/bench.py` (scenes, constraints, descriptors, fitness),
`biogripper/search/brick_qd.py` (archive, emitter, coupons, CLI).

```
uv run biogripper bricks qd <family> --evals 2000 --seed 6001 [--procs 16]
uv run biogripper bricks qd --all --evals 2000 --seed 6001 [--include-pending]
uv run biogripper bricks show <family>
```

## The benches

| Group | Families | Scene | d1 (8 bins) | d2 (8 bins) | Fitness |
|---|---|---|---|---|---|
| Segments | vertebra, fin_ray, flexure, log_spiral, jamming_string, dxl_joint, rolling_contact | `build_mjcf` of a one-finger design: iso50 mount and palm welded to the world, finger pointing down, petg root, taper 1.0, six segments of the family, pad_plain tip, spool (xl330_m288, 10 mm) and route at defaults; vertebra adds the default return strip with no rest curl (its joints are pins), the other families no antagonist; joint stiffness from the family's geometry law (params.yaml `joint_stiffness_law`; rolling_contact: the table value, its two cam hinges coupled so the tip compliance is taken over the free coordinates); a fixed 30 mm cylinder 1 mm off the ventral face of segment 0 and the root top | tip bending stiffness at rest, N/mm, log bins over 3e-5 to 3 (linear compliance J K^-1 J^T at q = 0; K = joint stiffness, plus the position gain for servo joints) | curl, degrees, 0 to 360: sum of the joint angles after a ramp to 60 % of the actuator limit (spool pull, or each servo's range) and a 1 s hold, cylinder off | 0.5 min(1, F / 31.2 N) + 0.3 conformity + 0.2 (1 - cost). F: normal force on the cylinder averaged over the whole 1 s grasp hold (version 9; the last 0.2 s before); 31.2 N = 0.6 x the bench spool's maximum pull. Conformity: fraction of the six segments touching the cylinder (> 0.01 N), averaged over the same window. Since version 9 (2026-11-09) elliptic friction cones, and every evaluation is the mean of 8 runs (curl and grasp) from qpos0 + N(0, 1e-9) seeded by the family and the parameters; d2 is the mean curl, d1 the unjittered rest stiffness, the sd over the 8 runs is `fitness_sd` (evals.csv, elite metrics) |
| Tips | pad_plain, pad_scales, pad_pocket, pad_bristle, tip_bistable, pad_miura (retired 2026-11-14, `docs/decisions/2026-11-14-retire-waterbomb-miura.md`) | written in `bench.py` (`build_mjcf`'s tip is one box with four contact points at most): a carriage dragged 50 mm distal-first, a slide pressed down at 5 N, the pad on a pitch hinge at its dorsal centre with the params.yaml vertebra tpu95a joint stiffness; rigid sphere cells on a 2 mm grid from the template geometry; pad_friction from params.yaml; elliptic friction cones; gravity off. Two runs: a plane, and a textured plane (1 mm ridges on a 4 mm grid) | contact patch area on the plane, mm^2, 0 to 256: 2 mm grid cells carrying > 0.01 N, averaged over the steps in contact after 40 % of the drag | lateral-to-normal force ratio on the textured plane, 0.4 to 2.0: ratio of the lateral and normal impulses over the same window (the plane ratio, which equals pad_friction, is a metric) | 0.7 fraction of the patch cells above 0.5 x the mean cell force (plane) + 0.3 (1 - cost); the 0.5 N count is a metric |
| Tips: scoop | tip_nail_scoop (plus the tips row above) | the tip as `build_mjcf` builds it (pad box, wedge mesh, one-way hinge), in the coupon's pinch pose leaning 35 deg toward the closing direction, pushed 14 mm along the table at 1 N into the M1 cloth of `sim/tasks.py` (its leading 20 mm a hinged flap with a round 1 mm edge), then lifted 10 mm | as the tips | as the tips | 0.35 cells + 0.35 lift fraction (rise of the flap's front after the lift / 10 mm) + 0.3 (1 - cost) |
| Tips: microspine | pad_microspine (bench.yaml version 4) | as the tips, with one contact cell per spine at its tip (sphere r 0.4 mm, `protrusion_mm` under the face, leaning `rake_deg` toward proximal) on its own root hinge (blade bending E t b^3 / (4 hp), E of TPU 95A), the face as 2 mm cells that touch only when the spines lie flat; every run also proximal-first (surface features run into the throats), and the textured pair again with the pad welded to the slide | as the tips (plane, distal-first) | lateral-to-normal on the textured plane proximal-first; anisotropies (proximal-first / distal-first) on the plane, the ridge grid and the ridge grid with the pad welded (`anisotropy_spines`) are metrics | as the tips |
| Tips: tread | pad_tread (bench.yaml version 5) | as the tips, the face on 1 mm cells sampled with the template's `on_land` (3 x 3 points each): land cells on the face, groove cells `relief_mm` above it where the grooves are at least 1 mm wide (narrower grooves stay on the face); friction `pad_friction.pad_tread` x `pad_tread_friction_multiplier.<pattern>`; plus a ridge pair: distal-first over the ridges across the stroke only, then along it only (pitch hinge free) | as the tips, each contact cell weighted by its land fraction (the land area in contact) | as the tips; the pair's ratios, `anisotropy_tread` (across / along) and the carriage travel (a stall when the lands lock on the ridges) are metrics | as the tips |
| Tips: core | pad_core (bench.yaml version 5) | as the tips, each 2 mm cell on a normal slide carrying its share of the core's stiffness from the profile (members as clamped beams, E of TPU 95A x params.yaml `pad_core_stiffness_law.factor`; end blocks over their columns, inner members spread over the core span; a Winkler bed, the skin not bending over the pad) | as the tips | as the tips; core stiffness, end-block share, post buckling load and cell travel are metrics | as the tips |
| Tips: Miura | pad_miura (added under version 5, 2026-10-21; retired 2026-11-14) | as the tips with the face as a flat box (`tips.miura.model: box`; `panels`, off, puts the cells on panel rows chained by crease hinges, stiffness params.yaml `pad_miura_hinge_law`); friction `pad_friction.pad_miura` (0.6, pad_plain's value, `source: default`); cost from stand-in volumes until the template exists, no quick DfM. Plus the media runs of `sim/bench_media.py`: pick (two tips on a parallel jaw at 10 N each, the flat cloth square, the folded one at four fold phases and the M3 sponge, lifted 60 mm) and wipe hold (the tip pressed at 5 N on the folded wiping cloth on the 63 mm pipe and in the 24 cm bowl, dragged 30 mm) | as the tips | as the tips | as the tips; `pick` (mean weight share carried) and `hold` (mean cloth travel / tip travel) are metrics, in the fitness (0.35 cells + 0.175 pick + 0.175 hold + 0.3 (1 - cost)) only with `tips.options.media_fitness` (off) |
| Tips: variants | pad_bristle `rake_deg`, tip_bistable `frame` (2026-10-21) | pad_bristle: also the rake pair (each bristle on a root hinge, round TPU cantilever 3 E I / h, leaning `rake_deg` proximal; pad welded; both ways on the plane and the ridge grid). tip_bistable framed: end-block cells at `segment_friction` of the frame material, the leaf's rest stop hard | as the tips | as the tips | as the tips; `anisotropy_bristle_*` and `bistable_*` (snaps, flag "does not snap" for an unframed TPU leaf, cycle counts) are metrics; absent parameters (rake 0, frame none) leave every earlier result unchanged |
| Wrists | wrist, dxl_wrist | `build_mjcf` of iso50 + wrist + palm + a minimal finger, tool axis horizontal, 300 g payload and 5 N downward load at the TCP 100 mm past the hub seat | lateral compliance at the TCP, mm/N, log bins over 0.1 to 1000 (linear at q = 0) | bend reached against payload and load at full actuator effort, degrees, 0 to 180 (0 when the wrist sags) | 0.7 margin + 0.3 (1 - cost). Margin = min(1, available / needed moment): needed, the largest joint torque that holds the loaded wrist straight; available, the stall torque (dxl_wrist) or the tendon pull limit of the drive (stall torque / drum radius, hardware/servos.yaml; the wrist's own `servo` on its drum, `WristCAD.drive`, since 2026-10-21; the servo is searched since 2026-10-23) times the moment arm of the template's tendon holes |
| Wrists: passive | wrist_cross_flexure, wrist_waterbomb (retired 2026-11-14) | as the wrists (no actuator); the waterbomb carries the axial slide `w_axial` | as the wrists | bend under the load, degrees, 0 to 180 (deflection after 1.5 s, capped by the stops) | 0.7 margin + 0.3 (1 - cost); margin = min(1, tilt stiffness x stop angle / holding torque). The waterbomb's force against compression (plateau force, band) is a metric |
| Wrists: buckle ring | wrist_buckle_ring (version 4) | as the passive wrists; each tilt hinge is the two-branch law of params.yaml `joint_stiffness_law.wrist_buckle_ring` (stiff `WristBuckleRingCAD.buckle_model` estimate up to the buckling moment, then `post_buckle_ratio` x that) | as the wrists | as the passive wrists | as the passive wrists, the margin reading the spring moment at the stop from the model (the knee counts). Metrics: buckling moment and angle, whether the D5 load buckles the ring, the static bend under it, the measured moment-angle curve of `w_j0` and its knee |

Stiffness laws, joint ranges and the reasons for every bench choice:
`docs/decisions/2026-10-14-brick-benches.md`. The curl axis uses each family's range: the
wedge (vertebra), `range_deg` (dxl_joint), or the template's geometric stop (flexure: the
hinge gap closes). fin_ray, log_spiral and jamming_string
have no range parameter and no stop in their templates: 30 deg per joint, so their curl axis
collapses toward 180 deg wherever the tendon saturates the joints.

Print cost: grams of the bench part(s) = CAD volume x density (params.yaml) x fill (0.35 +
0.65 infill_pct / 100, the validator's rule; infill_pct is the genome's explicit value, else
the material profile's, TPU 95A 8 %, since 2026-10-20: docs/decisions/2026-10-20-default-infill.md;
the archives on disk were run with 15 % for every material), normalised by the heaviest corner of the
parameter box (continuous parameters at their maximum, infill 100 %, every enum combination).
The slicer is not called per candidate (`cost.mode: volume`).

## Constraints

An invalid candidate counts against the budget and is logged in `evals.csv` with its reason:
`check_params`; the validator on the bench design, kept to the brick under test (printability
contract, build volume, the template's `brick_geometry` check; the status check is dropped so
templates and pending drawings can be benched); the quick DfM proxy on the CAD part(s): 5th
percentile wall thickness (100 ray samples) under the material's `min_wall_mm` less 0.02 mm,
or an overhang fraction over 0.25 at the brick's print orientation.

## The search

Design variables are the brick YAML parameters (ranges scaled to [0, 1]; integer ranges
rounded; enums as the rounded index; single-valued enums fixed; the keys of bench.yaml
`search.frozen` held at the YAML default: pad_plain `infill_pct` and `skin`, which change only
the mass on the tips bench). The first 200 evaluations are
uniform random; then each candidate is a uniformly chosen elite plus Gaussian noise of 0.1 of
each range. Batches of 32 candidates are generated from the archive as it stood after the
previous batch, so a seed gives the same archive with any number of processes. Repeated
parameter vectors reuse their result (flag `cached` in `evals.csv`) and still count.

## Calibration coupons

`pick_calibration_elites(archive, k=3)`: the best elite, then greedy farthest-point in
descriptor space (bin coordinates) among the elites whose fitness is at least 0.7 of the
best. They are the `calibration_elites` of `elites.yaml` and the red circles on `heatmap.png`.

## Files per family

`<family>/archive.parquet` (one row per elite), `<family>/elites.yaml` (run summary,
calibration elites, every elite with parameters, descriptors, fitness and metrics),
`<family>/evals.csv` (every evaluation), `<family>/heatmap.png`. Restricted families
(`restricted: true`) write to `assets/restricted/out/bricks/<family>/` only (git-ignored);
their heat maps stay off Slack and figures. `bricks show <family>` prints a run's summary.

## Archives (seed 6001)

Retired bricks (2026-11-14, status `unavailable`, no biological source; `docs/decisions/2026-11-14-retire-waterbomb-miura.md`):
`wrist_waterbomb` (archive kept in `wrist_waterbomb/`, row marked below) and `pad_miura` (no
archive of its own; the smoke runs `_candidates/pad_miura-smoke-300*` are kept). Their files and
results stay; `bricks qd --all` skips them (`brick_qd.qd_families` reads the status), the coupon
build skips their calibration elites, and they enter no library freeze.

From each family's `elites.yaml` (table refreshed 2026-11-09; the comment on each row names the last run).
Coverage is elites / 64 cells; QD score the
sum of the elite fitnesses. `rolling_contact`, `pad_microspine` and `wrist_buckle_ring` were run
on 2026-10-20 with bench.yaml version 4 (decision
`docs/decisions/2026-10-20-rolling-microspine-buckle-benches.md`), `pad_tread` and `pad_core`
on 2026-10-20 with version 5 (decision `docs/decisions/2026-10-20-tread-core-benches.md`);
pad_plain's archive stands under version 5 (its frozen keys are the defaults the bench
assumed); wall times are on the process count shown.

| Family | Group | Evals | Invalid | Elites | Coverage | QD score | Best | Seed | Processes | Wall s |
|---|---|---|---|---|---|---|---|---|---|---|
| dxl_joint | segments | 2000 | 338 | 19 | 0.297 | 12.72 | 0.796 | 6001 | 16 | 94.6 |   <!-- re-run 2026-11-09 under bench.yaml version 9 (docs/decisions/2026-11-09-bench-v9-segments.md) -->
| fin_ray | segments | 2000 | 0 | 28 | 0.438 | 18.80 | 0.721 | 6001 | 16 | 69.9 |   <!-- re-run 2026-11-09 under bench.yaml version 9 (docs/decisions/2026-11-09-bench-v9-segments.md) -->
| flexure | segments | 2000 | 544 | 32 | 0.500 | 13.94 | 0.705 | 6001 | 16 | 45.0 |   <!-- re-run 2026-11-09 under bench.yaml version 9 (docs/decisions/2026-11-09-bench-v9-segments.md) -->
| jamming_string | segments | 2000 | 0 | 8 | 0.125 | 3.51 | 0.506 | 6001 | 16 | 60.1 |   <!-- re-run 2026-11-09 under bench.yaml version 9 (docs/decisions/2026-11-09-bench-v9-segments.md) -->
| log_spiral | segments | 2000 | 688 | 12 | 0.188 | 5.91 | 0.642 | 6001 | 16 | 142.7 |   <!-- re-run 2026-11-09 under bench.yaml version 9 (docs/decisions/2026-11-09-bench-v9-segments.md) -->
| rolling_contact | segments | 2000 | 302 | 4 | 0.062 | 3.40 | 0.966 | 6001 | 16 | 273.4 |   <!-- re-run 2026-11-09 under bench.yaml version 9 (docs/decisions/2026-11-09-bench-v9-segments.md) -->
| vertebra | segments | 2000 | 297 | 22 | 0.344 | 14.72 | 0.890 | 6001 | 16 | 64.4 |   <!-- re-run 2026-11-09 under bench.yaml version 9 (docs/decisions/2026-11-09-bench-v9-segments.md) -->
| pad_bristle | tips | 2000 | 694 | 21 | 0.328 | 14.78 | 0.841 | 6001 | 11 | 1608.2 |   <!-- re-run 2026-10-23 under bench.yaml version 6 (docs/decisions/2026-10-23-bench-v6-tips.md) -->
| pad_core | tips | 2000 | 0 | 48 | 0.750 | 29.08 | 0.800 | 6001 | 11 | 144.5 |   <!-- re-run 2026-10-23 under bench.yaml version 6 (docs/decisions/2026-10-23-bench-v6-tips.md) -->
| pad_microspine | tips | 2000 | 181 | 20 | 0.312 | 18.09 | 0.920 | 6001 | 11 | 197.0 |   <!-- re-run 2026-10-23 under bench.yaml version 6 (docs/decisions/2026-10-23-bench-v6-tips.md) -->
| pad_plain | tips | 2000 | 0 | 7 | 0.109 | 5.79 | 0.907 | 6001 | 11 | 45.1 |   <!-- re-run 2026-11-04 with the pad material frozen, bench.yaml version 8 (docs/decisions/2026-11-04-pad-material-frozen.md) -->
| pad_pocket | tips | 2000 | 0 | 6 | 0.094 | 4.64 | 0.821 | 6001 | 11 | 34.5 |   <!-- re-run 2026-11-04 with the pad material frozen, bench.yaml version 8 (docs/decisions/2026-11-04-pad-material-frozen.md) -->
| pad_scales | tips | 2000 | 567 | 13 | 0.203 | 8.23 | 0.867 | 6001 | 11 | 38.0 |   <!-- re-run 2026-11-04 with the pad material frozen, bench.yaml version 8 (docs/decisions/2026-11-04-pad-material-frozen.md) -->
| pad_tread | tips | 2000 | 26 | 17 | 0.266 | 14.55 | 0.879 | 6001 | 11 | 415.1 |   <!-- re-run 2026-10-23 under bench.yaml version 6 (docs/decisions/2026-10-23-bench-v6-tips.md) -->
| tip_bistable | tips | 2000 | 203 | 2 | 0.031 | 1.52 | 0.762 | 6001 | 11 | 7.2 |   <!-- re-run 2026-10-23 under bench.yaml version 6 (docs/decisions/2026-10-23-bench-v6-tips.md) -->
| tip_nail_scoop | tips | 2000 | 285 | 18 | 0.281 | 13.31 | 0.905 | 6001 | 11 | 107.7 |   <!-- re-run 2026-10-23 under bench.yaml version 6 (docs/decisions/2026-10-23-bench-v6-tips.md) -->
| tip_corner_scraper | tips | 2000 | 114 | 12 | 0.188 | 7.34 | 0.740 | 6001 | 16 | 232.2 |   <!-- first run 2026-10-26 at bench.yaml version 7 (docs/decisions/2026-10-26-tip-corner-scraper-bench.md) -->
| dxl_wrist | wrists | 2000 | 0 | 7 | 0.109 | 6.19 | 0.935 | 6001 | 16 | 57.0 |   <!-- re-run 2026-11-05 after the infill rule, the mass model and the root box (docs/decisions/2026-11-05-stale-archive-reruns-2.md) -->
| wrist | wrists | 2000 | 174 | 5 | 0.078 | 4.30 | 0.902 | 6001 | 16 | 73.3 |   <!-- re-run 2026-11-05 after the root box (docs/decisions/2026-11-05-stale-archive-reruns-2.md) -->
| wrist_buckle_ring | wrists | 2000 | 85 | 9 | 0.141 | 5.71 | 0.898 | 6001 | 16 | 182.2 |   <!-- re-run 2026-11-05 after the infill rule, the mass model and the root box (docs/decisions/2026-11-05-stale-archive-reruns-2.md) -->
| wrist_cross_flexure | wrists | 2000 | 274 | 15 | 0.234 | 8.84 | 0.950 | 6001 | 16 | 68.6 |   <!-- re-run 2026-11-05 after the infill rule, the mass model and the root box (docs/decisions/2026-11-05-stale-archive-reruns-2.md) -->
| wrist_waterbomb (retired) | wrists | 2000 | 644 | 6 | 0.094 | 3.44 | 0.869 | 6001 | 16 | 105.1 |   <!-- RETIRED 2026-11-14, status unavailable, docs/decisions/2026-11-14-retire-waterbomb-miura.md; re-run 2026-11-05 after the infill rule, the mass model and the root box (docs/decisions/2026-11-05-stale-archive-reruns-2.md) -->
