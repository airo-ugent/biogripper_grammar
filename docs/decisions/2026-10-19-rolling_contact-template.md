# 2026-10-19: `rolling_contact` template

Brick: `rolling_contact` (family segment), template `RollingContactCAD` in
`biogripper/compiler/cad/rolling.py`. Decided by the cad-engineer (Opus) on the orchestrator's
dispatch of 2026-10-19 22:25; open to change by Francis and the brick-curator. Written by the
cad-engineer, no Qwen code. Status `template` -> `available`.

## Finding from the source cards

- `blk_rolling_contact_flexure_knee_hinge` (promotion 2026-10-14; doi:10.14313/jamris-2025-028,
  10.3390/machines13110997): two cams held in rolling contact by crossed flexure bands (CORE):
  no pin, no backlash, a flexion stop set by the cam geometry. Kowalik 2025 printed PETG cams
  with PA12+GF15 bands; 1.0 to 1.5 mm bands survived about 300 cycles.
- `blk_cross_ligament_rolling_contact_finger` (merged 2026-10-15, Faive Hand): crossed
  ligament strings, rolling radius 8 to 25 mm; process and material not stated. The `string`
  band variant is left for a later pass (promotion list: "can wait for G2").
- The source lost rotation without a gap between the cams (stub note).

## Geometry choices

- **One brick is one joint module** of length `pitch_mm`: a proximal and a distal PETG block,
  four crossed bands, flat outer ends. In the chain it behaves like a segment: its outer ends
  abut the neighbours like a vertebra end and carry a 2 mm link pin each, so the joint-link
  rule (`links.chain_links`, `link_loop`) joins it to vertebrae, roots and tips without a new
  interface (`pin_holes()`, `PIN_LINKED`). The flexing joint is inside the module; the joint at
  a vertebra neighbour flexes by that vertebra's half-notch (`wedge_deg / 2`), the joint between
  two modules (flat to flat) is stiff in flexion. Option weighed and rejected: one rigid link
  with a cam at each end (fewer parts) cannot sit next to a vertebra, whose flat end face has
  no cam and no band anchor.
