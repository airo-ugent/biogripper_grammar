# 2026-11-10: coupon plate pass on the bench v9 archives (fw check by cell distance, lock key by response and material)

Cad-engineer (Opus), dispatched by the orchestrator (`coupon-plate-pass`). Branch
`coupon-plate-pass` from main 9f4099c, written 2026-11-10 from 09:01 CET; revised from 09:24 CET
after the orchestrator's review (decision 3 revised). Coupon-selection code,
docs and generated files only: no template geometry, brick YAML, bench.yaml, archive, params.yaml,
reporter or proxy changed. No print, no Slack post, no GPU, no Qwen.

Follows "Open" 1, 2, 3 and 5 of `docs/decisions/2026-11-09-coupon-heldout-and-tranche-rules.md`.

## Orchestrator decisions (2026-11-10)

The orchestrator decided the open points of the 2026-11-09 entry as follows (recorded here as the
orchestrator's decisions):

1. **vertebra_fw_check.** The held-out check should test the factor away from its fit. Among
   default-key elites (full_width, rectangular, round) in a tranche-1 material that are not already
   coupons, take the one farthest in descriptor-cell distance from the fitting coupon; ties by
   fitness, then cell.
2. **fin_ray_e3 stays in tranche 2.** `TRANCHE1_MAX_TPU_G` stays 42 g. In the review the
   orchestrator accepted tranche 1 over 24 h of printer time and kept vertebra_e1 in tranche 1 (the
   best elite). The PLA plates go on the H2D and the TPU plates on whichever printer has TPU
   (Raman decides). No P1S slicing in this pass.
3. **half_round_lock.** Fit on the coupon whose rest tip stiffness responds most when the factor
   doubles, and check on the other one. If the check responds by less than 5 %, replace it with the
   most responsive archive candidate that is not already a coupon, if one reaches 5 %. Otherwise
   keep it and state the weakness. Make this a rule (fit on the most responsive, check on the next)
   for the vertebra lock keys only. **Revised by the orchestrator on 2026-11-10 (review of this
   pass)**, because the first version added a near-rigid PLA check at (7,0), which tests the factor
   outside the regime where designs use it:
   - lock-key candidates are restricted to the material the key's elites use: the majority
     material of that joint's elites in the archive (today TPU 95A). On a tie or with no majority,
     say so and fall back to the tranche-1 materials;
   - fit: the most responsive candidate in that set, coupon or archive;
   - check: the most responsive existing coupon other than the fit, if it reaches 5 %; else the
     next archive candidate that reaches 5 %; else keep it and flag it.
4. **dxl_joint and dxl_wrist servo-model checks** are not part of this pass; they wait for the
   Dynamixel inventory step.
5. **Regenerate** the plates, `manifest.yaml`, the README tables and the approval texts.

## What

1. **Default-key check by cell distance** (`coupons.vertebra_key_coupons`). For the held-out check
   of `joint_stiffness_law.vertebra.factor`, archive candidates are ordered by tranche-1 material
   first (PLA or TPU 95A), then by Euclidean bin distance to the nearest fitting coupon of the key,
   largest first, then by fitness (descending), cell and eval index. The fit role and the other key
   keep the 2026-11-09 ordering. Chebyshev and Manhattan distances pick the same elite here.
2. **Lock-key roles by response and material** (`coupons.key_doubling_response`,
   `lock_key_materials`, `LOCK_RESPONSE_MIN_PCT` = 5). The response is the change of the MJCF rest
   tip stiffness when the key's params.yaml factor doubles. The model is the segment bench model
   (`sim.bench.segment_model`: hanging mount, return strip, bench masses), and the stiffness is the
   bench's d1 (`tip_stiffness_n_per_mm`). This is the doubling test of the 2026-11-09 entry, and the
   function reproduces its numbers (vertebra_e1 1.76 %, vertebra_e3 9.89 %, vertebra_e2 72.85 %,
   eval 874 84.07 %). For every key except `default` (today `half_round_lock`), as revised:
   - candidates: the key's coupons and the archive elites of its joint that are not already
     coupons, in the plurality material of that joint's archive elites (`lock_key_materials`;
     today TPU 95A, 7 of 10, PETG 2, PLA 1). On a tie or with no elite, the tranche-1 materials, and
     the note says so;
   - fit: the most responsive candidate, coupon or archive. An archive fit is `vertebra_<label>_fit`
     (`vertebra_hrl_fit`, `HRL_ID`; the 2026-11-05 coupon of the same role was `vertebra_hrl`, a
     different elite, so the id is not reused);
   - check: the most responsive other coupon if it reaches 5 %; else the next archive candidate
     that does (`vertebra_<label>_check`); else the most responsive other coupon, kept with a
     weakness note (with no other coupon, the next archive candidate, flagged);
   - every other coupon of the key stays printed and measured, not held out, and its `fits` becomes
     "none: not a fitting or check coupon ... measured and reported, never fitted", so
     `scripts/fit_coupons.py` skips it;
   - each response is written to the coupon's `prediction.doubling_response_pct` and its note.

   `expand` then sets each `_lock` variant's `held_out` to its elite's flag. The `default` key is
   unchanged (decision 3 applies to the lock keys only). The first version of this pass (commit
   a029d14) ranked only the existing coupons and replaced a check under 5 % with the most
   responsive tranche-1 archive elite; that gave fit vertebra_e3 and check (7,0) PLA, superseded
   by bc16d22.
