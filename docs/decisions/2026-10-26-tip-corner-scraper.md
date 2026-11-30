# 2026-10-26: `tip_corner_scraper`, an engineered inside-corner scraper tip

Brick: `tip_corner_scraper` (family tip, status `template`, not restricted), new. Template
`TipCornerScraperCAD` in `biogripper/compiler/cad/tips.py`, YAML
`grammar/bricks/tip_corner_scraper.yaml`. Added by the cad-engineer (Opus) on the orchestrator's
dispatch of 2026-10-26, under prereg question 19 as decided by the silence rule
(`docs/decisions/2026-10-23-prereg-decisions-by-silence.md`, row 19: "the cad-engineer may add it
as an engineered brick (like the mounts) with its own decision entry and a printed coupon as its
evidence"). One word from Francis reverses row 19 and with it this brick. Written by the
cad-engineer, no Qwen code.

## Why an engineered brick

Tasks S4 (inside corner, two tiles at 90 degrees) and S2 (24 cm stainless bowl, its rim band) of
spec section 6.1 need an edge that reaches the corner line with the folded cloth over it. No tip
in the library does: `pad_plain` and the other pads present a flat or rounded face whose corners
bridge a concave corner (card 218 below), and `tip_nail_scoop` is a one-sided wedge made for
getting under a cloth on a plane. Four scouting batches found no biological source and no printed
corner tip (`docs/decisions/2026-10-21-promotions-batch-04.md`, "Scrapers and corner tips", and
its scouting gap 2), so the brick is engineered, like the mounts (`iso50`, `rm49`, `rq85_finger`,
`dg2f_tip`): `biology: none`, and its criterion-1 evidence is a printed coupon, not a card.

## Sources (design hints only)

`sources:` names the two parked batch-4 cards the curator pointed at; their status stays
`parked` (cards are the brick-curator's):

| Card | Used for |
|---|---|
| blk_compliant_bowl_rim_inside_corner_wedge (batch-4 rank 195; ToilBot 2020, 8 of 10 bowl and 7 of 10 floor soil removals with a compliant end-effector) | the form: a soft wedge whose leading lip seats in the inside corner, loaded along its axis, swept along the corner; the wedge range (card 25 to 60 deg) |
| blk_conformal_inside_corner_wedge_tip (rank 218; Hubert and Kratz 2021, corner pressure falls with t/R over 0.2 to 0.8) | the rule that the contact layer's thickness against the corner radius, not the durometer, decides whether the apex loads: a thin land (`lip_mm`) and an explicit nose radius (`lip_radius_mm`); the TPU lip option |

blk_rhombic_bulge_texture_for_wet_sliding (rank 27) is not used: the trials wipe dry-erase dots
with a dry cloth, and a drained face is a variant for a wet task that does not exist yet.

## Geometry

One part, a side profile in XZ extruded over `lip_width_mm`, symmetric about the section's
mid-plane, edge across the width at +X (part frame of every tip; it abuts the last segment with
its proximal face and takes the segment's `height_mm`):

1. **Edge**: a land `lip_mm` thick at x = +L/2 whose two corners are filleted with
   `lip_radius_mm` (the nose). The radius is capped at the full round of the land at the wedge
   angle, `(lip_mm / 2) / tan(45 - wedge_deg / 4)`; a larger request builds the full round and
   `check()` says "reduced to fit" (a warning).
2. **Lip**: two flanks at `wedge_deg / 2` to the axis, back to the junction J where a flank meets
   the line `CORNER_CLEAR_MM` = 2.0 mm off a wall, the walls being the two planes at 45 degrees
   through the corner in which the nose sits (aligned pose).
3. **Shoulder**: from J at 45 - `CORNER_TILT_DEG` = 35 deg to the axis up to the full section. The
   shoulder diverges from the walls, so the body keeps 2.0 mm aligned and still clears them with
   the finger tilted: the largest tilt with the body at least 1.0 mm off is 11 deg at the
   defaults (12.5 at 20 deg wedge, 7.5 at 60, 2.0 at 70: hence the range stops at 60).
4. **Block**: the full section for `CORNER_PIN_ZONE_MM` = 4.4 mm behind the proximal face, with
   the pin2 hole (2.2 mm from the proximal and dorsal faces) and the blind tendon channel of every
   tip (depth min(L/2, the full-section length), never under the shoulder). Where the shoulder
   has not reached the full section there (a short tip on a tall section) the block steps up.

Printed on its side (`edge_flat`, profile on the bed, as `tip_nail_scoop`), so flanks and nose are
traced by perimeters and the pin hole is vertical. One part in one material: TPU 95A on the TPU
nozzle alone (a squeegee-like lip) or PETG (a rigid scraper). It is single-part because nothing
in it needs a hard and a soft piece: the lip loads in compression along the bisector, so a TPU
lip does not need a stiff backing to reach the corner (the 20 N load shortens the default TPU lip
by about 0.09 mm, `lip_compression_mm`, a tapered-bar estimate at 26 MPa), and a PETG lip is
already rigid. A PETG body with a replaceable TPU lip is the obvious two-part variant if the
coupon shows the TPU edge wearing or the body flexing; it is not built now.

The corner model behind `corner_gap(p, tilt_deg)`: the two walls touch the profile at its support
points in their normal directions (rigid lip); the gap is the lip's support minus the body's
(everything behind the lip). A uniform cloth layer offsets nose and body alike and leaves the gap
unchanged; what consumes the gap is the cloth squeezing more under the nose than beside the
shoulder, and the lip's own compression. The 2.0 mm target and the 1.0 mm floor are assumptions
the coupon's inspection checks (cloth thickness free and under 20 N).

The MJCF uses the generic tip box (`mjcf: {geom: box}`: the last section times `length_mm`, the
tip's friction from `pad_friction`, default 0.8). A box has corners where the wedge has flanks, so
in the S4 scene the box reaches the walls before the edge would: the box is a stand-in for
compile and mass only. A convex wedge mesh (from `profile()`, as the nail mesh of
`tip_nail_scoop`) is for the sim-engineer with the bench below.

## Parameters

| Parameter | Range | Default | Note |
|---|---|---|---|
| `length_mm` | 12 to 30 | 18 | proximal face to edge |
| `lip_width_mm` | 8 to 25 | 16 | the edge and the whole tip across Y; not the segment's `width_mm` (a context key the compiler overwrites); the link loops sit outside the wider of tip and segment |
| `lip_mm` | 0.8 to 3.0 | 1.2 | land at the edge (card 218's t; 0.8 is the printability floor) |
| `wedge_deg` | 20 to 60 | 40 | included angle of the flanks; 70 leaves 2 deg of tilt |
| `lip_radius_mm` | 0.4 to 1.5 | 0.6 | nose fillet; the bare nose seats in a corner fillet of this radius, `lip_mm` / R under 0.8 on the S4 jig's grout radius (card 218) |
| `material` | tpu95a, petg | tpu95a | one part |

The dispatch suggested `pad_mm` (TPU under the lip) and `width_mm`; the first has no meaning in a
one-part symmetric wedge (the lip thickness is set by `lip_mm` and `wedge_deg`), the second is
`lip_width_mm` for the reason in the table. Defaults: 18 x 16 x 10 mm on the 10 mm default
section, 2114 mm3, 1.56 g in TPU 95A (compile of the fixture below).

## What the template cannot build

`check()` fails (validator `brick_geometry`, compile `geometry`) a combination whose body comes
within `CORNER_MIN_GAP_MM` = 1.0 mm of a wall with the edge seated, with the fix in the message:

- a short tip on a tall section (the stepped block): "raise length_mm". At the defaults the
  shortest length that clears is 12 mm up to a 12 mm section, 14 at 16 mm, 16 at 20, 18 at 25,
  21 at 30, 26 at 40 (a `fin_ray` base). Over the 32 range corners: none fail on a 10 mm section,
  the 16 with `length_mm` 12 fail from 16 mm up;
- a wide, thick lip on a low section, where the flank itself reaches the full section close to
  the walls: "lower wedge_deg or lip_mm" (8 of 32 corners on a 6 mm section, all with
  `wedge_deg` 60 and `lip_mm` 3).

`build()` builds every combination (a valid single solid); only `material` outside the enum
raises. The sampler's coupling `rules._couple_corner_scraper` redraws a failing tip: `length_mm`
from the lengths that clear, else `wedge_deg` at the longest length, else `lip_mm` at its minimum.
It only matters once the brick is `available` (the sampler draws `available` and `printed_ok`
tips only).

## Compiler and grammar wiring

- `biogripper/grammar/effective.py`: `tip_corner_scraper` in `PIN_LINKED` (its pin2 hole takes the
  joint's link loops like every tip); `parts_of` stays 1.
- `biogripper/grammar/rules.py`: `_couple_corner_scraper`, called from `_couple_tip`.
- `biogripper/compiler/cad/coupons.py`: `FIXED_TESTS["tip_corner_scraper"] = "corner_wipe"`, a pair
  test like `pick` (`PAIR_TESTS`: two tips per variant).
- No change to `biogripper/sim/bench.py` (single part, its `material` is the part's) or to any
  other brick's geometry. `experiments/bricks/bench.yaml` is not touched.

Fixture `tests/fixtures/corner_scraper_finger.json` (the coupon carrier: 2F-85, two fingers of six
PETG flexures; finger 0 the default TPU tip, finger 1 the blunt PETG tip): `validate` gives the one
error "tip_corner_scraper has status template"; `compile` 17 parts, 28.0 g printed, no geometry
messages, both tips `edge_flat`; `mjcf --scene ur5e` builds (nq 26, nu 7).

## Coupon plan (the brick's evidence)

`hardware/calibration/coupons.yaml` `coupons.tip_corner_scraper`, kind fixed, print class
`calibration`, one part per tip, two tips per variant, on the `tip_nail_scoop` carrier (its pinned
tips swap): `csc_tpu_default` (defaults), `csc_tpu_sharp` (20 deg, 0.8 mm lip, 0.4 mm nose),
`csc_tpu_blunt` (60 deg, 2.0 mm, 1.0 mm nose; held out), `csc_petg_default` (the rigid scraper,
tranche 3), and the reference `csc_ref_pad_plain` (a `pad_plain` pair, 18 mm). All four scraper
variants pass `check()` on the carrier's 10 mm tip section (body gap 2.0, 2.0, 1.96 and 2.0 mm;
tilt 11, 12.5, 7 and 11 deg).

The test: wiping the S4 inside-corner jig (two glazed tiles at 90 degrees) and the S2 bowl rim
with the folded 20 x 20 cm microfibre cloth held by the 2F-85, the 10 x 10 dry-erase dot stencil
over the 20 x 20 cm patch, never more than 20 N on the surface (prereg item 12; read as item 23
settles), overhead photos before and after, `biogripper trials coverage` counting cleared cells;
five repeats per variant and target, three strokes along the corner (S4) or the rim band (S2).
Recorded: cleared fraction of all cells and of the corner row (cells within 20 mm of the corner
line) or rim band, peak normal force, and whether the body behind the lip touched a wall (cloth
mark or video), into `hardware/calibration/measurements/tip_corner_scraper_wipe.csv`. The
brick's evidence for `available` is the corner-row cleared fraction of `csc_tpu_default` or
`csc_petg_default` above `csc_ref_pad_plain`'s over the five repeats, with no body touch; the
brick-curator decides. Inspection first: land thickness and included angle against the targets,
the nose radius on a loupe photo, the folded cloth's thickness free and under 20 N, mass per tip.

The coupon is not printed here: it waits for the printer and a `#request` approval like every
calibration print (`/print-queue`, bambu workflow, human confirmation, inspection into
`hardware/prints/<job>.yaml`).

## Renders

- `docs/decisions/fig/2026-10-26-tip-corner-scraper-tip.png`: the tip alone at the defaults
  (Mitsuba, `biogripper.viz.mitsuba_render`, 256 spp, from the fixture's compiled `f0_tip.stl`).
- `docs/decisions/fig/2026-10-26-tip-corner-scraper-corner.png`: finger 0 of the fixture (six
  PETG flexures and the tip, straight, flexion faces flush) with the edge seated in a floor-and-wall
  tile corner, the finger on the bisector. Cloth not drawn.
- `docs/decisions/fig/2026-10-26-tip-corner-scraper-section.png`: the section through the corner,
  aligned and tilted by the 11 deg tolerance, the 2.0 mm shoulder gap marked (matplotlib, from
  `profile()`).

## Tests

`tests/cad/test_tip_corner_scraper.py` (109 cases): the YAML (family, status, port, sources,
material enum, orientation); a clean build and `check()` at the defaults, land plus fillets equal
to `lip_mm`; the 32 range corners on 6, 10 and 20 mm sections (valid single solid, bounding box
`length_mm` x `lip_width_mm` x `height_mm` within 0.3 mm); one part in TPU or PETG, PLA refused;
the 2.0 mm aligned gap, tilt tolerance at least 10 deg, a 20 deg tilt failing, lip compression
under half the gap; wedge angle against reach and tilt; the `check()` messages (radius warning and
full-round build, the tall-section and low-section failures and their fixes); ports (`tendon_in`,
blind depth inside the full section) and `pin_holes`; `PIN_LINKED`; the coupling repairing two
failing tips on a 24 mm section; watertight STLs; the fixture through validate, compile and MJCF;
the coupon entry expanding to five `corner_wipe` coupons and building a pair.
`tests/grammar/test_bricks.py`: the registry list gains the brick, and the count is pinned at 39.

## What remains

1. The tips bench (`experiments/bricks/bench.yaml`, sim-engineer, Task 14b) has no corner task:
   the sim-engineer adds this family's bench (a corner or rim wipe, the convex wedge mesh in the
   MJCF) before any per-brick archive. Until then it has no archive and no elites.
2. The coupon print: plates and estimates from `biogripper coupons build --slice` and `biogripper coupons requests`, approval in
   `#request`, the bambu workflow, inspection, then the wipe test above.
3. Promotion to `available` by the brick-curator on the coupon numbers (a decision entry), and
   `printed_ok` at the G1 freeze if the coupon printed and was measured.
4. The S4 jig's grout or corner radius, measured, to state `lip_mm` / R for the coupon variants.
5. Not scheduled in the plan yet (row 19 says it enters after the bench v6 pass); the
   orchestrator places it in `docs/tasks.xlsx`.
