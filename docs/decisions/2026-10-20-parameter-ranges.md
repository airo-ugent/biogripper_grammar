# 2026-10-20: parameter ranges and couplings for buildable blind draws

Bricks: `vertebra`, `log_spiral`, `rolling_contact`, `jamming_string`, `fin_ray`, `route`
(couplings in `rules.derive`, no YAML change); `ratchet` (geometry: crest land). The
validator's finger-length rule. Decided by the cad-engineer (Opus) on the orchestrator's dispatch
of 2026-10-20 08:00; open to change by Francis. Written by the cad-engineer, no Qwen code.

## Finding

A blind design (`sampler.blind_stream`: class, mount, `rules.derive`) passed the validators in
52 of 2000 derivations (2.60 %, seed 1001, main at f006468). The orchestrator's note said 0.1 to
0.5 % per draw; the same seed and method here gives 2.6 %; either way most draws were spent on
geometry rejections. First errors of the 1948 rejected designs: palm root pockets past the disc
(858), spool counterbores (229), log_spiral moment arm
(145), flexure pin holes (130), tpu_strip tendon in a channel under 4 mm (95), vertebra moment
arm (85), finger length (57), rolling-contact cam flats (36). Per family, the share of fingers
failing their own check: vertebra 43.1 %, rolling_contact 37.6 %; per brick drawn uniformly in
its YAML ranges: palm 62.2 %, spool 39.5 %, wrist 30.8 %. Full tables:
`experiments/archive/range-validity-2026-10-20.md` (script `scripts/range_validity.py`).

Most rejections are combinations of two or more parameters (pitch against wedge, wall and
channel; overlap against pitch; palm spacing against diameter and finger count), which no single
YAML range excludes without removing buildable designs. So: tighten a YAML range where one bound
alone is never buildable, and couple the rest in `derive`, which draws the coupled parameter
uniformly from the interval the template rule leaves given the others. The checks are unchanged.

## YAML range changes

| Brick | Parameter | Before | After | Reason |
|---|---|---|---|---|
| `flexure` | `pitch_mm` min | 4.0 | 10.0 | two blocks of 2 x PIN_EDGE (3.6 mm) for the pin holes plus the 2 mm shortest hinge = 9.2 mm; below it no hinge length gives pin holes |
| `spool` | `spool_radius_mm` min | 5.0 | 7.0 | the XL330 horn screw counterbores need 7.0 mm (bolt circle / 2 + counterbore / 2 + 0.8 mm); the XM430 needs 11.5, coupled |
| `palm` | `spacing_mm` max | 80 | 62 | two root pockets (20 x 18 mm) inside the largest 90 mm disc need spacing <= 62.1 mm; three need <= 54.6 |
| `ratchet` | `pitch_mm` min | 1.0 | 1.6 | with the 0.8 mm crest land below, a tooth keeps at least 0.8 mm of ramp |

Each YAML line carries a comment naming this entry.

## Couplings in `rules.derive`

All in `biogripper/grammar/rules.py` under "parameter couplings", each citing the template rule
it follows; quantities a template exposes are read from it (rolling-contact `need_pitch`,
spool horn pattern from `kit.servo`).

- Route: `channel_mm` by tendon kind, nylon_0_7 1 to 3 mm (the range before 2026-10-14),
  tpu_strip 4 to 5 mm (validator 2). The route is drawn before the segments; its channel feeds
  the section couplings.
- Vertebra: pitch floor 2 tan(wedge / 2) (wall + channel + 0.5) + 1 mm and height floor
  wall + channel + 0.5 + 2 x 1.8 mm (flexion moment arm with the 1 mm top land and the pin
  spine at the 0.8 mm pin-wall floor); a locked finger draws width >= 4 wall + channel + 3.2 mm
  (twin 0.8 mm lock bosses beside the channel).
- log_spiral: the same floors at its fixed 60 degree wedge and 1.2 mm wall; `ratio` and
  `start_mm` drawn so the distal section `start * ratio ** (n - 1)` keeps the height floor and
  6 mm (fewer segments where no ratio can).
- Flexure: pitch floor 9.4 mm; `hinge_len_mm` drawn up to the shortest pitch less 4 x PIN_EDGE;
  width >= 1.2 + channel + hinge_mm (channel clears the hinge).
