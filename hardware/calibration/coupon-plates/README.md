# Calibration coupon plates (plan Task 18)

Built on 2026-10-20 by the cad-engineer; decision `docs/decisions/2026-10-20-calibration-coupons.md`.
Tranches 2 and 3 re-planned on 2026-11-14 after the retirement of wrist_waterbomb and pad_miura
(`docs/decisions/2026-11-14-retire-waterbomb-miura.md`: their coupons are skipped by
`coupons.expand`; tranche 1, its tables and its approval texts are unchanged, mi_plain_reference
included while its request is pending). Tranches 2 and 3 re-sliced again on 2026-11-16 with the
catfish-lip `csl_*` coupons of tip_corner_scraper in place of the wedge variants and elites
(`docs/decisions/2026-11-16-coupon-tranches-2-3-reslice.md`; tranche 1 unchanged). Tranches 2 and 3
re-sliced on 2026-11-17 for the H2D with the three tip_corner_scraper elites of the pre-bent-lip
archive (`tip_corner_scraper_e1` to `e3`, no longer skipped) and the new `csl_tpu_prebent`
(`docs/decisions/2026-11-17-coupon-tranches-2-3-reslice-prebend.md`; per-plate sha256, bounds and
margins in `tranches-2-3-h2d.yaml`, top views `renders/t2-h2d-*.png`, `renders/t3-h2d-*.png`;
tranche 1 unchanged). Regenerated on 2026-11-10 from the bench v9 archives with the selection rules of
`docs/decisions/2026-11-09-coupon-heldout-and-tranche-rules.md` and
`docs/decisions/2026-11-10-coupon-plate-pass-v9.md` (plate pass); the tables below are those plates.
Tranche 1 approved on 2026-11-17 by Raman ("approved, P1S, drop"): its 2 PLA plates stay as sliced
for the H2D, its 7 TPU 95A plates were re-sliced for the P1S (hand-started from the USB stick, no
camera; `tranche-1-p1s.yaml`, `renders/`), and mi_plain_reference is dropped
(`docs/decisions/2026-11-17-tranche-1-tpu-on-p1s.md`).
Print class `calibration` for every plate: `#request` approval only (tranche 1, approved:
`approval-requests.md`; tranches 2 and 3, not yet: `approval-requests-later.md`), then the print workflow of `docs/kit/printing.md` (plate-clear
snapshot, layer-3 snapshot, `bambu wait --snapshot`, removal notice, human confirmation,
inspection in `hardware/prints/<job>.yaml`). On the P1S there are no snapshots and no `bambu wait`:
Raman starts each plate by hand, and the removal notice, his confirmation and the print-log entry
with his inspection still follow per plate. A coupon is measured only after a human confirmed
its plate. Nothing here has been printed.

Regenerate (deterministic; the plate files are git-ignored, so the orchestrator rebuilds them in
the main checkout before printing):

```
uv run biogripper coupons build --out build/coupons --slice    # coupons, fixtures, plates, DfM
uv run biogripper coupons tables --plates build/coupons/plates.json
uv run biogripper coupons requests                              # approval texts per tranche
uv run biogripper coupons list                                  # ids, tests, held-out coupons
```

Files: `build/coupons/<tranche>/plate-<material>[-infill<pct>][-n].gcode.3mf` (what `bambu print` takes;
a coupon whose parameters set `infill_pct` prints on a plate of its own infill),
`build/coupons/<tranche>/compile.json`, `slice.json` and `dfm.json`, `build/coupons/coupons.json`
(the full manifest with part names); `manifest.yaml` here (committed: ids, tests, held-out
flags, the params.yaml key each coupon fits, the expected values) is what
`scripts/fit_coupons.py` reads. Part names on the plates are `<coupon id>__<part>`.

## Tranche plan

