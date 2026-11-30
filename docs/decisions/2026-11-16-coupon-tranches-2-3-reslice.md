# 2026-11-16: coupon tranches 2 and 3 re-sliced with the catfish-lip coupons

Cad-engineer (Opus), dispatched by the Fable orchestrator. Worktree branch
`worktree-agent-abdfb80faffcd2273` from main 5676b5c, written 2026-11-16 from 07:44 CET. Generated
files and docs only: no template geometry, brick YAML, coupons.yaml, params.yaml or code changed.
Nothing printed, nothing uploaded to a printer, no Slack post, no Qwen. Tranche 1 untouched.

## Why

On 2026-11-14 two changes reached the coupon set after tranches 2 and 3 were last sliced:

- `docs/decisions/2026-11-14-retire-waterbomb-miura.md` (part 1) retired wrist_waterbomb and
  pad_miura and re-sliced t2 and t3 (66:52, 663 g; 24:20, 550 g).
- `docs/decisions/2026-11-14-tip-corner-scraper-catfish-lip.md` (part 2) withdrew the four wedge
  variants of tip_corner_scraper (`csc_tpu_default`, `csc_tpu_sharp`, `csc_tpu_blunt`,
  `csc_petg_default`), skipped the three wedge archive elites (`tip_corner_scraper_e1` to `e3`)
  and added `csl_tpu_default`, `csl_tpu_neck08`, `csl_tpu_neck20` (held out) and
  `csl_petg_default`. It edited the manifest and the README coupon table by hand but left the
  plates, the tranche figures and `approval-requests-later.md` stale.

So the committed t2 and t3 plates still carried seven wedge parts and none of the eight lip parts.

## How

The path of the 2026-11-10 plate pass and the 2026-11-14 re-plan, restricted to t2 and t3:

1. `uv run --env-file ~/.config/biogripper/env biogripper coupons build --out build/coupons`
   (no `--slice`): 133 coupons, 619 parts, the manifest rewritten by the generator.
2. `coupons_cli.slice_group` on `build/coupons/t2/compile.json` and `t3/compile.json` only. This is
   the function `coupons build --slice` calls per group: `slice_sh.slice_parts` (the
   `~/tools/bambu-agent/scripts/slice.sh` wrapper behind `biogripper slice`), packed to the 255 mm
   coupon row, H2D profiles of `hardware/print-profiles/materials.yaml`, then the DfM critic
   without Qwen.
3. t1 and hold were not sliced: their `slice.json`, `dfm.json` and plate files were copied from the
   main checkout's `build/coupons/` (the 2026-11-10 build that the tranche-1 requests describe).
   Their regenerated `compile.json` is byte-identical to the main checkout's, all 126 t1 and 48
   hold STLs are byte-identical, and their rows of the new `plates.json` equal the old ones.
4. `coupons plates`, `coupons tables --plates build/coupons/plates.json`, and `coupons requests`
   with `--dest` pointed at a scratch file, so `approval-requests.md` was not written.

## Tranche figures

Slicer minutes and grams (`build/coupons/plates.json`); parts are printed pieces; coupons are the
coupons whose last part prints in that tranche.

| Tranche | Before (2026-11-14): plates, time, grams, parts, coupons | After (2026-11-16) |
|---|---|---|
| t1 | 9, 27:21, 298 g, 126, 28 | unchanged |
| t2 | 8, 66:52, 663 g, 301, 63 | 8, 67:04, 662 g, 300, 62 |
| t3 | 4, 24:20, 550 g, 147, 39 | 4, 24:06, 546 g, 145, 37 |
| hold | 4, 18:37, 450 g, 48, 6 | unchanged |
| all | 25, 137:10 | 25, 137:08 |

## Per plate

Only these plates changed; t2 `plate-pla`, `plate-pla-2`, `plate-pla-infill93`, `plate-tpu95a`,
`plate-tpu95a-infill12` and t3 `plate-petg`, `plate-petg-2` carry the same parts with the same
time and grams.

| Plate | Before: parts, time, grams | After | Parts moved |
|---|---|---|---|
| `t2/plate-tpu95a-2` | 99, 26:45, 207.2 g | 105, 28:59, 221.6 g | out: csc_tpu_default, csc_tpu_sharp, csc_tpu_blunt (two tips each), tip_corner_scraper_e3 tip; in: csl_tpu_default, csl_tpu_neck08, csl_tpu_neck20 (two tips each), log_spiral_e1 f0_seg03 to f0_seg05 and f0_tip, log_spiral_e3 f0_seg00 to f0_seg02 (from `plate-tpu95a-3`) |
| `t2/plate-tpu95a-3` | 34, 5:48, 42.0 g | 27, 3:46, 26.9 g | out: the seven log_spiral parts above |
| `t2/plate-tpu95a-infill45` | 6, 1:32, 14.2 g | 6, 1:33, 14.2 g | none; the slicer gave 5,551 s against 5,550 s, which rounds across 92.5 min |
| `t3/plate-petg-3` | 26, 3:28, 88.1 g | 25, 3:16, 85.4 g | out: tip_corner_scraper_e2 tip |
| `t3/plate-petg-4` | 93, 10:42, 160.4 g | 92, 10:41, 159.5 g | out: csc_petg_default (two tips), tip_corner_scraper_e1 tip; in: csl_petg_default (two tips) |

