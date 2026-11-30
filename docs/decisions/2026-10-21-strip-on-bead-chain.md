# 2026-10-21: no `tpu_strip` tendon on a `jamming_string` finger

Bricks: `jamming_string` and `route` (a grammar rule between them; no template, YAML or range
change). Decided by the cad-engineer (Opus) on the orchestrator's dispatch of 2026-10-21
(item 2), from the open question of `docs/decisions/2026-10-21-strip-yoke-coupling.md`. Open to
change by Francis and Remko (Task 26). No Qwen code.

## Problem

A `jamming_string` bead threads the chain's own string through a hole of `string_mm` + 0.3 mm
(0.8 to 1.3 mm, `JammingStringCAD.dims`); it ignores the route's `channel_mm`. The `tpu_strip`
tendon is 3.3 to 4.4 x 1.5 mm (`effective.strip_section_mm`, 4 to 5 mm channels). So a bead
chain on a strip route compiles beads that the strip cannot pass, the validator said nothing
(it checks the route's channel only), and the simulator models the finger as a jamming hinge.
At seed 1001, 348 of 654 bead-chain fingers drew a strip (333 of 2,000 designs).

## Options weighed

1. **Bead hole takes the strip** (the route's 4 to 5 mm round channel, or a slot), jamming
   recorded as unknown. A 4 to 5 mm bead cannot hold such a hole at all, and on the larger beads the wall left
   round the hole is thin. More to the point, the brick's mechanism is the beaded-string
   jamming of its five cards (blk_beaded_string, arXiv 2502.04190, and the four merged in
   batch 3): a thin, inextensible
   string pulled tight presses the bead flats together. A TPU 95A strip stretches 24 to 57 %
   at the stall pulls of the palm-fit entry, so the chain would not jam the way the cards and
   the MJCF hinge assume. The search would score, and could shortlist, a combination no card
   supports, with behaviour the simulator credits but the print would not show.
2. **Strip not allowed on a bead chain** (chosen). The finger's tendon is its string; a nylon
   0.7 mm line threads every bead hole (`string_mm` >= 0.5 mm, hole >= 0.8 mm). Strips stay
   in the search for every family whose channel follows `channel_mm`.

Option 2 keeps the search honest: every scored bead chain is the mechanism its cards describe,
and no archive cell is filled by a design whose key behaviour is unknown. A strip-driven bead
chain, if wanted, would be a new brick variant with its own card, coupon and decision.

## Rule

- `validate.STRIP_FORBIDDEN = {"jamming_string"}`; the tendon validator (2) adds:
  "finger i: tendon tpu_strip cannot run through jamming_string (the beads thread their own
  string of string_mm, a hole of string_mm + 0.3 mm, and jam on a thin inextensible string);
  use route.tendon nylon_0_7".
- `rules._couple_route(f, reg)` / `_route_without_strip(route, reg)`: on a bead chain a
  `tpu_strip` route becomes `nylon_0_7` and its channel is mapped by the affine map from the
  strip range [4, 5] onto the nylon range [1, 3] of `ROUTE_CHANNEL_MM` (4.5 -> 2.0 mm). No random
  number is drawn; the nylon channel stays uniform on [1, 3] (measured mean 2.01 mm over 654
  fingers). `_finger` applies it as soon as the route is drawn (before the segment draws, which
  do not read the channel for a bead chain); the `tendon` operator (new route) and the
  `swap_family` operator (new family under an old route) apply it after the edit. `param`,
  `add_seg`, `drop_seg`, `retip`, `toggle_lock` and `crossover` cannot create the combination.
- The spool follows the route as before (`spool_context`): a bead chain gets the round drum.

## Measurements (blind stream, seed 1001, 2,000 draws, as `scripts/range_validity.py` `blind`)

| State | Valid | Designs with a strip on a bead chain |
|---|---|---|
| main 361d1f9 | 1,973 (98.65 %) | 333 |
| validator rule only (same 2,000 designs) | 1,647 (82.35 %) | 333, 326 of them valid before |
| this branch (validator and `derive`) | 1,973 (98.65 %) | 0 |

333 of 2,000 design_ids change, exactly the 333 that carried a strip on a bead chain; the other
1,667 are identical (no draw consumed). No valid design became invalid or the reverse; the 27
rejections are the same root-pocket errors as before.

Stored designs: `experiments/archive/b3-probe-designs-2026-10-19.json` holds 2 such fingers in 40
designs; they now fail validation (a probe archive, not a library or round input).

## Tests

`tests/grammar/test_strip_on_bead_chain.py` (11): the validator rejects a strip on a bead chain
with the message and accepts nylon on beads and strips on a vertebra chain; the channel map at
4.0, 4.25, 4.5 and 5.0 mm; other families and nylon routes untouched; no random number drawn;
300 blind derivations at seed 1001 put no strip on beads while still drawing strips elsewhere;
the `tendon` and `swap_family` operators keep beads on nylon.
