# 2026-11-17: `tip_corner_scraper` `form: tooth_prebent`, the lip drawn pre-bent

Brick: `tip_corner_scraper` (template `biogripper/compiler/cad/tips.py:TipCornerScraperCAD`, YAML
`grammar/bricks/tip_corner_scraper.yaml`). Geometry change: a new value of the `form` enum. Decided
by the orchestrator on 2026-11-16 (Raman Talwar was asked on Slack at 09:26 with a default of
2026-11-17 12:00 and did not object); carried out by the cad-engineer (Opus). It implements row 2
of the "Geometry" table of `2026-11-16-scraper-lip-tilt-wall-contact.md`, the alternative the
2026-11-14 entry had rejected for later. Open to change by Francis. No Qwen. CPU MuJoCo only.
Nothing printed or sliced.

## Why

The 5 N press puts every TPU lip on its stop, and the stop turns the crown toward the stop-side
wall. At the +10 deg rung of the corner ladder that takes the default lip from 1.21 mm (the wedge,
or the lip locked at 0) to 0.44 mm, under the 1.0 mm floor (2026-11-16 entry, "Measurements").
The 2026-11-14 entry rejected the pre-bent crown because the nose passes `length_mm` and
`profile()` would have to describe two poses. Both costs are handled below.

## What changed

**Parameter: `form: tooth_prebent`**, a second value of the existing `form` enum, not a new
parameter. The brick already has eight parameters, the limit of the promotion rules
(`2026-10-14-promotions-batch-01.md` rule 3; `tests/cad/test_tip_corner_scraper_lip.py` and
`test_merge_variants*.py` assert it). The convention stays as for `form`:

| `form` | Builds | Who has it |
|---|---|---|
| absent | the solid wedge of 2026-10-26, byte for byte | every design before 2026-11-14 |
| `tooth` | the catfish-tooth lip of 2026-11-14, byte for byte | `csl_*` coupons, archive of 2026-11-16, f4f2785dc162 |
| `tooth_prebent` | the same keyhole, neck and slit; the crown drawn turned dorsally | new designs only |

No existing design, coupon or archive entry names `tooth_prebent`, so none changes geometry or
design_id. Checked by sha256 against main b0dd39f, pinned in
`tests/cad/test_tip_corner_scraper_prebend.py`: the STLs of the default wedge, the default tooth,
`csl_tpu_neck08`, `csl_tpu_neck20`, `csl_petg_default` and elite e3 as a tooth, and the corner-run
MJCF (`bench.corner_model` at +10 deg, `mj_saveLastXML`) of the wedge, the tooth and e3. The
existing pins (fixture 951f5850a4ff, wedge elite, MJCF `LEGACY_SHA`) also still pass.

**Geometry** (`neck_geometry`, `_rest_outline`, `split_regions`, `rest_extents`, `turn`,
`prebend_deg`):

- The keyhole search is the tooth's, so keyhole, neck, hinge and stiffness are identical.
- The crown is everything distal of the body's slit face x_k - 0.3 mm (from the top down to the
  keyhole centre K) and of the neck's mid-line K, hinge, foot F. It is drawn turned by
  -`prebend_deg` about the hinge (the edge toward -Z, dorsal), fused to the body. A triangle
  hinge-K-turned K fills the sliver the turn opens on the keyhole side of the neck; on the
  dorsal side the turned crown overlaps the body and the fusion takes the union.
- `prebend_deg` is the angle that brings the body's slit corner B = (x_k - 0.3, h(s_k + 0.3)),
  turned with the crown, onto the crown's slit face x_k + 0.3. So the slit is drawn 0.6 mm wide
  with parallel faces, the same as the tooth's, and pressing the crown by `prebend_deg` closes it
  at B and puts every crown point back on the wedge outline. `theta_stop_deg` (the rotation from
  the as-drawn pose to the stop) equals `prebend_deg`.
- It is 0 to 1.4 deg less than the tooth's stop angle over the range corners (kept as `theta_slit_deg`). The tooth's
  stop is where the crown's corner at h(s_k - 0.3) reaches the body; the pre-bent stop is where
  the crown face reaches B, which stands higher on the shoulder: 7.02 deg against 7.81 at the
  defaults, 4.07 against 4.30 for e3. "Pre-bent by its stop angle" in the dispatch is therefore
  `prebend_deg`, not the tooth's 7.81.

