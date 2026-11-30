# Tips bench fitness: stalls, the short-pad artefact and question 21

Sim-engineer (Opus), 2026-10-20, on the orchestrator's dispatch of 09:55 (CPU only, 12
processes, no Qwen). Input to Francis's question 21 in `#request`. Defaults are unchanged: the
options below are off in `experiments/bricks/bench.yaml` (still version 5) and the committed
archives in `experiments/bricks/<family>/` are untouched.

Code: `biogripper/sim/bench.py` (`stall_of`, `cells_term`, the per-step records of `_drag`),
`biogripper/search/brick_qd.py` (`elite_flags`, `n_flagged_stalled`), `bench.yaml`
`groups.tips.options`, tests `tests/sim/test_bench_tips_options.py`, runs
`scripts/tips_bench_candidates.py`. Data: `experiments/bricks/_candidates/tips-f025/`
(f = 0.25 with the hold-off and the stall cap, the audit of the committed elites, the f sweep)
and `experiments/bricks/_candidates/tips-hold/` (hold-off and stall cap, no f).

The dispatch names eight tip archives; there are nine with a committed archive (pad_plain,
pad_scales, pad_pocket, pad_bristle, tip_bistable, tip_nail_scoop, pad_microspine, pad_tread,
pad_core). All nine were run.

## 1. Stall detection (`options.stall`)

A drag run is a stall when the carriage gets less than `travel_fraction` (0.5) of the commanded
50 mm, or its lateral-to-normal ratio exceeds `ratio_cap` (2.0, the top of the d2 range).
`stalled` (the run that gives d2), `stalled_plane`, `stalled_ridges_across` and
`stalled_ridges_along` (pad_tread pair) are recorded as metrics whatever the option says. With
`enabled: true`, d2 takes the cap (the raw ratio stays in `lateral_to_normal_textured`) and the
elite carries `flags: [stalled]`; `elites.yaml` reports `n_flagged_stalled`. Unstalled drags end
at 44 to 47 mm of carriage travel (servo lag); the locks end at 4.7 to 14.3 mm.

Committed elites re-evaluated with the version-5 bench (110 valid of 115; fitness reproduced to
0 in every family):

| Family | Elites | d2 run flagged | Travel, ratio of the flagged | Ridge pair flagged (metric only) |
|---|---|---|---|---|
| pad_bristle | 19 | 1, cell (3, 7) | 14.3 mm, 12.61 (lock) | |
| pad_microspine | 21 | 1, cell (1, 7) | 44.1 mm, 2.13 (cap only) | |
| pad_tread | 18 | 1, cell (0, 7) | 46.8 mm, 2.15 (cap only) | 6 across, 0 along: travel 4.7 to 7.1 mm, ratios 16.8 to 18.7 |
| pad_plain, pad_scales, pad_pocket, tip_bistable, tip_nail_scoop, pad_core | 8, 14, 6, 2, 16, 11 | 0 | | |

Three of 110 elites are flagged on d2: one lock by travel, two by the ratio cap alone (the
carriage moved; the pad rode over the ridges). The 17.3 of the dispatch is the tread pair
across the stroke, a metric, not d2. In the candidate runs: f0.25, 2 flagged (bristle 1,
microspine 1); hold-off, 4 (bristle 2, microspine 1, tread 1).

