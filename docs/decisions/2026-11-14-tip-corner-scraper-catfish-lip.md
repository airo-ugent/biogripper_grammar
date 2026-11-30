# 2026-11-14: `tip_corner_scraper` redrawn as a catfish-tooth lip; `wrist_cross_flexure` biology

Bricks: `tip_corner_scraper` (template `biogripper/compiler/cad/tips.py:TipCornerScraperCAD`, YAML
`grammar/bricks/tip_corner_scraper.yaml`): a new form, `form: tooth`, with a geometry change and
two new parameters; designs without `form` keep the solid wedge of 2026-10-26 byte for byte.
`wrist_cross_flexure` (`grammar/bricks/wrist_cross_flexure.yaml`): sources and `biology:` only, no
geometry change. Decided by the cad-engineer (Opus) on the orchestrator's dispatch of 2026-11-14
(part 2 of 2), carrying out Raman Talwar's decision of the same day
(`2026-11-14-bio-inspired-bricks-only.md`, `2026-11-14-bio-audit-actions.md`). Open to change by
Francis. No Qwen code. Nothing was printed; one single-part slice was run for a printability check.

## Why

Raman's direction of 2026-11-14: every mechanism brick needs a real biological source. The audit
(`2026-11-14-bio-source-audit.md`) found the corner scraper's solid symmetric wedge engineered
throughout and recommended a lip after the scraping teeth of suckermouth catfishes; the actions
entry adopted it. The batch-5 promotion (`2026-11-14-promotions-batch-05.md`) merged the two
catfish cards into the brick for this redesign.

## Task A: `wrist_cross_flexure` (bookkeeping)

- `sources`: `blk_cruciate_crossed_four_bar_finger_joint` added (the validator's source check
  passes; it is in `grammar/blocks/index.yaml`, status verified) beside
  `blk_knee_cruciate_crossed_four_bar` from the promotion.
- `biology:` "crossed cruciate ligaments of the mammalian knee (crossed four-bar, instant centre at
  the crossing); limit: the blades also carry compression, which ligaments do not; the two-axis
  stack has no knee counterpart". Header comment updated.
- No geometry change, checked: first finger v3 aa1cd0703174 with `wrist: wrist_cross_flexure` at
  its defaults (design_id eea11d56c7fa) compiled before (7256f29) and after: design_id unchanged and
  all 19 STLs byte-identical (sha256).

## Task B: what the biology gives, and what it does not

| Card | What the brick takes | Numbers on the card |
|---|---|---|
| blk_catfish_soft_dentin_bending_scraper (Geerinckx 2012, 10.1086/667532; 10.1002/jmor.10547) | a stiff distal part on a thin middle portion that bends one way, curvature concentrated in one short segment, material placed asymmetrically about the neutral axis | source: teeth bent by hand to 180 deg without breaking; 90 deg kink between proximal and middle parts; 6 to 10 canals on the posterior side. No size, force or stiffness. Hinge length 0.8 to 2.5 mm and cap fraction are the worker's proposals |
| blk_soft_epithelial_socket_per_scraper_tooth (same papers) | the reason one stiff element on a compliant mount keeps contact on an uneven surface; the later replaceable-crown variant (below) | source: one tooth row per jaw. No size or force; sleeve, pitch and tilt values are proposals |
| blk_fused_parrotfish_beak_scraping_edge (10.64898/2026.04.27.721161) | one continuous edge across the width rather than separate teeth; the round root of the neck (no notch) | qualitative FEA: a fused edge and smooth profiles lower stress concentration. No radius |
| blk_compliant_bowl_rim_inside_corner_wedge, blk_conformal_inside_corner_wedge_tip (batch 4, parked) | design hints for the corner seating, as before: the outline, the land, the nose radius, lip_mm / R | as in `2026-10-26-tip-corner-scraper.md` |

No dimension of the lip is taken from the biology: the cards carry none. The keyhole (1.6 mm)
lies inside the card's proposed hinge length; the neck range (0.8 to 2.0 mm) is the printability
floor up to five lines. The corner seating is engineered: no organism seats a convex edge in a
concave corner (audit, "Limit").