The 138 h of coupon printing (137:53 after the 2026-11-17 re-slice of tranches 2 and 3, counted as
before with tranche 1 on the H2D at 27:21; 137:13 with tranche 1 as approved, 26:41; 137:08 after the
2026-11-16 re-slice; 137:10 on the
2026-11-14 re-plan without wrist_waterbomb and pad_miura; 162 h on the
2026-11-10 plates; 127 h on 2026-10-20) cannot all go before G1
(2026-11-30) beside the other prints, so the plates come in four tranches (orchestrator,
2026-10-20). Each tranche is whole plates of its own (`build/coupons/<tranche>/`); a coupon whose
parts span tranches (the PETG blocks and disks of rolling_contact, the passive wrists and some tip
nails, fin_ray_e2's PETG segments, the nail carrier) is complete, and measurable, only after its
last tranche (column "Tranche" below, for example `t2+t3`; `manifest.yaml` `spans`). The PETG
finger roots and mounts of the coupons print in PLA (`manifest.yaml` `material_overrides`): they
are rigid anchors, a fixed body in the MJCF, and this keeps PETG out of tranches 1 and 2.

- **Tranche 1** (approved 2026-11-17; 9 plates, 26:41, 293 g; PLA, 2 plates, 4:47, 124.0 g, on the
  H2D's left nozzle; TPU 95A, 7 plates, 21:54, 168.7 g, on the P1S, hand-started; 27:21 and 298 g
  with the H2D TPU plates and mi_plain_reference): the
  families every design so far uses. vertebra_e1, e2 and e3 and the two archive coupons
  vertebra_fw_check and vertebra_hrl_fit (table below),
  flexure_e1 to e3, fin_ray_e1, pad_plain_e1 to e3, the plain-pad reference tips of the fixed
  entries (csc_ref_pad_plain, pc_plain_reference, tr_plain_reference; mi_plain_reference dropped
  2026-11-17), the
  five link_loop coupons on their carrier (f0_root, f0_seg04, f0_seg05 of cfd08e0de7ef and a
  short return strip), the three strip tensile specimens (return_strip), the wiping pinch
  ee87183ac012, the PLA and TPU clearance bars, and the three thin-feature test parts
  (pad_bristle_e1, pad_scales_e3, ratchet_default), with their fixtures (root clamp, two tip
  holders, three scale links, mass hanger, ridge plate). finger_root, route and spool have no
  coupon of their own: the root is a rigid anchor, the spool is the servo's, and the route's
  `tendon_friction.nylon_0_7` comes out of the tendon test of the tranche-1 cantilevers (load
  against unload) in the MJCF fit of `biogripper/sim/calibrate.py`.
  The deferral is a rule (`coupons.tranche_of`, 2026-11-09): an archive coupon of a tranche-1
  family waits for tranche 2 when its own material is not PLA or TPU 95A (its segments print in
  tranche 3: fin_ray_e2, PETG), or when its TPU 95A parts weigh 42 g or more
  (`TRANCHE1_MAX_TPU_G`, kept by the orchestrator on 2026-11-10: fin_ray_e3, the held-out fin ray
  coupon, 44.0 g). fx_h04 to fx_h08 stay deferred by id. Tranche 1 is over 24 h of printer time,
  accepted by the orchestrator on 2026-11-10: the parts that set `infill_pct` (the segments of the
  five vertebra coupons and the three plain pads) print on plates of their own infill (six small
  plates, 6:47 on the H2D; the five TPU ones 6:05 on the P1S), and vertebra_fw_check is 22.6 g of
  TPU 95A (2:04 on its P1S plate).
- **Tranche 2**: the remaining PLA and TPU 95A coupons: the other tips, fin_ray_e3, the fixed
  flexure hinges, the vertebra lock variants, log_spiral, jamming_string, rolling_contact
  bands and the wrists' TPU and PLA parts, and the wrist and rolling-contact fixtures; the TPU
  95A scraper lips (`csl_tpu_*`, `csl_tpu_prebent` on the same plate as `csl_tpu_default`, and
  the held-out pre-bent archive elite `tip_corner_scraper_e3`). Approval texts drafted, not asked.
- **Tranche 3**: every PETG part, after PETG replaces TPU 95A on the right nozzle (the AMS is off),
  with `csl_petg_default` and the PETG scraper elites `tip_corner_scraper_e1`, `e2`. Approval texts
  drafted, not asked.
- **Held**: the Dynamixel housings, after the servo drawings and the inventory.

"Unlocks" lists the params.yaml values still at `source: default` or `default-law` that the
tranche makes fittable: a value unlocks with the tranche that completes its first coupon that is
not held out; the method says how (press slope or ratio by `scripts/fit_coupons.py`, gravity curl
fit or MJCF fit by `biogripper/sim/calibrate.py`). "Held-out checks" are the values whose held-out
coupon the tranche completes. Tranche 1 alone fits and checks both vertebra keys; the fin ray
factor gets its fit (fin_ray_e1, a gravity curl fit) and waits for tranche 2 for its check
(fin_ray_e3). Generated by `uv run biogripper coupons tables`.

The vertebra coupons, one fitting coupon and one held-out check per joint key of the MJCF
(`coupons.vertebra_key_coupons`). The `default` key's check is the archive elite farthest in
descriptor cells from its fitting coupon (orchestrator, 2026-11-10). The half_round_lock key
(orchestrator, 2026-11-10, revised the same day): the candidates are the key's coupons and the
archive elites of its joint in the joint's majority material (TPU 95A: 7 of 10 elites); the fit is
the most responsive candidate, coupon or archive, by the change of the rest tip stiffness when the
factor doubles; the check is the most responsive other coupon if it reaches 5 %, else the next
archive candidate that does (`coupons.key_doubling_response`, `lock_key_materials`,
`LOCK_RESPONSE_MIN_PCT`). "Response" is that change for the coupon's own key.

| Coupon | Source | Cell | Fitness | Material, joint | Fits | Held out | Response | Tip force at 20 mm, method | Tranche |
|---|---|---|---|---|---|---|---|---|---|
| vertebra_e2 | calibration elite | (6,0) | 0.730 | PLA, full_width | `joint_stiffness_law.vertebra.factor` | | +72.9 % | 3.9 N, thread and mass | t1 |
| vertebra_fw_check | archive, added | (2,4) | 0.743 | TPU 95A, round | `joint_stiffness_law.vertebra.factor` | yes | +14.9 % | 0.043 N, tendon curl | t1 |
| vertebra_hrl_fit | archive, added | (4,1) | 0.752 | TPU 95A, half_round_lock | `joint_stiffness_law.vertebra.half_round_lock` | | +20.2 % | 0.25 N, thread and mass | t1 |
| vertebra_e3 | calibration elite (medoid) | (3,2) | 0.749 | TPU 95A, half_round_lock | `joint_stiffness_law.vertebra.half_round_lock` | yes | +9.9 % | 0.19 N, thread and mass | t1 |
| vertebra_e1 | calibration elite | (1,5) | 0.890 | TPU 95A, half_round_lock | none (neither the fit nor the check) | | +1.8 % | 0.011 N, tendon curl | t1 |

vertebra_e1 is still printed and measured (it is a calibration elite and the bench's best
vertebra), but it fits nothing and is not the key's fidelity number; its `fits` says why.
`vertebra_fw` and `vertebra_hrl_check` are not added (vertebra_e2 fits the factor, vertebra_e3
checks half_round_lock). The three `_lock` coupons say in their note and `prediction.check` which
coupons the half_round_lock factor is fitted and checked on (`coupons.lock_check`).

Ties within the noise: five segment coupons, fin_ray_e1, fin_ray_e2, rolling_contact_e1,
rolling_contact_e3 and vertebra_e2, are chosen over another elite by a stored fitness gap of 0.005
or less that the measured ranges do not support (seven comparisons in
`experiments/calibration/noise-floor-v9/bench-noise-floor-ranks.csv`, `supported_measured` 0). They are
kept for determinism: the bench resolves them the same way every run, and another elite would be
a coupon of about the same fitness. Their `note` in the manifest says so, read from that file.

| Tranche | Plates | Grams | Printer time | Coupons completed | params.yaml values it unlocks (from `source: default`) | Held-out checks |
|---|---|---|---|---|---|---|
| t1 | 9 | 293 | 26:41 | 27 | `antagonist_modulus_mpa.tpu95a` (slope or ratio); `joint_stiffness_law.fin_ray.factor` (gravity curl fit); `joint_stiffness_law.flexure.factor` (gravity curl fit); `joint_stiffness_law.vertebra.factor` (press slope); `joint_stiffness_law.vertebra.half_round_lock` (press slope); `media.pad_friction` (MJCF fit); `media.pad_young_pa` (MJCF fit); `pad_friction.pad_bristle` (slope or ratio); `pad_friction.pad_plain` (slope or ratio); `pad_friction.pad_scales` (slope or ratio) | `joint_stiffness_law.flexure.factor`, `joint_stiffness_law.vertebra.factor`, `joint_stiffness_law.vertebra.half_round_lock`, `pad_friction.pad_plain` |
| t2 | 8 | 667 | 67:26 | 64 | `joint_stiffness_law.jamming_string.factor` (gravity curl fit); `joint_stiffness_law.log_spiral.factor` (gravity curl fit, press slope); `joint_stiffness_law.wrist_cross_flexure.factor` (slope or ratio); `pad_friction.pad_core` (slope or ratio); `pad_friction.pad_microspine` (slope or ratio); `pad_friction.pad_pocket` (slope or ratio); `pad_friction.pad_tread` (slope or ratio); `pad_friction.tip_bistable` (slope or ratio); `pad_friction.tip_nail_scoop` (slope or ratio); `pad_tread_friction_multiplier.hex_channel` (slope or ratio); `pad_tread_friction_multiplier.knurl` (slope or ratio); `pad_tread_friction_multiplier.ridge` (slope or ratio) | `joint_stiffness_law.fin_ray.factor`, `joint_stiffness_law.flexure.factor`, `joint_stiffness_law.jamming_string.factor`, `joint_stiffness_law.log_spiral.factor`, `joint_stiffness_law.wrist_cross_flexure.factor`, `pad_friction.pad_bristle`, `pad_friction.pad_core`, `pad_friction.pad_microspine`, `pad_friction.pad_pocket`, `pad_friction.pad_scales`, `pad_friction.pad_tread`, `pad_friction.tip_bistable`, `pad_friction.tip_corner_scraper`, `pad_tread_friction_multiplier.ridge` |
| t3 | 4 | 550 | 24:29 | 39 | `joint_stiffness_law.wrist_buckle_ring.factor` (slope or ratio); `joint_stiffness_nmm_per_rad.rolling_contact.tpu95a.default` (gravity curl fit, slope or ratio) | `joint_stiffness_law.wrist_buckle_ring.factor`, `joint_stiffness_law.wrist_cross_flexure.factor`, `joint_stiffness_nmm_per_rad.rolling_contact.tpu95a.default`, `pad_friction.tip_nail_scoop` |
| hold | 4 | 450 | 18:37 | 6 | none | - |

### Fit method per tranche-1 coupon

| Coupon | Test | Expected tip force at 20 mm (N) | Method |
|---|---|---|---|
| clearance_pla | clearance |  | neither: inspection or pick |
| clearance_tpu95a | clearance |  | neither: inspection or pick |
| csc_ref_pad_plain | corner_wipe |  | neither: inspection or pick |
| fin_ray_e1 | press | 0.0022 | gravity curl fit (tendon curl, MJCF with gravity, calibrate.py) |
| flexure_e1 | press | 0.0013 | gravity curl fit (tendon curl, MJCF with gravity, calibrate.py) |
| flexure_e2 | press | 0.0032 | gravity curl fit (tendon curl, MJCF with gravity, calibrate.py) |
| flexure_e3 (held out) | press | 0.0018 | gravity curl fit (tendon curl, MJCF with gravity, calibrate.py) |
| ll_c41 | link_loop |  | neither: inspection or pick |
| ll_c47_cl0 | link_loop |  | neither: inspection or pick |
| ll_c47_cl05 (held out) | link_loop |  | neither: inspection or pick |
| ll_c47_t08 | link_loop |  | neither: inspection or pick |
| ll_c64 | link_loop |  | neither: inspection or pick |
| pad_bristle_e1 | tip_drag |  | neither: ratio or slope of its own test (fit_coupons.py) |
| pad_plain_e1 | tip_drag |  | neither: ratio or slope of its own test (fit_coupons.py) |
| pad_plain_e2 | tip_drag |  | neither: ratio or slope of its own test (fit_coupons.py) |
| pad_plain_e3 (held out) | tip_drag |  | neither: ratio or slope of its own test (fit_coupons.py) |
| pad_scales_e3 | tip_drag |  | neither: ratio or slope of its own test (fit_coupons.py) |
| pc_plain_reference | force_compression |  | neither: ratio or slope of its own test (fit_coupons.py) |
| ratchet_default | ratchet |  | neither: inspection or pick |
| strip_tensile | tensile |  | neither: ratio or slope of its own test (fit_coupons.py) |
| tr_plain_reference | tip_drag |  | neither: ratio or slope of its own test (fit_coupons.py) |
| vertebra_e1 | press | 0.0106 | gravity curl fit (tendon curl, MJCF with gravity, calibrate.py) |
| vertebra_e2 | press | 3.889 | press-slope method (thread_mass, fit_coupons.py) |
| vertebra_e3 (held out) | press | 0.1888 | press-slope method (thread_mass, fit_coupons.py) |
| vertebra_fw_check (held out) | press | 0.0434 | gravity curl fit (tendon curl, MJCF with gravity, calibrate.py) |
| vertebra_hrl_fit | press | 0.2477 | press-slope method (thread_mass, fit_coupons.py) |
| wipe_pinch | wipe |  | neither: force error and MJCF contact fit (calibrate.py) |

## Plates

Print class `calibration` on every plate; the H2D (PLA left nozzle, TPU 95A right nozzle
through the bypass, PETG on the right nozzle after a spool swap while the AMS is off), except the
tranche-1 TPU 95A plates, which print on the P1S (rows `t1 (P1S)`). Grams and
minutes are the slicer's (Bambu Studio through `biogripper slice`, profiles of
`hardware/print-profiles/materials.yaml`); support grams are the wrapper's overhang estimate.
Every part per plate is listed in the approval texts.

