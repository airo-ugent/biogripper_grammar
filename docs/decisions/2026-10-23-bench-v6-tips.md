# 2026-10-23: bench.yaml version 6 for the tips bench, nine tip archives re-run

Implemented by the sim-engineer (Opus) on the orchestrator's dispatch of 2026-10-23 09:01, for
item 21 of `docs/decisions/2026-10-23-prereg-decisions-by-silence.md` (decided by the silence
rule). Evidence: `docs/research/2026-10-20-tips-bench-fitness.md` and
`docs/research/2026-10-20-bistable-bench.md`; the orchestrator's note of 2026-10-20 11:46 in
`docs/decisions/2026-10-20-tip-template-fixes.md`. CPU only, no Qwen, no GPU. A later answer
from Francis on item 21 replaces this entry before `prereg-v1`; after it, an amendment file.

## 1. What version 6 sets (`experiments/bricks/bench.yaml`)

| Key | Version 5 | Version 6 |
|---|---|---|
| `groups.tips.options.stall` | off | `{enabled: true, travel_fraction: 0.5, ratio_cap: 2.0}` |
| `groups.tips.options.pitch_hold_off` | off | `{enabled: true, stop_margin_deg: 2.0}` |
| `groups.tips.options.min_contact_fraction` | null | null (not adopted) |
| `groups.tips.options.pitch_lock_exempt` | off | `{enabled: true}` (only `tip_bistable` declares `bench: {pitch_holdoff: exempt}`) |
| `groups.tips.options.bistable_leaf_travel` | `pad_plus_rise` (2.24 mm) | `inversion` (1.47 mm, the printed arch; crown stays 0.76 mm proud) |
| `search.frozen.tip_bistable` | absent | `[material]` (tpu95a) |

- A drag whose carriage gets under 25 of 50 mm, or whose lateral-to-normal ratio exceeds 2.0, is
  a stall: d2 takes 2.0 and the elite carries `flags: [stalled]`.
- `biogripper/search/brick_qd.py` `pick_calibration_elites` drops flagged elites before the best
  is taken, so `min_fitness_ratio` 0.7 is against the best unflagged elite; a stalled elite is
  never a coupon. `elites.yaml` now records `bench_version`.
- All options off in a copy of bench.yaml reproduces version 5 (the tests use that as `_v5`).
- No geometry code, template or brick YAML changed.

## 2. Archives before and after (seed 6001, 2,000 evaluations, 11 processes)

Version 5 is the committed archive at 8bd03d9 (kept in git history, not copied to a `v5/`
folder: `biogripper/compiler/cad/coupons.py` reads `experiments/bricks/*/elites.yaml` and two
copies on disk invite the wrong one). Stalled v5 counts: pad_core from its `stalled` metric; the
other v5 archives predate the metric, so the count is the elites with d2 above 2.0, which
matches the re-evaluation audit in the tips-bench report (section 1).