- rolling_contact: pitch floor the template's `need_pitch` (cam flats clear the band pockets);
  width >= channel + 10 mm (four 1.2 mm bands beside the channel gap).
- Spool: radius >= the servo's counterbore floor (XL330 7.0, XM430 11.5 mm).
- Palm: drawn after the fingers; diameter and spacing so the root pockets stay in the disc with
  the roots the compiler passes (first segment height, at least the 20 x 18 mm defaults the
  validator checks with), and on iso50 or rm49 spacing >= 95 mm - 1.2 x the shortest finger
  (opening estimate).
- Segment count and pitches: the count is drawn from those the pitch range can stretch to the
  target length, the pitches are solved with the clipping in place (before, clipped proximal
  pitches left a finger at 55 mm against a 65 mm target), and a raised pitch floor lowers the
  count. `fin_ray` takes 1 or 2 rays of `length_mm` = target / n (a ray is a whole finger; four
  to eleven rays exceeded the bed); `jamming_string` takes 1 to 3 segments with the bead count
  that reaches the target in the pitch range.
- Part budget: a chain takes at most (60 - 7) / k - 6 printed parts (k fingers; mount, palm and
  the largest wrist off the top, root, tip, strip, spool and loop sheet per finger), so bead
  strings and rolling-contact modules stay within validator 4; TPU collars are dropped when the
  budget has no room for them.

Effect on the marginals: coupled parameters are no longer uniform over their YAML range but over
the buildable part of it given the others (vertebra height, flexure hinge length, palm diameter
and spacing, route channel, log_spiral ratio and start). The blind arm thus
samples the buildable space uniformly per parameter as far as the rules allow, which is what the
spec's blind baseline needs. Mutation (`_mutate_param`) still perturbs one shared parameter in
its YAML range and may break a coupling; the validators filter those, and the tightened YAML
ranges remove the never-buildable ones.

## Finger length rule

`validate.finger_length_mm` summed `pitch_mm`, so an eight-bead `jamming_string` segment counted
9 mm instead of 72 mm and a fin_ray its pitch instead of its `length_mm`. It now sums
`chain_lengths_mm` (the template's `chain_length` where it has one, as the compiler lays the
chain out and as the bed-length rule already did). TCP offset, opening and the return strip's
mass estimate follow.

## Ratchet crest land (geometry change)

The ratchet strip failed DfM at 0.28 mm minimum thickness (5th percentile, `critics.dfm`) at the
default 2 mm pitch in every material (0.8 mm floor). A range change cannot fix it: the saw-tooth
crest is sharp at every pitch, and the measured value only clears 0.8 mm at pitches of 5 mm and
more (2.5 mm teeth, 2.5 times the default lock increment) because the sharp crest then covers a
smaller share of the surface. So the template changed (`biogripper/compiler/cad/locks.py`):
each tooth keeps a flat crest `TIP_LAND_MM` = 0.8 mm behind its vertical face, and the pawl tooth
is the complement of the gap between two teeth (base pitch - land) so it still seats. Measured
minimum thickness after: strip 1.07 to 1.56 mm, pawl 0.81 to 1.2 mm over pitch 1.6 to 3.0, 6 to
24 teeth, both releases. Bounding boxes unchanged. No ratchet coupon has been printed
(`hardware/prints/` has none), so nothing is reprinted.

## Result