Side finding: 5 of the 16 committed tip_nail_scoop elites (cells (2, 1), (2, 0), (5, 1), (3, 1),
(7, 1)) are now invalid under the current validator: `nail_geometry.py` rejects their yield
hinge on the relief clause, and the message quotes the pad-length clause ("needs a pad of at
least 11.6 mm (length_mm - protrusion_mm is 20.6)"). For the cad-engineer.

## 2. Short-pad artefact: loaded fraction and hold-off

Options: `min_contact_fraction` f (the cells term is zero when the loaded fraction of the pad
face, area-weighted and averaged over the drag as d1, is under f; pad_microspine's face is its
spine cells) and `pitch_hold_off` (a step within 2 deg of the 20 deg pitch stop counts zero, so
the term scales with the time off the stop). Gating per step was tried first and dropped: the
dragged pad chatters, and per step a 20 mm pad_plain loads 0.1 to 0.3 of its face.

The f sweep on the first 200 evaluations of each committed run (uniform in the box, seed 6001;
`survey_f_sweep.json`): best fitness and the length of that pad.

| Family | Loaded median | Share >= 0.25 / 0.5 | Version 5 | f 0.10 | f 0.25 | f 0.50 | Hold-off | f 0.25 + hold-off |
|---|---|---|---|---|---|---|---|---|
| pad_plain | 0.25 | 0.55 / 0.00 | 0.968 (8.1) | 0.968 (8.1) | 0.968 (8.1) | 0.268 | 0.933 (16.1) | 0.872 (17.5) |
| pad_scales | 0.15 | 0.10 / 0.00 | 0.965 (8.1) | 0.965 (8.1) | 0.965 (8.1) | 0.265 | 0.881 (25.9) | 0.553 (26.0) |
| pad_pocket | 0.27 | 0.61 / 0.00 | 0.945 (15.1) | 0.945 (15.1) | 0.861 (16.0) | 0.245 | 0.861 (16.0) | 0.861 (16.0) |
| pad_bristle | 0.26 | 0.65 / 0.01 | 0.967 (8.3) | 0.967 (8.3) | 0.967 (8.3) | 0.948 (9.8) | 0.914 (19.9) | 0.813 (28.9) |
| tip_bistable | 0.14 | 0.00 / 0.00 | 0.875 | 0.875 | 0.179 | 0.179 | 0.179 | 0.179 |
| tip_nail_scoop | 0.13 | 0.16 / 0.00 | 0.963 (15.9) | 0.963 (15.9) | 0.613 (15.9) | 0.613 | 0.825 (24.3) | 0.613 (15.9) |
| pad_microspine | 0.81 | 1.00 / 0.90 | 0.956 (16.0) | 0.956 (16.0) | 0.956 (16.0) | 0.956 (16.0) | 0.906 (32.6) | 0.906 (32.6) |
| pad_tread | 0.26 | 0.54 / 0.00 | 0.967 (10.6) | 0.875 (29.7) | 0.875 (29.7) | 0.267 | 0.875 (29.7) | 0.875 (29.7) |
| pad_core | 0.44 | 0.78 / 0.22 | 0.965 (8.0) | 0.965 (8.0) | 0.965 (8.0) | 0.812 (22.7) | 0.832 (22.1) | 0.832 (22.1) |

Values without a length are cost-only pads (cells term zero). An 8 mm pad_plain on its stop
loads one row of four, 0.25 of its face: f = 0.25 alone does not remove it. f = 0.5 removes
every pad except pad_microspine and 22 % of pad_core. A rigid cell bed on a rigid plane rocks
under the drag moment and loads 0.1 to 0.5 of its face whatever its length; the loaded fraction
measures that rocking and the face's cell layout (scale ramps, nail blade, bistable frame), not
conformity. The hold-off removes the artefact in every family where it appears.

## 3. Archives before and after (2,000 evaluations, seed 6001, 12 and 11 processes)

Best elite as length (mm) and fitness; "v5 best re-scored" is the committed best under
f 0.25 + hold-off.

| Family | v5 best | v5 best re-scored | f0.25 + hold best | Hold-off best | Coverage v5 / f0.25+h / hold | QD v5 / f0.25+h / hold |
|---|---|---|---|---|---|---|
| pad_plain | 8.0, 0.968 | 0.268 | 17.5, 0.887 | 16.1, 0.933 | 0.125 / 0.125 / 0.109 | 7.02 / 4.91 / 6.00 |
| pad_scales | 8.0, 0.966 | 0.266 | 27.0, 0.687 | 24.0, 0.895 | 0.219 / 0.188 / 0.219 | 12.24 / 3.82 / 9.31 |
| pad_pocket | 15.0, 0.945 | 0.861 | 16.2, 0.865 | 16.2, 0.865 | 0.094 / 0.094 / 0.094 | 5.11 / 3.75 / 4.91 |
| pad_bristle | 8.0, 0.971 | 0.271 | 19.7, 0.873 | 19.5, 0.920 | 0.297 / 0.281 / 0.313 | 16.26 / 13.59 / 16.81 |
| tip_bistable | 18 (fixed), 0.875 | 0.175 | 18, 0.179 | 18, 0.179 | 0.031 / 0.031 / 0.031 | 1.75 / 0.35 / 0.35 |
| tip_nail_scoop | 12.8, 0.975 | 0.625 | 15.4, 0.616 | 22.2, 0.946 | 0.250 / 0.266 / 0.313 | 10.62 / 9.19 / 16.69 |
| pad_microspine | 15.0, 0.959 | 0.259 | 22.5, 0.937 | 22.5, 0.937 | 0.328 / 0.313 / 0.313 | 19.70 / 18.46 / 18.46 |
| pad_tread | 10.0, 0.970 | 0.270 | 24.0, 0.884 | 17.2, 0.945 | 0.281 / 0.250 / 0.250 | 16.33 / 10.33 / 14.09 |
| pad_core | 8.0, 0.973 | 0.273 | 22.6, 0.852 | 22.6, 0.852 | 0.172 / 0.188 / 0.188 | 9.16 / 7.48 / 7.48 |

Family ranking:

- Best fitness. v5: nail_scoop, core, bristle, tread, plain, scales, microspine, pocket,
  bistable (the first eight within 0.945 to 0.975). f0.25 + hold-off: microspine, plain, tread,
  bristle, pocket, core, scales, nail_scoop, bistable. Hold-off: nail_scoop, tread, microspine,
  plain, bristle, scales, pocket, core, bistable.
- QD score. v5: microspine, tread, bristle, scales, nail_scoop, core, plain, pocket, bistable.
  f0.25 + hold-off: microspine, bristle, tread, nail_scoop, core, plain, scales, pocket,
  bistable. Hold-off: microspine, bristle, nail_scoop, tread, scales, core, plain, pocket,
  bistable.

The ranking changes under both candidates. f0.25 moves pad_scales (QD 12.24 to 3.82) and
tip_nail_scoop (best 0.975 to 0.616) down through their face layout. All 2,000 tip_bistable
evaluations sit on the pitch stop (crown on the centre leaf, end blocks recessed): with the
hold-off its cells term is zero everywhere. The calibration coupons of every family except
tip_bistable move to 15 to 33 mm pads (`elites.yaml` of each candidate folder).

Residual: the hold-off best pad_plain (16.1 mm) still rocks at 4.5 deg pitch with 0.22 of its
face loaded and a cells term of 1.0; the uniformity term rewards a few equally loaded rows.
tip_nail_scoop's hold-off best leans at 15.9 deg, under the 18 deg on-stop threshold.

## 4. Recommendation for question 21

1. Enable the stall cap as built (travel under 0.5 of 50 mm or ratio above 2.0; d2 = 2.0;
   flag). It changes three committed elites; flagged elites should not be calibration coupons
   (not implemented; one line in `pick_calibration_elites`).
2. Enable the pitch hold-off (penalty, 2 deg margin). It removes the 8 to 15 mm pads resting on
   the stop in the seven families where they won (best elites now 16.1 to 22.6 mm), changes QD
   by -2.9 to +0.6 in eight families and +6.1 in tip_nail_scoop, and leaves the friction-moment
   physics (mu H against half the length) in the bench.
3. Do not adopt `min_contact_fraction`. f = 0.1 changes only pad_tread; f = 0.25 does not
   remove the 8 mm pad on its own and penalises families by their face layout (pad_scales QD
   12.24 to 3.82); f = 0.5 removes all pads but pad_microspine and some pad_core. Reconsider
   when the pads conform (pad_core bed, a soft-pad model).
4. Before the hold-off goes in: tip_bistable rests on the stop for every parameter set; its
   bench needs the crown and blocks fixed (or the family exempted), otherwise its archive is
   cost only.

If Francis agrees: bench.yaml version 6 with the two options on, the nine tip archives re-run
at seed 6001 into the committed folders (about 22 min on 11 processes), and a decision entry.
