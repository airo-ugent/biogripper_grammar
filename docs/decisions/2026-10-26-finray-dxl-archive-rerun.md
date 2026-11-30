# 2026-10-26: fin_ray and dxl_joint archives re-run; the MJCF segment box takes the built section

Owner: sim-engineer (Opus), on the orchestrator's dispatch of 2026-10-26 (open points (a) and (b)
of `docs/decisions/2026-10-26-tip-height-on-flexures.md`). Branch `archives-after-tip-section`
from main d19a67c, written 2026-10-26 12:29 CET. CPU only (MuJoCo 3.15.x, `bricks qd` with the
one-thread-per-worker bound of `docs/decisions/2026-10-23-brick-qd-thread-bound.md`), no GPU, no
Qwen. No template, brick YAML, bench.yaml fitness or descriptor definition changes;
`hardware/calibration/coupons.yaml` and the coupon plates are not touched.

## 1. Archives (2,000 evaluations, seed 6001, 16 processes)

"Committed" is the archive on main d19a67c; "base" is the same run on d19a67c (tip-section rule
only, scratch output, not committed); "after" is this branch (tip-section rule plus section 2:
built-section segment box and the 18 mm fin_ray law width), committed under
`experiments/bricks/<family>/`.

| Family | Run | Invalid | Elites | Coverage | QD score | Best | Wall s |
|---|---|---|---|---|---|---|---|
| fin_ray | committed (4820260, 2026-10-20) | 0 | 30 | 0.469 | 20.72 | 0.777 | 59.7 |
| fin_ray | base d19a67c | 0 | 29 | 0.453 | 19.84 | 0.750 | 38.7 |
| fin_ray | after | 1 | 28 | 0.438 | 19.75 | 0.791 | 36.5 |
| dxl_joint | committed (8cb453c, 2026-10-14) | 402 | 18 | 0.281 | 12.67 | 0.816 | 89.0 |
| dxl_joint | base d19a67c | 356 | 19 | 0.297 | 12.61 | 0.799 | 74.0 |
| dxl_joint | after | 384 | 19 | 0.297 | 12.74 | 0.799 | 71.7 |
| flexure | committed (e5f08bb, 2026-10-20) | 494 | 33 | 0.516 | 15.74 | 0.722 | 20.6 |
| flexure | 9b8131f, d19a67c and this branch (identical) | 560 | 33 | 0.516 | 14.47 | 0.724 | 13.9 |

Elite cells changed, committed to after (a cell lost, gained, or held by a different elite):
fin_ray 31 (lost (5,3), (6,0), (6,1); gained (2,0); the 27 kept cells all hold a new elite;
fitness in kept cells -0.036 to +0.076, mean +0.010); dxl_joint 15 (gained (3,1); 14 of 18 kept
cells hold a new elite; -0.055 to +0.083, mean -0.018). Split by cause: committed to base 30
(fin_ray) and 14 (dxl_joint), base to after 30 and 13. All dxl_joint invalids are the template's
pitch check on parameter draws (no simulation failure); the counts differ because the emitter's
parents differ. The fin_ray archive loses its stiffest column (0.17 to 0.71 N/mm): the law's width
goes from 20 to 18 mm (x 0.9) and the box mass falls 7 %.

What made each committed archive stale (one evaluation of the committed elite re-run at each
commit):
- fin_ray: the committed eval 0 reproduces at 9b8131f (0.426600, d2 181.317) and moves at d19a67c
  (0.426691) and on this branch (0.426796): the tip rule, then section 2.
- dxl_joint: the committed coupon e1 (XC330, pitch 38, range 173, PLA) gives 0.8158, 59.84 g at
  8cb453c and e5f08bb; 0.7986, 89.93 g at 20a2ce5 (the fitted mass model of 2026-10-20, which
  re-ran only vertebra, fin_ray and tip_nail_scoop); 0.7756, curl 389.6 deg at d19a67c (tip box
  15 x 15 to 37 x 38.9 mm); 0.7986, curl 370.3 deg on this branch (segment box, below). The
  dxl_joint archive was stale since 2026-10-20, not only since this morning.