**Two poses, one outline.** `profile()` is unchanged and remains the wedge outline. For
`tooth_prebent` that is the pressed pose. Every neck angle (`_pose`, `corner_gap`, `edge_seats`,
`tilt_tolerance_deg`, the MJCF hinge, the bench) counts from the as-drawn pose: 0 is the part as
printed and `theta_stop_deg` is the wedge outline. `_pose` subtracts `prebend_deg` before it turns
the crown. Because the tooth's `prebend_deg` is 0.0, the tooth's numbers are unchanged, and
`corner_gap(p, tilt, theta_stop_deg)` of the pre-bent lip equals the wedge's `corner_gap` exactly
(test).

**`check()` for `tooth_prebent`** (errors):

| Pose | Rule |
|---|---|
| pressed (wedge outline) | body within 1.0 mm of a wall with the edge seated: the wedge's message |
| as drawn (no press or a light one) | the edge must seat; the body must stay 1.0 mm off ("as drawn (crown pre-bent x deg) ...") |
| material | `petg` fails: "form tooth_prebent needs material tpu95a ...; use form tooth" |
| neck | as the tooth (minimum, fit) |

Across the 64 YAML range corners on 6, 10 and 20 mm sections, the pre-bent lip passes exactly
where the tooth passes: 16, 44 and 32 corners. `prebend_deg` is 2.9 to 8.7 deg.

**Bounding box.** As drawn, the nose stands 0.08 to 0.35 mm past `length_mm` over the range
corners (0.21 mm at the defaults, 0.32 mm for e3). Where the crown reaches the full section, its
dorsal face can pass -height_mm / 2 by up to 0.05 mm, and the crown's slit corner (B turned
with the crown) can pass +height_mm / 2 by up to 0.16 mm. `rest_extents(p)` reports all three, and the tests check the
built box against `length_mm` + `nose_overshoot_mm` (not the 0.3 mm rule of
`tests/cad/test_templates.py`, which does not run on this `template`-status brick). The proximal
face, the pin hole and the section interface are unchanged. The nose sits at its nominal position
only when pressed. When the brick reaches `available`, `expected()` in `test_templates.py` needs
the same allowance for `tooth_prebent`, or the defaults (no `form`) are the case it tests.

**Other code**

- `biogripper/compiler/mjcf/build_mjcf.py`: `corner_tooth_meshes` turns the lip and band
  polygons by -`prebend_deg` (joint zero = as drawn), and the site `f{i}_tip` sits on the turned
  edge. The joint range [-90, theta_stop_deg] and the stiffness are unchanged.
- `biogripper/sim/bench.py` `corner_model`: the crown's cloth strips (position, normal, tangent)
  are turned the same way.
- The plane and textured runs read `_h` (the pressed outline) and are unchanged. Their cells are
  the pin block's flat, 4 mm or more away from the crown, which turns by at most 0.7 mm at the
  nose.
- `biogripper/grammar/rules.py` `_couple_corner_scraper`: a sampled `tooth_prebent` in PETG
  becomes `form: tooth` before the length coupling.

## Validator and PETG: what was chosen

- **No new validator rule.** The validator does not require or warn on `tooth_prebent` for team
  or worker TPU designs. Both forms are in the enum, and the archive decides between them. The
  pre-bend rests on one simulated number (the press closing the stop), and the unbent tooth is
  what the `csl_*` coupons will measure. Warning agents toward an unprinted form would come before
  the evidence. `LEGACY_ABSENT` is unchanged (`form` must be set by team and workers). Tested.