3. **Approval-text DfM sentence from `dfm.json`** (`coupons_cli._dfm_text`). The fixed sentence
   named three thin-feature parts. On these plates only pad_bristle_e1's tip is flagged in tranche
   1.
4. **Regenerated** (twice; the second time after the revision, from an emptied
   `build/coupons`): `uv run biogripper coupons build --out build/coupons --slice` (about 6 min, 16
   cores), `coupons tables --plates build/coupons/plates.json`, `coupons requests` and
   `coupons list`. Committed: `manifest.yaml`, `approval-requests.md`,
   `approval-requests-later.md`, and the README (generated tables, the tranche-1 fit-method table,
   the vertebra key table, DfM and prose). The plate files stay git-ignored under `build/coupons/`
   of this worktree; the orchestrator rebuilds them in the main checkout before printing.

## Why

- Decision 1: the 2026-11-09 check sat one cell from vertebra_e2 (cell (6,1) against (6,0), tip
  stiffness 0.1936 against 0.1944 N/mm). That is a weak test of the factor away from its fit.
- Decision 3: vertebra_e1, the 2026-11-09 fit, moves by 1.8 % when the factor doubles, so the
  return strip sets its stiffness and the measurement hardly constrains the factor. The new fit
  (4,1) moves by 20.2 % and the check vertebra_e3 by 9.9 %; both are TPU 95A thread-and-mass
  coupons (0.25 and 0.19 N at 20 mm), so `.half_round_lock` becomes a press-slope fit in
  `scripts/fit_coupons.py`, checked by a press slope, instead of a gravity curl fit on vertebra_e1.
- The revision: (7,0) responds most (97.6 %) because it is a near-rigid PLA design (fitness 0.193,
  1.0 degree bench curl, 23.8 N at 20 mm); the designs that use half_round_lock are TPU 95A.

## Half_round_lock responses (rest tip stiffness, factor doubled)