- flexure: not identical to the committed archive, but not because of today's changes. The
  2,000 evaluations (without the `ms` column) are identical on 9b8131f (before the tip rule),
  d19a67c and this branch. The committed eval 0 (0.290807) reproduces at e5f08bb and changes at
  20a2ce5 (0.276796), the 2026-10-20 mass model; `docs/research/2026-10-20-mass-model.md` re-scored
  the flexure elites then (0 cells changed) and left the archive. The full re-run changes all 33
  elites (same 33 cells), QD 15.74 to 14.47. The committed flexure archive is kept as it is here
  (its coupons sit on tranche 1); the re-run is in the open points.

### Calibration-coupon elites

Coupon ids follow the order of `calibration_elites` (`coupons.elite_coupons`); the medoid of
the three is held out. design_id is the bench design's.

| Coupon | Before: cell, fitness, k (N/mm), curl (deg), design_id | After: cell, fitness, k, curl, design_id |
|---|---|---|
| fin_ray_e1 | (1,1), 0.777, 1.41e-4, 68.1, 8cc357b8058f (t1) | (1,1), 0.791, 1.40e-4, 73.7, dd0e03c69699 |
| fin_ray_e2 | (6,0), 0.715, 0.193, 36.3, a9012ae89c80 (t2) | (4,4), 0.611, 0.0119, 180.3, 4ba8b71016e0 |
| fin_ray_e3 | (4,4), 0.612, 0.0108, 180.4, a115b48dea42 (t1, held out) | (5,0), 0.746, 0.0469, 40.6, e1181c870869 (held out) |
| dxl_joint_e1 | (4,7), 0.816, 0.0363, 450.5, efa0fef8d1df | (5,7), 0.799, 0.0400, 367.7, 0701723fca4c |
| dxl_joint_e2 | (5,2), 0.716, 0.0443, 133.5, b5f5b7336081 | (4,2), 0.699, 0.0381, 132.1, 25ca6e5ae729 |
| dxl_joint_e3 | (3,4), 0.625, 0.0090, 221.8, 21aae46296a6 (held out) | (3,5), 0.589, 0.0090, 264.4, 1e2a77738b1d (held out) |

All six coupon designs change. fin_ray: the cell (6,0) is gone, so the PLA e2 (42 g, deferred to
tranche 2) gives way to a PETG elite at (5,0), which becomes the held-out medoid; the old e3 cell
(4,4) is now e2 with a new elite. dxl_joint: three new elites, all still XC330 or XL330 axial in
PLA. `coupon-plates/manifest.yaml` and `approval-requests.md` still name the old six design_ids
(the tranche-1 PLA and TPU plates carry fin_ray_e1 8cc357b8058f and fin_ray_e3 a115b48dea42). No
coupon has been printed (`hardware/prints/` holds 2026-10-15-a and 2026-10-16-a, no coupon). The plates
regenerate with the tranche after prereg question 27, from these archives; the tranche-1
requests should not be posted before that.

## 2. Section readers