## The form chosen

The wedge's outline with a cut behind the lip: a keyhole across the width whose centre keeps
`neck_mm` of material to the dorsal face (-Z), and a 0.6 mm slit from the keyhole to the flexion
face (+Z). The lip (the crown: nose, flanks, the start of the shoulder) hangs on the neck.

- Toward -Z (dorsal) the crown bends freely: the slit opens, the neck's dorsal face takes the
  compression. This is the catfish tooth's one bending direction.
- Toward +Z the slit closes after `theta_stop_deg` and the crown bears on the body: the stop. The
  stop is engineered; the card says only that the tooth is built to bend one way.
- A press along the axis acts on the nose, which lies above the neck (z = 0 against the hinge at
  z = -1.77 mm), so it turns the crown onto its stop. In the S4 corner and on the S2 rim the lip is
  then a rigid wedge tilted by at most `theta_stop_deg`; it bends away when a load from the
  flexion side exceeds the press's moment (a grout step, a tile edge, a stroke with the contact
  face leading).

Where the keyhole goes (`neck_geometry`): its distal edge at s_b, the end of the lip (the
junction J of the 2026-10-26 entry); it moves proximally in 0.05 mm steps until the slit closes
within `NECK_STOP_MAX_DEG` = 10 deg, and it must stay 0.8 mm distal of the pin block and of the
tendon channel's blind end. If it cannot, `check()` fails the combination.

`profile()` is unchanged: the outline of the unbent lip with keyhole and slit filled, which is
the wedge's outline. The MJCF meshes and the tips bench read it and build as before.

### Geometry at the defaults (18 x 16 x 10 mm, 40 deg, 1.2 mm lip, 0.6 mm nose, 1.2 mm neck)

| Quantity | Value |
|---|---|
| keyhole centre | 5.52 mm behind the edge, 0.48 mm dorsal of the axis (x = 3.48, z = -0.48) |
| crown (edge to keyhole) | 4.72 mm (= s_b, the old lip) |
| neck | 1.2 mm thick, 1.6 mm long (the keyhole), hinge at x = 4.04, z = -1.77 |
| stop | the 0.6 mm slit closes at 7.8 deg toward +Z |
| nose to hinge | 4.96 mm; press moment arm 1.77 mm |
| neck stiffness, beam estimate E W t^3 / (12 x 1.6) | 37 N mm/rad in TPU 95A (26 MPa); 2,880 in PETG (2 GPa, nominal) |
| PETG neck yield (4 % strain, nominal) | about 6.1 deg; TPU 95A: 90 deg is 59 % nominal surface strain |
| body to wall, edge seated | 2.00 mm unbent (as the wedge); 1.39 mm on the stop |
| tilt tolerance (body 1.0 mm off) | 11 deg unbent; 4.0 deg on the stop (5 deg toward the stop side leaves 0.94 mm, 10 deg away 1.51) |
| volume | 2,057 mm3 against the wedge's 2,114 (57 mm3 cut) |
| slice (Bambu Studio, H2D, edge_flat) | TPU 95A 1.63 g, 22.6 min, 0.15 mm layers; PETG 1.47 g, 19.8 min, 0.2 mm |

What follows, as estimates for the coupon to check: in TPU a 5 N press holds the crown on its
stop (8.9 N mm against 37 N mm/rad x 0.136 rad = 5.0 N mm to reach it); with that press it leaves
the stop toward -Z under about 2.8 N at the nose; with no press, 10 deg toward -Z takes about
1.3 N. In PETG a 20 N press turns the crown 0.7 deg, short of the stop: the PETG lip is in effect
the rigid wedge, its neck a hinge that yields after an overload of about 6 deg.

### Materials

- TPU 95A alone: the neck bends and springs back; the edge is TPU, stiff only because the crown is
  thick (bending stiffness of a 4.6 mm crown section against the 1.2 mm neck, about 57 times). The
  hard wear edge of the tooth is not reproduced.
- PETG alone: a rigid scraper; the neck is a stop-limited hinge that yields, a fuse rather than a
  flexible tooth.
