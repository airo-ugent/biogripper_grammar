# 2026-11-17: coupon tranches 2 and 3 re-sliced with the pre-bent-lip scraper coupons

Cad-engineer (Opus), dispatched by the Fable orchestrator. Worktree branch
`worktree-agent-aa7ffc02009610b7e` from main 455b30b, written 2026-11-17 from 13:40 CET. Nothing
printed, nothing sent to a printer or the USB stick, no Slack post, no Qwen. No brick template,
brick YAML, bench, archive or sim code changed. Tranche 1 untouched (checks below). Francis can
change any of this.

## Why

Two changes of today reached the coupon set after Monday's re-slice
(`2026-11-16-coupon-tranches-2-3-reslice.md`):

- `2026-11-17-scraper-prebend-archive-rerun.md` replaced the tip_corner_scraper archive. Its three
  calibration elites become the `tip_corner_scraper_e1` to `e3` coupons. The committed manifest
  still listed e1 to e3 under `skipped` with the reason "legacy elite without form", which was
  already wrong after the archive of 2026-11-16.
- `2026-11-17-scraper-lip-prebend.md` added `form: tooth_prebent` and proposed one coupon at the
  defaults.

## Decisions

**(a) `csl_tpu_prebent`, orchestrator's decision, recorded here.** One new variant in
`hardware/calibration/coupons.yaml` `coupons.tip_corner_scraper`: `{form: tooth_prebent}` at the
brick defaults, TPU 95A (the YAML default material), two tips like every `csl_*` pair, not held
out. Its measurement purpose is that of `csl_tpu_default` (inspection, `neck_bend`, `corner_wipe`
against `csc_ref_pad_plain`) plus two items written into the entry's `measure:` block, where the
other coupons have theirs:

- inspection: the as-printed crown angle against `prebend_deg` (7.0 deg dorsal at the defaults;
  `csl_tpu_default` on the same photo reads 0) and the nose past `length_mm` (0.21 mm, 18.21 mm
  overall; the built STL is 18.205 mm);
- `press_5n` (new, for `csl_tpu_prebent` and `csl_tpu_default`): does a 5 N press into the S4
  corner close the slit onto the stop, at 0 and +10 deg, and the crown angle under the press. The
  archive's [1,2] elite (neck 1.90 mm) never reaches its stop in simulation. The `stop_side` line
  of `neck_bend` now names both stop angles (7.8 deg tooth, 7.0 deg pre-bent).

**Tranche: 2, not 3.** The dispatch and the pre-bend entry say "tranche 3, next to the other `csl_*`
pieces". The TPU `csl_*` pieces are in tranche 2: `coupons.tranche_of` puts every non-PETG coupon
of a family outside tranche 1 in t2, and t3 is the PETG tranche (PETG on the right nozzle after the
spool swap, where no TPU part can print). The rule placed `csl_tpu_prebent` on
`t2/plate-tpu95a-2`, the plate of `csl_tpu_default`, `csl_tpu_neck08` and `csl_tpu_neck20`, which
is what "measured on the same plate" asks for. Only `csl_petg_default` is in t3.

**(b) The PETG scraper elites fit nothing.** By the generic elite rule every tip elite "fits"
`pad_friction.<family>`. `CalibParams.pad_friction` gives a PETG tip_corner_scraper geom
`segment_friction.petg` (0.4), not `pad_friction.tip_corner_scraper` (0.6, the TPU lip), and the
manifest predicted 0.4 for e1 and e2. `scripts/fit_coupons.py` would have scaled the TPU value by a
PETG drag ratio. `coupons.elite_coupons` now writes, for a tip_corner_scraper elite whose material
is not TPU 95A, `fits: "none: a PETG lip takes segment_friction.petg in the MJCF ...; drag reported
against it, not fitted here"`, which `fit_coupons.py` skips (no params key). Seven lines in
`biogripper/compiler/cad/coupons.py`; no other family and no tranche-1 coupon changes (manifest
diff below).

## Scraper coupons

`coupons.expand` on the committed archive picks exactly the three elites the sim-engineer listed
(test `test_archive_elite_coupons_are_the_listed_elites`). Tip coupons carry no design id (they are
not compiled designs), so the STL sha256 identifies the geometry.