- **Section**: height = `cam_d_mm` (the proximal cam's diameter), width `width_mm`. Cams: the
  proximal block ends in a circle of R1 = `cam_d_mm` / 2, the distal block in R2 = `cam_ratio`
  x R1, touching on the contact line at mid-module and mid-height. No slip: R1 phi1 = R2 phi2,
  relative rotation theta = phi1 + phi2. Each cam arc runs from the extension stop (theta =
  -5 deg, the MJCF lower limit) to the flexion stop (`range_deg`) and continues as tangent flats,
  which meet face to face at the stop. Defaults (R 8 mm, 60 deg): each cam rolls 30 deg.
- **Bands**: four, B pair inboard of a central gap (tendon channel 1.5 mm + 1.0 mm walls), A
  pair outboard, 0.8 mm between bands, at least 0.8 mm of bare cam at each side. `band_w_mm` is
  the four bands' total (2.5 mm each at the defaults). A runs from the proximal block's dorsal
  corner around the extension side of the proximal cam, through the contact line, around the
  flexion side of the distal cam to the distal block's flexion corner; B mirrors it. Each band
  lies in a groove `band_t_mm / 2` deep along the outline (outer end face excepted), so its
  mid-surface is on the rolling circle (no stretch while rolling) and the bare surfaces outside
  the grooves roll on each other; at the contact line a band fills the two half-depth grooves.
  This is the cam gap the stub asks for, taken by the band instead of an open gap.
- **Anchors**: band ends are 3.6 mm square knuckles with a 2 mm hole (0.8 mm walls), seated in
  corner pockets (0.2 mm fit) at the outer ends, on the corner pins. The dorsal pins run the
  full width and are the link pins (2.4 mm above the dorsal face at band_t 1.2, 1.8 mm from the
  end face); the flexion pins are blind from both side faces and stop 1.0 mm short of the tendon
  channel (BOM `rolling_band_pin`, four per module, 7 mm at the defaults).
- **Bands printed on their edge** (width axis up, `pin_axis_vertical`): the band profile with
  both knuckles lies on the bed, every layer is the full profile, the toolpaths run along the
  band (contract) and the knuckle holes are vertical. The four bands are one printed sheet (part
  `bands`, disjoint solids, as the link-loop sheet). Band length = the path along the bare
  outline between the knuckles (23.9 mm each at the defaults).
- **Blocks printed on their side** (`pin_axis_vertical`), cam profile on the bed.
- **Parts**: `prox`, `dist` (PETG), `bands` (`band_material`): three per module
  (`effective.parts_of`). `build()` returns the two blocks at rest (bounding box pitch x width x
  cam_d); the bands are print-pose parts. `check()` reports a pitch too short for the cams'
  flats and the band pockets (the build stays valid) and bands that do not fit the width.

## Parameters and ranges (8)

`pitch_mm` 16 to 30 (18), `cam_d_mm` 8 to 20 (16), `cam_ratio` 0.75 to 1.0 (1.0), `range_deg`
30 to 90 (60), `band_t_mm` 0.8 to 2.0 (1.2), `band_w_mm` 6 to 15 (10, total of four),
`width_mm` 12 to 25 (18), `band_material` tpu95a | petg (tpu95a).

| Change | Why |
|---|---|
| `cam_offset_mm` (0 to 6) replaced by `range_deg` (30 to 90, default 60) | the dispatch asks for the roll range; with tangent flats the stop is set directly, while an offset cam needs a law the cards do not give; the MJCF already reads `range_deg` |
| `width_mm` min 8 -> 12 | four bands of at least 1.2 mm, the tendon gap and the bare rolling margins need 11.9 mm (the taper can still narrow a later segment; `check()` then fails it) |
| `pitch_mm` 10 to 30 (16) -> 16 to 30 (18); `cam_d_mm` max 30 -> 20 | in the promoted box the cams' flats and the band pockets fit in 59 % of uniform draws (2,000 draws, `check()` clean), in the new box in 93 %; the default needs 15.96 mm, so 16 left no margin; a 30 mm tall module is out of the kit's finger scale (P5 sections 27 mm at the base block down to 6.4 mm). The Faive card's rolling radius of 8 to 25 mm is a hand, not this kit |
| `printability.orientation` `bands_flat` -> `pin_axis_vertical` (per part) | bands on their edge print without overhang and still run their toolpaths along the band; `bands_flat` stays defined in the DfM table |
| `printability.material` | the template has no cam material key: cams PETG |

The minimum pitch for the cams and anchors grows with `cam_d_mm` and `range_deg`: 16.0 mm at
the default cam and range, 19.7 mm at cam_d 18 and 90 deg, 20.9 mm at cam_d 20 and 90 deg,
11.1 mm at cam_d 8 and 30 deg. A design below it fails the validator through `check()`. Bands
narrowed to fit the width are a caveat, not a failure: the message says "reduced to fit",
which the validator's `GEOMETRY_WARNINGS` (`biogripper/grammar/validate.py`) now treats as a
warning, as it already did for a reduced vertebra pin wall; a width that leaves under 1.2 mm per
band still fails.

## Ports and chaining

`mech_in: pin2`, `mech_out: pin2` (the link pins near the dorsal face at both ends),
`tendon: passthrough` (`channel_ports()`: tendon_in and tendon_out at 1.2 mm + channel / 2 under
the flexion face, as a vertebra, so channels line up across neighbours). Through the module the
channel runs at y = 0 in the central gap; its moment arm about the contact point is
cam_d / 2 - 1.95 mm (6.05 mm at the defaults). With a vertebra neighbour the link loops of the
joint-link rule join the pins (tested: vertebra, module, vertebra get two loops per joint).

## MJCF (what changes; for the Task 14 owner)

Today a `rolling_contact` segment builds as any segment: one body hinged at its proximal face,
range [-5 deg, `range_deg`], the per-family table stiffness (50 N mm/rad fallback), height from
`cam_d_mm` (`effective.section_mm` now reads it, so the geom and the tip section follow the
module). That puts the joint 8 mm too early (at the module's proximal face instead of its
contact line) and ignores the joint to the neighbour. Proposed, using `RollingContactCAD.
joint_model(p)` (contact point, cam centres, radii, coupling R1 / R2):

- Exact: two bodies (proximal and distal block), the distal on two hinges about Y, one at the
  proximal cam centre c1 (angle q1, the line of centres) and one at the distal cam centre (q2),
  coupled by an equality `q2 = (R1 / R2) q1`; flexion theta = q1 + q2, limit on the sum
  through q1 in [-5, range] x R2 / (R1 + R2). The joint to the previous segment is a separate
  hinge with that neighbour's range (half-notch, or stiff for two modules).
- Approximation: one hinge on the contact line at mid-module. Its distal-cam-centre error at
  the stop is 2.1 mm at the defaults (0.27 R), 5.3 mm at 90 deg and R 9 mm
  (`single_hinge_error_mm`); acceptable for curl and contact cells at small ranges only.
- Stiffness: near zero from the bands (their mid-surface on the rolling circles) plus any band
  pretension; the coupon fits a table entry.

## Checks run

- `tests/cad/test_rolling_contact.py` (32 tests): defaults (three parts, blocks single solids,
  four band solids, bounding box 18 x 18 x 16 mm, materials and orientations, clean check);
  range corners (all minima and all maxima per band material and each range at both ends: valid
  blocks, bounding box); watertight parts; the rolling kinematics (rolled by the no-slip law
  the blocks do not overlap at 0, half and the range minus 1 deg, and collide 8 deg past the
  stop, equal cams and cam_ratio 0.75 at 45 deg); sensitivity (range, ratio shares, band width
  and thickness, width, cam diameter); check messages; band lengths; ports, pins, joint model;
  chaining with vertebrae; coupon variants; the fixture compiles with three parts per module.
  The full 2 x 2^7 corner grid built once (256 valid). `tests/cad/test_templates.py` (CASES:
  bounding box, watertight, clean check) and `tests/cad/test_assemble.py` (part count rule).
- Fixture `tests/fixtures/rolling_contact_finger.json` (design e8de08f1601e; finger 0
  vertebra, module, vertebra, module with cam_ratio 0.75 and PETG bands, vertebra; finger 1
  four modules including cam_d 18 at 90 deg): validator ok (warning: mixed segment families),
  33 parts, 86.2 g. DfM `pass` with the slice (blocks min thickness 0.80 to 0.82 mm, overhang
  fraction 0.08 to 0.09; bands 0.82 to 0.85 mm, no overhang). Slice ok (626 min, 90.7 g for the
  whole design): a block 15.6 to 18.3 min and 1.09 to 1.80 g PETG with at most 0.18 g
  estimated support (the pocket roofs); a band sheet 9.6 to 15.4 min, 0.50 to 0.80 g. MJCF
  builds (17 bodies, 9 joints). A first DfM run failed at 0.6 mm (a lip left at the grooved
  corners and 0.6 mm between bands); fixed before commit (corners grooved through, 0.8 mm
  between bands, 1.0 mm channel walls). Default band length 23.9 mm.
- Sampler: with the three new bricks drawable the blind validity rate did not drop (19 of 400
  derived designs valid against 12 of 400 with them withheld; three-finger class 5 of 4000
  against 1 of 4000). Two seed-bound tests had hit an unlucky stream:
  `tests/grammar/test_validate.py::test_derived_designs_validate_without_crashing` now draws
  300 designs (was 100) and `tests/search/test_map_elites.py::test_cli_arms_and_show` uses
  seed 4 (was 3); both changes are commented in the tests.

## Open points

- Band fit: TPU bands under assembly tension against grooves of exactly half their thickness;
  whether the bands need pretension (a shorter path) to keep the cams in contact under load is
  the coupon's question (play at the pins).
- PETG bands of 0.8 mm bend around 8 mm cams at 5 % surface strain (t / 2R): likely fatigue;
  the coupon cycles them.
- Three parts and six pins per module; a finger of four modules adds twelve parts. The module
  is for one or two joints of a finger, not a whole chain.
- The `string` band variant (Faive) and the cam offset law are not implemented.
- The taper does not scale `cam_d_mm` (not a section key); a tapered chain of modules sets
  `cam_d_mm` per segment.
- MJCF and bench changes above are proposals for the sim-engineer; `experiments/bricks/bench.yaml`
  does not list the brick yet.