Measured on the built parts (union of the parts' bounding boxes, Y across and Z dorso-ventral,
against the template's `distal_section`):

| Family, parameters | Built bounding section W x H mm | `distal_section` | MJCF box on main | Validator `segment_section_mm` |
|---|---|---|---|---|
| flexure 16; 9.45 | 16 x 16; 9.45 x 9.45 | same | same | same |
| fin_ray base 25; base 40 | 18 x 25; 18 x 40 | same | 20 x 25; 20 x 40 | 25 x 25; 40 x 40 |
| log_spiral index 0; start 6, ratio 0.8, index 3 | 18 x 18; 6 x 6 | same | 18 x 18; 3.07 x 3.07 | 18 x 18; 6 x 6 (start_mm, no index) |
| dxl_joint XL330 axial; offset | housing 32.15 x 38.9, fork 37 x 38.9; housing 44.45, fork 48.2 x 38.9 | 37 x 38.9; 48.2 x 38.9 | 15 x 15, then the servo body 20 x 26 | 20 x 34 |
| dxl_joint XM430 axial; offset | fork 45 x 51.4; 56.2 x 51.4 | same | 15 x 15, then 28.5 x 34 | 28.5 x 46.5 |

For these four templates the distal section is also the bounding section (prisms; fin_ray's is
defined as its bounding section; the dxl_joint fork is wider than the housing and as high), and
for all four the proximal height equals it too (fin_ray's base block is `base_mm` high, the
dxl_joint housing `Z_h`). One helper now gives it: `effective.built_section_mm(kind, p, reg)`,
the template's `distal_section(p)` where it has one, else `section_mm(p)`; `tip_section_mm` calls
it (same values as at d19a67c).

| Reader | Where | Means | Status |
|---|---|---|---|
| Tip context | `effective.tip_section_mm` (compiler, validator `brick_contexts`, `rules._tip_section`, readiness strip ports, MJCF tip, render) | distal section of the last segment | aligned at 91dffce; now through `built_section_mm` (refactor, no value changes) |
| MJCF segment box | `build_mjcf.seg_dims`: geom size, the box mass (bench.yaml `body_mass: box`), tendon moment arms H/2 - offset, the bench cylinder's offset (`bench.segment_model` reads H/2 from the geom) | bounding section | **aligned**: `built_section_mm`. fin_ray 20 to 18 mm wide; dxl_joint 15 x 15 to the fork envelope (then max with the servo body, as before); log_spiral held at 6 mm (only designs the validator rejects) |
| fin_ray stiffness law | `calibration.segment_stiffness`, `w` | the ray's width (bounding) | **aligned**: the template's 18 mm (was 20, "the bench fin width, build_mjcf" in the params.yaml comment); factor 1.0 `default-law` unchanged; stiffness x 0.9 |
| Render | `scripts/assembled_render.resolve` | segment bounding section; root as compiled | **aligned**: `built_section_mm`, root `finger_context["seg_h"]`. It raised `TypeError` on every flexure, fin_ray or dxl_joint finger (`float(None)`) |
| Root height and palm pocket | `effective.finger_context["seg_h"]` (root `seg_height_mm`, `hub_context.root_depth_mm`), `readiness` route arm (`h0`), `rules.derive` palm depth | proximal height of segment 0 | **not changed**: proximal, not distal (the numbers coincide for these families); a first flexure gives 20 (built 16 for the default), a first dxl_joint 20 (built 38.9), fin_ray and log_spiral are right. What-if below: it changes the blind stream |
| Validator section | `validate.segment_section_mm`: mass estimate, build volume, b2 width, `b3_predicted` | bounding section from parameters | **not changed**: fin_ray reads base x base, dxl_joint the servo body, log_spiral `start_mm` for every index. What-if below: it changes b2 |
| log_spiral law | `calibration.segment_stiffness`, `section_mm(p)[1]` | built section | not changed: it differs from the built section only below 6 mm, where the validator rejects the design |
| Bench | `bench.py` | none of its own | segments read the MJCF geom; tips bench on vertebra; `_standin_pieces` is pad_miura only |

### What-if on the seed-1001 blind stream (measured, not applied)

`sampler.sample_blind(2000, 1001)` and b2 under each candidate, monkeypatched in a scratch script;
"base" reproduces the pinned edges 4.82, 5.94, 7.42, 9.64.

| Candidate | design_ids changed | b2 values changed | b2 bin changed (pinned edges) | Occupancy under pinned edges | Quantile edges |
|---|---|---|---|---|---|
| base (this branch) | 0 | 0 | 0 | 402, 399, 399, 399, 401 | 4.82, 5.94, 7.42, 9.64 |
| validator section = built (fin_ray W x B, dxl_joint fork; log_spiral as passed, no index) | 0 | 609 | 275 | 277, 400, 488, 416, 419 | 5.22, 6.24, 7.61, 9.77 |
| b2 width only, `built_section_mm` over `segment_params` (with the log_spiral index) | 0 | 1,079 | 596 | 171, 370, 520, 485, 454 | 5.57, 6.66, 7.92, 9.97 |
| root height = built (flexure, dxl_joint first segment) | 81 (first at draw 7) | 0 on the shared draws | 0 | 402, 399, 399, 399, 401 | 4.82, 5.94, 7.42, 9.64 |

The applied changes (MJCF box, fin_ray law, render) do not enter the sampler or the validator:
the blind stream and its b2 values are unchanged, and the pinned tests in
`tests/search/test_descriptors.py` pass. Recommendation, for the orchestrator and the
experiment-registrar before `prereg-v1`: b2's "widest distal section" should read the built
section (the third row; the validator row is a partial fix because the validator passes no
log_spiral index), with a re-pin of the b2 edges by `scripts/b2_rebin.py` in the same change; the
validator's mass and build-volume estimate can take the same helper then. The root height is a
cad-engineer change (root template context and palm pocket, 81 hub draws change).

### Identity

`compile_design` before (d19a67c) and after (this branch), sha256 of every STL, over the 9
`tests/fixtures/*.json` and the 80 b3-probe designs (`experiments/archive/b3-probe-designs-2026-10-19.json`
and `-21.json`, 40 each; the -21 file alone holds 40): 2,860 of 2,860 STLs identical (89 designs).
No design_id changes.

MJCF (`build_mjcf` at the defaults, every geom size and position, body mass, joint stiffness,
body position, tendon length): 8 of the 9 fixtures identical. `blind_long_return_strip.json`
changes on its 11 fin_ray segment bodies only: box width 20 to 18 mm, body mass -7.2 % (1.877 to
1.742 g on `f0_seg0`), joint stiffness x 0.9 (40.78 to 36.70 N mm/rad on `f0_j0`). Bench models
at the defaults: fin_ray segments 20 to 18 mm wide, 2.080 to 1.933 g, 3.744 to 3.370 N mm/rad;
dxl_joint XL330 axial box 26 x 20 to 38.9 x 37 mm (H x W), 21.47 to 27.60 g per segment (servo
plus the 0.15 frame fraction of the box), cylinder 29.0 to 35.45 mm off the axis; XM430 offset
(pitch 55) 34 x 28.5 to 51.4 x 56.2 mm, 92.15 to 112.27 g, cylinder 33.0 to 41.7 mm; flexure
identical.

## Tests

`tests/mjcf/test_segment_section.py` (15): `seg_dims`, `built_section_mm` and `distal_section`
agree for flexure (16, 9.45), fin_ray (base 25, 40), log_spiral (index 0, held 6 mm) and
dxl_joint (XL330 axial, XM430 offset); vertebra, rolling_contact and jamming_string keep
`section_mm`; the built parts' bounding box equals `built_section_mm` for flexure, fin_ray and
dxl_joint (axial, offset); the fin_ray law reads 18 mm; the dxl_joint bench box and cylinder
follow the fork. No test pinned fin_ray or dxl_joint elites.

## Open points

1. b2 and the validator section (section 2 what-if): a registrar decision with a re-pin, before
   `prereg-v1`.
2. Root height for a first flexure (20 against 16 mm) and a first dxl_joint (20 against 38.9 mm):
   cad-engineer, with the blind-stream change of section 2.
3. The flexure archive (stale since 20a2ce5; the re-run is identical across today's commits) and,
   by the same mass-model entry, jamming_string, log_spiral and rolling_contact (re-scored then,
   cells kept, not re-run): re-run with the coupon regeneration after question 27, so the tranche-1
   flexure coupons and the archives agree. Not done here because it moves tranche-1 coupons
   (flexure_e2 goes from a PLA elite at (4,0) to a TPU elite at (2,0)).
4. The MJCF still lays a fin_ray out as six bodies of `pitch_mm` (the bench's six-segment finger),
   while the CAD ray is one solid of `length_mm` (Research Plan, "the MJCF sizes fin_ray by
   `pitch_mm`"); not a section reader, unchanged.
5. bench.yaml `body_mass: box` gives a dxl_joint body the servo mass plus 0.15 of the box; with
   the fork envelope that frame estimate is 6.1 g heavier per XL330 segment. The `compiled` mode
   (proposed for the 6002 re-run) replaces it with the housing and fork masses.

Figure: `docs/decisions/fig/2026-10-26-finray-dxl-archive-rerun.png`, before and after heat maps
of fin_ray and dxl_joint with the calibration elites ringed. Sources:
`experiments/bricks/{fin_ray,dxl_joint}/elites.yaml` at d19a67c and on this branch.
