# 2026-10-21: part budget with each tip's own part count

Bricks: none changed in geometry; `rules.derive` and the mutation operators
(`biogripper/grammar/rules.py`) and the part counter (`biogripper/grammar/effective.py`).
Decided by the cad-engineer (Opus) on the orchestrator's dispatch of 2026-10-21 (the open point
of `docs/decisions/2026-10-21-pad_miura-template.md`: the budget assumed 2 parts per tip, a
default Miura tip has 9). Open to change by Francis and the orchestrator. No Qwen code.

## What the budget means (unchanged)

The spec's part cap: at most 60 printed parts per design (spec section 6.4 item 5, "Budgets";
validator 4, `validate.MAX_PARTS`). `derive` splits it over the fingers before it draws them:
mount, palm and the largest wrist off the top, the rest per finger, and per finger the root,
return strip, spool and loop sheet (4) and the tip off, the remainder for the chain
(`_part_budget`, which caps the chain's segment count at draw time).

## Change

1. **Counts from the templates.** `effective.finger_part_count(f, reg)` counts one finger's
   printed parts with `parts_of` for every brick, the tip included (pad_miura 1 + 2 rows,
   tip_nail_scoop 2, tip_bistable 2 with a frame and 1 without, plain pads 1); `part_count` sums
   it (a refactor, same numbers). The wrist reserve asks the usable wrist templates
   (`_wrist_reserve`: the most parts `parts_of` gives over each wrist's enums at its range
   maxima; `wrist` at three segments 5, `wrist_buckle_ring` 3), where it was a fixed 5.
2. **The tip at draw time.** The chain is drawn before the tip, so its budget still holds
   `TIP_RESERVE` = 2 parts for the tip (the figure of before), and with a known tip (the
   `swap_family` mutation) max(2, the tip's parts). Keeping 2 keeps the chain draws, so the
   random stream does not move.
3. **The cap after the draw.** `_fit_parts(d, reg)` runs at the end of `derive` (and after the
   `retip` mutation): if `part_count` is over 60, it first takes `pad_miura` rows, one at a
   time from the tip with the most (`length_mm` less one row pitch, so the drawn offset in the
   row stays; not below 2 rows or the 20 mm range floor), then distal segments, one at a time
   from the finger with the most parts, down to the family minimum (locks and tendon anchors
   follow, as `_fit_bed`). It draws no random number and leaves a design under the cap as it is.

Rejected after measuring: fitting each finger to its share ((60 - top) // k) as soon as its tip
is drawn. It trims fingers whose design is under the cap (a three-finger palm whose other tips
are plain pads), and because the palm coupling draws conditionally on the fingers, the stream
diverged after the first trimmed finger: 1,771 of 2,000 design_ids changed in the what-if
below, validity 94.3 % (12 new "finger length under 60 mm" failures).

## Measurements

Blind stream as `scripts/range_validity.py` `blind` draws it (class, mount, `derive`,
`validate`), seed 1001, 2,000 draws, at 90c0536, before and after this change. Per-draw
records (design_id, errors, tips, part count) from a scratch replica of that loop.

| Registry | State | Valid | Over the cap | design_ids as before |
|---|---|---|---|---|
| today (pad_miura `template`) | before | 1,870 (93.5 %) | 0 | |
| today | after | 1,870 (93.5 %) | 0 | 2,000 of 2,000 |
| what-if: pad_miura `available` | before | 1,895 (94.8 %) | 5 | |
| what-if | after | 1,900 (95.0 %) | 0 | 1,995 of 2,000 |

- Today no usable tip has more than 2 parts, so the cap never binds through a tip: no design
  changes (the largest blind design has 54 parts).
- With pad_miura usable, 664 of the 2,000 designs carry a Miura tip. Five broke the cap (61 to
  65 parts; four three-finger palms, one two-finger), each with one to three Miura tips (with
  them pad_plain twice, pad_scales once). After the change these five are valid at 59 or 60
  parts: one to three rows taken on each (rows per Miura tip 4, 3 -> 3, 3; 4, 4 -> 2, 3;
  4, 3 -> 2, 3; 4, 2 -> 3, 2), and on `dcd5be11a61d` -> `586886a513bc` (63 parts, rows 3, 4, 2)
  one row and then one distal segment of finger 0 (8 to 7), because its two 3-row tips could
  not lose a row above the 20 mm length floor. The other 1,995 design_ids are identical, so the
  stream did not move.
- The first errors of the rejected designs are the same before and after apart from the five:
  today 103 "return_strip: yoke narrower than the strip" and 27 "palm: root pockets past the
  disc"; in the what-if 70 and 28, plus three single ones.

## Is this a derive-stream change?

No. The random stream is the same draw for draw, and with today's library (`template` status
for pad_miura and tip_nail_scoop) every derived design is byte-for-byte the design of before:
the blind, MAP-Elites seed and library-run numbers are unchanged. Once pad_miura is usable,
`derive` output changes only for the draws that broke the cap (5 in 2,000 at seed 1001), which
were invalid before. `mutate` changes only through `retip` (a fitted Miura tip) and
`swap_family` on fingers whose tip has more than 2 parts.

For `docs/decisions/2026-10-20-palm-fit.md` (98.8 % at seed 1001) and the prereg draft
(`experiments/prereg/prereg-v1-draft.md`, item 3 of the descriptor questions, which cites it):
this change does not touch that figure. The same measurement at 90c0536 gives 93.5 % before
this change, the drop coming from the 103 "return_strip: yoke narrower than the strip"
rejections (the antagonist context added after the palm-fit entry), so the 98.8 % in the
prereg draft is stale for another reason (orchestrator).

## Tests

`tests/grammar/test_part_budget.py` (15): the chain budgets keep their figures (20, 11, 23, 13)
and the wrist reserve its 5; a known tip's reservation; tip counts from the templates; finger
counts sum to the design count on the eight fixtures; the fit takes Miura rows before segments,
whole rows and no more than needed; segments go when rows are spent, locks and anchors follow;
with pad_miura usable, 60 derived palms at seed 1001 all under the cap and every design under
the cap identical to the unfitted derive (one in 60 over the cap); today's registry derives none
over the cap; `retip` holds the cap.

## Open

- `tip_nail_scoop` cannot be made usable as it stands: on a 4.51 mm last section (seed 1001)
  `nail_scoop_geometry` raises in `rules._couple_tip` (`builds`) and again in
  `links.antagonist_context` (`pin_holes`), so `derive` and `validate` crash instead of
  rejecting. Found while measuring; not fixed here (a template and coupling question for its
  own entry).
- With pad_miura usable, the reservation of 2 per tip leaves the cap check to `_fit_parts`; if
  Miura tips become common in the elites, a larger reservation for palms that draw them is a
  stream change to weigh at `prereg-v1`.