- **PETG is refused (check() error).** The bench measures PETG necks at 0.1 to 1.5 deg under
  the press, so a pre-bent PETG crown would stay at about -`prebend_deg`, a rigid wedge tilted
  dorsally by 4 to 9 deg. That shape gains at the +10 deg rung and loses on the - side, which the
  one-sided ladder does not test (the 2026-11-16 entry's "signed ladder" open point). Allowing it
  would hand the search a shape that games the ladder. The sampler coupling repairs a sampled
  PETG pre-bend to `tooth`. The per-brick genome (below) does not pass through the coupling, so
  those genomes are rejected as invalid.

## Results (corner run, bench v9 settings as committed: 5 N, 2 cloth layers)

`experiments/calibration/tip-corner-scraper-prebend/probe.csv` (script
`scripts/tip_corner_scraper_prebend.py probe`, 30 runs, 3 s on 16 processes). Each cell is the
least body gap over the scored steps in mm, with the mean neck angle in deg for the lips.

| Design | form | stop (deg) | 0 deg | +5 deg | +10 deg | -10 deg | corner term mean of 0/5/10 |
|---|---|---|---|---|---|---|---|
| csl_tpu_default (40 deg, neck 1.2) | tooth | 7.81 | 1.38 / 7.84 | 0.93 / 7.84 | 0.44 / 7.84 | 1.51 | 0.076 |
| | tooth_prebent | 7.02 | **2.00** / 7.05 | **1.61** / 7.06 | **1.21** / 7.06 | 1.21 | 0.207 |
| | wedge | - | 2.00 | 1.61 | 1.21 | 1.21 | 0.212 |
| e3 [3,1] (TPU, 51 deg, neck 1.185) | tooth | 4.30 | 1.56 / 4.35 | 1.05 / 4.35 | 0.46 / 4.35 | 1.09 | 0.199 |
| | tooth_prebent | 4.07 | **1.99** / 4.11 | **1.49** / 4.11 | **0.98** / 4.11 | 0.98 | 0.183 |
| | wedge | - | 2.00 | 1.50 | 0.98 | 0.98 | 0.191 |

- In every pre-bent run the neck sits on its stop in every scored step (`neck_on_stop_fraction`
  1.0). The run's gap equals `corner_gap(p, tilt, measured neck angle)` within 0.001 mm and the
  wedge's within 0.006 mm.
- The default lip goes from 0.44 to 1.21 mm at +10 deg, the target. Its mean corner term rises
  from 0.076 to 0.207 (wedge 0.212).
- e3 now has the wedge's gaps. That is still 0.98 mm at +10 deg, so the 10 deg rung stays at
  zero: a 51 deg wedge touches as a wedge (finding 1 of the 2026-11-16 entry). Its mean corner
  term drops slightly (0.199 to 0.183), because on the stop the tooth leaned its crown toward the
  +5 deg wall and covered more there. The pre-bend restores the wedge's tilt tolerance (11 deg at
  the defaults, against 4.0 on the stop); it does not fix wide wedges.
- As drawn, with no press, the pre-bent default lip's CAD gaps are 1.45, 1.84 and 1.75 mm at 0,
  +5 and +10 deg, and 1.01 and 0.52 mm at -5 and -10 deg. A press too light to close the stop
  leaves the dorsal side short at negative tilt, the mirror of the tooth's problem. At 5 N the
  bench closes the stop for both designs. To reach the stop, the axial press times the nose's
  moment arm about the hinge must exceed k x `prebend_deg` = 37.4 N mm/rad x 0.123 rad = 4.6 N mm
  at the defaults. The arm grows from 1.15 mm as drawn to 1.77 mm on the stop, so the estimate is
  about 2.6 N axial, with wall friction and cloth not counted. The 5 N press of the bench and the
  trials is about twice that.

Figure: `docs/decisions/fig/2026-11-17-scraper-lip-prebend.png` (script `... fig`). Left: the
built part's mid-plane section as drawn, with the wedge outline dashed. Middle: the same part with
its crown turned back by 7.02 deg; the outline lies on the wedge's, and the slit is closed at its
top. Right: the gap against tilt from `probe.csv`. The pre-bent curves lie on the wedge's.

## Printability

- Orientation `edge_flat` (profile on the bed). The turn is in the profile plane, so every face
  is still a vertical extrusion along Y. Nothing new overhangs, and no support is needed.
- The slit is drawn 0.6 mm wide with parallel faces over its full height (test probes 0.05 mm
  inside each face at three heights), the same as the tooth. Printed edge_flat, its width is set
  by the line width (0.4 mm nozzle; 1.5 lines), not the layer height. The TPU profile prints
  0.15 mm layers (`hardware/print-profiles/materials.yaml` override), not the 0.2 mm in the
  dispatch. No TPU 95A slit minimum has been measured yet. The 2026-11-14 entry's working figure
  is that TPU closes a 0.4 mm gap. The clearance bars of `2026-10-20-calibration-coupons.md`
  measure holes, not slits. The `csl_tpu_default` inspection ("a 0.5 mm shim passes from end to
  end") will be the first measurement, and it applies to both forms.
- The neck thins by (r_k + t/2)(1 - cos `prebend_deg`): 0.011 mm at the defaults, under 1 %
  (stiffness about 3 % lower). The dorsal face carries a 7 deg kink at the neck.
- Volume 2,078 mm3 against the tooth's 2,057 (+21 mm3: the sliver at the top of the slit's crown
  face).

## What comes next

**Sim-engineer (the archive re-run; not done here):**

