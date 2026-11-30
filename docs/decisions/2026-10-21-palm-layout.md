# 2026-10-21: `palm` four-finger layouts (batch-4 merge)

Brick: `palm` (family hub, status `available`), template `PalmCAD` in
`biogripper/compiler/cad/hub.py`. Decided by the cad-engineer (Opus) on the orchestrator's
dispatch of 2026-10-21, from the merge of blk_anisodactyl_and_zygodactyl_claw_digits (rank 2;
Senthil 2024, ABS on a Fortus 250mc, proof loads 64.3 N per digit, 86.1 N anisodactyl, 74.1 N
zygodactyl) in `docs/decisions/2026-10-21-promotions-batch-04.md`. Open to change by Francis
and the brick-curator. Written by the cad-engineer, no Qwen code.

## Changes

- New parameter `layout`: `radial` | `anisodactyl` | `zygodactyl`, default `radial` (6
  parameters).
- `finger_count` gains 4: enum 2, 3, 4, default 3.
- `PalmCAD` places the root pockets at the layout's angles (forward = +Y, the first radial
  finger's direction): `radial` evenly as before; `anisodactyl` at 45, 90, 135 and 270 deg (three
  forward 45 deg apart, one rear 135 deg from the outer forward ones); `zygodactyl` at 45, 135,
  225 and 315 deg (two forward, two rear, equidistant as the source built it, which is the
  radial four turned 45 degrees: a two-against-two pinch across the X axis). All four layouts
  sit on the radius of four radial roots, `finger_radius(4, spacing_mm)` = `spacing_mm` / sqrt 2,
  so `spacing_mm` stays the chord of the radial four. A bird layout with a finger count other
  than 4 is built radial and `check()` reports "needs finger_count 4" (an error).
- `finger_angles`, `root_footprints`, `root_gap` and `min_spacing` take the layout (default
  radial, so every existing call is unchanged). `min_spacing` now scales its bisection bound by
  the closest neighbours' chord for a bird layout (anisodactyl neighbours are 0.54 of the
  spacing apart; the old bound assumed one spacing and returned a value that still overlapped).
  The radial bound is unchanged.

## Four pockets on the disc (the curator's check)

Smallest disc for four pockets (20 x 18 mm roots, 1 mm gap, best yaw over 0 to 30 deg, from
`min_spacing` and `finger_radius`): radial and zygodactyl 56.2 mm (12 x 17.6 mm roots: 44.4;
24 x 18: 62.2); anisodactyl 88.1 mm at 22 deg yaw (12 x 17.6: 74.3; 24 x 18: 94.9). So the
radial and zygodactyl fours fit the 50 to 90 mm range easily; the anisodactyl four fits the 90
mm disc only with first-segment heights up to about 21 mm, and not at all with 24 mm roots
(`check()`: "root pockets reach ... past the 90 mm disc"). The `diameter_mm` range stays 50 to
90: raising it for one layout would change every palm draw. Insert count of a four-finger palm:
4 + 2 x 4 = 12, inside the 24 limit.

## Spec and search: four fingers are not in the grammar yet

The spec (section 4.3, binding: "Hub -> Root^k, k in {2, 3}"; section 4.2 table: "finger count
(2 or 3)") and the validator ("complete gripper with 4 fingers, needs 2 or 3") keep k at 2 or
3. This entry does not change either. To keep the search inside the spec, `rules.derive` draws
the palm from `_spec_palm`: `finger_count` 2 or 3 and no `layout`, in the YAML order of before,
so the random stream and the design JSON of every derived palm are what they were before this
entry (`tests/grammar/test_couplings.py`). Mutations do not touch palm parameters. A
four-finger design can be written and compiled (the template builds it) but fails the
validator until the spec admits k = 4.

## Geometry and byte checks

The radial pockets are cut by the same loop over `finger_angles(n)` as before (now through
`PalmCAD.angles`). STL hashes of the palm at the defaults (3 fingers) and every range end of
before (finger_count 2 and 3, spacing 20 and 62, angle 0 and 30, diameter 50 and 90, pla and
petg) equal before and after. The orientation rules (`flange_down`, `flange_up` with the bay)
are unchanged.

## Checks run

- `tests/cad/test_merge_variants_b4.py`: the enums and defaults; radial angles unchanged for
  2, 3 and 4 fingers; the zygodactyl set is the radial four turned 45 deg; the anisodactyl gaps
  45, 45, 135, 135; a bird layout with 3 fingers raises in `finger_angles` and is reported by
  `check()`; each layout with four fingers at its minimum spacing (+0.2 mm) on the 90 mm disc at
  22 deg yaw builds one valid solid of 90 x 90 x 14 mm with no check message and its four tendon
  holes where the template places them; 24 mm roots in the anisodactyl layout do not fit 90 mm
  at any yaw from 0 to 30; the default is radial.
- `tests/cad/test_templates.py`, `tests/cad/test_palm_fit.py`, `tests/grammar/test_couplings.py`
  (derived palms pass their check, stay at 2 or 3 fingers without `layout`, same stream).

## What the MJCF and the validator need (sim-engineer, orchestrator)

- `biogripper/compiler/mjcf/build_mjcf.py` places finger i at `2 pi i / n` and radius
  `spacing_mm / 2` whatever the palm; the CAD places it at `finger_angles(n, layout)` and
  `finger_radius(n, spacing_mm)`. For a bird layout the MJCF needs both from `hub.py`
  (`finger_angles`, `finger_radius`); the radius already differs for three fingers today.
- Four fingers need a spec revision of k in {2, 3} (Francis, through the orchestrator), then
  the validator's finger-count rule, the sampler's classes and `_couple_palm`, which already
  takes n.
