# 2026-10-26: `tip_corner_scraper` in the MJCF and on the tips bench (bench.yaml version 7)

The sim-engineer (Opus) did this on the orchestrator's dispatch of 2026-10-26, as the plan Task 14b
follow-up of `docs/decisions/2026-10-26-tip-corner-scraper.md` ("What remains", item 1), in the
way `tip_nail_scoop` entered bench version 3 (`docs/decisions/2026-10-14-batch1-brick-benches.md`).
CPU only (MuJoCo 3.15.0), no Qwen, no GPU. No other brick's geometry, template or bench result
changed. The numbers freeze with bench.yaml at `prereg-v1`; Francis can change any of this.

## 1. MJCF (`biogripper/compiler/mjcf/build_mjcf.py`)

- `_Builder.corner_tip`: body `f{i}_tip` welded to the last segment as every tip (the pin2
  attachment), site `f{i}_tip` on the edge (the tendon and strip sites stay on the last segment as
  for every tip). Two convex meshes of `TipCornerScraperCAD.profile()` extruded over
  `lip_width_mm` (the tip's own width, not the segment's), on the last segment's section:
  `f{i}_tip_lip_geom` (edge plane to s_b: nose and flanks) and `f{i}_tip_geom` (the body behind
  it: shoulder and pin block). `corner_meshes` cuts the profile at x_b = L/2 - s_b.
- Both polygons are convex except where the pin block steps up: on the 10 mm bench section, 77 of
  3,000 random combinations, all with `length_mm` under 13.4. MuJoCo collides the hull there.
  Against a plane or a flat tile the hull's support equals the profile's, so the seat in a corner
  and the body-to-wall gap are those of `corner_gap` (section 3 shows the run reproduces it).
- Friction: new key `pad_friction.tip_corner_scraper: 0.6, source: default` (TPU 95A as pad_plain;
  it was the 0.8 code fallback). A PETG tip takes `segment_friction.petg` (0.4), as the PETG nail of
  `tip_nail_scoop` (`CalibParams.pad_friction`). The params.yaml note says the corner_wipe coupon
  fits it once that coupon records the drag force (its `fits:` is none today).
- Mass: material density times `_fill`, or with `part_masses` the compiled part's mass split
  between the meshes by profile area.
- The brick YAML's `mjcf:` line, parameter-free, as its comment announced:
  `{geom: box}` became `{geom: mesh, lip: mesh}`.
- Fixture `tests/fixtures/corner_scraper_finger.json` with `--scene ur5e`: nq 26, nu 7 (as with
  the box), 300 steps without warnings.

## 2. Bench (`biogripper/sim/bench.py`, `experiments/bricks/bench.yaml` version 7)

- Plane and textured runs as every tip. The cells (`_pad_cells`) come from the profile's lower
  half on the 2 mm grid over `length_mm` x `lip_width_mm`: recess H/2 - h(s) at each cell's
  proximal edge, 0 on the pin block's flat. Stall cap and pitch hold-off of version 6 apply.
  These runs are not pitch-locked: the brick does not declare `pitch_holdoff: exempt`.
- Corner run (`tips.corner`; `corner_model`, `_corner`, `_corner_ladder`). Task S4's inside corner:
  two box tiles at +-45 deg about a vertical bisector, the corner line along the drag, friction
  `media.surface_friction` (0.6), which is what the task set gives the S4 tiles. The tip is built by
  `corner_tip` on the 10 mm bench section. A free slide across the corner lets the corner seat it.
  It is pressed with the 5 N of the tips bench down the bisector and dragged 50 mm along the corner
  line (300 press and 1,000 drag steps, scored after 40 % of the drag). The run is repeated at
  tilts of 0, 5 and 10 deg about the corner line. 10 deg is `CORNER_TILT_DEG`, the pose error the
  shoulder is drawn for.
- Pitch-locked: yes. The tip is welded to the holder at the set tilt. The finger's flexion axis is
  the edge, which here is the corner line, so drag friction along it puts no moment on that
  hinge. The finger is stiff across it. Tilt is set by the ladder, not by a hinge.