- A PETG crown on a TPU neck is the variant that matches the tooth (hard edge, soft bend). The
  repairability rule keeps soft and hard parts separate, so it would be a PETG crown pinned or
  clipped into a TPU neck and socket, the socket card's replaceable element. Worth it after the
  coupon if the TPU edge wears or rounds over; not built now, because the joint between crown and
  neck is a design of its own (a 2 mm pin across a 4 to 5 mm crown leaves 1.2 mm walls).

## What changed

| Parameter | Range | Default | Drawn | Meaning |
|---|---|---|---|---|
| `length_mm` | 12 to 30 | 18 | yes | unchanged |
| `lip_width_mm` | 8 to 25 | 16 | yes | unchanged |
| `lip_mm` | 0.8 to 3.0 | 1.2 | yes | unchanged (the crown's land) |
| `wedge_deg` | 20 to 60 | 40 | yes | unchanged (the crown's flanks) |
| `lip_radius_mm` | 0.4 to 1.5 | 0.6 | yes | unchanged (the nose) |
| `material` | tpu95a, petg | tpu95a | yes | unchanged |
| `form` | enum [tooth], no default | absent = wedge | yes | new: tooth, the lip; absent, the solid wedge of every design before 2026-11-14 |
| `neck_mm` | 0.8 to 2.0 | 1.2 | yes | new: neck thickness; the wedge ignores it |

Eight parameters, the limit. No wedge parameter had to be replaced: the crown is the wedge's lip,
so `lip_mm`, `wedge_deg` and `lip_radius_mm` keep their meaning. A tooth-row variant would have
needed a ninth (the count); see Alternatives.

Code:

- `tips.py`: constants `CORNER_FORMS`, `NECK_KEY_MM` 1.6, `NECK_SLIT_MM` 0.6, `NECK_MIN_MM` 0.8,
  `NECK_STOP_MAX_DEG` 10, `NECK_YIELD_STRAIN`; in `TipCornerScraperCAD`: `form()`,
  `neck_geometry()`, `_pose()`, `edge_seats()`, `corner_gap(..., bend_deg)`,
  `tilt_tolerance_deg(..., bend_deg)`, the new `check()` clauses and the two cuts in `build()`.
  The wedge path of `build()`, `geometry()`, `profile()` and `corner_gap()` is untouched.
- `biogripper/grammar/validate.py` (outside `compiler/cad`, needed to keep agents off the wedge):
  `LEGACY_ABSENT = {("tip_corner_scraper", "form"): "tooth"}` and `LEGACY_ERROR_AGENTS = {team,
  workers}`. A design written by the team or a Qwen worker that uses the brick without `form` fails
  with "builds the legacy shape ...; set form: tooth"; any other design (human, and the samplers'
  arms, which always write `form`) gets the same text as a warning. The per-brick bench builds its
  designs with provenance `map_elites`, so it can still re-score the wedge archive (the
  sim-engineer's `tests/sim/test_bench_corner_scraper.py` does).
- `biogripper/compiler/cad/coupons.py` `expand()`: an archive elite without `form` is skipped with
  a reason ("legacy elite ...; re-run the per-brick archive"), so the wedge elites of the 2026-10-26
  archive are no longer coupons.

### `check()` (errors unless marked)

| Problem | Message ends |
|---|---|
| neck under 0.8 mm (only outside the YAML range) | "raise neck_mm" |
| no keyhole position closes the stop within 10 deg, or none fits before the pin block and channel | "no neck fits behind the lip (...); raise length_mm or lower neck_mm" |
| on its stop the crown meets a wall before the nose | "the edge does not seat; lower wedge_deg" |
| on its stop the body comes within 1.0 mm of a wall | "on its stop (x deg) the body stands ... ; raise length_mm or lower wedge_deg" |
| body within 1.0 mm unbent; nose radius reduced to fit (warning) | as for the wedge |

On the 10 mm section 44 of the 64 range corners pass; the 20 that fail all have `length_mm` 12 and
fail "no neck fits". All 32 corners at 30 mm pass on 6 (except 8 thin 60 deg lips on their stop
and the wedge's own 8 low-section failures), 10 and 20 mm sections.
`rules._couple_corner_scraper` reads `check()`, so the sampler's coupling lengthens a short lip as
it did a short wedge (test).

## Traceability: old ids keep the wedge; the search gets only the lip

Mechanism (the `pad_plain.tendon_exit` precedent, inverted): the new form must be named. A design
without `form` is a design from before 2026-11-14 and builds the solid wedge; every design, test
fixture, coupon and archive entry that uses the brick has no `form`, so all keep their geometry and
design_ids. Explicit `form: wedge` is refused by the enum, so the wedge has no new ids.

How the search gets only the lip:

| Path | Why it gets the lip |
|---|---|
| sampler (`rules.sample_params`, blind arm, MAP-Elites seeds, `retip`) | draws from the enum, which is [tooth], and writes `form: tooth` |
| mutations (`rules.mutate`) | `param` mutates segment ranges only; `retip` redraws the tip through the sampler |
| per-brick archive (`search.brick_qd.ParamSpace`) | a one-value enum is fixed: every genome decodes to `form: tooth`; `neck_mm` enters the genome |
| agent rounds and workers (`agents.swarm.library_summary`) | they see `form: {enum: [tooth]}` and no default; a design of theirs (provenance team or workers) that leaves it out fails `validate` |
| coupons | the fixed variants name `form: tooth`; the wedge elites are skipped |

The brick is still `template`, so no search draws it today; this holds from its promotion on.

Checked: before (7256f29) and after, sha256 of 158 STLs and two design_ids (a scratch script, not committed):
the fixture `tests/fixtures/corner_scraper_finger.json` (951f5850a4ff, both tips and its 15 other
parts), the four wedge coupons (two tips each) and the three archive coupons as `build_coupon` built them, the
15 elites and calibration elites of `experiments/bricks/tip_corner_scraper/elites.yaml` on the
10 mm bench section, the 96 old range corners on 6, 10 and 20 mm sections, and the Task A wrist
design: all byte-identical, design_ids unchanged. After the coupon edit the coupon ids changed (see
below); the other 147 STLs and both ids were checked again at the end, all equal. The test file pins the fixture's two
tip STLs and one archive elite.

## Affected designs and coupons

- Designs: none changes id. The new example design is **f4f2785dc162**
  (`tests/cad/data/corner_scraper_lip_f4f2785dc162.json`, provenance human, round 0, parent
  951f5850a4ff): the coupon carrier with `form: tooth` on both tips, TPU on finger 0 and PETG on
  finger 1. Against its parent only `f0_tip` and `f1_tip` differ. `validate`: the single error
  "tip_corner_scraper has status template"; `compile`: 17 parts, 26.7 g, no geometry message;
  `mjcf --scene ur5e`: nq 26, nu 7.
- Coupons (`hardware/calibration/coupons.yaml` `coupons.tip_corner_scraper`): the four wedge
  variants (`csc_tpu_default`, `csc_tpu_sharp`, `csc_tpu_blunt`, `csc_petg_default`, never
  printed) are withdrawn and their ids not reused. New: `csl_tpu_default`, `csl_tpu_neck08`,
  `csl_tpu_neck20` (held out), `csl_petg_default` (tranche 3), and `csc_ref_pad_plain` unchanged.
  All four pass `check()` on the carrier's 10 mm section (stop 7.8, 7.5, 8.7, 7.8 deg; body on the
  stop 1.39, 1.41, 1.31, 1.39 mm). New measurement `neck_bend` (stiffness both ways, stop angle,
  ten overload bends) and an `on_stop` column in the wipe log. `tip_corner_scraper_e1` to `e3`
  (wedge elites) are skipped until the archive is re-run.
- Coupon-plate tables: the brick's rows of `hardware/calibration/coupon-plates/manifest.yaml`
  (coupons and skipped) and of `README.md` (per-coupon table) are edited by hand to match
  `expand()`. Not edited, because they mix bricks and the part-1 branch edits the same lines: the
  tranche summary rows of the README and the plate lists of `approval-requests-later.md`. They are
  stale for this brick until the next `uv run biogripper coupons build --slice` and `coupons
  tables` / `coupons requests`, which the retirements of part 1 need anyway; no plate was sliced.
- Per-brick archive `experiments/bricks/tip_corner_scraper/`: stale (wedge genomes, five-dimensional;
  the lip's is six with `form` fixed). It stays as the wedge's record; re-run is the sim-engineer's.

## What the sim needs (sim-engineer; `compiler/mjcf` and `sim` not touched here)

Nothing breaks: `corner_tip` and the tips bench read `profile()`, `geometry()` and `_h()`, which
return the wedge's outline for the lip too (test `test_profile_is_the_wedge_outline`; the MJCF of
f4f2785dc162 builds). The lip is then simulated as a rigid wedge, which is its pressed state minus
the stop rotation. For the bending neck:

1. Split `f{i}_tip_lip_geom` into a child body at the hinge `neck_geometry(p)["hinge"]` (CAD x, z;
   the crown is everything distal of `x_k`), on a hinge joint along y.
2. Stiffness `k_nmm_per_rad` (beam estimate, 37 N mm/rad at the TPU defaults) until the coupon
   gives one; a one-way range: `[-large, +theta_stop_deg]` with +Z the stop side (MuJoCo `range`
   with `limited`, the stop as the limit; or a stiff spring beyond `theta_stop_deg`). PETG: the
   same with its stiffness (in effect locked).
3. The mass split between crown and body by profile area as now.
4. Calibration: `coupons.yaml` `neck_bend`: the free-side moment-angle slope gives k; the slit's
   closing angle gives the stop; the overload bends say whether the TPU neck keeps its zero.
   A params.yaml key (for example `joint_stiffness_law.tip_corner_scraper.neck`) is the
   sim-engineer's to name.
5. The bench's corner ladder at +5 and +10 deg tilt toward the stop side will show body touch
   once the hinge exists (gap 0.94 mm and less on the stop at 5 deg); that is the geometry, not
   a model error.

## Alternatives rejected

- **A row of teeth across the width, each on its own neck** (closest to the tooth row and the
  socket card). Printed `edge_flat` (Y up), the gaps between teeth are horizontal slots: each
  tooth above a gap is a cantilever over air, 5 to 8 mm long, which needs support in TPU and
  sags in PETG. Turning the part to print the teeth upright puts the necks across the layers,
  where they break. A tooth count would also be a ninth parameter. The parrotfish card argues for
  the fused edge on a scraping lip; the row stays a later variant if the coupon shows the single
  edge bridging an uneven corner.
- **A symmetric neck on the axis with reliefs both sides**: no moment from the press, so the
  crown is a strut pinned at the nose and at the neck and buckles one way or the other at about
  7.5 N (37 N mm/rad over 5 mm) in TPU, inside the 20 N limit. The dorsal neck makes the press
  close the stop instead.
- **The crown drawn pre-bent dorsally by `theta_stop_deg`**, so that the pressed pose is exactly
  the aligned wedge (11 deg of tilt on the stop instead of 4). The nose moves 0.2 to 0.4 mm past
  `length_mm` (bounding-box rule) and `profile()` would have to describe two shapes for the MJCF.
  Kept as an open point for after the coupon.
- **The socket card's compliant collar** (the stiff lip in a TPU sleeve on the pin): a two-part
  brick; it is the two-material variant above.
- **A kinked tooth (the 90 deg kink of the card)**: the corner press runs along the finger's axis;
  a kinked crown would load its neck in bending at every press and lose the seat.
- **A new brick name** (`tip_catfish_lip`) with the wedge retired: needs a curator promotion
  entry, and the audit's action is a redesign of this brick.

## The analogy and where it stops

The lip is like the tooth in four respects: a thick distal part on the thinnest section, the
material of that section on one side of the axis, bending in one direction, and one stiff element
on a compliant mount that keeps contact on an uneven surface. It differs: the tooth bends by graded
mineralisation in one material, the lip by geometry (a keyhole) in one uniform material; the
tooth's edge is harder than its shaft, the TPU lip's is not; the stop and the press-closes-stop
behaviour are engineered; the tooth works in a row of many, the lip is one; the 180 deg bend
without fracture is the tooth's, not a claim for printed TPU (the overload item of the coupon
measures it); and the corner seating, the wedge outline and the shoulder are engineered.

## Checks

- 158 legacy STLs byte-identical and design_ids unchanged (above).
- `tests/cad/test_tip_corner_scraper_lip.py` (new, 92 cases): the fixture's tips and an archive
  elite against pinned sha256; the wedge ignores `neck_mm`; the lip at the defaults (keyhole,
  crown, stop, stiffness, corner gaps, tilt); one valid watertight body of the driving size for
  five parameter sets and the volume cut; keyhole, slit and neck probed in the part across the
  width; neck thickness against the parameter; `profile()` the wedge's outline and `corner_meshes`
  building; the 64 range corners on the 10 mm section (check, gaps, seat, stop) and 8 builds; the
  `check()` messages (neck under the minimum, no room, body on the stop, edge not seating via a
  patched slit, radius warning); unknown form refused; YAML (enum, ranges, at most 8 parameters,
  source order, biology); sampler and genome; the coupling; the workers' library summary; the
  validator's provenance rule; f4f2785dc162 through validate, compile, MJCF and its difference
  from the parent.
- `tests/cad/test_tip_corner_scraper.py` (updated, the wedge): YAML test renamed and reworded
  (sources now end with the two engineering cards; the wedge by absence of `form`); `RANGES`
  leaves out `neck_mm` (still 2^5 corners); the coupon test expects the `csl_*` ids and the
  skipped elites.
- Printability: the two tips of f4f2785dc162 sliced alone through `biogripper.compiler.slice`
  (H2D profiles of `hardware/print-profiles/materials.yaml`); a mid-height layer of each G-code
  drawn: slit and keyhole stay open between perimeters, the neck is perimeters only. Nothing was
  sent to a printer.

## Figures

- `docs/decisions/fig/2026-11-14-tip-corner-scraper-lip-compare.png`: wedge and lip at the
  defaults, same scale, mid-plane profile and 3/4 view.
- `docs/decisions/fig/2026-11-14-tip-corner-scraper-lip-corner.png`: the lip seated in a 90 deg
  corner, mid-plane section: unloaded (body 2.00 mm off the walls), on its stop (geometry, 1.39 mm),
  and bent 20 deg dorsally (drawn, not simulated, 0.23 mm: the bent crown's shoulder nears the
  flexion-side wall, which the press prevents in the corner). Cloth not drawn.
- Script: `scripts/tip_corner_scraper_lip_figs.py`.

## Open points

- The coupon: does the 0.6 mm slit print open in TPU over 16 mm (inspection item), is the stop at
  7.8 deg, does the neck keep its zero after the overload bends.
- Tilt on the stop is 4 deg against the wedge's 11: the pre-bent crown (Alternatives) if the
  coupon shows body touch.
- The PETG-crown-on-TPU-neck two-part variant, and the catfish lip fringe of the batch-5 entry
  (`blk_catfish_lower_lip_unculi_brush_fringe`), after the coupon.
- The per-brick archive re-run and the bench hinge (sim-engineer).
- `assets/tasks/tasks.yaml` does not exist; S4 and S2 are from spec section 6.1 and
  `coupons.yaml`.

## Files

- `biogripper/compiler/cad/tips.py`, `biogripper/compiler/cad/coupons.py`,
  `biogripper/grammar/validate.py`
- `grammar/bricks/tip_corner_scraper.yaml`, `grammar/bricks/wrist_cross_flexure.yaml`
- `hardware/calibration/coupons.yaml`, `hardware/calibration/coupon-plates/manifest.yaml`,
  `hardware/calibration/coupon-plates/README.md`
- `tests/cad/test_tip_corner_scraper_lip.py`, `tests/cad/test_tip_corner_scraper.py`,
  `tests/cad/data/corner_scraper_lip_f4f2785dc162.json`
- `scripts/tip_corner_scraper_lip_figs.py`, `docs/decisions/fig/2026-11-14-tip-corner-scraper-lip-*.png`
