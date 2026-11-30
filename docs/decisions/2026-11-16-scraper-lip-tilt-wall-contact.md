# 2026-11-16: the corner scraper lip's body-wall contact at the 10 deg tilt

Brick: `tip_corner_scraper` with `form: tooth`. The sim-engineer (Opus) did this analysis on the
orchestrator's dispatch of 2026-11-16 (about 09:00, done 09:25), after `2026-11-16-scraper-lip-hinge-sim.md`.
CPU MuJoCo only, no Qwen, nothing printed. No change to the template, `grammar/bricks/` or
`experiments/bricks/bench.yaml`. One code change: a latent bug in this morning's `_corner`, fixed
with a test (section "Bug fixed"). It does not move any archive number. Francis can change any of
this.

## Question

This morning's re-run reported that 12 of the 14 elites touch a wall with the tip body at the
10 deg rung of the corner ladder, which scores that rung zero. The wedge archive had 1 of 12. The
question is whether this is (a) an artefact of the bench or the new MJCF split, or (b) a property
of the lip, and how it compares with the wedge at the same parameters.

## Answer

(b). The bench and the MJCF reproduce the template's own gap model. Two different properties of
the lip cause the touches, and in 11 of the 12 touching elites the wedge at the same parameters
also touches:

1. **Wide wedges, in any material.** At 50 deg and above the outline leaves less than 1.0 mm at
   +10 deg even as a rigid wedge (0.60 to 0.64 mm at 60 deg, 0.88 to 0.99 mm at 50 to 54 deg). That
   is the 2026-10-26 bench's finding for `csc_tpu_blunt` (0.65 mm). The six PETG elites are all at
   60 deg, and their necks turn only 0.3 to 1.5 deg.