| Family | Best v5 / v6 | QD v5 / v6 | Coverage v5 / v6 | Elites v5 / v6 | Stalled v5 / v6 | Invalid v5 / v6 | Best v6 (length, pitch) | Wall s |
|---|---|---|---|---|---|---|---|---|
| pad_plain | 0.969 / 0.926 | 7.02 / 5.95 | 0.125 / 0.109 | 8 / 7 | 0 / 0 | 0 / 0 | 16.1 mm, 4.4 deg | 46 |
| pad_scales | 0.966 / 0.885 | 12.24 / 8.40 | 0.219 / 0.203 | 14 / 13 | 0 / 0 | 572 / 525 | 24.0 mm, 0.1 deg | 48 |
| pad_pocket | 0.945 / 0.842 | 5.11 / 4.78 | 0.094 / 0.094 | 6 / 6 | 0 / 0 | 0 / 0 | 16.2 mm, -0.1 deg | 37 |
| pad_bristle | 0.971 / 0.841 | 16.26 / 14.78 | 0.297 / 0.328 | 19 / 21 | 1 / 3 | 325 / 694 | 18.0 mm, 0.1 deg | 1,608 |
| tip_bistable | 0.875 / 0.762 | 1.75 / 1.52 | 0.031 / 0.031 | 2 / 2 | 0 / 0 | 56 / 203 | 18 mm fixed, locked | 7 |
| tip_nail_scoop | 0.953 / 0.905 | 14.19 / 13.31 | 0.281 / 0.281 | 18 / 18 | 0 / 0 | 255 / 285 | 22.0 mm, 15.3 deg | 108 |
| pad_microspine | 0.959 / 0.920 | 19.70 / 18.09 | 0.328 / 0.313 | 21 / 20 | 1 / 2 | 207 / 181 | 23.7 mm, 0.1 deg | 197 |
| pad_tread | 0.970 / 0.879 | 16.33 / 14.55 | 0.281 / 0.266 | 18 / 17 | 1 / 1 | 67 / 26 | 17.2 mm, -0.1 deg | 415 |
| pad_core | 0.938 / 0.800 | 36.36 / 29.08 | 0.719 / 0.750 | 46 / 48 | 1 / 1 | 0 / 0 | 16.1 mm, 0.8 deg | 145 |

- No v6 best elite is on the pitch stop (`on_stop_fraction` 0 for all nine). The v5 bests of
  the eight sized families were 8 to 15 mm pads at 6.5 to 20.1 deg pitch; the v6 bests are 16 to
  24 mm pads.
- Stalled v6 elites: pad_bristle (2,7), (3,7), (4,7) lock (carriage 10 to 14 mm, ratio 12.8
  to 14.9); pad_microspine (0,7), (1,7), pad_tread (0,7) and pad_core (4,7) pass the cap only
  (carriage 35 to 42 mm, ratio 2.21 to 2.44).
- tip_bistable: both elites are TPU 95A leaves in a PLA frame, pitch-locked, crown flat (d1
  96 mm^2): snap_n 4 snaps (d2 0.82, cell (3,2)), snap_n 6 holds (d2 0.68, cell (3,1)). The
  fitness is 0.7 + 0.3 (1 - cost) at cells term 1.0, the cost term only. The 2 elites are the
  snap and hold cells the 11:46 note asked the coupons to come from, so the fitness rule and
  that rule pick the same pair here. 195 of its 203 invalid evaluations are cache hits on 8
  parameter sets (DfM: leaf or wall under 0.8 mm).
- pad_bristle's extra invalids are DfM wall-thickness failures (48 to 379, all distinct
  parameter sets): the v6 search visits more thin-wall parameter sets. Its 1,608 s is OpenCascade's
  per-process thread pool contending inside 11 cores (section 6).
- Material: pad_plain, pad_scales and pad_pocket coupons are all PLA in v6 (TPU 95A, one PETG
  in v5). The bench gives one face friction per family (`params.yaml pad_friction`), so the
  material acts only through mass and print cost. At the v6 pad_plain best (16.1 mm, cells term
  1.0) TPU 95A prints 1.82 g against PLA 1.45 g under the fitted mass model, fitness 0.907
  against 0.926. The v5 archives predate the per-material infill and the fitted mass model
  (2026-10-20), so their cost term is not the one that ranks the materials today.

Ranking by QD v6: pad_core, pad_microspine, pad_bristle, pad_tread, tip_nail_scoop, pad_scales,
pad_plain, pad_pocket, tip_bistable (v5: the same order with pad_tread above pad_bristle).

## 3. Coupons against `hardware/calibration/coupon-plates/manifest.yaml`

The manifest's tip coupons are the v5 `calibration_elites` in all nine families (checked
parameter by parameter). Under v6 every one of the 26 tip coupons changes its parameters. The
plates and the manifest are not edited here; regenerating them (`biogripper coupons build`) and
re-approving tranche 1 is a later human-approved step.