| Coupon | Cell | Parameters | Held out | Fits | Tranche, plate | STL sha256 (first 12) |
|---|---|---|---|---|---|---|
| `tip_corner_scraper_e1` | [0,0] | PETG, tooth, length 24.266, lip_width 8.0, lip 1.394, wedge 45, lip_radius 1.386, neck 1.146 | no | none (PETG) | t3, `plate-petg-4` | 36b121300c37 |
| `tip_corner_scraper_e2` | [6,0] | PETG, tooth, length 30.0, lip_width 22.988, lip 1.659, wedge 49, lip_radius 0.776, neck 1.737 | no | none (PETG) | t3, `plate-petg-3` | 9c9b5d8b2389 |
| `tip_corner_scraper_e3` | [3,1] | TPU 95A, tooth_prebent, length 29.103, lip_width 12.207, lip 2.76, wedge 60, lip_radius 1.217, neck 1.36 | yes | `pad_friction.tip_corner_scraper` (check) | t2, `plate-tpu95a-2` | 9ca97fc57717 |
| `csl_tpu_prebent` (new) | - | `{form: tooth_prebent}`, defaults | no | none (comparison) | t2, `plate-tpu95a-2` | 90f0420c2c07 |
| `csl_tpu_default` | - | `{form: tooth}` | no | none | t2, `plate-tpu95a-2` | a98c2287d2b9 (unchanged) |
| `csl_tpu_neck08` | - | `{form: tooth, neck_mm: 0.8}` | no | none | t2, `plate-tpu95a-2` | 0a5d9e9eb120 (unchanged) |
| `csl_tpu_neck20` | - | `{form: tooth, neck_mm: 2.0}` | yes | none | t2, `plate-tpu95a-2` | 0bab98706b26 (unchanged) |
| `csl_petg_default` | - | `{form: tooth, material: petg}` | no | none | t3, `plate-petg-4` | a98c2287d2b9 (unchanged) |