2. **The TPU stop.** The 5 N press puts every TPU elite and the default lip on its stop
   (3.8 to 7.8 deg; `neck_on_stop_fraction` 1.0). The crown, with its shoulder band, turns toward
   the stop-side wall by that angle. That takes 0.43 to 0.77 mm off the +10 deg gap: 1.21 to
   0.44 mm at the defaults, 0.98 to 0.46 mm for e3. The cad-engineer predicted this on 2026-11-14:
   the tilt tolerance on the stop is 4.0 deg, against 11 deg unbent (item 5 of "What the sim
   needs").

The hinge alone accounts for 1 of the 12 touching elites: [4,1] (TPU, 48 deg), with 1.05 mm locked
and 0.45 mm on its stop. The jump from 1 of 12 to 12 of 14 comes mostly from where the search went:

- 11 of the 12 wedge elites sat 0.00 to 0.07 mm above the floor at 47 to 50 deg.
- With the hinge, any neck rotation over about 0.3 deg costs those designs the 10 deg rung.
- In the sweep, the best lip that clears the 10 deg rung and the best lip that does not score the
  same (0.701 and 0.698). Wider wedges win back at 0 and 5 deg what they lose at 10 deg.

## Artefact checks

| Suspect | Test | Result |
|---|---|---|
| band/body meshes, hinge position | run's least gap against `TipCornerScraperCAD.corner_gap(p, tilt, measured neck angle)`, 15 designs x 5 tilts x 4 cloth variants (300 runs) | max difference 0.030 mm |
| mesh split itself | lip with the neck locked at 0 against the wedge (no `form`), same parameters | within 0.01 mm at every tilt, all 15 designs |
| "the body leans in" | holder pitch-locked; neck locked at the stop against the free hinge | for every TPU elite on its stop and the default, locked-at-stop gives the free hinge's gap to 0.002 mm: the crown sits on the stop, the body does not move |
| physical body contact | normal force on body and band meshes in every scored step of all 375 runs | 0.000 N; the wall load (6.7 to 7.1 N with cloth) goes through the lip and its strips. "Body touch" means the gap is under the 1.0 mm floor (`min_gap_mm`, cloth squeezed under 20 N). No mesh hits the wall |
| which part is closest | body mesh and shoulder band measured apart | the band (the crown's shoulder, x_b to x_k) in all 15 designs at +10 deg. The body behind the keyhole is also under 1.0 mm for every TPU lip on its stop (0.54 to 0.60 mm) and over 1.0 mm for the PETG 60 deg elites (0.88 to 1.05 mm). The wedge counts the same band as body, so the rule is the same for both forms |
| cloth layer | `cloth_layers` 0 (bare) | TPU on its stop: band gap within 0.09 mm of the cloth run at every tilt (same stop). PETG: the bare rigid lip sinks 0.06 to 0.31 mm into the tile and its band gap drops by up to 0.27 mm. Every design that touches with cloth also touches bare, so the cloth does not cause the touch |
| tilt pivot | the lateral slide is free and the tip is welded at the tilt | the gap depends on orientation and seat only (the first row) |
| the ladder's sign | tilts -10 and -5 added | the ladder tilts toward the stop side, the worst side for the lip. At -10 deg the default lip has 1.51 mm and the wedge 1.21 mm. Section "Recommendation" explains why this is not changed |

## Measurements (corner run, 5 N, 1.4 mm cloth; bench v9 settings)

Each cell: least body gap (mm) / neck angle (deg) / normal force through the lip and its cloth
strips (N) / corner term of that tilt. The body and band force is 0.00 N everywhere.

| Design | Variant | 0 deg | +5 deg | +10 deg | corner term (mean) | gap at -10 deg |
|---|---|---|---|---|---|---|
| e1 [0,0] PETG 60 deg, neck 1.58 (best, 0.709) | hinge | 1.83 / 0.37 / 7.11 / 0.396 | 1.21 / 0.36 / 7.05 / 0.425 | 0.59 / 0.32 / 7.01 / 0 | 0.274 | 0.67 |
| | locked 0 | 1.88 / 0.02 / 7.10 / 0.397 | 1.26 / 0.02 / 7.05 / 0.423 | 0.63 / 0.02 / 7.01 / 0 | 0.273 | 0.63 |
| | wedge | 1.88 / - / 7.07 / 0.404 | 1.26 / - / 7.05 / 0.423 | 0.63 / - / 7.01 / 0 | 0.276 | 0.63 |
| e2 [6,0] PETG 48 deg, neck 1.37 (0.559) | hinge | 1.98 / 0.14 / 6.94 / 0.221 | 1.51 / 0.15 / 7.07 / 0.238 | 1.03 / 0.15 / 7.03 / 0.259 | 0.239 | 1.05 |
| | locked 0 | 2.00 / 0.01 / 6.95 / 0.221 | 1.53 / 0.01 / 7.07 / 0.237 | 1.05 / 0.01 / 7.04 / 0.252 | 0.237 | 1.05 |
| | wedge | 2.00 / - / 6.99 / 0.221 | 1.53 / - / 7.08 / 0.237 | 1.05 / - / 7.04 / 0.252 | 0.237 | 1.05 |
| e3 [3,1] TPU 51 deg, neck 1.18, stop 4.30 (0.559) | hinge | 1.56 / 4.35 / 7.04 / 0.288 | 1.05 / 4.35 / 7.05 / 0.308 | 0.46 / 4.35 / 7.07 / 0 | 0.198 | 1.09 |
| | locked 0 | 1.99 / 0.05 / 6.99 / 0.268 | 1.49 / 0.05 / 7.05 / 0.281 | 0.98 / 0.05 / 7.04 / 0 | 0.183 | 0.98 |
| | wedge | 2.00 / - / 7.09 / 0.283 | 1.50 / - / 7.00 / 0.289 | 0.98 / - / 7.08 / 0 | 0.191 | 0.98 |
| csl_tpu_default TPU 40 deg, neck 1.2, stop 7.81 | hinge | 1.38 / 7.84 / 6.93 / 0.227 | 0.93 / 7.84 / 6.90 / 0 | 0.44 / 7.84 / 6.91 / 0 | 0.076 | 1.51 |
| | locked 0 | 2.00 / 0.04 / 6.72 / 0.190 | 1.61 / 0.04 / 6.86 / 0.204 | 1.21 / 0.04 / 6.95 / 0.227 | 0.207 | 1.21 |
| | wedge | 2.00 / - / 6.90 / 0.198 | 1.61 / - / 6.88 / 0.211 | 1.21 / - / 6.97 / 0.226 | 0.212 | 1.21 |

e1 is also the best elite. All 14 elites, plus the locked-at-stop and bare variants:
`experiments/calibration/tip-corner-scraper-tilt-contact/probe.csv`. At +10 deg the gap is under
1.0 mm for 12 of 14 elites with the hinge, for 11 of 14 with it locked, and for 11 of 14 as wedges.

A correction to this morning's entry: it says the TPU elites "sit at 3.9 to 5.4 deg on their
necks ..., not on the stop". Their stops are 3.8 to 5.3 deg (wide wedges place the keyhole where
the slit closes sooner), and the archive's own `corner_neck_on_stop_fraction_*` is 1.0 for all six.
They are on their stops. The only TPU elite off its stop is [1,2] (30 deg, neck 2.0 mm, stop 8.5,
at 2.5 to 2.8 deg), and it clears (1.07 mm).

## Which part of the parameter space clears +10 deg

1,000 uniform random lips in the YAML box (seed 6101), each through the full `bench()`, and the
wedge at the same parameters (`sweep.csv`). 770 lips are valid; 68 more are valid only as wedges
(no neck fits, or the body is under 1.0 mm on the stop).

| Material | wedge_deg | n | lip clears +10 | wedge clears +10 | median neck at 0 deg | best lip fitness | best wedge fitness |
|---|---|---|---|---|---|---|---|
| PETG | 20 to 45 | 264 | 100 % | 100 % | 0.07 to 0.15 deg | 0.701 | 0.71 |
| PETG | 46 to 50 | 50 | 58 % | 96 % | 0.16 deg | 0.69 | 0.72 |
| PETG | 51 to 60 | 85 | 0 % | 0 % | 0.22 deg | 0.70 | 0.70 |
| TPU 95A | 20 to 30 | 85 | 22 % | 100 % | 7.6 deg | 0.66 | 0.68 |
| TPU 95A | 31 to 45 | 145 | 1 % | 100 % | 5.9 to 6.5 deg | 0.62 | 0.65 |
| TPU 95A | 46 to 60 | 141 | 0 % | 0 to 91 % | 3.9 to 5.3 deg | 0.63 | 0.68 |

- PETG clears wherever the wedge clears, up to 45 deg, and in 58 % of the 46 to 50 deg band, where
  a thin neck turns enough to cross the floor. The best PETG lip that clears (43 deg, neck 0.91 mm)
  scores 0.701. The wedge archive's best (49 deg, PETG), built as a lip with `neck_mm` 2.0, clears
  at 1.005 mm and scores 0.738, above the re-run archive's best of 0.709. With `neck_mm` 0.8 to 1.6
  it drops to 0.69 (gap 0.74 to 0.99 mm). The 2,000-evaluation re-run did not find that corner
  (`wedge_elites_as_lips.csv`).
- TPU clears in 21 of 371 lips. All 21 have `neck_mm` 1.59 to 1.99 and wedge_deg 20 to 38 (median
  25), so the stiff neck keeps the crown 1.3 to 4.4 deg short of its stop. Their fitness is 0.24
  to 0.59 (median 0.28), against 0.656 for the best TPU lip. With both forms valid, the hinge costs
  TPU a median 0.036 in fitness (corner term -0.08) and PETG 0.003.
- Fitness at the top of the box is flat across the 10 deg rung: best clearing lip 0.701, best
  touching lip 0.698.

Figure: `docs/decisions/fig/2026-11-16-scraper-lip-tilt-wall-contact.png`. Left: the gap against
tilt for e1, e2, e3 and the default, with the hinge and with it locked. Right: the sweep's +10 deg
gap against wedge_deg, coloured by fitness.

## Recommendation

**Leave the bench as is. The tilt-10 zero is an honest penalty.** Nothing in the run differs from
the template's geometry, and the same floor applies to the wedge. Each bench change that would
remove the zero is a change of the test toward the design:

- Lower `min_gap_mm` or drop the 10 deg rung: this re-admits the 60 deg wedges, which have touched
  since 2026-10-26.
- Count the shoulder band as crown: this moves the floor for the lip only. The wedge counts the
  same material as body.
- A signed ladder (-10 to +10): this looks neutral, because the wedge gives the same gap at plus
  and minus, but it would favour the lip on a guess. The ladder's + side is the side the finger
  bends to (CAD +Z, flexion). A finger that gives under the press tilts the tip that way, so the
  + side may be the realistic one. No measurement gives the sign or spread of the S4 pose error.
  This can be recorded as an open question for `prereg-v1` (experiment-registrar), not as a fix.

**Geometry: optional, and only if a TPU lip should hold a 10 deg pose error.** It is a request
for the cad-engineer, not made here. The cause is the stop angle, which the press always closes in
TPU. Two candidates, both sized on `corner_gap` (which matches the run within 0.03 mm),
`geometry_options.csv`:

| Change (tooth only; the wedge stays byte-identical) | Default lip at +10 deg on its stop | Cost |
|---|---|---|
| none | 0.45 mm | - |
| crown drawn pre-bent dorsally by `theta_stop_deg` (the 2026-11-14 entry's rejected alternative): the pressed pose becomes the unbent outline | 1.21 mm (the locked-at-0 run) | nose 0.2 to 0.4 mm past `length_mm` (bounding-box rule); `profile()` must describe two poses (MJCF and bench meshes) |
| `CORNER_CLEAR_MM` 2.0 to 2.95 mm for the tooth | 1.00 mm (stop 7.8 to 5.8 deg) | lip 2.1 mm longer (s_b 4.72 to 6.83 mm), which changes the corner cover and the plane run; [1,2] needs 2.65, [4,1] 3.10; nothing up to 3.5 mm clears 50 deg and wider |
| shoulder drawn for a larger tilt (`CORNER_TILT_DEG`) | no value up to 25 deg reaches 1.0 mm | - |

Neither change helps wedges at 50 deg and wider, which touch as wedges. My recommendation is the
pre-bent crown, if Francis or the orchestrator wants TPU lips to compete at 10 deg. If the lip
stays as drawn, the archive is right that the search prefers PETG, which in this bench is a
rigid wedge with a fuse. The cost, either way:

- a cad-engineer change with a decision entry;
- the meshes for the bent profile in `corner_tooth_meshes`;
- an archive re-run (about 5 min on 16 CPU processes);
- new ids for the four `csl_*` coupons, which were re-sliced this morning and not yet printed.

It should be decided before tranche 3 prints.

## Bug fixed (this morning's hinge code)

`biogripper/sim/bench.py` `_corner` took `info.get("on_crown")` (a list, one flag per cloth strip)
as "this is a lip". With `cloth_layers: 0` (the bare tip that `corner_cloth_mm` supports) the list
is empty, so the run left the shoulder band out of the gap and reported no neck angle. For the
default lip at +10 deg it gave 0.575 mm (body alone) instead of 0.43 mm (band).

- Fix: the flag is now the key's presence.
- Test: `tests/mjcf/test_corner_scraper_lip_hinge.py::test_bare_corner_run_counts_the_band_and_reports_the_neck`.
- `bench.yaml` uses 2 layers, so no archive number depends on this path. The archive re-run at seed
  6001 after the fix (`bricks qd tip_corner_scraper --evals 2000 --seed 6001`, 16 processes, 265 s)
  gives 14 elites, coverage 0.2188, QD 8.0914, best 0.7093 and 169 invalid. `evals.csv`,
  `elites.yaml` and `archive.parquet` equal this morning's row for row once the timing fields
  (`ms`, `wall_s`, `ms_per_eval*`) are dropped, and `archive.parquet` and `heatmap.png` are
  byte-identical. The committed files were kept.

Tests: `uv run pytest tests/sim tests/mjcf tests/critics tests/search -q` gives 590 passed,
1 skipped, 1 xfailed (734 s). The two corner scraper test files on the final tree give 25 passed.

## Files

- `scripts/tip_corner_scraper_tilt_contact.py` (`probe`, `sweep 1000`, `wedge-archive <yaml>`,
  `geometry`, `fig`)
- `experiments/calibration/tip-corner-scraper-tilt-contact/`: `probe.csv` (375 runs),
  `sweep.csv` (1,000 designs), `wedge_elites_as_lips.csv` (48), `geometry_options.csv`
- `docs/decisions/fig/2026-11-16-scraper-lip-tilt-wall-contact.png`
- `biogripper/sim/bench.py` (`_corner`, the fix), `tests/mjcf/test_corner_scraper_lip_hinge.py`
  (one test)