| Family | Manifest (v5): cell, parameters | v6 `calibration_elites`: cell, parameters |
|---|---|---|
| pad_plain | e1 (1,1) 8.0 mm TPU; e2 (6,1) 29.9 mm TPU; e3 (4,1) 25.9 mm TPU | (1,0) 16.1 mm PLA; (6,1) 29.8 mm PLA; (3,1) 21.6 mm PLA |
| pad_scales | e1 (1,7) 8.0 mm, pitch 2.59, TPU; e2 (1,0) 12.2 mm, 3.22, TPU; e3 (4,3) 28.9 mm, 1.60, TPU | (1,2) 24.0 mm, 2.68, PLA; (4,3) 30.0 mm, 2.50, PLA; (1,0) 14.0 mm, 4.00, PLA |
| pad_pocket | e1 (1,0) 15.0 mm TPU; e2 (3,1) 28.3 mm TPU; e3 (0,1) 17.2 mm PETG (pocket 12 x 12 x 4) | (1,1) 16.2 mm PLA; (3,1) 28.0 mm PLA; (0,0) 15.0 mm PLA (pocket 12 x 12 x 4) |
| pad_bristle | e1 (0,1) 8.0 mm, p 3.0, h 6, d 0.79; e2 (3,7) 30 mm, p 2.20, h 7, d 0.90 (stalls); e3 (5,2) 30 mm, p 1.79, h 6, d 0.93 | (0,1) 18.0 mm, p 3.0, h 6, d 0.79, rake 0; (4,6) 28.0 mm, p 1.87, h 4, d 0.82, rake 15; (6,2) 30 mm, p 1.75, h 4, d 1.05, rake 19 |
| tip_bistable | e1 (1,2) snap_n 6, TPU, no frame; e2 (1,1) snap_n 4, TPU, no frame (both on the pitch stop) | (3,2) snap_n 4, TPU, PLA frame (snaps); (3,1) snap_n 6, TPU, PLA frame (holds) |
| tip_nail_scoop | e1 (1,2) 12.0 mm, PLA, wedge 12; e2 (6,0) 29.3 mm, PETG, wedge 45; e3 (3,0) 27.0 mm, PLA, wedge 37 | (1,0) 22.0 mm, PETG, wedge 32, protrusion 5.36; (7,1) 30.0 mm, PLA, width 23.8, wedge 40; (0,3) 14.6 mm, PLA, wedge 36 |
| pad_microspine | e1 (1,0) 15 mm, 2 x 8, rake 59, protrusion 6.0, TPU; e2 (0,7) 15 mm, 1 x 4, rake 55, steel; e3 (2,4) 39.4 mm, 3 x 7, rake 43, TPU | (1,1) 23.7 mm, 2 x 8, rake 31, protrusion 1.5, TPU; (0,6) 25.3 mm, 2 x 7, rake 30, steel; (2,4) 40 mm, 3 x 8, rake 43, TPU |
| pad_tread | e1 (0,1) 10 mm hex_channel; e2 (0,7) 10 mm knurl (stalls, ratio 2.15); e3 (4,2) 32.3 mm ridge, dir 58 | (0,1) 17.2 mm ridge, P 3.36, dir 46; (4,2) 32.1 mm ridge, P 7.18, dir 29; (0,4) 13.5 mm ridge, P 3.5, dir 25 |
| pad_core | e1 (1,5) 8.0 mm auxetic 4.77; e2 (7,1) 24.0 mm auxetic 5.94; e3 (6,6) 23.0 mm auxetic 6.0 | (2,1) 16.1 mm auxetic 5.50; (6,7) 22.7 mm auxetic 5.46; (7,2) 24.2 mm auxetic 5.86 |

- Two coupons on the current plates are stalled elites: pad_bristle_e2 (the locking bristle
  pad of the tips-bench report) and pad_tread_e2 (ratio 2.15). Under v6 neither is eligible.
- The stalled exclusion changed three v6 picks against the plain rule: pad_bristle (4,7) to
  (4,6), pad_microspine (0,7) (fitness 0.919) to (0,6), pad_tread (0,7) to (0,4).