- Cloth: the strips stand in for the folded cloth over the edge. They sit every 0.5 mm of arc
  length on both flanks, from the edge to 1 mm behind the full section, and run across the width.
  Each strip is a capsule (r 0.2 mm) on a normal slide. Together they form a Winkler layer of 2 x
  `tasks.CLOTH_LAYER_TH_M` = 1.4 mm at `media.pad_young_pa` (200 kPa, the task set's compliant
  pad), with friction `media.cloth_friction`. The rigid meshes meet the walls only when a strip is
  fully compressed.
- Score per step: the corner-row cover of each wall. This is the arc length of the loaded strips
  whose contact lies within 20 mm of the corner line (the coupon's corner row), projected on the
  wall and divided by 20 mm. The two walls are averaged. A strip counts as loaded above 0.01 N per
  4 mm^2, the plane run's patch threshold.
- Body touch: a step whose body gap is under 1.0 mm counts zero. The body gap is the least distance
  of the body mesh to a wall minus the lip's distance to the same wall (`mj_geomDistance`), which
  is the decision entry's gap model with its 1.0 mm floor. The term is the mean over the drag,
  then over the ladder (`corner_row_fraction`).
- Metrics per tilt (`corner_*_<t>deg`): cover with and without the penalty, touch fraction, least
  body gap, lip-to-wall distance, rigid body force, `reach_mm` (the loaded strip nearest the
  corner line), drag ratio, wall normal force, carriage travel and stall. Ladder-wide:
  `corner_body_touch` and `corner_stalled`. A corner stall is a metric only. d2 keeps the
  textured-run stall of version 6.
- Fitness: `fitness_by_family.tip_corner_scraper: {cells: 0.35, corner: 0.35, cost: 0.3}`, the
  pattern of `tip_nail_scoop`'s scoop. Cost: the normalised print cost of every tip (heaviest
  corner 8.71 g).
- Descriptors: the tips group's two as they stand (D5). For a wedge, d1 (the plane patch, 16 to
  171 mm^2 over the elites) and d2 (the textured ratio, 0.40 to 0.87) both compute, so no
  substitute was needed.
- Thread bound: `bricks qd` runs under `docs/decisions/2026-10-23-brick-qd-thread-bound.md`
  (16 processes, 1 thread each).

Identity of the earlier families: pad_plain at seed 6001 with 2,000 evaluations on this branch
(scratchpad run) gives `evals.csv`, without the `ms` column, equal row for row to the committed
version-6 archive. `elites` and `calibration_elites` are also equal apart from `ms`. The code
paths of the other families only gain a branch they never take, plus `+ 0.0` in the fitness. The
nine version-6 archives stand and keep `bench_version: 6`.

## 3. The run against the gap model

At the bench section the run's body gap equals `corner_gap` (tests, 0.05 mm tolerance):

| Tip | 0 deg | 5 deg | 10 deg | corner term (0 / 5 / 10 deg) |
|---|---|---|---|---|
| defaults (40 deg, 1.2 mm, 0.6 mm) | 2.00 | 1.61 | 1.21 | 0.198 / 0.211 / 0.226 |
| csc_tpu_sharp (20 deg, 0.8, 0.4) | 2.00 | 1.73 | 1.46 | 0.135 / 0.130 / 0.152 |
| csc_tpu_blunt (60 deg, 2.0, 1.0) | 1.96 | 1.30 | 0.65 | 0.326 / 0.331 / 0.000 (touch) |

At 5 N with the 1.4 mm cloth, the default lip leaves 0.36 mm of cloth under the nose, and the walls
carry 6.9 N in total, which is sqrt(2) x 5 N within 3 %.

## 4. Archive (`experiments/bricks/tip_corner_scraper/`, seed 6001, 2,000 evaluations)

| Coverage | Elites | Best | QD score | Invalid | Wall s (16 proc) | ms per eval, single |
|---|---|---|---|---|---|---|
| 0.188 | 12 of 64 | 0.740 | 7.34 | 114 | 232 | 1,656 |