| Tranche | Plate file | Material | Parts | Grams | Minutes | Support g |
|---|---|---|---|---|---|---|
| t1 | `build/coupons/t1/plate-pla.gcode.3mf` | pla | 22 | 111.9 | 244 | 0.6 (est.) |
| t1 | `build/coupons/t1/plate-pla-infill93.gcode.3mf` | pla | 6 | 12.1 | 44 | 0.0 (est.) |
| t1 (P1S) | `build/coupons/tranche-1-p1s/t1-p1s-01-tpu95a.gcode.3mf` | tpu95a | 33 | 67.1 | 564 | 0.5 (est.) |
| t1 (P1S) | `build/coupons/tranche-1-p1s/t1-p1s-02-tpu95a-2.gcode.3mf` | tpu95a | 36 | 53.4 | 384 | 1.3 (est.) |
| t1 (P1S) | `build/coupons/tranche-1-p1s/t1-p1s-03-tpu95a-infill5.gcode.3mf` | tpu95a | 6 | 16.4 | 124 | 0.2 (est.) |
| t1 (P1S) | `build/coupons/tranche-1-p1s/t1-p1s-04-tpu95a-infill10.gcode.3mf` | tpu95a | 6 | 5.6 | 49 | 0.2 (est.) |
| t1 (P1S) | `build/coupons/tranche-1-p1s/t1-p1s-05-tpu95a-infill12.gcode.3mf` | tpu95a | 6 | 5.4 | 47 | 0.2 (est.) |
| t1 (P1S) | `build/coupons/tranche-1-p1s/t1-p1s-06-tpu95a-infill15.gcode.3mf` | tpu95a | 3 | 6.8 | 56 | 0.2 (est.) |
| t1 (P1S) | `build/coupons/tranche-1-p1s/t1-p1s-07-tpu95a-infill45.gcode.3mf` | tpu95a | 6 | 14.0 | 90 | 0.2 (est.) |
| t2 | `build/coupons/t2/plate-pla.gcode.3mf` | pla | 22 | 121.8 | 264 | 3.8 (est.) |
| t2 | `build/coupons/t2/plate-pla-2.gcode.3mf` | pla | 105 | 125.7 | 377 | 6.1 (est.) |
| t2 | `build/coupons/t2/plate-pla-infill93.gcode.3mf` | pla | 6 | 12.1 | 44 | 0.1 (est.) |
| t2 | `build/coupons/t2/plate-tpu95a.gcode.3mf` | tpu95a | 23 | 134.6 | 1235 | 1.6 (est.) |
| t2 | `build/coupons/t2/plate-tpu95a-2.gcode.3mf` | tpu95a | 99 | 206.1 | 1599 | 4.5 (est.) |
| t2 | `build/coupons/t2/plate-tpu95a-3.gcode.3mf` | tpu95a | 36 | 46.8 | 388 | 0.8 (est.) |
| t2 | `build/coupons/t2/plate-tpu95a-infill12.gcode.3mf` | tpu95a | 6 | 5.4 | 47 | 0.0 (est.) |
| t2 | `build/coupons/t2/plate-tpu95a-infill45.gcode.3mf` | tpu95a | 6 | 14.2 | 92 | 0.1 (est.) |
| t3 | `build/coupons/t3/plate-petg.gcode.3mf` | petg | 10 | 124.5 | 231 | 0.8 (est.) |
| t3 | `build/coupons/t3/plate-petg-2.gcode.3mf` | petg | 18 | 176.6 | 379 | 1.1 (est.) |
| t3 | `build/coupons/t3/plate-petg-3.gcode.3mf` | petg | 26 | 89.0 | 214 | 0.7 (est.) |
| t3 | `build/coupons/t3/plate-petg-4.gcode.3mf` | petg | 93 | 160.4 | 645 | 10.3 (est.) |
| hold | `build/coupons/hold/plate-petg.gcode.3mf` | petg | 3 | 18.6 | 46 | 0.1 (est.) |
| hold | `build/coupons/hold/plate-pla.gcode.3mf` | pla | 25 | 241.0 | 568 | 6.6 (est.) |
| hold | `build/coupons/hold/plate-pla-2.gcode.3mf` | pla | 17 | 160.7 | 306 | 4.3 (est.) |
| hold | `build/coupons/hold/plate-tpu95a.gcode.3mf` | tpu95a | 3 | 29.4 | 196 | 0.4 (est.) |