The longest t2 plate grows from 26:45 to 28:59 because the packer now fits seven log_spiral parts
onto it that sat on `plate-tpu95a-3` before; the tranche total moves by 12 minutes.

## Checks

- No retired or withdrawn coupon on any t2 or t3 plate: no `wb_*`, `mi_*` (the kept
  `mi_plain_reference` is t1), `wrist_waterbomb_e*`, `tip_corner_scraper_e*` or `csc_*` wedge part.
  `csc_ref_pad_plain`, the plain-pad reference, stays in t1.
- Every `csl_*` coupon is placed once: both tips of `csl_tpu_default`, `csl_tpu_neck08` and
  `csl_tpu_neck20` on `t2/plate-tpu95a-2`, both tips of `csl_petg_default` on `t3/plate-petg-4`.
  No part name occurs twice across the 25 plates; the 300 t2 and 145 t3 parts of the groups'
  `compile.json` are all placed, and the packing replay matches the slicer's part count per plate.
- Bed: extrusion bounds of each plate's G-code (moves after `MACHINE_START_GCODE_END`) against the
  extruder printable area in the 3mf's own `project_settings.config` (H2D: left nozzle X 0 to 325,
  right X 25 to 350, Y 0 to 320; height 320 and 325 mm). Smallest margin 14.4 mm
  (`t3/plate-petg-4`, 269.7 x 165.6 mm with brims), then 14.9 (`t2/plate-tpu95a`), 16.4
  (`t2/plate-tpu95a-2`, 263.1 x 253.5 mm); all others 22 mm or more. Tallest 34.0 mm. Top views:
  `docs/decisions/fig/2026-11-16-coupon-t2-t3-plates.png` (coupon parts only).
- DfM: t2 fails on the same three thin bristle tips as before (pad_bristle_e2 0.79 mm,
  bristle_rake20 0.75 mm, bristle_rake40 0.61 mm, against the 0.8 mm TPU wall rule), which are
  thin-feature tests; t3 passes.
- Tranche 1: `git diff` shows no change to `approval-requests.md`, to any t1 coupon entry of
  `manifest.yaml` or to a t1 row of the README.

## What changed in the files

- `hardware/calibration/coupon-plates/approval-requests-later.md`: regenerated t2 and t3 sections;
  one header sentence pointing here. The held list keeps its committed `9:28` for
  `hold/plate-pla` (the regenerator rounds the same slice to 9:27, noted on 2026-11-14).
- `hardware/calibration/coupon-plates/manifest.yaml`: regenerated. The only diff is the order of
  the three `tip_corner_scraper_e*` entries under `skipped` (generator order instead of the
  hand-placed order of 2026-11-14); no coupon entry changed.
- `hardware/calibration/coupon-plates/README.md`: the t2 and t3 rows of the tranche table and the
  plate table, two prose lines. The coupon table already matched `coupons tables` row for row.
- `docs/decisions/fig/2026-11-16-coupon-t2-t3-plates.png`, this entry.

## Open

1. `approval-requests.md` (tranche 1, waiting on Raman's `mi_plain_reference` answer) still says,
   in its "Later tranches" lines, t2 8 plates, 66:52, 663 g and t3 4 plates, 24:20, 550 g. Left
   untouched as dispatched; the new figures are t2 67:04, 662 g and t3 24:06, 546 g. Fix together
   with the tranche-1 answer.
2. `pad_friction.tip_corner_scraper` is now unlocked and checked by no tranche. Before, t3
   unlocked it (the wedge elites `tip_corner_scraper_e1`, `e2`, tip_drag) and t2 checked it (`e3`,
   held out). The `csl_*` coupons are `corner_wipe` comparisons and `neck_bend` measurements that
   fit nothing. The value stays at `source: default` until the per-brick archive is re-run on the
   lip (sim-engineer) and its elites become coupons, or a params key for the lip is named.
3. The plate files are git-ignored. The orchestrator rebuilds t2 and t3 in the main checkout
   before printing them (`coupons build --slice` re-slices t1 too, which gives the same t1 plates
   with the one-minute rounding noted above).

## Tests

`uv run pytest -q -n 8` over the coupon, plate and manifest tests (`tests/cad/test_coupons.py`,
`test_coupon_lock_keys.py`, `test_tip_corner_scraper.py`, `test_tip_corner_scraper_lip.py`,
`test_coupler.py`, `test_coupler_strip.py`, `test_nail_geometry.py`, `test_pad_microspine.py`,
`test_pad_tread.py`, `test_rolling_contact.py`, `test_root_height.py`, `test_tip_section.py`,
`test_wrist_buckle_ring.py`, `tests/test_fit_coupons.py`, `tests/grammar/test_retired_bricks.py`):
517 passed. Then `uv run pytest tests/cad -q`: 1,624 passed, 1 skipped.
