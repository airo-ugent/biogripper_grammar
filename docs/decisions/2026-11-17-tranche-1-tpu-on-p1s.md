# 2026-11-17: calibration tranche 1 approved; its TPU 95A plates re-sliced for the P1S, mi_plain_reference dropped

Cad-engineer (Opus), dispatched by the Fable orchestrator. Worktree branch
`worktree-agent-a72568c47f8ecf288` from main b0dd39f, written 2026-11-17 from 12:07 CET. Nothing
printed, nothing sent to a printer or the USB stick, no Slack post, no Qwen.

## Approval

Raman in `#request`, 2026-11-17 12:06 CET, thread ts 1794913538.542929, verbatim: "approved, P1S,
drop". The orchestrator's reading, which this entry implements:

- tranche 1 (batch 1) of the calibration coupons is approved, print class `calibration`;
- its 7 TPU 95A plates print on the Bambu P1S, hand-started by Raman from the USB stick, without
  the camera workflow;
- `mi_plain_reference`, the pick control of the retired pad_miura
  (`docs/decisions/2026-11-14-retire-waterbomb-miura.md`), is dropped from the batch;
- the 2 PLA plates (`plate-pla`, `plate-pla-infill93`) stay as sliced on 2026-11-10 for the H2D.

## What changed against the plate pass v9 (2026-11-10)

| | Pass v9 (approved request texts) | Now |
|---|---|---|
| PLA plates | 2 on the H2D, 4:04 and 0:44, 124.0 g | unchanged, not re-sliced (same files) |
| TPU 95A plates | 7 on the H2D right nozzle, 22:34, 173.6 g, 98 parts | 7 on the P1S, 21:54, 168.7 g, 96 parts |
| Packing | 255 mm coupon row, H2D bed | 225 mm square, P1S bed |
| Coupons on TPU plates | 27 coupons plus ll_carrier | 26 plus ll_carrier (mi_plain_reference out) |
| Tranche 1 | 9 plates, 27:21, 298 g, 28 coupons | 9 plates, 26:41, 293 g, 27 coupons |

