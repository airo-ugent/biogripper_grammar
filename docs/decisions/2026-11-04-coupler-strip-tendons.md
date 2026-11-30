# 2026-11-04: the coupler takes `tpu_strip` tendons; one tendon kind per coupler

Brick: `coupler` (template change: strip inputs on the yoke; no parameter or range change; status
stays `template`). Validator: the coupler's tendon-kind rule. Readiness: `strip_strain` on a
coupler. Decided by the cad-engineer (Opus) on the orchestrator's dispatch of 2026-11-04 (branch
`coupler-strip`), implementing item 28, option (a), of
`docs/decisions/2026-11-03-prereg-decisions-by-silence-2.md` (from the stop report
`docs/decisions/2026-10-23-coupler-in-blind-draws.md`). The mixing rule below is the
cad-engineer's call, open to change by Francis. No Qwen code. Nothing printed.

## Problem

The coupler (one servo, one spool, a floating yoke; `docs/decisions/2026-10-20-palm-fit.md`
section 3) joined only `nylon_0_7` cords: the yoke had a 1.0 to 2.0 mm hole and a knot
counterbore per input, and the validator rejected any other tendon ("takes nylon_0_7 tendons
only"). The `tpu_strip` tendon is a printed TPU 95A strap whose section follows the route's
channel, 3.3 to 4.4 x 1.5 mm in the 4 to 5 mm strip channels
(`docs/decisions/2026-10-21-strip-in-round-channel.md`). It cannot be knotted.

## The strip's yoke end and the yoke input

Same interface as the strip's end on the flat spool and the return strip's yokes: a 2 mm steel
dowel through a hole in the strip (kit rule: soft and hard parts pinned, repairable).

- **Strip end** (`actuator.strip_tab_mm`, `strip_tab`): the strip's last
  `3.0 + yoke thickness + 2.0` mm (9 mm on the default 4 mm yoke) is a tab of width
  max(w, 1.8 + 2 x 1.2) = 4.2 mm for the 3.3 to 3.9 mm strips (4.4 mm strips keep their
  width), 1.5 mm thick, with a 1.8 mm hole 3.0 mm from the end (the TPU grips the pressed 2 mm
  dowel, as in the return strip), then a 45 degree taper to the strip width. The widening
  answers the open point of the strip entry: a 3.3 mm strip left 0.65 mm each side of the
  dowel; the tab leaves 1.2 mm (three 0.4 mm lines).
- **Yoke input** (`CouplerCAD._strip_yoke`): per strip input, at the same pitch point as a
  cord's hole, a slot through the yoke, 1.9 mm radial (strip 1.5 + 2 x 0.2 play) by w_tab +
  0.4 mm tangential (4.6 mm), so the strip's width runs tangential, as it lies across the
  finger in its root (no twist between palm hole and yoke); and on the yoke's -Z face (away
  from the palm) a radial groove 6.4 x 2.1 mm, 1.0 mm deep, across the slot. Assembly: the
  strip is threaded from the root end through root, palm hole and slot, its tab pushed through
  the slot from the palm side, and a 2 x 6 mm dowel pressed through the tab's hole below the
  yoke; the pull seats the dowel in the groove, where it bears 2.0 mm each side of the slot.
  The output stays the 0.7 mm cord from the centre hole to the round drum, so the coupler's
  spool is unchanged.
- **Size**: the yoke grows to keep the 2 mm rim round the slot and groove footprints: disc
  22.97 mm (was 18.4 mm) at the defaults for three inputs, bar 10.74 mm wide (was 6.4 mm) for
  two. New check (`_strip_check`): slot and groove 0.8 mm clear of the centre hole and its
  counterbore, neighbouring footprints 0.8 mm apart (`hub.polygon_gap`), groove under the
  thickness with 1.2 mm left, a width for every strip input. `min_pitch_radius_mm` gives the
  floor: 4.7 mm for two inputs, 5.0 / 5.1 / 5.6 mm for three inputs of 3.3 / 4.4 / 6.0 mm
  strips (cords: 4.0, as before). A derive coupling must keep strip yokes above it (the
  what-if below maps [4, floor) onto [floor, 10] without a random number, as
  `_couple_strip` does for beads).