- Kept cells with new parameters: pad_plain (6,1), pad_scales (1,0) and (4,3), pad_pocket
  (3,1), pad_bristle (0,1), pad_microspine (2,4), pad_tread (0,1) and (4,2).
- The PLA flat pads (section 2) would fit `pad_friction.pad_plain`, `pad_scales` and
  `pad_pocket`, which the bench and the coupons treat as the TPU face value. Whether the plates
  keep the v6 PLA elites or the family is frozen at tpu95a like tip_bistable is the
  orchestrator's call before the plates are regenerated; nothing is changed here.
- No lamella pad_core elite reaches 0.7 of the best (lamella best 0.729 against 0.800); the
  lamella press stays the fixed coupon `pc_lamella` in `hardware/calibration/coupons.yaml`.

## 4. Lamella press note

The note: `docs/research/2026-10-20-bistable-bench.md` section 1 finding 2, adopted in the
orchestrator's note of 2026-10-20 11:46 (`docs/decisions/2026-10-20-tip-template-fixes.md`),
following the pad_core open point in `docs/decisions/2026-10-20-tread-core-benches.md`. All
lamella sheets lean the same way, so a press on a flat tile pushes the skin distally and tile
friction resists it: at mu 0.6 the press reads 20.7 N/mm where the free-shift value is 8.7 N/mm
(`core_press_nmm`, metric `core_press_platen_nmm`). `docs/research/2026-10-20-tips-bench-fitness.md`
has no lamella text.

Version 6 does not change how it is scored. Version 6 touches the cells term (hold-off), d2
(stall cap) and tip_bistable's drag; `core_stiffness`, the Winkler bed and
`core_press_platen_nmm` are unchanged. It stays because the drag bench's skin slides under the
drag, so the free-shift stiffness is the right one there; the friction-bound value belongs to the
press coupon, a measurement protocol matter. Still open: `coupons.yaml`
`coupons.pad_core.measure.press` quotes 8.7 N/mm with no PTFE film and no fit against
`core_press_nmm` at the measured friction (cad-engineer, asked at 11:46 on 2026-10-20).

## 5. Tests

`tests/sim/test_bench_tips_options.py`: `test_version_6_has_the_stall_cap_and_the_hold_off_on`,
`test_a_stalled_elite_is_never_a_coupon`,
`test_committed_tip_archive_is_version_6_without_stalled_coupons` (nine families). Pins that
read the committed bench.yaml as version 5 now take the explicit all-off config, which
reproduces every old value exactly; no pinned number changed. The nail-scoop fitness identity
reads `cells_term`; the bistable leaf's rest stop is hard for every frame under the inversion
travel. Per-pin reasons in the commit messages of 3d095a3 and bff424d.
`uv run --env-file ~/.config/biogripper/env pytest -q tests/sim tests/search`: 280 passed,
1 skipped, 1 xfailed (`scratchpad/pytest-v6-tips.txt`); `tests/mjcf tests/critics`: 168 passed.

## 6. Run notes

- 11 worker processes (`--procs 11`), but each worker's OpenCascade tessellation (quick DfM)
  starts its own thread pool sized to the 64 logical CPUs; `OMP_NUM_THREADS` and friends do not
  reach it. The first attempt drove the load average to 228 on 64 cores during pad_bristle. It
  was stopped and pad_bristle and pad_tread were re-run with `taskset -c 32-42` (11 cores).
  The first seven families ran unpinned.
- Pinning does not change an archive: pad_plain re-run pinned and single-threaded gives the same
  `evals.csv` (columns eval to ms, md5 9c67d040...) and the same elites, except their timings.
- Proposal (not done): bound the OpenCascade pool in `brick_qd._init_worker`, or pin the run's
  affinity from `--procs`, so the process count bounds the cores.
- pad_miura is in the tips family list but has no archive (it waits for its template,
  `docs/decisions/2026-10-21-pad-miura-bench.md`), so nine archives were re-run, not ten.