Monday's three elites (2026-11-16 archive, all `form: tooth`: PETG 60 deg, PETG 48 deg, TPU
51 deg) are not built. They were never on a plate (Monday's plates skipped them), the expansion now
reads only the new archive, and the e1 to e3 STLs on the plates differ from every older build
(main checkout `build/coupons/parts/`, 2026-11-10: 88c8245754cb, 6642502f8f58, 7b07e19448e0).
`csl_tpu_default` and `csl_petg_default` share one STL: the template does not draw the material.
The built e3 is 29.41 mm long (length 29.103 + the pre-bent nose, 0.31 mm) and 10.05 mm high.

## What changed against Monday

| | 2026-11-16 | 2026-11-17 |
|---|---|---|
| coupons built (all tranches) | 133, 132 in the committed manifest after today's `mi_plain_reference` drop (e1 to e3 skipped) | 136 (+3 scraper elites, +`csl_tpu_prebent`) |
| t2 parts / coupons completed | 300 / 62 | 303 / 64 |
| t3 parts / coupons completed | 145 / 37 | 147 / 39 |
| manifest `skipped` | 19 entries, 3 of them "legacy elite without form" | 16 entries, no tip_corner_scraper entry |

Parts moved (Monday's plate texts against the new `plates.json`); every other plate carries the
same parts:

| Plate | Monday: parts, time, grams | Now | Parts moved |
|---|---|---|---|
| `t2/plate-tpu95a-2` | 105, 28:59, 221.6 g | 99, 26:39, 206.1 g | in: `csl_tpu_prebent` tip_1, tip_2, `tip_corner_scraper_e3` tip; out: log_spiral_e1 f0_seg01 to f0_seg05 and f0_tip, log_spiral_e3 f0_seg00 to f0_seg02 (nine parts, to `plate-tpu95a-3`) |
| `t2/plate-tpu95a-3` | 27, 3:46, 26.9 g | 36, 6:28, 46.8 g | in: the nine log_spiral parts |
| `t3/plate-petg-3` | 25, 3:16, 85.4 g | 26, 3:34, 89.0 g | in: `tip_corner_scraper_e2` tip |
| `t3/plate-petg-4` | 92, 10:41, 159.5 g | 93, 10:45, 160.4 g | in: `tip_corner_scraper_e1` tip |

The shelf packer sorts parts by depth; three new tips on the TPU plate pushed nine log_spiral parts
to the third TPU plate, which undoes Monday's move. The unchanged plates re-sliced within one
minute and 0.05 g of Monday's (multi-threaded slicer, as noted on 2026-11-17 for tranche 1).

## Per plate (H2D, as planned on Monday)

Profiles of `hardware/print-profiles/materials.yaml`: `Bambu Lab H2D 0.4 nozzle`, `0.20mm Standard
@BBL H2D`; PLA on the left nozzle (0.2 mm layers), TPU 95A and PETG on the right (TPU 0.15 mm
layers with the project overrides, PETG 0.2 mm), textured PEI, 255 mm coupon row. Times are the
slicer's rounded to the minute as in the request texts (seconds in `tranches-2-3-h2d.yaml`).
Margins: extrusion bounding box of the G-code (all layers, brims and supports, start G-code
excluded) to the plate's nozzle area from the 3mf's own `extruder_printable_area` (left X 0 to 325,
right X 25 to 350, Y 0 to 320). The H2D profile has no bed exclusion area.

| Plate | Parts | Time | Grams | Extrusion x, y, height (mm) | Margins L, R, F, B (mm) | sha256 (first 12) |
|---|---|---|---|---|---|---|
| `t2/plate-pla` | 22 | 4:24 | 121.8 | 250.0 x 241.4, 34.0 | 50.0, 25.0, 43.8, 34.8 | 5369b05e9c31 |
| `t2/plate-pla-2` | 105 | 6:17 | 125.7 | 249.6 x 138.3, 20.0 | 50.2, 25.2, 91.3, 90.4 | 24f49dbdfe94 |
| `t2/plate-pla-infill93` | 6 | 0:44 | 12.1 | 204.6 x 3.8, 15.2 | 72.7, 47.7, 158.1, 158.1 | 9374cfae966b |
| `t2/plate-tpu95a` | 23 | 20:35 | 134.6 | 262.0 x 249.4, 33.0 | 14.2, 48.8, 35.3, 35.3 | a4ee5c6fea72 |
| `t2/plate-tpu95a-2` | 99 | 26:39 | 206.1 | 256.4 x 251.0, 32.0 | 23.8, 44.8, 36.0, 33.0 | 42a219c0039a |
| `t2/plate-tpu95a-3` | 36 | 6:28 | 46.8 | 246.6 x 38.2, 27.4 | 26.7, 51.7, 140.9, 140.9 | 0cb7e92702d5 |
| `t2/plate-tpu95a-infill12` | 6 | 0:47 | 5.4 | 189.0 x 6.0, 6.0 | 55.5, 80.5, 157.0, 157.0 | f558d62ece16 |
| `t2/plate-tpu95a-infill45` | 6 | 1:32 | 14.2 | 176.4 x 19.6, 6.0 | 61.8, 86.8, 150.2, 150.2 | 89e736ba469e |
| t2 total, 8 plates | 303 | 67:26 | 666.7 | | | |
| `t3/plate-petg` | 10 | 3:51 | 124.5 | 254.6 x 203.8, 12.6 | 22.7, 47.7, 58.1, 58.1 | ff162a237b99 |
| `t3/plate-petg-2` | 18 | 6:19 | 176.6 | 254.6 x 246.8, 18.0 | 22.7, 47.7, 36.6, 36.6 | aabb145da95b |
| `t3/plate-petg-3` | 26 | 3:34 | 89.0 | 252.6 x 249.2, 23.0 | 23.7, 48.7, 35.4, 35.4 | 17c975b3eafd |
| `t3/plate-petg-4` | 93 | 10:45 | 160.4 | 268.8 x 168.0, 22.0 | 14.5, 41.7, 76.2, 75.8 | ea992f1d4d06 |
| t3 total, 4 plates | 147 | 24:29 | 550.4 | | | |

## Tranche figures

| Tranche | 2026-11-16: plates, time, grams, coupons | 2026-11-17 |
|---|---|---|
| t1 | 9, 27:21, 298 g, 28 (H2D TPU plates) | approved 2026-11-17: 9, 26:41, 293 g, 27 (TPU on the P1S); not touched |
| t2 | 8, 67:04, 662 g, 62 | 8, 67:26, 667 g, 64 |
| t3 | 4, 24:06, 546 g, 37 | 4, 24:29, 550 g, 39 |
| hold | 4, 18:37, 450 g, 6 | unchanged |
| all | 25, 137:08, 1,956 g | 25, 137:53 and 1,965 g on Monday's basis (t1 at 27:21, 298 g); 137:13 and 1,960 g with tranche 1 as approved |

t2 now completes the held-out check of `pad_friction.tip_corner_scraper` (e3); t3 unlocks nothing new
(decision b). The unlock lists are otherwise as on Monday (`coupons tables`).

## Checks

- **Tranche 1 unchanged.** `git diff --stat` on `tranche-1-p1s.yaml`, `renders/t1-p1s-*.png` and
  `approval-requests.md` down to its "Later tranches" lines: no change to tranche-1 files; in
  `approval-requests.md` only the two t2 and t3 lines changed. The manifest diff is the three
  `tip_corner_scraper_e*` entries and `csl_tpu_prebent` added under `coupons` and the three stale
  skip entries removed; no other coupon entry changed (tranche-1 entries included). The 18 files of
  the main checkout's `build/coupons/tranche-1-p1s/` (7 plates and the manifest), `t1/compile.json` and
  the 9 `t1/*.gcode.3mf` match their sha256 taken before this work (`sha256sum -c`, 18 OK) after
  the copy into the main tree. The regenerated t1 group has 124 parts: the 126 of the main
  checkout's 2026-11-10 `t1/compile.json` less the two `mi_plain_reference` tips (dropped this
  morning), nothing else; all 124 t1 and 48 hold STLs are byte-identical to the main checkout's.
  t1 and hold were not sliced; their slice results were copied from the main checkout into the
  worktree's git-ignored build folder.
- **Existing `csl_*` unchanged.** The STLs of `csl_tpu_default`, `csl_tpu_neck08`,
  `csl_tpu_neck20` and `csl_petg_default` (both tips each) built on this branch equal those of a
  build of 455b30b before any change (sha256 in the table above); their manifest entries
  (params, group, parts, no design id) did not change. `tests/cad/test_tip_corner_scraper_prebend.py`
  pins the tooth STLs against b0dd39f and still passes.
- **Bed.** All 12 plates inside their nozzle area, smallest margin 14.2 mm (`t2/plate-tpu95a`,
  left), then 14.5 mm (`t3/plate-petg-4`, left); Monday reported 14.9 and 14.4 for the same plates
  (placement differs by the re-slice). The slicer's `outside` flag is false on every plate.
  `t2/plate-tpu95a-2` was turned by -90 deg by the slicer's arrange (3mf build transform); the
  render script places labels through that transform. No packed bounding boxes overlap on any
  plate. Tallest plate 34.0 mm.
- **Slicer warnings.** `Metadata/slice_info.config` of every plate carries no `<warning>`; the
  slicer wrapper returned status ok for all 12 plates. No diagnostic re-slice with kept logs was
  run (tranche 1 did one; its only log lines were the headless display errors).
- **Renders.** First-layer top views from the G-code, one per plate,
  `hardware/calibration/coupon-plates/renders/t2-h2d-<plate>.png` and `t3-h2d-<plate>.png`
  (`scripts/coupons_h2d_plates.py`, new). Looked at one by one: all parts inside the bed and the
  nozzle area, no part overlaps, labels on their parts (some labels of the dense TPU and PETG plates
  overlap each other, not the parts). On `t3/plate-petg-4` and `t2/plate-tpu95a-2` the brims of
  neighbouring parts merge, as on Monday's plates.
- **DfM** (no Qwen): t2 fails on the same three thin bristle tips as before (pad_bristle_e2 0.79 mm,
  bristle_rake20 0.75 mm, bristle_rake40 0.61 mm under the 0.8 mm TPU rule), thin-feature tests;
  t3 passes. The new tips pass.
- **Copies.** The 8 t2 and 4 t3 `.gcode.3mf` and a `manifest.yaml` per tranche were copied into
  the main checkout's `build/coupons/t2/` and `t3/`. Nothing else was written in the main tree.

## Risks

- **Stale files in the main checkout.** `build/coupons/t2/` still holds `plate-tpu95a-4` and
  `plate-tpu95a-infill5` (2026-10-20), `t3/` holds `plate-petg-5`, `plate-petg-6` and
  `plate-petg-infill41` (2026-10-20 and 2026-11-10), and the t2 and t3 `compile.json`, `slice.json`,
  `dfm.json` and `slice/` there are the 2026-11-10 build. They were not deleted (the dispatch
  allowed overwriting only). Only the files named in each folder's `manifest.yaml` are the
  current plates; the stale ones should be removed before anyone prints from those folders.
- **Pre-bent crown as printed.** No TPU 95A slit minimum is measured; a 0.6 mm slit over 16 mm may
  fuse. The crown angle on the print may differ from 7.0 deg (TPU relaxes after removal); the
  coupon measures exactly that.
- **e3 does not show the pre-bend's gain** (60 deg lip, 0.57 mm at +10 deg in the probe). It is a
  held-out friction check and a pre-bend print check, not the corner-gain demonstration
  (`csl_tpu_prebent` is).
- **Long TPU plates.** `t2/plate-tpu95a-2` (26:39, 99 parts) and `t2/plate-tpu95a` (20:35) are
  unchanged in kind from Monday; stringing and lifted small parts remain the likely faults.

## Open

1. **No coupon fits `pad_friction.tip_corner_scraper`.** The only TPU scraper elite (e3) is held
   out; the PETG elites measure PETG (decision b); the `csl_*` coupons are comparisons. The value
   stays `source: default` (0.6) until a non-held-out TPU coupon is added or the corner_wipe log
   records the drag force (`params.yaml` comment). Second pre-bent elite [1,1] (23 deg, 1.39 mm at
   +10 deg) would be such a coupon if the orchestrator adds it by hand.
2. **`tests/cad/test_templates.py` needs an allowance for the pre-bent nose** (0.08 to 0.35 mm past
   `length_mm`, up to 0.05 mm below and 0.16 mm above the section) once `tip_corner_scraper`
   reaches `available`; today the brick is `template` and that test does not run on it.
3. Moving tranche 2 or 3 to the P1S is a human choice; the texts here are H2D texts.
4. The `accept:` line of the coupons.yaml entry names `csl_tpu_default` or `csl_petg_default`; the
   brick-curator decides whether `csl_tpu_prebent` counts toward `available`.

## Files

- `hardware/calibration/coupons.yaml`: `csl_tpu_prebent` variant, its inspection line, the
  `stop_side` angles and `press_5n` under `measure.neck_bend`, three header comment lines.
- `biogripper/compiler/cad/coupons.py`: decision (b), seven lines in `elite_coupons`.
- `hardware/calibration/coupon-plates/manifest.yaml` (regenerated by `coupons build`),
  `tranches-2-3-h2d.yaml` (new), `README.md` (intro, tranche plan, t2 and t3 rows of the tranche
  and plate tables, four coupon rows), `approval-requests-later.md` (regenerated t2 and t3 drafts,
  hand-edited header and headings marking them as drafts, not asked), `approval-requests.md` (the
  two "Later tranches" lines for t2 and t3 only), `renders/t2-h2d-*.png`, `renders/t3-h2d-*.png`
  (new, 12).
- `scripts/coupons_h2d_plates.py` (new): bounds, margins, warnings, renders and manifests of H2D
  coupon plates.
- `tests/cad/test_tip_corner_scraper.py`: the coupon entry test updated; three new tests (the
  archive elites as listed, `csl_tpu_prebent` builds two TPU tips in t2, the committed manifest).
  `tests/slice/test_coupons_h2d_plates.py` (new): the helpers and the committed t2 and t3 manifest.

## Tests

`uv run --extra dev --env-file ~/.config/biogripper/env pytest <paths> -q -n 8`, output to a file:

- the coupon, plate and manifest set of the 2026-11-16 and 2026-11-17 entries
  (`tests/cad/test_coupons.py`, `test_coupon_lock_keys.py`, `test_tip_corner_scraper.py`,
  `test_tip_corner_scraper_lip.py`, `test_tip_corner_scraper_prebend.py`, `test_coupler.py`,
  `test_coupler_strip.py`, `test_nail_geometry.py`, `test_pad_microspine.py`, `test_pad_tread.py`,
  `test_rolling_contact.py`, `test_root_height.py`, `test_tip_section.py`,
  `test_wrist_buckle_ring.py`, `tests/test_fit_coupons.py`, `tests/grammar/test_retired_bricks.py`)
  plus `tests/slice`: 692 passed. The first run had one failure that is on main as well:
  `test_tip_corner_scraper_lip.py::test_sampler_and_genome_draw_the_lip` decoded genomes of equal
  genes, which since 08eb700 (`ParamSpace.decode` couples by default) turn a PETG pre-bend into the
  tooth. The test now checks the raw genome with `couple=False` and the coupling separately.
- `tests/cad`: 1,717 passed, 1 skipped.
- `tests/sim/test_bench_corner_scraper.py`, `tests/mjcf/test_corner_scraper_prebend.py`: 19 passed.

`scripts/make_catalogue.py` regenerated 21 catalogue pages (plate times and the new scraper
coupons).

## How it was run

1. Baseline `uv run --env-file ~/.config/biogripper/env biogripper coupons build --out <scratch>
   --manifest <scratch>` on 455b30b (135 coupons, 620 parts; e1 to e3 already expand).
2. The two edits above, then `biogripper coupons build --out build/coupons` (136 coupons, 622
   parts; writes the manifest).
3. `coupons_cli.slice_group` on `build/coupons/t2/compile.json` and `t3/compile.json` only (115 s
   and 63 s), `coupons plates`, `coupons tables --plates build/coupons/plates.json`, `coupons
   requests` with `--dest` and `--later` in scratch, then `scripts/coupons_h2d_plates.py`.