- All 114 invalid evaluations fail `check()` with "the body stands ... mm off the corner wall",
  either a short tip on the stepped block or a wide, thick lip. None is a cache hit.
- Best elite, cell (0,0): `length_mm` 22.45, `lip_width_mm` 8.0, `lip_mm` 3.0, `wedge_deg` 49,
  `lip_radius_mm` 1.16, PETG. Its terms: cells 1.00, corner 0.361, cost 0.122 (1.06 g). Body gap
  1.02 mm at 10 deg; reach 0.54 mm.
- 9 of the 12 elites sit on a parameter stop. The best sits on two: `lip_width_mm` at its minimum
  and `lip_mm` at its maximum. Four elites sit at `length_mm` 30 and four at `lip_width_mm` 8.
  The search pushes toward narrow lips (more pressure on the cloth at the same 5 N) and thick lands
  beyond the template's ranges.
- Wedge angle: 11 of 12 elites are at 47 to 50 deg, where the body gap at 10 deg tilt is 1.00 to
  1.07 mm. A wider wedge presses a wider band of the corner row. The touch penalty at the top of
  the ladder stops it. The one 60 deg elite, (3,1), touches at 10 deg (gap 0.59 mm).
- Material: 6 PETG and 6 TPU 95A elites, and the best is PETG. In the corner run the pair friction
  is the wall's 0.6 for both (MuJoCo takes the larger), and the lip is rigid in both. So the
  material acts only through the plane run's friction (PETG 0.4 against 0.6, so less pitching
  moment) and through print cost.
- What separates the elites: the cells term of the plane run. It is 0 when the pad rides the
  20 deg pitch stop and 0.79 to 1.00 off it, where the block's flat is long enough under the hinge.
  On the stop are all four coupon variants (18 mm), the two elites under 18 mm, and some longer
  TPU 95A tips in the 32-point survey (21 and 24 mm). The corner term spans 0.244 to
  0.367 over the elites. Fitness differences between elites therefore come mostly from tip length
  and material on the plane, and only second from the corner geometry.

## 5. Coupons: the cad-engineer's variants against the archive

Bench results of the four scraper variants of `coupons.yaml coupons.tip_corner_scraper`, and of the
three `calibration_elites`. The ratio is to the best (0.740); the gap is at 10 deg.

| Variant | Cell | Fitness (ratio) | Cells | Corner | Reach mm | Gap mm | Touch | Cost | Elite in that cell |
|---|---|---|---|---|---|---|---|---|---|
| csc_tpu_default | (1,2) | 0.320 (0.43) | 0.00 | 0.212 | 0.50 | 1.21 | no | 0.181 | 0.339 |
| csc_tpu_sharp | (1,2) | 0.296 (0.40) | 0.00 | 0.139 | 0.43 | 1.46 | no | 0.175 | 0.339 |
| csc_tpu_blunt (held out) | (1,1) | 0.320 (0.43) | 0.00 | 0.219 | 0.66 | 0.65 | yes | 0.190 | 0.680 |
| csc_petg_default | (1,0) | 0.327 (0.44) | 0.00 | 0.212 | 0.50 | 1.21 | no | 0.158 | 0.720 |
| elite (0,0): 22.45 / 8.0 / 3.0 / 49 deg / 1.16, PETG | (0,0) | 0.740 (1.00) | 1.00 | 0.361 | 0.54 | 1.02 | no | 0.122 | itself |
| elite (2,1): 30.0 / 12.23 / 2.35 / 50 deg / 0.43, TPU | (2,1) | 0.615 (0.83) | 0.81 | 0.303 | 0.58 | 1.01 | no | 0.247 | itself |
| elite (5,0): 30.0 / 18.5 / 2.56 / 47 deg / 1.29, PETG | (5,0) | 0.593 (0.80) | 0.84 | 0.270 | 1.15 | 1.06 | no | 0.320 | itself |