- **Loads** (E and strengths not measured): at the strip strain limit of readiness (10 %,
  2.6 MPa at the params.yaml default E of 26 MPa) the tab's net section beside the hole sees
  3.6 MPa (3.3 mm strip) to 4.4 MPa (4.4 mm) and the two shear-out planes ahead of the hole
  (2 x 2.1 x 1.5 mm) 2.0 to 2.7 MPa, an order of magnitude under TPU 95A datasheet strengths;
  the strip's strain, not the end, limits it. The dowel bears on PETG at 4.1 MPa at 37 N
  (XL330, r 7 mm, two inputs, stall).
- **Tilt**: for two inputs the yoke tilts about the tangential axis of both slots, which bends
  the strips in their thin direction at the slot mouths. For three inputs part of a tilt turns
  a strip about its own radial axis (in-plane), taken by the slot's 0.2 mm play and the free
  strip above the yoke; the coupon below measures whether the yoke still reaches
  `equalise_mm`.

What the compile records for a coupled strip (strip designs on a coupler only, so cord outputs
are unchanged): the tendon's BOM row and its `channels.json` `strip_tendons` entry get
`yoke_end` (input, tab w x t x length, taper, hole, hole from end, dowel, slot), and the BOM
gets one `coupler_strip_pin<k>` row, `steel_dowel_2x6`, per strip input
(`CouplerCAD.hardware`). The compiler and the validator give the coupler the same context,
`effective.coupler_context`: `inputs`, and for a strip coupler `input_tendons` and
`input_strip_w_mm` (each strip's width from its own route's channel).

## Balancing a strip finger against cord fingers: mixing is rejected

Statics of the floating yoke (the 2026-10-21 coupler model, `CouplerCAD.pull_n`,
`docs/decisions/2026-10-21-coupler-mjcf.md`): with its inputs on one pitch circle and free to
tilt, force and moment balance give every input the same pull, stall / (r n), whatever the
tendon. The yoke equalises lengths, not stiffnesses: under the same pull a strip stretches
F L / (E w t) and a cord F L / (E A). E w t is 128.7 to 171.6 N for the 3.3 to 4.4 mm strips
(E 26 MPa, default); E A of the 0.7 mm nylon is about 962 N (E 2.5 GPa, an ESTIMATE for nylon
6 monofilament, not in the repo). A strip stretches 5.6 to 7.5 times as far as a cord. The
difference has to come out of the yoke's tilt travel (`equalise_mm`: 4.5 mm at the default
6 mm pitch radius with three inputs, 7.5 mm at 10 mm), which is there for the fingers closing
on an object at different times. Past it the yoke pulls rigidly and the stiff cord fingers take
the load, which neither the MJCF nor the readiness row models (both assume the equal share).

