# 2026-11-04: pad material frozen at TPU 95A, three tip archives re-run

Implemented by the sim-engineer (Opus) on the orchestrator's dispatch of 2026-11-04, for item 27
of `docs/decisions/2026-11-03-prereg-decisions-by-silence-2.md` (decided by the silence rule).
Evidence: `docs/decisions/2026-10-23-bench-v6-tips.md` section 2 ("Material") and section 3.
Branch `sim-v3-silence` from main a328eca, written 2026-11-04 09:03 CET. CPU only (MuJoCo
3.15.x, 11 processes), no GPU, no Qwen. A later answer from Francis on item 27 replaces this
entry before `prereg-v1`; after it, an amendment file.

## Why

The tips bench gives one face friction per family (`params.yaml pad_friction.<family>`, the TPU
95A face value the coupons fit), so for pad_plain, pad_scales and pad_pocket the material acts
only through mass and print cost. Under version 6 the search picked PLA for every calibration
elite of the three families on the cost term alone: a PLA coupon would then be used to fit a
friction the bench applies to TPU. Same reasoning as tip_bistable in version 6.

## What changed in `experiments/bricks/bench.yaml` (all of it)

- `version: 7` to `version: 8`, with a history comment line naming item 27 and this entry.
- `search.frozen`: `pad_plain: [infill_pct, skin]` to `[infill_pct, skin, material]`; new
  `pad_scales: [material]` and `pad_pocket: [material]`; a four-line comment above `frozen`.
  The brick YAML default is `tpu95a` for all three (`grammar/bricks/pad_*.yaml`), so frozen
  means TPU 95A.

Nothing else in bench.yaml, no brick YAML, template or fitness. Item 30 (b2) does not touch
bench.yaml (`docs/decisions/2026-11-04-b2-built-section.md`).

## Archives (seed 6001, 2,000 evaluations, 11 processes)

"Base" is the same command on a328eca without the freeze (scratch output): it reproduces the
committed version-6 archives exactly (same evaluations, elites, QD score and best), so every
change below is the freeze.

| Family | Coverage before / after | Elites | QD score before / after | Best before / after | Invalid before / after | Best after (length, pitch) | Wall s |
|---|---|---|---|---|---|---|---|
| pad_plain | 0.109 / 0.109 | 7 / 7 | 5.952 / 5.795 | 0.926 / 0.907 | 0 / 0 | 16.1 mm, 4.5 deg | 45 |
| pad_scales | 0.203 / 0.203 | 13 / 13 | 8.398 / 8.231 | 0.885 / 0.867 | 525 / 567 | 24.6 mm, 0.1 deg | 38 |
| pad_pocket | 0.094 / 0.094 | 6 / 6 | 4.778 / 4.639 | 0.842 / 0.821 | 0 / 0 | 16.2 mm, 0.0 deg | 35 |

- The same cells in all three (no cell lost or gained). Fitness change in kept cells: pad_plain
  -0.037 to -0.012 (mean -0.022), pad_scales -0.039 to +0.011 (mean -0.013), pad_pocket -0.029 to
  -0.020 (mean -0.023): the heavier TPU part costs more. Every elite is TPU 95A (before: pad_plain
  7 PLA; pad_scales 10 PLA, 3 PETG; pad_pocket 4 PLA, 2 PETG).
- No stalled or flagged elite in any of the three. pad_scales' invalid evaluations are DfM
  wall failures on distinct parameter sets, as before.
- `elites.yaml` records `bench_version: 8` for the three; the other tip archives stay at 6 (and
  tip_corner_scraper at 7).

## Calibration elites and the coupon plates

| Coupon | Manifest today (v5 parameters) | After (v8 `calibration_elites`) |
|---|---|---|
| pad_plain_e1 | 8.0 mm TPU, t1 | (1,0) 16.10 mm TPU, fitness 0.907, t1 |
| pad_plain_e2 | 29.88 mm TPU, t1 | (6,1) 29.88 mm TPU, 0.775, t1 |
| pad_plain_e3 (held out) | 25.93 mm TPU, t1 | (3,1) 19.69 mm TPU, 0.782, t1, held out |
| pad_scales_e1 | 8.0 mm, pitch 2.59, TPU, t2 | (1,2) 24.57 mm, pitch 2.91, TPU, 0.867, t2, **now held out** |
| pad_scales_e2 | 12.16 mm, 3.22, TPU, t2 | (4,3) 30.0 mm, 3.08, TPU, 0.718, t2 |
| pad_scales_e3 (thin-feature test) | 28.90 mm, 1.60, TPU, t1, held out | (1,0) 14.20 mm, 3.99, TPU, 0.832, t1, **no longer held out** |
| pad_pocket_e1 (held out) | 15.0 mm TPU, t2 | (1,1) 16.17 mm TPU, 0.821, t2, held out |
| pad_pocket_e2 | 28.31 mm TPU, t2 | (3,1) 28.29 mm TPU, 0.710, t2 |
| pad_pocket_e3 | 17.24 mm **PETG**, t3 | (0,0) 15.00 mm TPU, 0.786, **t2** |

Plates that change when they are regenerated (`biogripper coupons build`, waiting for the
printer; not run here, `manifest.yaml` and the plates untouched):

- Tranche 1, TPU 95A plate(s): pad_plain_e1 to e3 and pad_scales_e3 change parameters.
- Tranche 2, TPU 95A plate(s): pad_scales_e1, e2, pad_pocket_e1, e2 change parameters, and
  pad_pocket_e3 joins from tranche 3.
- Tranche 3, PETG plate(s): pad_pocket_e3 leaves.
- Tranche 1 and 2 PLA plates: unchanged by this entry.

Two points for the regeneration: pad_scales_e3 is one of the three tranche-1 thin-feature test
parts (`coupons.THIN_FEATURE_TESTS`); at its new 3.99 mm scale pitch (was 1.60) it tests a
coarser feature. And the held-out medoid of pad_scales moves from e3 to e1, so tranche 1 now
carries a fitting pad_scales coupon, not the held-out one. Both follow from the existing coupon
rules; whether the thin-feature test keeps a fine-pitch part is the cad-engineer's call.

## Tests

`tests/sim/test_bench_tips_options.py` (the three archives are version 8 and all-TPU; the three
families freeze `material`), `tests/sim/test_bench_tread_core.py` (pad_plain freezes infill,
skin and material at 15 %, none, tpu95a), `tests/sim/test_bench_corner_scraper.py` (version 7
or later).