Every half_round_lock elite in a tranche-1 material: the coupons and the archive elites with that
joint. Under the revised rule only the TPU 95A rows are candidates (the joint's majority material);
(7,0) PLA and the two PETG elites ((5,0), (5,1)) are not.

| Cell | Fitness | Eval | Material | Response | Role after this pass |
|---|---|---|---|---|---|
| (7,0) | 0.1933 | 1623 | PLA | +97.6 % | not a candidate (minority material); was vertebra_hrl_check in the first version |
| (4,1) | 0.7518 | 1838 | TPU 95A | +20.2 % | vertebra_hrl_fit (added, fit) |
| (3,2) | 0.7486 | 1319 | TPU 95A | +9.9 % | vertebra_e3, held-out check |
| (2,5) | 0.8821 | 1824 | TPU 95A | +7.0 % | none |
| (3,1) | 0.7510 | 1026 | TPU 95A | +6.0 % | none |
| (4,2) | 0.7437 | 1917 | TPU 95A | +3.5 % | none |
| (1,5) | 0.8902 | 1580 | TPU 95A | +1.8 % | vertebra_e1, fits no key, not held out (printed, measured) |
| (1,4) | 0.5454 | 1518 | TPU 95A | +1.8 % | none |

The `default` key for comparison: vertebra_e2 +72.9 %, the new vertebra_fw_check +14.9 %. The
2026-11-09 check at (6,1) was +84.1 %.

## Default-key check by cell distance

The fit is vertebra_e2 at (6,0). Default-key candidates in PLA or TPU 95A, with their distance
from (6,0): (2,4) round TPU 95A 5.66; (2,3) rectangular TPU 95A 5.00; (3,4) round TPU 95A 5.00;
(2,2) round TPU 95A 4.47; (4,4) round PLA 4.47; (3,3) round PLA 4.24; (4,3) rectangular PLA 3.61;
(5,2) full_width PLA 2.24; (6,1) full_width PLA 1.00. The PETG full_width elite (3,5), at 5.83,
would be farther, but the material rule puts tranche-1 materials first.

vertebra_fw_check is (2,4): eval 596, fitness 0.7429, joint round, TPU 95A, pitch 17.103, height
23.518, width 14.113, wedge 86, wall 1.965, infill 5 (mm, degrees, percent), design_id
cd2ef2895177. Expected: tip stiffness 0.00217 N/mm, 0.043 N at 20 mm (`tendon_curl`), law
stiffness 13.4 N mm/rad, bench curl 224 degrees.

vertebra_hrl_fit is (4,1): eval 1838, fitness 0.7518, TPU 95A, pitch 5.961, height 30.0, width
6.141, wedge 46, wall 1.934, infill 10, design_id 2312796767c0. Expected: 0.01238 N/mm, 0.25 N at
20 mm (`thread_mass`), law stiffness 24.2 N mm/rad, bench curl 83.3 degrees.

## Coupon list before and after

Three states:
- the committed plates (`manifest.yaml` of 4217369, 2026-10-20 archives), which the old approval
  texts described;
- main 9f4099c on the bench v9 archives (the 2026-11-09 rules, never built);
- this pass.

Only coupons of the tranche-1 segment families are listed. Every other coupon keeps its selection
and tranche from main. Grams are model masses of the built coupon, PLA / TPU 95A; the PETG root
prints in PLA and counts as PLA, and PETG segments are listed as PETG.

| Coupon | Committed plates: cell, fitness, material, role, tranche, g | Main 9f4099c (v9, 2026-11-09 rules) | This pass |
|---|---|---|---|
| vertebra_e1 | (2,5), 0.8789, TPU 95A hrl, fit `.half_round_lock`, t1, 4.6 / 18.9 | (1,5), 0.8902, TPU 95A hrl, fit `.half_round_lock`, t1, 4.6 / 22.9 | same elite; fits no key (1.8 %), not held out, t1, 4.5 / 22.9 |
| vertebra_e2 | (6,0), 0.7778, PETG fw, fit `.factor`, t2+t3 | (6,0), 0.7299, PLA fw, fit `.factor`, t1, 18.6 / 6.1 | unchanged, t1, 18.5 / 6.1 |
| vertebra_e3 | (3,1), 0.7516, TPU 95A fw, held out `.factor`, t1, 4.9 / 9.9 | (3,2), 0.7486, TPU 95A hrl, held out `.half_round_lock`, t1, 5.0 / 10.2 | same elite and role; held out `.half_round_lock` (9.9 %), t1, 4.9 / 10.2 |
| vertebra_fw_check | none | (6,1), 0.7497, PLA fw, held out `.factor`, t1, 24.6 / 6.5 | (2,4), 0.7429, TPU 95A round, held out `.factor`, t1, 4.3 / 22.6 |
| vertebra_hrl_fit | none (vertebra_hrl at (3,3) on 2026-11-05, never built) | none (skipped, e1 fits) | (4,1), 0.7518, TPU 95A hrl, fit `.half_round_lock` (20.2 %), t1, 5.3 / 10.5 |
| vertebra_e1_lock, e2_lock, e3_lock | t2 (e2_lock t2+t3); held out: e3_lock | t2; held out: e3_lock | t2; held out: e3_lock (follows its elite) |
| fin_ray_e1 | (1,1), 0.7770, TPU 95A, fit, t1, 5.5 / 42.6 | (0,1), 0.7208, TPU 95A, fit, t1, 5.7 / 38.8 | unchanged, t1, 5.5 / 38.8 |
| fin_ray_e2 | (6,0), 0.7153, PLA, fit, t2 | (5,2), 0.6921, PETG, fit, t2+t3 | unchanged, t2+t3 |
| fin_ray_e3 | (4,4), 0.6118, PLA, held out, t1, 41.6 / 3.9 | (2,4), 0.6297, TPU 95A, held out, t2 (44.0 g) | unchanged, t2 (decision 2), 4.5 / 44.0 |
| flexure_e1 | (0,7), 0.7222, TPU 95A, t1, 3.7 / 2.7 | (0,7), 0.7054, TPU 95A, t1 | unchanged, t1, 2.5 / 3.1 |
| flexure_e2 | (4,0), 0.5344, PLA, t1, 27.1 / 2.6 | (1,4), 0.5324, TPU 95A, t1 | unchanged, t1, 2.5 / 8.8 |
| flexure_e3 | (1,4), 0.5639, TPU 95A, held out, t1, 3.7 / 7.9 | (0,5), 0.5912, TPU 95A, held out, t1 | unchanged, t1, 2.5 / 7.2 |

Skip entries now: `vertebra_fw` (not needed: vertebra_e2) and `vertebra_hrl_check` (not needed:
vertebra_e3). Coupons: 121 on the committed plates, 147 on main, 148 here (+ vertebra_hrl_fit).

## Tranche table before and after

Slicer grams and minutes (`build/coupons/plates.json`). Before: the committed plates
(README of 9f4099c). After: this pass. Coupons completed: the coupons whose last part prints in
that tranche.

| Tranche | Before: plates, grams, printer time, coupons | After: plates, grams, printer time, coupons |
|---|---|---|
| t1 | 3, 297 g, 22:49, 22 | 9, 298 g, 27:21, 28 |
| t2 | 6, 702 g, 78:20, 35 | 8, 801 g, 86:27, 67 |
| t3 | 5, 599 g, 25:23, 37 | 6, 722 g, 30:03, 47 |
| hold | 4, 413 g, 15:45, 6 | 4, 450 g, 18:37, 6 |
| total | 18, 2,011 g, 142:17 | 27, 2,271 g, 162:28 |

(The old README's prose said 127 h; its own tranche table sums to 142:17.)

### Tranche-1 plates

PLA on the H2D's left nozzle (white PLA loaded today); TPU 95A on whichever printer has TPU (the
H2D's right nozzle, no TPU loaded today, or the P1S, which has TPU 95A), Raman decides
(orchestrator, 2026-11-10). The files are sliced for the H2D.

| Plate file | Material, nozzle | Time | Grams | Coupons on it |
|---|---|---|---|---|
| `build/coupons/t1/plate-pla.gcode.3mf` | PLA, left | 4:04 | 111.9 | fixtures (ridge plate, root clamp 1, mass hanger, tip holders 1 and 2, scale links), wipe_pinch, clearance_pla, ll_carrier, roots of fin_ray_e1, flexure_e1 to e3, vertebra_e1, e2, e3, vertebra_fw_check, vertebra_hrl_fit |
| `build/coupons/t1/plate-pla-infill93.gcode.3mf` | PLA, left | 0:44 | 12.1 | vertebra_e2 segments |
| `build/coupons/t1/plate-tpu95a.gcode.3mf` | TPU 95A, right | 12:40 | 97.2 | clearance_tpu95a, csc_ref_pad_plain, fin_ray_e1, flexure_e2, ll_c41, ll_c47_cl0, ll_c47_cl05, ll_c47_t08, ll_c64, ll_carrier, mi_plain_reference, pad_bristle_e1, pad_scales_e3, pc_plain_reference, ratchet_default, strip_tensile, tr_plain_reference, vertebra_e1, e2, e3, vertebra_fw_check, vertebra_hrl_fit (tips and strips), wipe_pinch |
| `build/coupons/t1/plate-tpu95a-2.gcode.3mf` | TPU 95A, right | 3:51 | 28.6 | flexure_e1 to e3, ll_carrier, ratchet_default, vertebra_e1, e3, vertebra_hrl_fit, wipe_pinch |
| `build/coupons/t1/plate-tpu95a-infill10.gcode.3mf` | TPU 95A, right | 0:48 | 5.5 | vertebra_hrl_fit segments |
| `build/coupons/t1/plate-tpu95a-infill12.gcode.3mf` | TPU 95A, right | 0:46 | 5.3 | vertebra_e3 segments |
| `build/coupons/t1/plate-tpu95a-infill15.gcode.3mf` | TPU 95A, right | 0:55 | 6.8 | pad_plain_e1, e2, e3 |
| `build/coupons/t1/plate-tpu95a-infill45.gcode.3mf` | TPU 95A, right | 1:29 | 13.9 | vertebra_e1 segments |
| `build/coupons/t1/plate-tpu95a-infill5.gcode.3mf` | TPU 95A, right | 2:05 | 16.3 | vertebra_fw_check segments |

PLA: 2 plates, 4:48. TPU 95A: 7 plates, 22:34. The approval texts are
`hardware/calibration/coupon-plates/approval-requests.md`, one per plate.

## P1S

Not sliced in this pass (orchestrator, 2026-11-10); recorded for when Raman puts the TPU plates on
the P1S. The P1S (hand-started, no camera) has TPU 95A. The tranche-1 TPU plates can be sliced for it with
the mapping of `build/first-finger-v3/ac1f4f7a1a4c-p1s/materials-p1s.yaml` (P1S 0.4 machine
profile, `0.20mm Standard @BBL X1C`, Generic TPU, textured PEI, and the same `tpu95a` overrides as
the H2D). Nothing was sliced for the P1S. A P1S slice would need the following:

- **A TPU-only input.** The tranche-1 `compile.json` also carries the PLA parts, and the P1S
  mapping has only `tpu95a`. Filter the TPU 95A parts into their own compile.json, as was done for
  the first finger.
- **A check of the bed.** `slice_sh.layout_plates` packs every plate in a fixed 300 x 300 mm area
  (`PLATE_XY_MM`), not the mapping's bed. The packed TPU plates measure 252.3 x 244.0 x 31.8 mm
  (`plate-tpu95a`), 248.3 x 37.6 mm (`-2`), and 205 x 21 mm or less (the five infill plates). All
  of them are inside the P1S's 256 x 256 mm, but `plate-tpu95a` leaves 3.7 mm in X. A different
  selection could pack wider than 256 mm and fail. A safe path packs to the mapping's bed (a
  `slice_sh` change for the owner of the slice wrapper) or checks the extrusion bounds of the P1S
  slice, as on 2026-11-09 (X 18 to 240 mm).
- **The per-infill plates** carry their `infill_pct` as per-part slicer settings, so they map
  unchanged.
- **The procedure.** The 2026-11-09 departure (`docs/decisions/2026-11-09-first-finger-tpu-on-p1s.md`)
  applies again: there are no snapshots and no `bambu wait`. A human must ask for or approve each
  P1S plate in `#request`, the file goes over the USB stick (Raman's folder), and confirmation and
  the print log follow as usual. The approval texts say `Printer: h2d, nozzle right` and would need
  P1S versions.
- **Time.** On the first finger the P1S and H2D slices took about the same time (2:37 against 2:39).
  The TPU plates would take about 22.6 h on the P1S while the H2D prints the 4:48 of PLA.

## Alternatives

- The first version of decision 3 (fit on the more responsive existing coupon, a check under 5 %
  replaced by the most responsive tranche-1 archive elite): implemented in a029d14, then revised
  by the orchestrator. It gave fit vertebra_e3 (9.9 %) and check (7,0) PLA (97.6 %).
- Fit and check from all tranche-1 candidates without the material restriction: fit (7,0) PLA,
  check vertebra_e3. Rejected by the revision for the same reason.
- Strict majority (more than half) instead of plurality for the material: the same result today
  (7 of 10). Plurality was taken because the dispatch names only ties as the fallback case.
- Fitness ordering for the default check (the 2026-11-09 rule): replaced by decision 1.
- Drop vertebra_e1 now that it fits nothing: not done. The orchestrator keeps it in tranche 1 as
  the archive's best vertebra (0.890). It is a calibration elite (Task 18 Step 1 prints all three),
  and its `_lock` variant compares against it. It stays measured and reported.
- Keep vertebra_e1's `fits` as the key: rejected. `fit_coupons.py` would then count a 1.8 %
  coupon in the key's fit.
- Reuse the id `vertebra_hrl` for the archive fit: not done. The 2026-11-05 `vertebra_hrl` was
  elite (3,3), and the noise-floor files of 2026-11-06 name it.

## Open

1. **vertebra_fw_check is a tendon-curl coupon** (0.043 N at 20 mm). Its check goes through the
   MJCF curl fit of `biogripper/sim/calibrate.py`, not the press slope. It responds +14.9 % to the
   factor.
2. **dxl_joint and dxl_wrist servo-model held-out checks**: still open (decision 4, Dynamixel
   inventory step).
3. **The fin ray factor has no held-out check in tranche 1** (fin_ray_e3 in t2, decision 2).
4. **P1S slicing for the tranche-1 TPU plates**, if Raman chooses the P1S, is a separate job (see
   P1S); `slice_sh.layout_plates` packs to 300 x 300 mm whatever the mapping.

## Tests

- `tests/cad/test_coupons.py`, new:
  - `test_fw_check_is_the_farthest_cell_from_its_fit`: farthest cell, tranche-1 material before a
    farther PETG elite, distance ties by fitness then cell;
  - `test_lock_key_rule_material_fit_and_check`: response stubbed per tag. Today's case: fit from
    the archive (4,1), check vertebra_e3, vertebra_e1 fits nothing, and the PLA and PETG rows are
    not candidates. Also: a coupon more responsive than every archive candidate fits; the other
    coupon under 5 % gives way to the next archive candidate at 5 % or more; with none, the weak
    check stays with a note; a coupon outside the majority material fits nothing;
  - `test_lock_key_materials_majority_and_tie`: plurality, tie, and no elite.
- Changed to the revised rule:
  - `test_hrl_coupon_from_committed_archive`: majority material, fit = the most responsive
    candidate, check at 5 % or more, the `_lock` flags;
  - `test_hrl_coupon_no_duplicate_when_an_elite_has_the_joint`,
    `test_heldout_check_added_when_missing`, `test_heldout_check_not_added_when_present`: stubbed
    responses, the `vertebra_hrl_fit` id, the tie fallback;
  - `test_hrl_coupon_skipped_without_half_round_lock_elites`,
    `test_heldout_check_skipped_without_candidate`: skip texts;
  - `test_hrl_coupon_builds_in_tranche_1`: now runs, on `vertebra_hrl_fit`;
  - `tests/cad/test_coupon_lock_keys.py`: the archive ids.
- Suite: `pytest tests/cad tests/sim tests/kit tests/ops` (counts in the handback).

## Files

- `biogripper/compiler/cad/coupons.py` (`key_doubling_response`, `lock_key_materials`,
  `LOCK_RESPONSE_MIN_PCT`, `MAT_TEXT`, `HRL_ID`, `vertebra_key_coupons`, `expand`, module docstring)
- `biogripper/compiler/cad/coupons_cli.py` (`_dfm_text`, the requests header)
- `tests/cad/test_coupons.py`, `tests/cad/test_coupon_lock_keys.py`
- `docs/kit/catalogue/` (regenerated)
- `hardware/calibration/coupon-plates/manifest.yaml`, `approval-requests.md`,
  `approval-requests-later.md`, `README.md`
- this entry