Example: the readiness load per tendon on the default XL330 coupler, 0.6 x 52 N / 3 = 10.4 N,
on a 116 mm path (the three-finger fixture's strip run): 9.4 mm for a 3.3 mm strip, 1.3 mm for
the cord, 8.1 mm apart, past the 4.5 mm travel before any object is touched. Over the blind
palms (seed 1001, 1,371 palms, every palm's tendons put on one coupler for the count; path =
chain to the anchor segment + root 20 mm + palm and bay drum 30.3 mm; `--mixing` in
`scripts/coupler_blind_whatif.py`):

| Palm tendons | Palms | Stretch difference, median (p10 to p90) | Over the travel at R 6 / R 10 mm |
|---|---|---|---|
| all nylon_0_7 | 371 | 0.5 mm (0.1 to 1.1) | 0 / 0 |
| all tpu_strip | 177 | 3.4 mm (0.6 to 7.1) | 43 / 6 |
| mixed | 823 | 11.4 mm (7.7 to 16.8) | 823 / 717 |

Decision: one tendon kind per coupler. A mixed coupler exceeds the travel at the default pitch
radius in every blind palm and at the largest in 87 % of them, so it would not share the load
as modelled. Validator (`validate.py`, `COUPLER_TENDONS`): "coupler: mixes tpu_strip and
nylon_0_7 tendons; one kind per coupler ...". A strip-only coupler shares well in most palms but
not all (24 % over at R 6 mm, from strips of different widths and lengths); that is a readiness
warning to add (below), not a validator rule, while E is a default.

## Blind stream (seed 1001, 2,000 designs; `scripts/coupler_blind_whatif.py`, writes nothing)

Registry as on this branch, the coupler set `available` in memory (as in the 2026-10-23 what-if),
the derive wrapper of that entry. "strip_too": a palm's spool tendons joined on one coupler where
there are at least two of one kind, a mixed palm keeps its spools; "all_palms": every palm
coupled, the mixed ones rejected by the rule and drawn again.

| Variant | Valid / derivations | Palms | With a coupler (2 / 3 inputs) | Bay servos 1 / 2 / 3 | b2 quantile edges |
|---|---|---|---|---|---|
| baseline (no wrapper) | 2,000 / 2,000 | 1,371 | 0 | 0 / 705 / 666 | 5.57, 6.66, 7.92, 9.97 |
| (c) cords coupled (2026-10-23) | 2,000 / 2,001 | 1,329 | 583 (456 / 127) | 331 / 732 / 266 | 5.52, 6.59, 7.85, 9.82 |
| (a) strip_too | 2,000 / 2,000 | 1,321 | 524 (363 / 161) | 524 / 304 / 493 | 5.60, 6.68, 8.02, 10.19 |
| (a) all_palms | 2,000 / 4,533 (44.1 %) | 1,330 | 1,330 (675 / 655) | 1,330 / 0 / 0 | 5.61, 6.72, 8.09, 10.23 |

- The dispatch quoted 2,000 of 2,001 for option (a) from the 2026-10-23 entry; that figure was
  its option (c) (cords coupled, the reject a fin_ray rib draw), reproduced above. With strips
  coupled too and mixed palms on spools, 2,000 of 2,000 derivations validate; every strip yoke
  passes its check with the pitch floor coupling.
- all_palms: of the 2,533 rejected, 2,178 fail on the mixing rule first and 355 on the geometry
  of mixed yokes (cord counterbores and strip footprints too close at small pitch radii, no
  floor coupling for mixed yokes). One servo per gripper for every palm therefore needs a
  sampler decision: draw the tendon kind once per palm (no palm mixes strip and cord fingers),
  a search-space change for the orchestrator, not a coupling; rejection sampling as in
  all_palms would bias the stream.
- No existing design_id changes: `sample_blind(2000, 1001)` with the registry as is gives the
  same 2,000 ids on main (3b08b54, a separate worktree) and on this branch, sha256 of the ids
  5f152705dc7fefc9 (first db64dd20cd08, last 1a66839670ab). `derive` is not changed here.
- **b2 for the sim-engineer's re-pin (not re-pinned)**: b2 does not read the actuator, so the
  edges move only because the coupler draw consumes random numbers. Under strip_too the
  quantile edges are 5.60, 6.68, 8.02, 10.19 against the pinned 5.57, 6.66, 7.92, 9.97
  (`docs/decisions/2026-11-04-b2-built-section.md`); occupancy under the pinned edges 389, 404,
  383, 400, 424 (bin 5 +6 % over 400). The largest shift is the top edge, +0.22. The re-pin
  belongs with the `derive` change that draws the coupler, on the stream that change produces.

## Identity

- `tests/fixtures/*.json` (9 designs): compiled on main (3b08b54, separate worktree) and on this branch:
  286 of 286 STLs byte-identical; `channels.json` and `joints.json` identical; `compile.json`
  identical once the output root in the paths is replaced.
- The three-finger fixture with its cords on a coupler (as `tests/cad/test_coupler.py` builds
  it): `hub`, `hub_coupler_yoke` and `hub_coupler_spool` STLs byte-identical on both. A cord
  yoke goes through the old code path (`dims` without `inputs`).
- `build_mjcf` is untouched.

## The assembled three-finger palm

Design 16a9aed2c916 (`tests/cad/data/coupler_strip_3finger_16a9aed2c916.json`, provenance
human): drawn by `rules.derive` at seed 8028 (not an arm seed) as the first three-finger iso50
palm with three vertebra fingers on `tpu_strip` routes, then joined on one coupler (YAML defaults,
XL330, r 10 mm, pitch radius 6 mm). Strips 4.0 / 3.4 / 3.6 mm (channels 4.6, 4.09, 4.21 mm).
Compile: 41 parts, 10 inserts, no geometry error (two microspine reduced-to-fit warnings on
f2's tip); validator: the only error is the coupler's `template` status.

Renders (`scripts/assembled_render.py --palm`, new mode: every finger placed in its root pocket
from `PalmCAD.angles` and `dims`, the yoke 12 mm under the plate in the bay, strips as ribbons
with tabs and dowels, the output cord, the spool and an XL330 box drawn under the bay):
`docs/decisions/fig/2026-11-04-coupler-strip-tendons-iso.png`, `-under.png` (bay opening, yoke,
spool), `-yoke.png` (the yoke from below with the palm hidden: tabs in their slots, dowels in
their grooves, the output cord).

The render's checks found two palm faults that are not the coupler's and that this entry does
not fix (both are palm geometry, each needs its own entry; reported to the orchestrator):

1. **Roots against their palm holes.** The pocket and the tendon hole are laid out for the
   deepest root (`hub_context` `root_depth_mm` is the maximum), but every root is bolted
   centred in its pocket (the two inserts at the pocket centre). A shallower root's channel
   lies (rd - H) / 2 off its hole: f0 here 4.73 mm off its 4.58 mm hole, f2 1.94 mm off a
   4.20 mm hole. On the baseline blind palms: 1,021 of 1,371 (see "Open").
2. **Bay opening.** With a bay (any palm with a spool or a coupler), a tendon hole outside the
   30.6 x 24.6 mm bay opening ends in the drum's solid top under the plate; here all three
   (f0 at (3.6, 15.0) mm). The bay's size is the open Task 26 question of the palm-fit entry;
   the yoke (23.0 mm) fits the opening's 24.6 mm short side with 0.8 mm each side, but the
   strips then lean about 44 degrees from the holes to the yoke at a 12 mm drop.

## Readiness and part budget

- `strip_strain` (`readiness.py`): a strip on a coupler now gets its share of the coupler's
  stall pull, stall / (r n) on the round drum, instead of "no spool stall pull". On
  16a9aed2c916: 17.3 N per strip, strain 11.1 / 13.1 / 12.3 %, row `pending` (over 10 %, E a
  default). Cord designs: no change.
- Part budget of 16a9aed2c916 against the same design on three spools: 41 printed parts against
  42, inserts 10 and 10, validator mass 273.0 g printed and 294.0 g total against 282.0 g and
  339.0 g (one 18 g servo instead of three), plus three 2 x 6 mm dowels. The strip yoke is
  1.92 g in PETG at the defaults against 1.29 g for the cord yoke; the validator's flat 6.0 g
  for the coupler covers both. The validator's and compiler's part counts agree (test).
- Open for the sim-engineer (readiness owner): a warning row for the stretch difference across
  a strip coupler's inputs at the servo row's load against `equalise_mm`, `pending` while E is
  a default; the assembly guide has no coupler steps yet (thread the strips, tab through the
  slot, dowel; the output cord knot).

## For the sim-engineer: MJCF (not changed here)

- A strip on a coupler is today an inextensible flexor at stall / (r n) (17.33 N per tendon on
  16a9aed2c916; `strip_flexor_section` returns None for a non-spool actuator). It should carry
  the strip's elastic member in series as on a spool (`_resolve_strip_flexors`): k = E w t / L
  with w from `coupler_context(d, reg)["input_strip_w_mm"]` (or the BOM row's `section_mm`), L
  from the yoke input to the anchor, the moment arm on the drum r (round drum, the output is
  the cord), not r + t / 2.
- The equal share stays right for a strip-only coupler while the inputs' stretch differences
  stay under `equalise_mm`; a yoke body with tilt limits (open in the coupler MJCF entry)
  would show where they do not.
- The palm hole offsets above put the tendon's entry off the root channel; the MJCF routes from
  the root, so it is unaffected, but a print would rub there.
- `experiments/bricks/bench.yaml` and the archives are untouched.

## What the brick-curator needs for the promotion

The coupler stays `template`. For `available`: a promotion entry in `docs/decisions/` naming
the brick, its sources (the four cards in `grammar/bricks/coupler.yaml`; the strip input rests
on `blk_printed_tpu_flat_belt_finger_tendon` and `blk_flat_printed_tpu_strap_tendon`, already
the route's sources, which the curator may add), the template class
(`biogripper.compiler.cad.actuator:CouplerCAD`), its tests and the coupon entry, plus Francis's
and Remko's Task 26 call on the bay (the palm-fit entry's condition). For `printed_ok`: the
coupons printed, measured and logged, now five (`hardware/calibration/coupons.yaml` `coupler`:
`cp_n3_r6` held out, `cp_n3_r10`, `cp_n2_r6`, `cp_n3_r6_pla`, and `cp_n3_r6_strip`, three 3.3 mm
strips with 4.2 mm tabs; acceptance adds no tab tear-out and no pull-through at 30 N and the
strips' stretch at 10 N per input). For the search: the `derive` change that draws the coupler
(one kind per coupler; the pitch floor for strip yokes), the mutation and crossover operators'
coupling (open since 2026-10-23), then the b2 re-pin.

## Open

- The two palm faults on the baseline blind palms (seed 1001, 1,371 palms, all with a bay since
  every palm carries spool tendons; roots centred in their pockets as the inserts place them):
  1,021 palms have at least one root channel off its palm hole by more than the hole's radius
  (largest offset 13.5 mm); 649 have at least one tendon hole outside the bay opening. Neither
  depends on the coupler or the tendon kind. They need a palm entry (holes per root, or roots
  located against the pocket's inner wall; the bay with Task 26) before any palm prints.
- The 2.5 GPa nylon modulus is an estimate; the coupler coupon's stretch reading at 10 N gives
  the strip side, the tendon pull test (Task 18) the cord side.

## Tests

`tests/cad/test_coupler_strip.py` (17): strip yokes valid with their bounding boxes within 0.3
mm over five parameter sets (two and three inputs, 3.3 to 6 mm strips, 3 to 6 mm thick); slot
and groove cut where they should be and solid beside them; the tab rule (4.2 / 4.2 / 4.4 / 6.0
mm, 1.2 mm ligaments, length 9 mm) and its solid; tab through the slot, 6 mm dowel spanning it;
pitch floors 4.7 / 5.0 / 5.1 / 5.6 mm and the check messages; the cord yoke unchanged (same
dims and volume with explicit cord kinds, no hardware); dowel rows, slot ports, equal share;
`coupler_context` per route and absent strips for cords; the validator's one-kind rule;
a strip-coupled design compiles with `yoke_end` rows and dowels and counts agreeing; readiness
strain on a coupler; the render design 16a9aed2c916 validates (template status only) and
compiles 41 parts with one servo; the `cp_n3_r6_strip` coupon builds the strip yoke.
`tests/cad/test_coupler.py`: the coupon list gains `cp_n3_r6_strip`.