DfM (no Qwen, `build/coupons/<tranche>/dfm.json`): tranches 3 and held pass; tranche 1 fails on
one thin-feature test part, printed as it is because that is what it tests: pad_bristle_e1 tip
(0.79 mm bristles against the 0.8 mm TPU wall rule, the archive's `bristle_d_mm`). pad_scales_e3
and ratchet_default, flagged on 2026-10-20, now pass. Tranche 2 fails on three bristle tips,
pad_bristle_e2 (0.79 mm), bristle_rake20 (0.75 mm) and bristle_rake40 (0.61 mm), for the same
reason. Every other part is watertight, within the wall and overhang rules and fits its nozzle.

The tranche-1 TPU 95A plates print on the P1S (approved 2026-11-17,
`docs/decisions/2026-11-17-tranche-1-tpu-on-p1s.md`). `scripts/coupons_p1s.py` packs them to a
225 mm square instead of the 255 mm coupon row and slices them with
`hardware/print-profiles/materials-p1s.yaml`; per plate the sha256, coupons, design ids, extrusion
bounds and bed margins are in `tranche-1-p1s.yaml`, the first-layer top views in `renders/`. The
smallest margin to the bed edge is 15.7 mm and no extrusion enters the P1S exclusion zone (X 0 to
18, Y 0 to 28 mm). The H2D TPU plates of 2026-11-10 (`build/coupons/t1/plate-tpu95a*`) are
superseded and are not printed. The P1S table rows above replace them; the minutes there are
rounded, the approval texts' h:mm drop the seconds.

## Measurement protocols

Common to every coupon: before testing, the inspection of the print log (key dimensions with
the calipers, defects, mass on the 0.1 g scale, photo); three repeats unless a line says
otherwise; numbers into a copy of `hardware/calibration/measurements-template.yaml`, raw CSVs
and photos under `hardware/calibration/measurements/`; then
`uv run python scripts/fit_coupons.py <file> --dry-run` and, once the table looks right,
without `--dry-run` (writes `source: coupon-<date>`, `residual_pct` and the previous value into
`params.yaml`). The held-out coupon of each family (column "Held out" below) is measured the
same way but never enters the fit: its error is the fidelity number of the G1 report
(acceptance: 20 %, spec section 7). The fit scales the params.yaml value by the geometric mean
of measured / expected over the other coupons; the MJCF fits that need a simulation (vertebra
with its return strip, damping, servos, the waterbomb strains, the buckle ring's post-buckle
ratio, the wiping contact) are `biogripper/sim/calibrate.py` (Task 18 Step 5, sim-engineer),
which reads the same measurement file.

| Test | Coupons | Rig and fixtures | What to measure, tool, repeats | Fits | Formula |
|---|---|---|---|---|---|
| `press` (segment cantilevers) | `<segment family>_e1..e3`, `fx_h04/06/08`, `vertebra_hrl_fit`, `vertebra_fw` and the held-out `vertebra_hrl_check`, `vertebra_fw_check` (archive coupons, only for a joint-key role no vertebra calibration elite takes, or, for the half_round_lock key, a more responsive archive elite in the joint's majority material; on the 2026-11-10 plates `vertebra_fw_check` and the fit `vertebra_hrl_fit`), `vertebra_e*_lock` (the lock coupons: stop angle and out-of-plane play against their elite, no fit; from the next plate pass their prediction gives every joint after a lock the half_round_lock key, as the MJCF does, so their tip stiffness is a check of `joint_stiffness_law.vertebra.half_round_lock`; the coupons it is fitted and held out on are named in each lock coupon's `prediction.check`, docs/decisions/2026-11-06-segment-bench-noise-floor.md) | finger root bolted to `fix_root_clamp_1` (two M3 low-head screws from the root's distal counterbores into the clamp's heat-set inserts, length base_h_mm + 2.5 mm, rounded down) held in the 2F-85 jaws or the bench vise; the tendon out of the clamp slot. Method from the expected tip force at 20 mm (column "method"): `ur_press` (at least 10 N) the UR probe presses the tip pin line in 1 mm steps to 20 mm, dwell 2 s, wrist F/T; `thread_mass` (0.05 to 10 N, the UR F/T cannot resolve it) the coupon hangs tip down, a thread from the tip pin runs horizontally over a smooth 4 mm steel rod to `fix_mass_hanger`, masses in steps up to the expected force at 20 mm, deflection from a phone photo against a mm grid; `tendon_curl` (under 0.05 N: 15 of the 24 cantilevers, down to 0.6 mN; the chain's own weight restores as much as its joints, so a press slope means nothing) the thread run is recorded once, and the fitted measurement is the tendon test | tip force (N) against tip displacement (mm), three repeats each way (load, unload); hysteresis at zero load; the tendon test for every coupon: coupon hanging tip down, hanging scale on the tendon at 0, 5, 10, 15, 20 N (and 31.2 N if it holds), curl angle per joint from a photo against a protractor grid, three repeats (compare `curl_deg_at_60pct`, the bench curl at 31.2 N); mass of the coupon | `joint_stiffness_law.<family>.factor` (vertebra with `half_round_lock`: `.half_round_lock`, fitted on the most responsive coupon, `vertebra_hrl_fit` on the 2026-11-10 plates, checked on `vertebra_e3`; rolling_contact elites: the table value) | `ur_press`, `thread_mass`: k_tip = slope through the origin of F against x (N/mm), factor_new = factor_old x geomean(k_meas / k_expected) by `scripts/fit_coupons.py`; `tendon_curl`: MJCF fit of curl against tendon force with gravity (`biogripper/sim/calibrate.py`), the script lists it as not fitted here |
| `servo_torque` (`dxl_joint`, `dxl_wrist`, plate group `hold`) | `dxl_*_e1..e3` | after the servo inventory and drawings only: housing on `fix_root_clamp_1`, servo on the U2D2 at the YAML supply; torque against angle with the UR pressing a lever on the horn at 2 deg steps, holding stiffness at the goal position, cable through the `cable_out` port to the next brick | torque (N m) against deflection (rad) at three goals; cable routing yes/no | `servos.<model>.kp_nm_per_rad`, `armature_kgm2` | MJCF step-response fit, `biogripper/sim/calibrate.py` |
| `tip_drag` (pads and tips) | `<tip family>_e1..e3`, `ms_*` | tip pinned (2 mm pin) in `fix_tip_holder_1` held in the 2F-85; the UR presses the pad face down on the medium at 5 N (wrist F/T), drags 50 mm distal-first at 10 mm/s; plane = the flat tile, textured = the tile with the 1 mm ridge sheet; `ms_*` per coupons.yaml (M1 cloth and M3 sponge, both directions, the medium's far edge on the hanging scale) | normal and tangential force (F/T, 10 Hz) over the steady part of the drag; contact patch on the plane from a carbon-paper print (mm^2, photo against a grid); three repeats per surface and direction | `pad_friction.<family>` | mu = mean(F_t / F_n) on the plane; patch and the textured ratio are compared with the archive's d1, d2 (no fit) |
| `pick` (tip_nail_scoop) | `nail_*` | the two-finger PETG flexure carrier `nail_carrier` (compiled from coupons.yaml, two fingers on the rq85_finger mount) on the lab's 2F-85, tips swapped per variant | as coupons.yaml `tip_nail_scoop.measure`: inspection, ten picks per target (M1 cloth, M3 sponge), the hinge run of `nail_yield20_petg` | success rate (no params.yaml value); hinge: `joint_stiffness_law.tip_nail_scoop.factor` in `calibrate.py` | as coupons.yaml |
| `moment_angle` (wrists, rolling modules) | `wrist_*_e1..e3`, `cf*`, `br_*`, `rc_*`, `wrist_e1` | wrists: mount disk on the fixed iso50 plate, wrist axis horizontal, `fix_wrist_lever` (100 mm) bolted to the hub disk with four M3; rolling modules: proximal block in `fix_rc_grip_t<nn>`, `fix_rc_lever_t<nn>` (50 mm) on the distal block, pins through the link-pin holes (the lever measures flexion only); the UR probe in the lever's dimple | moment (N mm) = probe force x lever arm against angle (rad) from the probe position, 1 mm steps (0.5 mm for `br_*`) to the stop and back, dwell 2 s, three repeats; stop angle, hysteresis (zero-moment angle after unload), knee for `br_*`; rolling: play at the pins, 1,000-cycle run per coupons.yaml | `joint_stiffness_law.<family>.factor`; `wrist_e1`: `joint_stiffness_nmm_per_rad.wrist.tpu95a.default`; rolling: `joint_stiffness_nmm_per_rad.rolling_contact.tpu95a.default` | k = slope through the origin over the first two thirds of the range (before the knee for the buckle ring); factor_new = factor_old x geomean(k_meas / k_expected) |
| `force_compression` (wrist_waterbomb; retired 2026-11-14, no `wb_*` coupon is built) | `wb_*` | as coupons.yaml `wrist_waterbomb`; `fix_press_plate` bolted to the hub disk | axial force against compression, 0.5 mm steps to 60 % of height, three repeats; panel fold mode photo at strain 0.3 and 0.6 | `wrist_axial_force.wrist_waterbomb.plateau_n` (onset, end strain and the protrusion exponent in `calibrate.py`) | plateau = mean force over strain 0.1 to 0.6; scale by geomean(measured / expected) |
| `tensile` (return strip) | `strip_tensile` (three specimens) | eye tabs on an M4 bolt in the vise and `fix_scale_link_m3` on the hanging scale, or masses on `fix_mass_hanger` | gauge width and thickness (calipers, three points); extension between the gauge notches (calipers or photo) at 0, 2, 5, 10, 15, 20 N, load and unload; one repeat per specimen | `antagonist_modulus_mpa.tpu95a` (and the sim-engineer's strip model) | E = (dF / dx) L0 / A, L0 = 60 mm |
| `link_loop` | `ll_*` | carrier `ll_carrier`: f0_root, f0_seg04, f0_seg05 of cfd08e0de7ef and a 40 mm strip, 2 mm steel pins | as coupons.yaml `link_loop.measure` (slot width, centre distance, slide-on by hand, pull-off force on `fix_scale_link_pin_1`, moment against angle with and without loops) | `eye_clearance_mm` default of `grammar/bricks/link_loop.yaml` by pick (brick YAML change with a decision entry) | expected loop stiffness E 2 t b / c (column "loop_n_per_mm") |
| `wipe` | `wipe_pinch` (design ee87183ac012) | the control pinch on the 2F-85 holding the microfibre cloth folded in eight, the flat tile, `scripts/trials/primitives.py wipe --force <n>` at 3, 5 and 8 N | measured normal force (F/T, 10 Hz) against the command, contact patch on the dot grid (`biogripper trials coverage`), pad slip; three rasters per force | `media.pad_friction`, `media.pad_young_pa` (`calibrate.py fit wipe`) | force error % = (measured - commanded) / commanded, acceptance 20 % |
| `clearance` | `clearance_pla`, `clearance_petg`, `clearance_tpu95a` | none | each pin hole with a 2 mm steel pin (slides by hand, light press, no fit) and each bore with an M3 heat-set insert at the material's iron temperature (seats straight, pull-out on the hanging scale); hole diameters with pin gauges | the fit classes (`hardware/interfaces`; templates' `FIT_CLEARANCE_MM` 0.3 until then) | pick the smallest class that slides by hand (pins) and seats straight (inserts) per material |
| `ratchet`, `inspection` | `ratchet_default`, `js_b8` | `fix_scale_link_pin_1` | ratchet: the pawl slides over the strip one way and holds the other, holding force on the hanging scale; bead string: threads on the 0.7 mm string, beads slide, breakaway moment under 5 and 10 N string tension (hanging scale on the string, 10 mm lever); three repeats | none (reported; the jamming_string elites fit its factor) | - |

## Coupons and expected values

Expected values from the current `params.yaml` (every `source: default` value is what these
coupons replace) and, for archive elites, the bench descriptors of `elites.yaml` (seed 6001).
Units in the key names. Generated by `uv run biogripper coupons tables`.

| Coupon | Tranche | Family | Test | Fit method | Held out | Design id | Fits | Expected (current params.yaml) |
|---|---|---|---|---|---|---|---|---|
| clearance_pla | t1 | interface | clearance | inspection or pick (no params.yaml value) |  |  | fit classes (hardware/interfaces) |  |
| clearance_tpu95a | t1 | interface | clearance | inspection or pick (no params.yaml value) |  |  | fit classes (hardware/interfaces) |  |
| csc_ref_pad_plain | t1 | pad_plain | corner_wipe | inspection or pick (no params.yaml value) |  |  | none (a comparison: corner-row and rim-band cleared fraction of each lip variant against csc_ref_pad_plain; neck_bend gives the sim its hinge stiffness and stop angle) |  |
| fin_ray_e1 | t1 | fin_ray | press | gravity curl fit (MJCF, biogripper/sim/calibrate.py) |  | 51ada136930e | joint_stiffness_law.fin_ray.factor | tip_stiffness_n_per_mm 0.000108; tip_force_n_at_20mm 0.0022; method tendon_curl; joint_stiffness_nmm_per_rad 0.8635; curl_deg_at_60pct 75.89 |
| flexure_e1 | t1 | flexure | press | gravity curl fit (MJCF, biogripper/sim/calibrate.py) |  | cb359d621bed | joint_stiffness_law.flexure.factor | tip_stiffness_n_per_mm 6.4e-05; tip_force_n_at_20mm 0.0013; method tendon_curl; joint_stiffness_nmm_per_rad 2.382; curl_deg_at_60pct 474.1 |
| flexure_e2 | t1 | flexure | press | gravity curl fit (MJCF, biogripper/sim/calibrate.py) |  | 8482d4a9c1eb | joint_stiffness_law.flexure.factor | tip_stiffness_n_per_mm 0.000159; tip_force_n_at_20mm 0.0032; method tendon_curl; joint_stiffness_nmm_per_rad 5.51; curl_deg_at_60pct 224.6 |
| flexure_e3 | t1 | flexure | press | gravity curl fit (MJCF, biogripper/sim/calibrate.py) | yes | f746a6dbc8b6 | joint_stiffness_law.flexure.factor | tip_stiffness_n_per_mm 9.1e-05; tip_force_n_at_20mm 0.0018; method tendon_curl; joint_stiffness_nmm_per_rad 3.385; curl_deg_at_60pct 268.7 |
| ll_c41 | t1 | link_loop | link_loop | inspection or pick (no params.yaml value) |  |  | link_loop eye_clearance_mm default (brick YAML, by pick) | loop_n_per_mm 15.22; slot_mm 2.3 |
| ll_c47_cl0 | t1 | link_loop | link_loop | inspection or pick (no params.yaml value) |  |  | link_loop eye_clearance_mm default (brick YAML, by pick) | loop_n_per_mm 13.28; slot_mm 2 |
| ll_c47_cl05 | t1 | link_loop | link_loop | inspection or pick (no params.yaml value) | yes |  | link_loop eye_clearance_mm default (brick YAML, by pick) | loop_n_per_mm 13.28; slot_mm 2.5 |
| ll_c47_t08 | t1 | link_loop | link_loop | inspection or pick (no params.yaml value) |  |  | link_loop eye_clearance_mm default (brick YAML, by pick) | loop_n_per_mm 8.851; slot_mm 2.3 |
| ll_c64 | t1 | link_loop | link_loop | inspection or pick (no params.yaml value) |  |  | link_loop eye_clearance_mm default (brick YAML, by pick) | loop_n_per_mm 9.75; slot_mm 2.3 |
| pad_bristle_e1 | t1 | pad_bristle | tip_drag | slope or ratio (scripts/fit_coupons.py) |  |  | pad_friction.pad_bristle | patch_area_mm2 20; lateral_to_normal_textured 0.7285; pad_friction 0.8 |
| pad_plain_e1 | t1 | pad_plain | tip_drag | slope or ratio (scripts/fit_coupons.py) |  |  | pad_friction.pad_plain | patch_area_mm2 56.61; lateral_to_normal_textured 0.5737; pad_friction 0.6 |
| pad_plain_e2 | t1 | pad_plain | tip_drag | slope or ratio (scripts/fit_coupons.py) |  |  | pad_friction.pad_plain | patch_area_mm2 192.9; lateral_to_normal_textured 0.6544; pad_friction 0.6 |
| pad_plain_e3 | t1 | pad_plain | tip_drag | slope or ratio (scripts/fit_coupons.py) | yes |  | pad_friction.pad_plain | patch_area_mm2 97.2; lateral_to_normal_textured 0.6749; pad_friction 0.6 |
| pad_scales_e3 | t1 | pad_scales | tip_drag | slope or ratio (scripts/fit_coupons.py) |  |  | pad_friction.pad_scales | patch_area_mm2 32; lateral_to_normal_textured 0.5386; pad_friction 1 |
| pc_plain_reference | t1 | pad_plain | force_compression | slope or ratio (scripts/fit_coupons.py) |  |  | pad stiffness per core (params.yaml media.pad_young_pa is the pad_plain value; a per-core entry follows the coupon) |  |
| ratchet_default | t1 | ratchet | ratchet | inspection or pick (no params.yaml value) |  |  |  |  |
| strip_tensile | t1 | return_strip | tensile | slope or ratio (scripts/fit_coupons.py) |  |  | antagonist_modulus_mpa.tpu95a | modulus_mpa 26; axial_n_per_mm_over_gauge 9.1 |
| tr_plain_reference | t1 | pad_plain | tip_drag | slope or ratio (scripts/fit_coupons.py) |  |  | pad_friction.pad_plain | pad_friction 0.6 |
| vertebra_e1 | t1 | vertebra | press | gravity curl fit (MJCF, biogripper/sim/calibrate.py) |  | 8c31ddee4a51 | none: not a fitting or check coupon of joint_stiffness_law.vertebra.half_round_lock (rest tip stiffness change when joint_stiffness_law.vertebra.half_round_lock doubles +1.8 %; neither the most responsive candidate nor the check); measured and reported, never fitted | tip_stiffness_n_per_mm 0.000531; tip_force_n_at_20mm 0.0106; method tendon_curl; joint_stiffness_nmm_per_rad 0.4992; curl_deg_at_60pct 248.4 |
| vertebra_e2 | t1 | vertebra | press | press slope (scripts/fit_coupons.py) |  | 60937a38bfc7 | joint_stiffness_law.vertebra.factor | tip_stiffness_n_per_mm 0.1944; tip_force_n_at_20mm 3.889; method thread_mass; joint_stiffness_nmm_per_rad 929; curl_deg_at_60pct 39.47 |
| vertebra_e3 | t1 | vertebra | press | press slope (scripts/fit_coupons.py) | yes | a0bf514134fb | joint_stiffness_law.vertebra.half_round_lock | tip_stiffness_n_per_mm 0.009441; tip_force_n_at_20mm 0.1888; method thread_mass; joint_stiffness_nmm_per_rad 9.677; curl_deg_at_60pct 98.88 |
| vertebra_fw_check | t1 | vertebra | press | gravity curl fit (MJCF, biogripper/sim/calibrate.py) | yes | cd2ef2895177 | joint_stiffness_law.vertebra.factor | tip_stiffness_n_per_mm 0.002171; tip_force_n_at_20mm 0.0434; method tendon_curl; joint_stiffness_nmm_per_rad 13.42; curl_deg_at_60pct 224 |
| vertebra_hrl_fit | t1 | vertebra | press | press slope (scripts/fit_coupons.py) |  | 2312796767c0 | joint_stiffness_law.vertebra.half_round_lock | tip_stiffness_n_per_mm 0.01238; tip_force_n_at_20mm 0.2477; method thread_mass; joint_stiffness_nmm_per_rad 24.22; curl_deg_at_60pct 83.27 |
| wipe_pinch | t1 | wipe | wipe | MJCF fit (biogripper/sim/calibrate.py) |  | ee87183ac012 | media.pad_friction, media.pad_young_pa | pad_friction 0.6; commanded_n 3, 5, 8 |
| bristle_rake00 | t2 | pad_bristle | tip_drag | slope or ratio (scripts/fit_coupons.py) |  |  | pad_friction.pad_bristle | pad_friction 0.8 |
| bristle_rake20 | t2 | pad_bristle | tip_drag | slope or ratio (scripts/fit_coupons.py) | yes |  | pad_friction.pad_bristle | pad_friction 0.8 |
| bristle_rake40 | t2 | pad_bristle | tip_drag | slope or ratio (scripts/fit_coupons.py) |  |  | pad_friction.pad_bristle | pad_friction 0.8 |
| bs_tpu_none | t2 | tip_bistable | snap | inspection or pick (no params.yaml value) |  |  | none (the snap_n thickness law TipBistableCAD.leaf_t is checked against the snap force per frame and material) |  |
| bs_tpu_pla | t2 | tip_bistable | snap | inspection or pick (no params.yaml value) |  |  | none (the snap_n thickness law TipBistableCAD.leaf_t is checked against the snap force per frame and material) |  |
| cp_n3_r6_pla | t2 | coupler | load_share | inspection or pick (no params.yaml value) |  |  | CouplerCAD.equalise_mm (YOKE_TILT_DEG); the coupler load share in the MJCF | equal share (1 / inputs within 10 %) up to equalise_mm (cp_n3_r6 4.5 mm, cp_n3_r10 7.5 mm, cp_n2_r6 6.0 mm), then the shortest input takes the pull; derived, no |
| csl_tpu_default | t2 | tip_corner_scraper | corner_wipe | inspection or pick (no params.yaml value) |  |  | none (a comparison: corner-row and rim-band cleared fraction of each lip variant against csc_ref_pad_plain; neck_bend gives the sim its hinge stiffness and stop angle) |  |
| csl_tpu_neck08 | t2 | tip_corner_scraper | corner_wipe | inspection or pick (no params.yaml value) |  |  | none (a comparison: corner-row and rim-band cleared fraction of each lip variant against csc_ref_pad_plain; neck_bend gives the sim its hinge stiffness and stop angle) |  |
| csl_tpu_neck20 | t2 | tip_corner_scraper | corner_wipe | inspection or pick (no params.yaml value) | yes |  | none (a comparison: corner-row and rim-band cleared fraction of each lip variant against csc_ref_pad_plain; neck_bend gives the sim its hinge stiffness and stop angle) |  |
| csl_tpu_prebent | t2 | tip_corner_scraper | corner_wipe | inspection or pick (no params.yaml value) |  |  | none (a comparison: corner-row and rim-band cleared fraction of each lip variant against csc_ref_pad_plain; neck_bend gives the sim its hinge stiffness and stop angle) |  |
| fin_ray_e3 | t2 | fin_ray | press | gravity curl fit (MJCF, biogripper/sim/calibrate.py) | yes | 42ecdbde9c2f | joint_stiffness_law.fin_ray.factor | tip_stiffness_n_per_mm 0.000582; tip_force_n_at_20mm 0.0116; method tendon_curl; joint_stiffness_nmm_per_rad 16.11; curl_deg_at_60pct 181.2 |
| fx_h04 | t2 | flexure | press | gravity curl fit (MJCF, biogripper/sim/calibrate.py) |  | b2bd42fd53df | joint_stiffness_law.flexure.factor | tip_stiffness_n_per_mm 4.8e-05; tip_force_n_at_20mm 0.001; method tendon_curl; joint_stiffness_nmm_per_rad 0.8875; curl_deg_at_60pct 56.51 |
| fx_h06 | t2 | flexure | press | gravity curl fit (MJCF, biogripper/sim/calibrate.py) | yes | 64e882e1e5b5 | joint_stiffness_law.flexure.factor | tip_stiffness_n_per_mm 0.000161; tip_force_n_at_20mm 0.0032; method tendon_curl; joint_stiffness_nmm_per_rad 2.995; curl_deg_at_60pct 57.21 |
| fx_h08 | t2 | flexure | press | gravity curl fit (MJCF, biogripper/sim/calibrate.py) |  | b4f91f155ac8 | joint_stiffness_law.flexure.factor | tip_stiffness_n_per_mm 0.000382; tip_force_n_at_20mm 0.0076; method tendon_curl; joint_stiffness_nmm_per_rad 7.1; curl_deg_at_60pct 57.91 |
| jamming_string_e1 | t2 | jamming_string | press | gravity curl fit (MJCF, biogripper/sim/calibrate.py) |  | 86e131d006ee | joint_stiffness_law.jamming_string.factor | tip_stiffness_n_per_mm 0.000126; tip_force_n_at_20mm 0.0025; method tendon_curl; joint_stiffness_nmm_per_rad 2.551; curl_deg_at_60pct 180.4 |
| jamming_string_e2 | t2 | jamming_string | press | gravity curl fit (MJCF, biogripper/sim/calibrate.py) |  | 3800e0de834c | joint_stiffness_law.jamming_string.factor | tip_stiffness_n_per_mm 0.00054; tip_force_n_at_20mm 0.0108; method tendon_curl; joint_stiffness_nmm_per_rad 10.2; curl_deg_at_60pct 179.2 |
| jamming_string_e3 | t2 | jamming_string | press | gravity curl fit (MJCF, biogripper/sim/calibrate.py) | yes | 4770246d0026 | joint_stiffness_law.jamming_string.factor | tip_stiffness_n_per_mm 0.000127; tip_force_n_at_20mm 0.0025; method tendon_curl; joint_stiffness_nmm_per_rad 2.551; curl_deg_at_60pct 180.4 |
| js_b8 | t2 | jamming_string | inspection | inspection or pick (no params.yaml value) |  |  | none: threading, bead slide and the breakaway moment on the hanging scale (reported; the elites fit the factor) |  |
| js_b8_collar | t2 | jamming_string | inspection | inspection or pick (no params.yaml value) |  |  | none: stiffness gain per newton of tendon tension, jammed against free, with and without collars (reported) |  |
| log_spiral_e1 | t2 | log_spiral | press | gravity curl fit (MJCF, biogripper/sim/calibrate.py) |  | c496b8ffb891 | joint_stiffness_law.log_spiral.factor | tip_stiffness_n_per_mm 0.001086; tip_force_n_at_20mm 0.0217; method tendon_curl; joint_stiffness_nmm_per_rad 92.66; curl_deg_at_60pct 181 |
| log_spiral_e2 | t2 | log_spiral | press | press slope (scripts/fit_coupons.py) |  | f9cda37edfbd | joint_stiffness_law.log_spiral.factor | tip_stiffness_n_per_mm 0.01068; tip_force_n_at_20mm 0.2135; method thread_mass; joint_stiffness_nmm_per_rad 194.5; curl_deg_at_60pct 120 |
| log_spiral_e3 | t2 | log_spiral | press | press slope (scripts/fit_coupons.py) | yes | f1e37d9ff30c | joint_stiffness_law.log_spiral.factor | tip_stiffness_n_per_mm 0.003479; tip_force_n_at_20mm 0.0696; method thread_mass; joint_stiffness_nmm_per_rad 108.6; curl_deg_at_60pct 173.1 |
| ms_default | t2 | pad_microspine | tip_drag | slope or ratio (scripts/fit_coupons.py) |  |  | pad_friction.pad_microspine | pad_friction 0.6 |
| ms_plain_reference | t2 | pad_plain | tip_drag | slope or ratio (scripts/fit_coupons.py) |  |  | pad_friction.pad_plain | pad_friction 0.6 |
| ms_rake30_h15 | t2 | pad_microspine | tip_drag | slope or ratio (scripts/fit_coupons.py) | yes |  | pad_friction.pad_microspine | pad_friction 0.6 |
| ms_rake60_h6 | t2 | pad_microspine | tip_drag | slope or ratio (scripts/fit_coupons.py) |  |  | pad_friction.pad_microspine | pad_friction 0.6 |
| ms_steel | t2 | pad_microspine | tip_drag | slope or ratio (scripts/fit_coupons.py) |  |  | pad_friction.pad_microspine | pad_friction 0.6 |
| nail_rigid_petg | t2 | tip_nail_scoop | pick | inspection or pick (no params.yaml value) |  | e90006c302b2 | pick success; joint_stiffness_law.tip_nail_scoop.factor from the hinge run | pad_friction 0.6 |
| nail_rigid_pla | t2 | tip_nail_scoop | pick | inspection or pick (no params.yaml value) | yes |  | pick success; joint_stiffness_law.tip_nail_scoop.factor from the hinge run | pad_friction 0.6 |
| pad_bristle_e2 | t2 | pad_bristle | tip_drag | slope or ratio (scripts/fit_coupons.py) |  |  | pad_friction.pad_bristle | patch_area_mm2 155.9; lateral_to_normal_textured 1.779; pad_friction 0.8 |
| pad_bristle_e3 | t2 | pad_bristle | tip_drag | slope or ratio (scripts/fit_coupons.py) | yes |  | pad_friction.pad_bristle | patch_area_mm2 192.6; lateral_to_normal_textured 0.9725; pad_friction 0.8 |
| pad_core_e1 | t2 | pad_core | tip_drag | slope or ratio (scripts/fit_coupons.py) |  |  | pad_friction.pad_core | patch_area_mm2 66.14; lateral_to_normal_textured 0.6898; pad_friction 0.6 |
| pad_core_e2 | t2 | pad_core | tip_drag | slope or ratio (scripts/fit_coupons.py) |  |  | pad_friction.pad_core | patch_area_mm2 193.3; lateral_to_normal_textured 1.813; pad_friction 0.6 |
| pad_core_e3 | t2 | pad_core | tip_drag | slope or ratio (scripts/fit_coupons.py) | yes |  | pad_friction.pad_core | patch_area_mm2 229.8; lateral_to_normal_textured 0.8051; pad_friction 0.6 |
| pad_microspine_e1 | t2 | pad_microspine | tip_drag | slope or ratio (scripts/fit_coupons.py) |  |  | pad_friction.pad_microspine | patch_area_mm2 46.92; lateral_to_normal_textured 0.7209; pad_friction 0.6 |
| pad_microspine_e2 | t2 | pad_microspine | tip_drag | slope or ratio (scripts/fit_coupons.py) |  |  | pad_friction.pad_microspine | patch_area_mm2 27.89; lateral_to_normal_textured 1.66; pad_friction 0.6 |
| pad_microspine_e3 | t2 | pad_microspine | tip_drag | slope or ratio (scripts/fit_coupons.py) | yes |  | pad_friction.pad_microspine | patch_area_mm2 72.14; lateral_to_normal_textured 1.244; pad_friction 0.6 |
| pad_pocket_e1 | t2 | pad_pocket | tip_drag | slope or ratio (scripts/fit_coupons.py) | yes |  | pad_friction.pad_pocket | patch_area_mm2 45.98; lateral_to_normal_textured 0.6081; pad_friction 0.6 |
| pad_pocket_e2 | t2 | pad_pocket | tip_drag | slope or ratio (scripts/fit_coupons.py) |  |  | pad_friction.pad_pocket | patch_area_mm2 99.81; lateral_to_normal_textured 0.6368; pad_friction 0.6 |
| pad_pocket_e3 | t2 | pad_pocket | tip_drag | slope or ratio (scripts/fit_coupons.py) |  |  | pad_friction.pad_pocket | patch_area_mm2 8; lateral_to_normal_textured 0.5395; pad_friction 0.6 |
| pad_scales_e1 | t2 | pad_scales | tip_drag | slope or ratio (scripts/fit_coupons.py) | yes |  | pad_friction.pad_scales | patch_area_mm2 56.64; lateral_to_normal_textured 0.9113; pad_friction 1 |
| pad_scales_e2 | t2 | pad_scales | tip_drag | slope or ratio (scripts/fit_coupons.py) |  |  | pad_friction.pad_scales | patch_area_mm2 128.5; lateral_to_normal_textured 1.08; pad_friction 1 |
| pad_tread_e1 | t2 | pad_tread | tip_drag | slope or ratio (scripts/fit_coupons.py) | yes |  | pad_friction.pad_tread | patch_area_mm2 26.34; lateral_to_normal_textured 0.6052; pad_friction 0.6 |
| pad_tread_e2 | t2 | pad_tread | tip_drag | slope or ratio (scripts/fit_coupons.py) |  |  | pad_friction.pad_tread | patch_area_mm2 141; lateral_to_normal_textured 0.8101; pad_friction 0.6 |
| pad_tread_e3 | t2 | pad_tread | tip_drag | slope or ratio (scripts/fit_coupons.py) |  |  | pad_friction.pad_tread | patch_area_mm2 5.889; lateral_to_normal_textured 1.223; pad_friction 0.6 |
| pc_auxetic | t2 | pad_core | force_compression | slope or ratio (scripts/fit_coupons.py) |  |  | pad stiffness per core (params.yaml media.pad_young_pa is the pad_plain value; a per-core entry follows the coupon) |  |
| pc_lamella | t2 | pad_core | force_compression | slope or ratio (scripts/fit_coupons.py) |  |  | pad stiffness per core (params.yaml media.pad_young_pa is the pad_plain value; a per-core entry follows the coupon) |  |
| pc_post | t2 | pad_core | force_compression | slope or ratio (scripts/fit_coupons.py) |  |  | pad stiffness per core (params.yaml media.pad_young_pa is the pad_plain value; a per-core entry follows the coupon) |  |
| pc_post_thick | t2 | pad_core | force_compression | slope or ratio (scripts/fit_coupons.py) | yes |  | pad stiffness per core (params.yaml media.pad_young_pa is the pad_plain value; a per-core entry follows the coupon) |  |
| tip_bistable_e1 | t2 | tip_bistable | tip_drag | slope or ratio (scripts/fit_coupons.py) |  |  | pad_friction.tip_bistable | patch_area_mm2 96; lateral_to_normal_textured 0.8193; pad_friction 0.6 |
| tip_bistable_e2 | t2 | tip_bistable | tip_drag | slope or ratio (scripts/fit_coupons.py) | yes |  | pad_friction.tip_bistable | patch_area_mm2 96; lateral_to_normal_textured 0.6811; pad_friction 0.6 |
| tip_corner_scraper_e3 | t2 | tip_corner_scraper | tip_drag | slope or ratio (scripts/fit_coupons.py) | yes |  | pad_friction.tip_corner_scraper | patch_area_mm2 96; lateral_to_normal_textured 0.6884; pad_friction 0.6 |
| tip_nail_scoop_e2 | t2 | tip_nail_scoop | tip_drag | slope or ratio (scripts/fit_coupons.py) |  |  | pad_friction.tip_nail_scoop | patch_area_mm2 235; lateral_to_normal_textured 0.6054; pad_friction 0.6 |
| tip_nail_scoop_e3 | t2 | tip_nail_scoop | tip_drag | slope or ratio (scripts/fit_coupons.py) |  |  | pad_friction.tip_nail_scoop | patch_area_mm2 20.59; lateral_to_normal_textured 1.061; pad_friction 0.6 |
| tr_hex | t2 | pad_tread | tip_drag | slope or ratio (scripts/fit_coupons.py) |  |  | pad_tread_friction_multiplier.hex_channel | pad_friction 0.6 |
| tr_knurl | t2 | pad_tread | tip_drag | slope or ratio (scripts/fit_coupons.py) |  |  | pad_tread_friction_multiplier.knurl | pad_friction 0.6 |
| tr_ridge | t2 | pad_tread | tip_drag | slope or ratio (scripts/fit_coupons.py) |  |  | pad_tread_friction_multiplier.ridge | pad_friction 0.6 |
| tr_ridge_c04 | t2 | pad_tread | tip_drag | slope or ratio (scripts/fit_coupons.py) | yes |  | pad_tread_friction_multiplier.ridge | pad_friction 0.6 |
| vertebra_e1_lock | t2 | vertebra | press | gravity curl fit (MJCF, biogripper/sim/calibrate.py) |  | 19ef08592f31 | none yet: lock engagement (stop angle, out-of-plane play) against vertebra_e1 | tip_stiffness_n_per_mm 0.000529; tip_force_n_at_20mm 0.0106; method tendon_curl; joint_stiffness_nmm_per_rad 0.3328 |
| vertebra_e2_lock | t2 | vertebra | press | press slope (scripts/fit_coupons.py) |  | 53c88119ed36 | none yet: lock engagement (stop angle, out-of-plane play) against vertebra_e2 | tip_stiffness_n_per_mm 0.241; tip_force_n_at_20mm 4.821; method thread_mass; joint_stiffness_nmm_per_rad 929 |
| vertebra_e3_lock | t2 | vertebra | press | press slope (scripts/fit_coupons.py) | yes | 160eee5184e0 | none yet: lock engagement (stop angle, out-of-plane play) against vertebra_e3 | tip_stiffness_n_per_mm 0.009344; tip_force_n_at_20mm 0.1869; method thread_mass; joint_stiffness_nmm_per_rad 6.451 |
| wrist_cross_flexure_e1 | t2 | wrist_cross_flexure | moment_angle | slope or ratio (scripts/fit_coupons.py) |  |  | joint_stiffness_law.wrist_cross_flexure.factor | lateral_compliance_mm_per_n 1.527; tilt_stiffness_nmm_per_rad 1.16e+04 |
| wrist_cross_flexure_e2 | t2 | wrist_cross_flexure | moment_angle | slope or ratio (scripts/fit_coupons.py) |  |  | joint_stiffness_law.wrist_cross_flexure.factor | lateral_compliance_mm_per_n 19.53; tilt_stiffness_nmm_per_rad 1010 |
| wrist_cross_flexure_e3 | t2 | wrist_cross_flexure | moment_angle | slope or ratio (scripts/fit_coupons.py) | yes |  | joint_stiffness_law.wrist_cross_flexure.factor | lateral_compliance_mm_per_n 10.35; tilt_stiffness_nmm_per_rad 1809 |
| br_default | t2+t3 | wrist_buckle_ring | moment_angle | slope or ratio (scripts/fit_coupons.py) |  |  | joint_stiffness_law.wrist_buckle_ring.factor | tilt_stiffness_nmm_per_rad 2961; switch_moment_nmm 368.6; switch_deg 7.13 |
| br_m8 | t2+t3 | wrist_buckle_ring | moment_angle | slope or ratio (scripts/fit_coupons.py) |  |  | joint_stiffness_law.wrist_buckle_ring.factor | tilt_stiffness_nmm_per_rad 3032; switch_moment_nmm 377.5; switch_deg 7.13 |
| br_tilt10 | t2+t3 | wrist_buckle_ring | moment_angle | slope or ratio (scripts/fit_coupons.py) |  |  | joint_stiffness_law.wrist_buckle_ring.factor | tilt_stiffness_nmm_per_rad 2.246e+04; switch_moment_nmm 606.8; switch_deg 1.55 |
| br_tilt40 | t2+t3 | wrist_buckle_ring | moment_angle | slope or ratio (scripts/fit_coupons.py) |  |  | joint_stiffness_law.wrist_buckle_ring.factor | tilt_stiffness_nmm_per_rad 482.7; switch_moment_nmm 134.4; switch_deg 15.96 |
| br_w16 | t2+t3 | wrist_buckle_ring | moment_angle | slope or ratio (scripts/fit_coupons.py) | yes |  | joint_stiffness_law.wrist_buckle_ring.factor | tilt_stiffness_nmm_per_rad 6768; switch_moment_nmm 873.8; switch_deg 7.4 |
| bs_petg_none | t3 | tip_bistable | snap | inspection or pick (no params.yaml value) |  |  | none (the snap_n thickness law TipBistableCAD.leaf_t is checked against the snap force per frame and material) |  |
| bs_tpu_petg | t2+t3 | tip_bistable | snap | inspection or pick (no params.yaml value) | yes |  | none (the snap_n thickness law TipBistableCAD.leaf_t is checked against the snap force per frame and material) |  |
| cf1_t08 | t3 | wrist_cross_flexure | moment_angle | slope or ratio (scripts/fit_coupons.py) |  |  | joint_stiffness_law.wrist_cross_flexure.factor | tilt_stiffness_nmm_per_rad 273.1 |
| cf1_t12 | t3 | wrist_cross_flexure | moment_angle | slope or ratio (scripts/fit_coupons.py) | yes |  | joint_stiffness_law.wrist_cross_flexure.factor | tilt_stiffness_nmm_per_rad 921.6 |
| cf1_t20 | t3 | wrist_cross_flexure | moment_angle | slope or ratio (scripts/fit_coupons.py) |  |  | joint_stiffness_law.wrist_cross_flexure.factor | tilt_stiffness_nmm_per_rad 4267 |
| cf2_default | t3 | wrist_cross_flexure | moment_angle | slope or ratio (scripts/fit_coupons.py) |  |  | joint_stiffness_law.wrist_cross_flexure.factor | tilt_stiffness_nmm_per_rad 921.6 |
| clearance_petg | t3 | interface | clearance | inspection or pick (no params.yaml value) |  |  | fit classes (hardware/interfaces) |  |
| cp_n2_r6 | t3 | coupler | load_share | inspection or pick (no params.yaml value) |  |  | CouplerCAD.equalise_mm (YOKE_TILT_DEG); the coupler load share in the MJCF | equal share (1 / inputs within 10 %) up to equalise_mm (cp_n3_r6 4.5 mm, cp_n3_r10 7.5 mm, cp_n2_r6 6.0 mm), then the shortest input takes the pull; derived, no |
| cp_n3_r10 | t3 | coupler | load_share | inspection or pick (no params.yaml value) |  |  | CouplerCAD.equalise_mm (YOKE_TILT_DEG); the coupler load share in the MJCF | equal share (1 / inputs within 10 %) up to equalise_mm (cp_n3_r6 4.5 mm, cp_n3_r10 7.5 mm, cp_n2_r6 6.0 mm), then the shortest input takes the pull; derived, no |
| cp_n3_r6 | t3 | coupler | load_share | inspection or pick (no params.yaml value) | yes |  | CouplerCAD.equalise_mm (YOKE_TILT_DEG); the coupler load share in the MJCF | equal share (1 / inputs within 10 %) up to equalise_mm (cp_n3_r6 4.5 mm, cp_n3_r10 7.5 mm, cp_n2_r6 6.0 mm), then the shortest input takes the pull; derived, no |
| cp_n3_r6_strip | t3 | coupler | load_share | inspection or pick (no params.yaml value) |  |  | CouplerCAD.equalise_mm (YOKE_TILT_DEG); the coupler load share in the MJCF | equal share (1 / inputs within 10 %) up to equalise_mm (cp_n3_r6 4.5 mm, cp_n3_r10 7.5 mm, cp_n2_r6 6.0 mm), then the shortest input takes the pull; derived, no |
| csl_petg_default | t3 | tip_corner_scraper | corner_wipe | inspection or pick (no params.yaml value) |  |  | none (a comparison: corner-row and rim-band cleared fraction of each lip variant against csc_ref_pad_plain; neck_bend gives the sim its hinge stiffness and stop angle) |  |
| fin_ray_e2 | t2+t3 | fin_ray | press | press slope (scripts/fit_coupons.py) |  | 9a696d1bcbfd | joint_stiffness_law.fin_ray.factor | tip_stiffness_n_per_mm 0.04521; tip_force_n_at_20mm 0.9042; method thread_mass; joint_stiffness_nmm_per_rad 699.7; curl_deg_at_60pct 95.15 |
| nail_wide_wedge_petg | t2+t3 | tip_nail_scoop | pick | inspection or pick (no params.yaml value) |  |  | pick success; joint_stiffness_law.tip_nail_scoop.factor from the hinge run | pad_friction 0.6 |
| nail_yield20_petg | t2+t3 | tip_nail_scoop | pick | inspection or pick (no params.yaml value) |  |  | pick success; joint_stiffness_law.tip_nail_scoop.factor from the hinge run | pad_friction 0.6 |
| ratchet_release | t3 | ratchet | ratchet | inspection or pick (no params.yaml value) |  |  |  |  |
| rc_petg_t08 | t3 | rolling_contact | moment_angle | slope or ratio (scripts/fit_coupons.py) |  |  | joint_stiffness_nmm_per_rad.rolling_contact.tpu95a.default | joint_stiffness_nmm_per_rad 50; tilt_stiffness_nmm_per_rad 50; stop_deg 60 |
| rc_petg_t12 | t3 | rolling_contact | moment_angle | slope or ratio (scripts/fit_coupons.py) |  |  | joint_stiffness_nmm_per_rad.rolling_contact.tpu95a.default | joint_stiffness_nmm_per_rad 50; tilt_stiffness_nmm_per_rad 50; stop_deg 60 |
| rc_ratio075 | t2+t3 | rolling_contact | moment_angle | slope or ratio (scripts/fit_coupons.py) |  |  | joint_stiffness_nmm_per_rad.rolling_contact.tpu95a.default | joint_stiffness_nmm_per_rad 50; tilt_stiffness_nmm_per_rad 50; stop_deg 45 |
| rc_tpu_t08 | t2+t3 | rolling_contact | moment_angle | slope or ratio (scripts/fit_coupons.py) |  |  | joint_stiffness_nmm_per_rad.rolling_contact.tpu95a.default | joint_stiffness_nmm_per_rad 50; tilt_stiffness_nmm_per_rad 50; stop_deg 60 |
| rc_tpu_t12 | t2+t3 | rolling_contact | moment_angle | slope or ratio (scripts/fit_coupons.py) | yes |  | joint_stiffness_nmm_per_rad.rolling_contact.tpu95a.default | joint_stiffness_nmm_per_rad 50; tilt_stiffness_nmm_per_rad 50; stop_deg 60 |
| rc_tpu_t20 | t2+t3 | rolling_contact | moment_angle | slope or ratio (scripts/fit_coupons.py) |  |  | joint_stiffness_nmm_per_rad.rolling_contact.tpu95a.default | joint_stiffness_nmm_per_rad 50; tilt_stiffness_nmm_per_rad 50; stop_deg 60 |
| rolling_contact_e1 | t2+t3 | rolling_contact | press | gravity curl fit (MJCF, biogripper/sim/calibrate.py) |  | cc3318e921c5 | joint_stiffness_nmm_per_rad.rolling_contact.tpu95a.default | tip_stiffness_n_per_mm 0.000902; tip_force_n_at_20mm 0.018; method tendon_curl; joint_stiffness_nmm_per_rad 50; curl_deg_at_60pct 346.3 |
| rolling_contact_e2 | t2+t3 | rolling_contact | press | gravity curl fit (MJCF, biogripper/sim/calibrate.py) |  | d9cb2bb251fe | joint_stiffness_nmm_per_rad.rolling_contact.tpu95a.default | tip_stiffness_n_per_mm 0.001175; tip_force_n_at_20mm 0.0235; method tendon_curl; joint_stiffness_nmm_per_rad 50; curl_deg_at_60pct 269.6 |
| rolling_contact_e3 | t2+t3 | rolling_contact | press | gravity curl fit (MJCF, biogripper/sim/calibrate.py) | yes | 813eb4f2a9bf | joint_stiffness_nmm_per_rad.rolling_contact.tpu95a.default | tip_stiffness_n_per_mm 0.001074; tip_force_n_at_20mm 0.0215; method tendon_curl; joint_stiffness_nmm_per_rad 50; curl_deg_at_60pct 297.7 |
| tip_corner_scraper_e1 | t3 | tip_corner_scraper | tip_drag | slope or ratio (scripts/fit_coupons.py) |  |  | none: a PETG lip takes segment_friction.petg in the MJCF (CalibParams.pad_friction); drag reported against it, not fitted here | patch_area_mm2 28.7; lateral_to_normal_textured 0.4906; pad_friction 0.4 |
| tip_corner_scraper_e2 | t3 | tip_corner_scraper | tip_drag | slope or ratio (scripts/fit_coupons.py) |  |  | none: a PETG lip takes segment_friction.petg in the MJCF (CalibParams.pad_friction); drag reported against it, not fitted here | patch_area_mm2 211.1; lateral_to_normal_textured 0.3969; pad_friction 0.4 |
| tip_nail_scoop_e1 | t2+t3 | tip_nail_scoop | tip_drag | slope or ratio (scripts/fit_coupons.py) | yes |  | pad_friction.tip_nail_scoop | patch_area_mm2 35.5; lateral_to_normal_textured 0.5846; pad_friction 0.6 |
| wrist_buckle_ring_e1 | t2+t3 | wrist_buckle_ring | moment_angle | slope or ratio (scripts/fit_coupons.py) | yes |  | joint_stiffness_law.wrist_buckle_ring.factor | lateral_compliance_mm_per_n 1.044; tilt_stiffness_nmm_per_rad 1.987e+04; switch_moment_nmm 186.1; switch_deg 0.54 |
| wrist_buckle_ring_e2 | t2+t3 | wrist_buckle_ring | moment_angle | slope or ratio (scripts/fit_coupons.py) |  |  | joint_stiffness_law.wrist_buckle_ring.factor | lateral_compliance_mm_per_n 0.7642; tilt_stiffness_nmm_per_rad 2.713e+04; switch_moment_nmm 296.1; switch_deg 0.63 |
| wrist_buckle_ring_e3 | t2+t3 | wrist_buckle_ring | moment_angle | slope or ratio (scripts/fit_coupons.py) |  |  | joint_stiffness_law.wrist_buckle_ring.factor | lateral_compliance_mm_per_n 3.183; tilt_stiffness_nmm_per_rad 6516; switch_moment_nmm 953.3; switch_deg 8.38 |
| wrist_e1 | t3 | wrist | moment_angle | slope or ratio (scripts/fit_coupons.py) |  |  | joint_stiffness_nmm_per_rad.wrist.tpu95a.default | lateral_compliance_mm_per_n 403.5; tilt_stiffness_nmm_per_rad 62.2 |
| wrist_e2 | t3 | wrist | moment_angle | slope or ratio (scripts/fit_coupons.py) |  |  | joint_stiffness_nmm_per_rad.wrist.tpu95a.default | lateral_compliance_mm_per_n 760.1; tilt_stiffness_nmm_per_rad 62.2 |
| wrist_e3 | t3 | wrist | moment_angle | slope or ratio (scripts/fit_coupons.py) | yes |  | joint_stiffness_nmm_per_rad.wrist.tpu95a.default | lateral_compliance_mm_per_n 416.7; tilt_stiffness_nmm_per_rad 62.2 |
| dxl_joint_e1 | hold | dxl_joint | servo_torque | MJCF fit (biogripper/sim/calibrate.py) |  | 3b8314104865 | servos.xl330_m288.kp_nm_per_rad | tip_stiffness_n_per_mm 0.004829; tip_force_n_at_20mm 0.0966; method thread_mass; curl_deg_at_60pct 383.4; kp_nm_per_rad 1.197; stall_torque_nm 0.52 |
| dxl_joint_e2 | hold | dxl_joint | servo_torque | MJCF fit (biogripper/sim/calibrate.py) |  | b5f5b7336081 | servos.xc330_m288.kp_nm_per_rad | tip_stiffness_n_per_mm 0.04432; tip_force_n_at_20mm 0.8863; method thread_mass; curl_deg_at_60pct 132.5; kp_nm_per_rad 5.887; stall_torque_nm 0.93 |
| dxl_joint_e3 | hold | dxl_joint | servo_torque | MJCF fit (biogripper/sim/calibrate.py) | yes | 818d34e3920c | servos.xc330_m288.kp_nm_per_rad | tip_stiffness_n_per_mm 0.04432; tip_force_n_at_20mm 0.8863; method thread_mass; curl_deg_at_60pct 268.8; kp_nm_per_rad 5.887; stall_torque_nm 0.93 |
| dxl_wrist_e1 | hold | dxl_wrist | servo_torque | MJCF fit (biogripper/sim/calibrate.py) |  |  | servos.xm430_w350.kp_nm_per_rad | lateral_compliance_mm_per_n 1.137 |
| dxl_wrist_e2 | hold | dxl_wrist | servo_torque | MJCF fit (biogripper/sim/calibrate.py) |  |  | servos.xl330_m288.kp_nm_per_rad | lateral_compliance_mm_per_n 0 |
| dxl_wrist_e3 | hold | dxl_wrist | servo_torque | MJCF fit (biogripper/sim/calibrate.py) | yes |  | servos.xm430_w350.kp_nm_per_rad | lateral_compliance_mm_per_n 1.137 |