Same seed and method, this branch: 2000 of 2000 blind derivations valid (100.0 %). Own-check
failure per segment family: fin_ray 0.2 %, all others 0.0 %; design validity per family 99.5
to 100 %. Non-segment bricks as derived: palm, spool, wrist, wrist_buckle_ring, finger_root,
tips, return strip 0.0 % failing; drawn uniformly in the new YAML ranges (the mutation
operator's view): palm 46.2 %, wrist 30.8 %, spool 26.5 %, wrist_buckle_ring 0.2 % failing.

Tests: `tests/grammar/test_couplings.py` (every coupled chain, route, spool, wrist and palm
passes its template check; blind derivations at least 80 % valid; the effective-length rule),
`tests/cad/test_ratchet_land.py` (ratchet parts at or above the 0.8 mm wall; strip box).

## Open

- The validator checks the palm with the template's default roots (20 x 18 mm) and no
  `spool_count`; the compiler builds it with the real roots and the spool count but never calls
  `check()`. With those parameters `PalmCAD.check` would also flag two or three spools on the
  one XL330 bay, which most blind palms with spools have. The coupling uses the larger of the
  two roots; the spool rule is a validator change, not a range change, for the orchestrator to
  assign.

  Closed in part later on 2026-10-20 (branch `worktree-agent-af11cdba5131ae2b0`). The validator
  and the compiler now size and check every hub, root, tip and the wrist with one context
  (`effective.finger_context`, `hub_context`, `brick_contexts`): the palm gets the finger count,
  the spool count and the root footprint (deepest first segment, widest root, deepest channel).
  `compile_design` runs each emitted brick's `check()` through `validate.brick_geometry` and
  records `geometry` (failures) and `geometry_warnings` in `compile.json`; `biogripper compile`
  exits 3 on a failure (`--allow-geometry` to override). The return strip is the one brick the
  compiler checks with parameters the validator cannot know (its length and yoke come from the
  built pin layout). Spools on the one XL330 bay stay a warning in both (`SPOOL_BAY_IS_ERROR`
  in `validate.py`, False) until Task 26 settles coupler or servo hub: every blind palm carries
  one spool per finger, so as an error it would reject all 1,319 palm designs of the 2,000.
  Two new template caveats are warnings: `finger_root: raised to 12 mm` (first segment under
  12 mm) and `pad_pocket: pad grown to` (1,003 roots and 419 tips in the 2,000 would hit them).

  Effect (blind seed 1001, 2,000 draws, `range_validity.blind` order): validity 100.0 % to
  75.0 % (1,499). All 501 rejections are `palm: neighbouring root pockets overlap` (304 of 687
  three-finger palms, 197 of 632 two-finger palms): `derive` couples the disc to the roots but
  not the spacing to the root width, and the template needs spacing >= pocket width + 1 mm
  (width = max(`base_w_mm`, 17.6), 18 to 25 mm; spacing short by 0.02 to 5.98 mm, median 2.3).
  Fix for the cad-engineer in `_couple_palm`: raise `s_lo` to the widest root's
  max(`base_w_mm`, 17.6) + 1 mm + `MARGIN_MM` before the diameter is drawn (the diameter floor
  then follows; at the extremes, three 25 mm roots on 30 mm segments, it is about 70 mm, under
  the 90 mm maximum). Not a range change. Template questions for the cad-engineer, with the
  numbers: (a) the overlap test is the tangential one for two fingers too, but two pockets
  face each other radially (overlap when spacing / 2 < root depth / 2 + 0.5 mm); 85 of the
  632 two-finger palms pass the check with overlapping pockets; the test also ignores
  `angle_deg` (up to 30 degrees); (b) the bay: 632 palms carry two spools and 687 three, all
  on one 30 x 24 x 20 mm XL330 bay in a 50 mm drum; either a `spool_count`-aware palm (one bay
  per spool, a larger drum) or the P5 coupler (one servo, three tendons) as a brick.

  The recorded fixture `tests/fixtures/vertebral_3finger.json` and the first printed finger's
  design (`first_finger_cfd08e0de7ef.json`) now fail `validate` on the palm alone: 24.5 mm deep
  roots at 40 mm spacing reach r = 38.3 mm on the 74 mm disc (78 mm holds them, or spacing at
  most 37.8 mm). The finger was printed alone (`--finger 0`), which compiles without geometry
  failures; the JSON files are unchanged because the MJCF and sim tests size the palm from
  them; the validator and compiler tests use 78 mm. Tests: `tests/grammar/test_validate.py`,
  `tests/cad/test_assemble.py` (palm context, overlap, the spool rule as an error failing both
  with the same message, the CLI exit code, the first finger).
- `segment_mass_g` estimates a jamming_string segment from `pitch_mm` alone (one bead).

### Orchestrator's decisions on the palm fit (2026-10-20 08:13)

- The fixture `a460bbd39fbb` and the first finger `cfd08e0de7ef` keep their JSON and ids (the
  74 mm P5 disc with 24.5 mm roots at 40 mm spacing); the validator's "root pockets overlap" is
  a recorded finding about the P5 copy, not a reason to change a printed design's id. New
  designs must pass; the search never uses the fixture.
- The single spool bay stays a warning (`SPOOL_BAY_IS_ERROR = False`) until Task 26 settles the
  coupler or a servo hub; the cad-engineer gets the three palm questions (spacing coupling in
  `derive`, the two-finger overlap test, the bay) as one dispatch.
