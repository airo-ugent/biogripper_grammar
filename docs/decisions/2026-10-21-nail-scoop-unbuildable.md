# 2026-10-21: `tip_nail_scoop` rejects sections it cannot build instead of raising

Brick: `tip_nail_scoop` (`biogripper/compiler/cad/nail_geometry.py`, `TipNailScoopCAD` in
`biogripper/compiler/cad/tips.py`). No geometry change for any buildable parameter set, no range
change. Decided by the cad-engineer (Opus) on the orchestrator's dispatch of 2026-10-21 (item 2),
from the open point of `docs/decisions/2026-10-21-part-budget-per-tip.md`. Open to change by
Francis and the orchestrator. No Qwen code.

## Finding

`nail_scoop_geometry` raised `ValueError` on two clauses: the height clause when the section
cannot hold the nail (edge_mm + 1.2 mm) between two 0.8 mm TPU skins, and the pad length clause
when length_mm - protrusion_mm leaves under 0.5 mm of tang after the 4 mm pin zone. The
validator's `brick_geometry` catches exceptions from `check()`, but two callers did not:
`rules._couple_tip` (`builds`, with yield_deg > 0) and `links.antagonist_context` through the
template's `pin_holes`, which the validator runs for the return strip. So `derive` and
`validate` crashed. With `pad_miura` and `tip_nail_scoop` usable at seed 1001, 6 of 2,000
derivations crashed (draws 364, 696, 703, 858, 891, 1215), all `jamming_string` fingers with
4.01 to 4.26 mm beads under a 2.5 to 3.0 mm nail.

## Change

- `nail_scoop_geometry` appends a failing message for both clauses (the height one now names
  the height it needs: "height 4.51 mm cannot hold a 3.2 mm nail between two 0.8 mm TPU skins
  (needs 4.8 mm; ...)") and lists the clause in a new key `unbuildable`. The pad over the nail
  is clamped to the skin so the derived numbers stay finite, and the hinge block is skipped
  (`hinge` None). Neither message matches `GEOMETRY_WARNINGS`, so both fail `validate` and
  `compile`. The wedge clause (wedge_deg outside (0, 90)) still raises; the YAML range is 10 to
  45 degrees.
- `TipNailScoopCAD.pad`, `nail` (so `parts` and `build`) raise `ValueError` with the messages when
  `unbuildable` is set: no part is built from clamped numbers. `check`, `pin_holes` and
  `channel_ports` return their values.
- For every buildable parameter set the returned dimensions are those of before (the new code
  runs only where the old one raised); the reference table `tests/cad/data/nail_scoop_reference.json`
  passes unchanged.

## Measurements (seed 1001, 2,000 draws)

Today's registry (`tip_nail_scoop` and `pad_miura` at `template`): no nail scoop is drawn, so
nothing changes: 1,973 valid on this branch with or without this item, 0 design_ids changed.

What-if, `pad_miura` and `tip_nail_scoop` usable (scratch registry, as the part-budget entry did
for pad_miura), first errors of the rejected:

| State | Valid | Crashes | Yoke | Palm disc | Nail height clause | Buckle ring |
|---|---|---|---|---|---|---|
| main c95fad9 | 1,873 (93.65 %) | 6 | 80 | 29 | 10 | 2 |
| this item only | 1,878 (93.90 %) | 0 | 75 | 28 | 17 | 2 |
| with the yoke coupling (this branch) | 1,953 (97.65 %) | 0 | 0 | 28 | 17 | 2 |

Stream: draws 0 to 363 are identical (341 valid in both). On main a crash leaves the generator
part-way through a design, so every draw after 364 differs from a crash-free stream; that is the
measurement loop catching the exception, not a change of `derive`. The yoke coupling then
changes 76 more design_ids (the 75 yoke failures and one with a palm error first) and draws
nothing.

The 17 nail height rejections are all `jamming_string` fingers with 4.0 to 5.2 mm beads: a bead
chain under a nail of 2.0 to 3.2 mm needs a bead of at least nail + 1.6 mm (+ 1.5 mm pad for
the pad clause to hold).

## Tests

`tests/cad/test_nail_scoop_unbuildable.py` (6): the 4.51 mm section reports, the message fails
and names 4.8 mm; the boundary of the clause at nail + 1.6 mm; no room for the tang reports;
`pin_holes` and `channel_ports` return while `build`, `parts`, `pad`, `nail` raise; buildable
parts unchanged; a bead-chain finger with a nail on a 4.51 mm bead goes through `brick_contexts`,
`_couple_tip` (yield_deg falls to 0) and `validate`, which rejects it with the height clause and
no "template check raised". `tests/cad/test_nail_geometry.py::test_height_clause` now expects the
message instead of the exception.

## Open

- Coupling for a nail scoop on a bead chain, the same affine bead map as
  `docs/decisions/2026-10-21-strip-yoke-coupling.md` with floor edge_mm + 1.2 + 1.5 + 0.8 mm
  (+ margin): it would take the 17 rejections of the what-if, and changes nothing while the
  brick is `template`. Left for the entry that makes `tip_nail_scoop` usable (its coupon is not
  printed).