(Elite parameters are `length_mm` / `lip_width_mm` / `lip_mm` / `wedge_deg` / `lip_radius_mm`;
reach at 0 deg.) All four variants sit under the 0.7 coupon threshold. Their corner terms
(0.139 to 0.219) are below every calibration elite's (0.270 to 0.361). The bench predicts that
csc_tpu_blunt touches the body at a 10 deg tilt.

Recommendation, for the cad-engineer and the orchestrator; neither `coupons.yaml` nor the plates
were edited. The v6 coupon rule (`docs/decisions/2026-10-23-bench-v6-tips.md`) makes a family's
coupons its archive `calibration_elites`. This coupon is a fixed comparison against pad_plain
(`fits: none`) that serves as the brick's promotion evidence, so I recommend a partial replacement:

- csc_tpu_sharp and csc_petg_default become elites (0,0) and (2,1). These are the bench's best,
  PETG, and its best TPU 95A coupon elite, and they test the bench's prediction that a 47 to 50 deg
  wedge with a thick land clears more of the corner row than the 40 deg default.
- Keep csc_tpu_default (the drawn defaults the evidence names), csc_tpu_blunt as held out (the one
  variant whose body touch the gap model predicts at 10 deg), and csc_ref_pad_plain.
- Leave out elite (5,0): it has the lowest corner term of the three and sits on the 30 mm length
  stop.

That keeps 2 of the 3 calibration elites, which departs from the rule by one. Points to weigh:
the elites were picked mostly on the plane run's cells term (section 4); (0,0) sits on two range
stops; and the bench's cloth layer is an assumption (section 6, point 1).

## 6. What remains

1. The cloth layer (1.4 mm, 200 kPa) is an assumption. The corner term and the 47 to 50 deg optimum
   move with it, and with `min_gap_mm` and the 10 deg ladder top. The coupon's inspection (the
   folded cloth's thickness, free and under 20 N) is the first number to put in.
2. The jig's corner or grout radius is not modelled. The walls meet in a sharp line, and
   `reach_mm` is reported but not scored (decision entry, open point 4).
3. The lip is rigid. A TPU 95A and a PETG lip differ only by plane friction and cost, and the
   0.09 mm TPU lip compression of the decision entry is not in the run.
4. Weights. With `{cells: 0.35, corner: 0.35, cost: 0.3}` the plane run ranks the archive more than
   the corner run does. If the archive should be ranked on the corner function (for example cells
   0.1, corner 0.6), that is a bench.yaml change before `prereg-v1`, decided by the orchestrator.
   It is not made here.
5. The S2 bowl-rim band, the coupon's second target, has no bench run.
6. `pad_friction.tip_corner_scraper` waits for a drag-force record in the corner_wipe coupon.
7. Range stops: `lip_width_mm` 8 and `lip_mm` 3.0 bind. Widening the ranges is a template matter
   (cad-engineer).

## 7. Tests and files

`tests/sim/test_bench_corner_scraper.py` (11 tests) covers:
- the fixture with the UR5e (nq 26, nu 7, no warnings);
- two convex meshes per tip, sized to `length_mm` x `lip_width_mm` within 0.3 mm, and lip plus body
  equal to the profile's area;
- friction by material;
- the run's body gap against `corner_gap` at 0 and 10 deg and for the 60 deg wedge;
- the default tip loading corner-row cells, with reach under 2 mm and the walls carrying sqrt(2) x
  5 N;
- the 60 deg wedge penalised at 10 deg;
- the fitness rule, bench version 7 and the committed archive.

Version pins in `test_bench_tread_core`, `test_bench_tips_options` and `test_bench_batch04` accept
7, since those families are unchanged, and `test_bench.py`'s family set gains the brick.

Figure: `docs/decisions/fig/2026-10-26-tip-corner-scraper-bench.png` shows the heat map, plus the
corner-run section of elite (0,0) at 0 and 10 deg mid-drag. The section is drawn from the MuJoCo
state with matplotlib, because this host's CPU has no offscreen GL (OSMesa absent) and EGL would
use the GPU.