Unchanged: every coupon's geometry, parameters and design id, the parts' print orientation, the
TPU 95A settings (0.15 mm layers, 0.2 mm first layer, 3 walls, 240 C, 3.2 mm3/s, 8 % gyroid or the
coupon's own infill, tree supports on the plate only) and the 10 params.yaml values tranche 1
unlocks (mi_plain_reference fitted nothing).

Layer height: the dispatch said 0.2 mm unless the plate definition says otherwise. The `tpu95a`
entry of `hardware/print-profiles/materials.yaml` sets 0.15 mm, the approved H2D plates were
sliced at 0.15 mm (their `project_settings.config`), and so was the first finger's P1S plate, so
the P1S plates keep 0.15 mm. A 0.2 mm slice would print a different coupon from the one the
archives predict for the bench comparison.

## How

1. `uv run --env-file ~/.config/biogripper/env biogripper coupons build --out build/coupons`
   (no `--slice`). The regenerated `build/coupons/t1/compile.json` was byte-identical to the main
   checkout's (the 2026-11-10 build the approval texts describe), and so were all 126 tranche-1
   STLs (sha256).
2. `scripts/coupons_p1s.py` (new): keeps the TPU 95A parts of `t1/compile.json` less the two
   `mi_plain_reference` tips, packs them to 225 mm (`coupons_cli.PLATE_ROW_MM`, read at call time)
   and calls `coupons_cli.slice_group`, the path of `coupons build --slice`: `slice_sh.slice_parts`
   (the `biogripper slice` wrapper around `~/tools/bambu-agent/scripts/slice.sh`), one plate per
   print group (material plus infill), then the DfM critic without Qwen. Mapping:
   `hardware/print-profiles/materials-p1s.yaml` (new; the first finger's P1S mapping of 2026-11-09,
   `Bambu Lab P1S 0.4 nozzle`, `0.20mm Standard @BBL X1C`, `Generic TPU`, textured PEI, with the
   H2D `tpu95a` overrides; the script refuses to run if the two override blocks differ). Then per
   plate: G-code extrusion bounds, slicer warnings, a first-layer render and the manifest row.
3. `RETIRED_KEEP` emptied in `biogripper/compiler/cad/coupons.py`, so a rebuild skips
   `mi_plain_reference` like the other pad_miura coupons (below). Rebuilt with it: `t1/compile.json`
   loses exactly the two `mi_plain_reference` tips; no other part record changes, and the PLA part
   set equals the approved PLA plates'.

### Why 225 mm and two mixed plates

The P1S profile's printable area is 0 to 256 mm in X and Y, with a bed exclusion zone at the front
left (X 0 to 18, Y 0 to 28 mm, the purge area). The H2D `plate-tpu95a` measured 252.3 x 244.0 mm;
on the P1S it would leave 1.9 mm per side in X and could not avoid the exclusion zone. Packed to
225 mm, the 69 parts of the two mixed H2D plates (less the Miura tips) still fit on two plates, so
no plate was added: plate 1 is full (224.4 x 204.6 mm of extrusion), plate 2 has room (213.0 x
100.2 mm). The parts moved between the two mixed plates (the H2D `plate-tpu95a` had 44 parts, now
33; `-2` had 27, now 36); the five infill plates carry the same parts as before.

## Per plate

Files in the main checkout: `build/coupons/tranche-1-p1s/` (git-ignored; also the manifest).
Manifest, committed: `hardware/calibration/coupon-plates/tranche-1-p1s.yaml`. Top views (first
layer from the G-code, part names, bed and exclusion zone):
`hardware/calibration/coupon-plates/renders/t1-p1s-<nn>-<plate>.png`. Times are the slicer's
prediction, seconds dropped. Margins are the distances from the extrusion bounding box (all
layers, supports included, start G-code purge excluded) to the bed edges, left, right, front, back.

| Order, file | Coupons (design id) | Time | Grams | Footprint, height (mm) | Margins L, R, F, B (mm) | sha256 |
|---|---|---|---|---|---|---|
| 01 `t1-p1s-01-tpu95a.gcode.3mf` | vertebra_e1 (8c31ddee4a51), e2 (60937a38bfc7), e3 (a0bf514134fb), vertebra_fw_check (cd2ef2895177), vertebra_hrl_fit (2312796767c0): loops and return strips; fin_ray_e1 (51ada136930e) segments and tip; wipe_pinch (ee87183ac012) loops; ll_carrier (cfd08e0de7ef) strip; ll_c41, ll_c47_cl0, ll_c47_cl05, ll_c47_t08, ll_c64; ratchet_default strip; clearance_tpu95a; pad_bristle_e1, pad_scales_e3, tr_plain_reference, pc_plain_reference, csc_ref_pad_plain (2 tips) | 9:24 | 67.12 | 224.4 x 204.6, 31.9 | 15.7, 15.9, 29.3, 22.1 | d421af86baba01e0d7ea9293a4a99c1956333492c02a3549494c54ab631dcbf2 |
| 02 `t1-p1s-02-tpu95a-2.gcode.3mf` | flexure_e1 (cb359d621bed), e2 (8482d4a9c1eb), e3 (f746a6dbc8b6) segments and tips; strip_tensile s1 to s3; wipe_pinch (ee87183ac012) tips and seg00; tips of vertebra_e1, e2, e3, vertebra_fw_check, vertebra_hrl_fit; ll_carrier (cfd08e0de7ef) f0_seg04, f0_seg05; ratchet_default pawl | 6:23 | 53.36 | 213.0 x 100.2, 30.1 | 21.5, 21.5, 75.9, 79.9 | 0634f01bd640ee00198f7cc5ee1d8377181032b3d0c3dd29df76305e142b18c1 |
| 03 `t1-p1s-03-tpu95a-infill5.gcode.3mf` | vertebra_fw_check (cd2ef2895177) 6 segments, 5 % | 2:04 | 16.40 | 165.6 x 16.6, 14.2 | 45.2, 45.2, 117.7, 121.7 | 223173fe083d3b0101c099a2eda2ea7d577c19c418b8f86f1747c3f672c06422 |
| 04 `t1-p1s-04-tpu95a-infill10.gcode.3mf` | vertebra_hrl_fit (2312796767c0) 6 segments, 10 % | 0:49 | 5.60 | 204.6 x 5.6, 6.2 | 25.7, 25.7, 123.2, 127.2 | b3e239e46f21153b7e2b24e0c0464610638ba5dcd102f6a39816214fdefa0238 |
| 05 `t1-p1s-05-tpu95a-infill12.gcode.3mf` | vertebra_e3 (a0bf514134fb) 6 segments, 12 % | 0:46 | 5.37 | 189.0 x 6.0, 6.0 | 33.5, 33.5, 123.0, 127.0 | f96b0f07b60a3da7f2582f5551c2b4af1a3aa5ffb20f071c3ce2c984c5730721 |
| 06 `t1-p1s-06-tpu95a-infill15.gcode.3mf` | pad_plain_e1, e2, e3 tips, 15 % | 0:55 | 6.83 | 75.2 x 9.6, 15.9 | 90.4, 90.4, 121.2, 125.2 | aad8e6856c47923304bf6ab11897f3646738ceea2ec8b217269cfea69fc04b82 |
| 07 `t1-p1s-07-tpu95a-infill45.gcode.3mf` | vertebra_e1 (8c31ddee4a51) 6 segments, 45 % | 1:29 | 13.99 | 176.4 x 19.6, 6.0 | 39.8, 39.8, 116.2, 120.2 | 70958004d5c646d7ac2616cb4e8a006fbfa4b4d1ea9d069b908aabde9623a49d |
| Total, 7 plates, 96 parts | | 21:54 | 168.7 | | | |

Print order: the two mixed plates first (they carry the return strips, loops, link-loop parts and
reference tips that need the longest checks), then the infill plates in infill order. Plate 1 is
the overnight plate.

## Checks

- **Ids before and after.** Approved TPU parts (the main checkout's `build/coupons/plates.json`,
  t1 TPU rows): 98. P1S plates: 96. Removed: `mi_plain_reference__tip_1`, `mi_plain_reference__tip_2`;
  added: none. Every one of the 96 STLs is byte-identical to the approved build. Each part name
  occurs once across the 7 plates; the packing replay matches the slicer wrapper's part count on
  every plate.
- **Bed.** Smallest margin to a bed edge 15.7 mm (plate 1, left). No extrusion point inside the
  exclusion zone on any plate; plate 1's front edge is at Y 29.3 mm, 1.3 mm behind the zone (the
  slicer's arrange moved the plate back to clear it: centred, it would have started at Y 25.7).
  The slicer's `outside` flag is false on every plate. Tallest plate 31.9 mm of the P1S's 250 mm.
  The slicer placed every plate object without rotation (checked from the 3mf build transform).
- **Slicer warnings.** Quoted per plate from `Metadata/slice_info.config` and, in a diagnostic
  re-slice of the same plate STLs with a copy of `slice.sh` that keeps its log, from `result.json`
  and `slice.log`: `"error_string": "Success."` and `"warning_message": ""` on all 7 plates. The
  logs carry two `[error]` lines on every plate from the headless run ("Wayland: Failed to connect
  to display", "glfwInit return error, code 65544"; no display, no effect on the G-code) and,
  on plates 1 and 2, internal `ZFiller: encounter idx from clip: <n>` lines (5 and 4); the plates
  sliced and their G-code covers all parts. The re-slice is not byte-identical (multi-threaded
  path order): the times differ by 1 to 5 s and the filament by under 0.01 g. The committed sha256
  are those of the delivered files.
- **First layer.** The renders were looked at one by one: all parts inside the bed, no overlaps,
  labels readable (narrow parts carry turned labels). The smallest first-layer contacts are the
  link-loop coupons on plate 1 (`ll_c41`, `ll_c47_cl0`, `ll_c47_t08`: 37 to 40 mm2 at 0.8 to 1.2
  mm height) and the ratchet pawl on plate 2 (44 mm2, 7 mm high). The vertebra loop pieces are
  small, upright, groups of about 3 x 7 mm footprints. These are the approved orientations; no part
  was turned for the P1S. The profile's `auto_brim` added no brim visible in the first layer.
- **DfM** (no Qwen, `build/coupons/t1-p1s/dfm.json`): fail on the one thin-feature test part, as
  approved: pad_bristle_e1 tip, 0.79 mm under the 0.8 mm TPU 95A wall rule.

## The print procedure on the P1S

As for the first finger (`docs/decisions/2026-11-09-first-finger-tpu-on-p1s.md`): the P1S answers
neither over the LAN nor the cloud and has no camera workflow here. Raman starts each plate by
hand from the USB stick, so the orchestrator takes no plate-clear or layer-3 snapshot and runs no
`bambu wait`. What still holds, per plate: the removal notice and the success-confirmation request
in `#request` (top level, approver tagged), a part counts as printed only after Raman (or Francis,
Elias) confirms, and each plate gets its own print-log entry `hardware/prints/<job>.yaml` with
printer `p1s`, print class `calibration`, the file name and sha256 from the manifest, the design
ids of its coupons, the slicer settings above, and Raman's inspection (key dimensions, defects,
mass). A coupon is measured only after its plates are confirmed; most coupons span plates (for
example vertebra_e1: loops and return strip on plate 1, tip on plate 2, segments on plate 7, root
on the H2D PLA plate).

## Risks

- **TPU stringing and first layer.** 33 parts on plate 1, many small, with travel between them:
  stringing between parts and a lifted link loop are the likely faults. The profile retracts 0.4
  mm at 240 C as on the first finger. A stringy coupon is cleaned by hand and noted in its
  inspection; a lifted or missing part is reprinted alone, not the whole plate.
- **Bed margin.** 15.7 mm at least to an edge and 1.3 mm in Y to the exclusion zone on plate 1. The
  P1S purge line runs in the zone; the slicer kept the plate out of it. If Raman sees the purge
  touch a part, the plate stops and goes back here.
- **Long unattended plate.** Plate 1 runs 9:24 with nobody watching a camera; a failure is found
  only at the next look.
- **Settings drift.** The P1S profile is the X1C 0.20 mm process with the TPU overrides. The five
  infill plates, which carry the same parts as on the H2D, slice within 2 % of their H2D times and
  within 0.1 g; the finger's TPU plate used the same mapping.
- **Stale H2D TPU files.** The main checkout still holds `build/coupons/t1/plate-tpu95a*.gcode.3mf`
  (H2D, with the Miura tips). They must not be printed; only `build/coupons/tranche-1-p1s/` is
  tranche 1's TPU.

## What the orchestrator does next

1. Copy the 7 files of `build/coupons/tranche-1-p1s/` to the USB stick, Raman's folder
   (`p1s-usb-stick` procedure: mount, add only these files, unmount, no power-off), keeping the
   names so they sort in print order.
2. Per plate, a start note in `#request` from `approval-requests.md` (file, coupons, time, grams,
   what to check at the start). No new approval is asked.
3. After each plate: the removal notice and the confirmation request (top level, Raman tagged),
   then `hardware/prints/<job>.yaml` with his inspection.
4. The PLA plates when the H2D is back, through the normal `bambu` workflow; the H2D approval texts
   stand.

## Files

- `scripts/coupons_p1s.py` (new), `hardware/print-profiles/materials-p1s.yaml` (new)
- `hardware/calibration/coupon-plates/tranche-1-p1s.yaml` (new, manifest),
  `hardware/calibration/coupon-plates/renders/t1-p1s-0{1..7}-*.png` (new)
- `hardware/calibration/coupon-plates/approval-requests.md` (rewritten by hand: approval, H2D PLA
  texts as approved, P1S start notes; the "Later tranches" lines corrected to the 2026-11-16
  re-slice: t2 8 plates, 67:04, 662 g; t3 4 plates, 24:06, 546 g)
- `hardware/calibration/coupon-plates/README.md` (tranche-1 figures, plate table rows, the P1S
  paragraph, mi_plain_reference rows removed)
- `hardware/calibration/coupon-plates/manifest.yaml`: the `mi_plain_reference` entry moved from
  `coupons` to `skipped`, by hand. A full regeneration on main b0dd39f also brings back the three
  `tip_corner_scraper_e*` archive elites (form `tooth`), which the 2026-11-16 entry had under
  `skipped`; that belongs to the scraper work and is not committed here.
- `biogripper/compiler/cad/coupons.py`: one line, `RETIRED_KEEP = {"mi_plain_reference": ...}`
  became `RETIRED_KEEP: dict[str, str] = {}`, plus two comment lines above it. Nothing else.
- `hardware/calibration/coupons.yaml`: the pad_miura comment, three lines.
- `tests/cad/test_coupons.py`: `test_expand_covers_every_archive_family` asserted
  `mi_plain_reference` in the built ids; it now asserts it is skipped, with the other pad_miura
  coupons.
- `tests/slice/test_coupons_p1s.py` (new): the P1S mapping equals the H2D `tpu95a` overrides on
  the P1S bed; plate order; the G-code bounds (arcs, first layer, exclusion zone, start G-code
  ignored); the committed manifest (96 parts once each, no `mi_*`, margins, layer height, order).

## Tests

`uv run --extra dev --env-file ~/.config/biogripper/env pytest -q`: the coupon, plate and manifest
tests of the 2026-11-16 entry (`tests/cad/test_coupons.py`, `test_coupon_lock_keys.py`,
`test_tip_corner_scraper.py`, `test_coupler.py`, `test_coupler_strip.py`, `test_nail_geometry.py`,
`test_pad_microspine.py`, `test_pad_tread.py`, `test_rolling_contact.py`, `test_root_height.py`,
`test_tip_section.py`, `test_wrist_buckle_ring.py`, `tests/test_fit_coupons.py`,
`tests/grammar/test_retired_bricks.py`) 517 passed; `tests/slice` 80 passed (4 new);
`tests/cad` 1,624 passed, 1 skipped.
