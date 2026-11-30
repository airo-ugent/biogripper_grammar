# 2026-10-21: palm deep-root case (exact root reach, narrowed roots in derive)

Brick: `palm` (`biogripper/compiler/cad/hub.py:PalmCAD.check`, check change, no geometry
change); `finger_root` (`base_w_mm` coupled in `rules.derive`, no range change). Decided by the
cad-engineer (Opus) on the orchestrator's dispatch of 2026-10-21 (item 2), following the open
question of `docs/decisions/2026-10-20-palm-fit.md` ("palm: root pockets past the disc") and
`docs/decisions/2026-10-21-strip-yoke-coupling.md`. Open to change by Francis and the
orchestrator. No Qwen code.

## Diagnosis

Blind stream of `scripts/range_validity.py` (`blind`), seed 1001, 2,000 draws, at 7ffd202:
1,973 valid (98.65 %); all 27 rejections are "palm: root pockets reach r = ..., past the disc".
All 27 are three-finger palms on the largest disc (90 mm) with first segments 36.7 to 40.0 mm
deep (the root depth is the first segment's height) and roots 21 to 25 mm wide (`base_w_mm`
drawn on 18 to 25 mm); first families fin_ray 8, jamming_string 5, rolling_contact 5. No yaw
(0 to 30 degrees) fits them, so `_couple_palm` left them with the 90 mm disc and the floor spacing (no draw) and the validator rejected them.

Two findings:

1. The template's test was a bound, not the reach: finger_radius + hypot(depth, width) / 2,
   the triangle inequality on the farthest corner. The exact distance of the farthest corner
   of the root footprints (the footprints of the overlap test, `hub.root_footprints`) is never
   larger and is up to 1.45 mm smaller: 36.46 against 38.29 mm for the 24.5 x 18 mm roots of
   `vertebral_3finger` and `first_finger_cfd08e0de7ef` on their 74 mm discs. Those two
   fixtures were rejected while their roots sit on the disc. `blind_long_return_strip`: 33.9
   against 34.5 mm on its 68 mm disc. On the 27 the exact reach is 45.0 to 48.7 mm: still past.
2. The 27 fit with narrower roots: with 18 mm roots every one fits the 90 mm disc at some yaw
   (reach 40.8 to 43.3 mm by the bound, at yaw 30).

## Change

- `hub.root_reach(n, spacing, depth, width, yaw, layout)`: the farthest footprint corner.
  `PalmCAD.check` compares it with the disc radius (was the bound). Same footprints as the
  overlap test, without the 0.3 mm pocket clearance, as before. Over the 1,353 blind palms no
  palm that passed fails now (`root_reach` <= the bound, tested). Measured with the pocket as
  cut (clearance included) 33 passing palms would fail by up to 0.27 mm, so the clearance stays
  out: a pocket corner may open at the rim by at most 0.3 x sqrt(2) mm, the root stays on the
  disc. The bird-layout limit of `docs/decisions/2026-10-21-palm-layout.md` stands (anisodactyl
  with 18 mm roots: 21 mm deep fits 90 mm, reach 44.2 mm; 22 mm does not, 45.2 mm).
- `rules._narrow_roots` (called by `_couple_palm` where no yaw fits): unless the template's
  test passes anyway at the floor spacing on the 90 mm disc, every `base_w_mm` above w_fit
  becomes w_fit, the widest root (0.01 mm steps, at least the YAML minimum 18 mm) whose floor
  spacing fits the 90 mm disc by the coupling's rule, at the drawn yaw or else the nearest whole
  degree (ties to the larger) that admits an 18 mm root. The palm then takes the 90 mm disc and
  the floor spacing, the values the degenerate draws gave, so no random number is consumed and
  only these designs change. The root depth is never touched: it is the first segment.
  Rejected alternatives: coupling the disc (it is already at its 90 mm maximum; a 100 mm disc
  is a range change that moves every palm's diameter draw, so every palm design_id), clamping
  the root depth (it would no longer match the first segment's height and tendon channel),
  rejecting earlier (the validator already gives the reason; a re-draw consumes numbers).

## Measurements (seed 1001, 2,000 draws, `range_validity.blind`)

| State | Valid | design_ids changed |
|---|---|---|
| main 7ffd202 | 1,973 (98.65 %) | |
| exact reach + narrowed roots | 2,000 (100 %) | 27, exactly the 27 palm rejections |

No valid design became invalid and no other design_id changed. In the 27, widths went from 21
to 25 mm to 18.01 to 23.44 mm; the yaw moved in 12 (for example 3 -> 16 degrees); spacing 38.98
to 41.32 mm on the 90 mm disc.

## Fixtures

All eight `tests/fixtures/*.json` now compile with exit 0 (`biogripper compile`). The three
that failed (`blind_long_return_strip` 2ea185969dba, `first_finger_cfd08e0de7ef` cfd08e0de7ef,
`vertebral_3finger` a460bbd39fbb) pass by the exact test; no fixture file changed, so their
design_ids and every STL are unchanged. `tests/grammar/test_validate.py` pinned the old bound
(`..._do_not_hold_their_roots`, 38.3 mm); it now asserts that they hold and that a 72 mm disc
does not (36.5 mm).

## Tests

`tests/grammar/test_palm_deep_roots.py` (10): the three fixtures pass with their design_ids;
`root_reach` is the farthest corner and never above the bound (300 random palms); a root past
the disc still fails with the exact number; deep three-finger roots are narrowed without a
random number (three cases, one at a yaw that must move) and pass the check on the 90 mm disc
with the overlap gap kept; a palm that fits is drawn as before; the fixture files keep their
discs. `tests/grammar/test_validate.py::test_recorded_fixture_and_first_finger_palms_hold_their_roots`.

## Open

- Open improvement (orchestrator, 2026-10-21: not taken now): the narrowing puts weight on
  w_fit (12 of 27 at 18.0 to 18.3 mm after a yaw move); choosing the yaw that allows the widest
  root instead of the nearest would keep wider roots.
- The palm bay for spool tendons (`BAY`, 30 x 24 x 20 mm, "one XL330") is smaller than the
  XL330 envelope of `hardware/servos.yaml` (20 x 34 x 26 mm); the bay layout is Task 26.
