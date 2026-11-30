# 2026-10-21: return-strip yoke coupled to the strip width (blind validity regression)

Bricks: `jamming_string` (`bead_mm` coupled in `rules.derive` and the mutation operators; no
range change, no geometry change), `return_strip` (no change; its check is the rule followed).
Decided by the cad-engineer (Opus) on the orchestrator's dispatch of 2026-10-21 (item 1), from
the measurement of `docs/decisions/2026-10-21-part-budget-per-tip.md`. Open to change by Francis
and the orchestrator. No Qwen code.

## Finding

Blind stream as `scripts/range_validity.py` `blind` draws it (class, mount, `derive`,
`validate`), seed 1001, 2,000 draws, main at c95fad9: 1,870 valid (93.5 %), against 98.8 % in
`docs/decisions/2026-10-20-palm-fit.md`. First errors of the 130 rejected: 103 "return_strip:
yoke narrower than the strip", 27 "palm: root pockets past the disc". 104 designs carry the yoke
error (one has the palm error first).

Every one of them is a `jamming_string` finger (tips pad_plain 30, tip_bistable 29,
pad_microspine 24, pad_scales 21). Neither the strip width nor the yoke is a parameter: the
strip is 6 mm (`tendon.STRIP_W_MM`), the yoke is laid out from the chain (`links.chain_links`):
its cheeks sit outside the link loops on the anchor pin, `LOOP_GAP_MM` (0.2 mm) further out.
A bead chain has no pin holes, so the tip joint is unlinked, the tip's pin carries no loops and
the tip-end yoke is the tip width + 0.4 mm; the tip takes the last section, which for a bead
chain is `bead_mm` (4 to 12 mm). A bead under 5.6 mm gives a yoke under the strip. The root end
(roots at least 17.6 mm wide) never binds.

## Change

`rules._couple_strip(f, reg)`: for a `jamming_string` finger whose strip yokes, laid out exactly
as the validator lays them out (`brick_contexts` on the finger, `links.antagonist_context`), fall
under `STRIP_W_MM`, the shared `bead_mm` is mapped from [4.0, floor) onto [floor, 12.0] by the
affine map, floor = 6.0 - 2 x 0.2 + `MARGIN_MM` 0.2 = 5.8 mm. A uniform draw on [4, 12] that
lands under the floor thus becomes a uniform value on [5.8, 12]: the bead marginal is uniform
over the buildable part of the range, as the other couplings draw. It consumes no random
number. A finger whose yoke already fits (a bead of 5.6 mm or more, a tip without pin holes, no
return strip) is left as drawn.

Called in `_finger` after `_couple_tip` (so the tip couplings, which draw conditionally on the
section, see the section they always saw and draw the same number of times), and in the mutation
operators `param` (a mutated bead can land under the floor), `swap_family` (a new bead chain) and
`retip` (a pinned tip on a bead chain). `add_seg`, `drop_seg` and `crossover` copy sections and
need nothing.

## Measurements (seed 1001, 2,000 draws, today's registry)

| State | Valid | First errors of the rejected |
|---|---|---|
| main c95fad9 | 1,870 (93.5 %) | 103 yoke narrower than the strip, 27 root pockets past the disc |
| this branch | 1,973 (98.65 %) | 27 root pockets past the disc |

Stream: no draw consumed. 104 of 2,000 design_ids change, exactly the 104 designs that carried
the yoke error (103 now valid; one, `c5849042b37d` -> `9d89a3c74a15`, keeps its palm error). The
other 1,896 are identical, and no valid design became invalid. The 27 palm rejections are the
three-finger palms with 36.5 to 40 mm deep first segments of the palm-fit entry (24 there; the
open question of that entry stands). The 98.65 % against the palm-fit 98.8 % is that difference
(27 against 24 disc failures; the library has changed since).

What-if with `pad_miura` and `tip_nail_scoop` usable: see
`docs/decisions/2026-10-21-nail-scoop-unbuildable.md` (1,953 valid, 97.65 %, no yoke errors).

## Tests

`tests/grammar/test_strip_yoke.py` (16): a 4.5 mm bead fails the strip check and the coupling
fixes it with the yoke at or above 6 mm; the affine map at five beads; beads of 5.6 mm and more,
other families and fingers without a strip are untouched; no random number drawn; 300 blind
derivations at seed 1001 with no yoke error; the `param`, `swap_family` and `retip` mutations
keep the yoke.

## Open

- The alternative was in the template: a yoke never narrower than the strip, the cheeks spaced
  at 6 mm on a narrow tip with a longer pin. Rejected here: the cheeks would stand off the tip's
  side faces by up to 0.8 mm each side with nothing holding them axially on the pin.
- A bead chain's tip pin carries no link loops at all (no pin holes in the beads): the tip is
  held to the chain by the tendon and the strip only. A Task 26 question, not this entry's.