1. The per-brick genome changes. `form` was a fixed one-value enum and is now a two-value enum
   dimension, so `ParamSpace` has 7 dimensions, not 6. The committed archive
   (`experiments/bricks/tip_corner_scraper/`, 6-dimensional, bench v9) is stale for the YAML. Re-run
   `uv run --env-file ~/.config/biogripper/env biogripper bricks qd tip_corner_scraper --evals 2000
   --seed 6001`. Decide whether this is a bench version bump with a note in
   `experiments/bricks/bench.yaml` (not touched here) and whether a re-run at seed 6002 is due.
2. About one quarter of the genomes (PETG with `tooth_prebent`) decode to a check() error and
   are invalid, cheaply. If that is too wasteful, `ParamSpace.decode` or `bench()` could apply
   the sampler's coupling. That is the sim-engineer's call.
3. `tests/sim/test_bench_corner_scraper.py::test_committed_archive_is_the_lip_with_its_hinge`
   asserts `form == "tooth"` for every elite. After the re-run it must accept `tooth_prebent`.
4. Optional: re-run `scripts/tip_corner_scraper_tilt_contact.py probe` and `sweep` with the new
   form to replace the 2026-11-16 sweep's TPU rows.
5. The plane and textured runs keep the pressed outline (above). Check that this is acceptable.

**Coupons (orchestrator and cad-engineer; not done here):** the four `csl_*` coupons keep
`form: tooth` and their ids, so nothing already sliced changes, and tranche 1 is not touched. If
the pre-bent lip is to be printed, the proposal is one new variant
`csl_tpu_prebent: {form: tooth_prebent}` at the defaults in
`hardware/calibration/coupons.yaml` `coupons.tip_corner_scraper` (tranche 3, beside
`csl_tpu_default`, so the two forms are measured on the same plate). Then run
`uv run biogripper coupons build --slice`, `coupons tables` and `coupons requests` for tranche 3,
with new inspection items: the as-printed crown angle (target 7.0 deg dorsal), the nose 0.21 mm
past 18.0 mm, and the slit closing at 7.0 deg under the stop-side load of `neck_bend`. Any new
archive elites become `tip_corner_scraper_e*` coupons after the re-run.

## Open points

- Does a 0.6 mm slit print open in TPU over 16 mm? This is the same question as for the tooth.
- The press that closes the stop on the real coupon. The bench closes it at 5 N; the estimate
  says about 3 to 4 N. A lighter press leaves the - side short (0.52 mm at -10 deg as drawn).
- The PETG crown on a TPU neck (2026-11-14) would combine the pre-bend with a hard edge. Not
  built.
- The sign of the S4 pose error is still unknown (2026-11-16, prereg question). The pre-bent
  lip is symmetric when pressed, so it no longer depends on that sign.

## Checks

- `tests/cad/test_tip_corner_scraper_prebend.py` (new): legacy STL and corner-run MJCF sha256
  against main for the wedge, the tooth, three `csl_*` tips and e3; geometry at the defaults (same
  keyhole and hinge, `prebend_deg` 7.02, B lands on the crown face); the pressed pose equals the
  wedge's gaps exactly at five tilts and its lip points are the wedge's; the gap restored (1.21 mm
  at +10 deg, tilt tolerance 11 deg); the built part is the as-drawn pose (crown points turned,
  slit 0.6 mm, keyhole, bounding box from `rest_extents`, watertight, one body); volume; the 64
  range corners with the tooth's verdict; builds at 4 corners; PETG refused and repaired by the
  coupling; the validator accepts the form with no new rule and fails it in PETG.
- `tests/mjcf/test_corner_scraper_prebend.py` (new): the MJCF meshes are the tooth's turned;
  at the stop, the site and the cloth strips coincide with the tooth's at 0; the corner run at 0,
  5 and 10 deg gives the wedge's gap with the neck on its stop.
- `tests/cad/test_tip_corner_scraper_lip.py`: the enum, genome and library-summary assertions
  updated for the second value.

## Files

- `biogripper/compiler/cad/tips.py`, `biogripper/compiler/mjcf/build_mjcf.py`,
  `biogripper/sim/bench.py`, `biogripper/grammar/rules.py`
- `grammar/bricks/tip_corner_scraper.yaml` (enum, header comment, printability notes)
- `tests/cad/test_tip_corner_scraper_prebend.py`, `tests/mjcf/test_corner_scraper_prebend.py`,
  `tests/cad/test_tip_corner_scraper_lip.py`
- `scripts/tip_corner_scraper_prebend.py`,
  `experiments/calibration/tip-corner-scraper-prebend/probe.csv`,
  `docs/decisions/fig/2026-11-17-scraper-lip-prebend.png`
