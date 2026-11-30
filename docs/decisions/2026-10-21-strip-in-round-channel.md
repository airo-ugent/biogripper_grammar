# 2026-10-21: the `tpu_strip` tendon is sized to pass the round route channel

Bricks: `route` (its `tpu_strip` tendon: section rule; no parameter or range change), `spool`
(flat drum width follows; geometry change for strip routes only). Decided by the cad-engineer
(Opus) on the orchestrator's dispatch of 2026-10-21 (item 3), from the open point of
`docs/decisions/2026-10-21-spool-flat-pulley.md`. Open to change by Francis and Remko (Task 26).
No Qwen code.

## Problem

`route.tendon: tpu_strip` is a 6 x 1.5 mm printed TPU strap (InstaGrasp, cards
blk_printed_tpu_flat_belt_finger_tendon and blk_flat_printed_tpu_strap_tendon), routed through
the segments' round channel of `channel_mm`, 4 to 5 mm for a strip (`rules.ROUTE_CHANNEL_MM`,
validator 2). A rectangle passes a round hole only if its diagonal does: 6 x 1.5 mm has a
6.18 mm diagonal, so no strip channel passed it.

## Options weighed

1. **Slot channel** (a `channel_shape: slot` on `route`, every segment, root and tip cutting a
   6.3 x 1.8 mm slot and reporting it in `channel_ports`): keeps the cards' strip, adds width
   floors to every section coupling (slot + two 1.2 mm walls, 8.7 mm, which a 4 mm bead chain or
   a narrow log-spiral end cannot give), and every strip design's segments change.
2. **Larger round channel** (strip channels up to 6.5 mm): one range change, but every segment
   floor coupled to the channel rises (vertebra height and pitch floors, flexure and rolling
   widths), the 1,518 strip designs of 2,000 at seed 1001 change, and the bigger hole costs the
   segments section.
3. **Strip sized from the channel** (chosen): the strip is the widest that passes the drawn
   round channel. No segment, root or tip geometry changes, no draw changes, no parameter is
   added; only the spool's flat drum (made this morning, never printed) follows the width.

## Rule

`effective.strip_section_mm(channel_mm)`: thickness 1.5 mm (the cards'), width the largest
0.1 mm step with diagonal + 2 x `STRIP_PLAY_MM` <= channel, play 0.15 mm per side (TPU prints
wide by about 0.1 to 0.2 mm per side and holes print small; the fit is a calibration item),
capped at the cards' 6 mm:

| channel_mm | 4.0 | 4.5 | 5.0 |
|---|---|---|---|
| strip | 3.3 x 1.5 | 3.9 x 1.5 | 4.4 x 1.5 |
| section, of 6 x 1.5 | 4.95 mm2, 55 % | 5.85 mm2, 65 % | 6.6 mm2, 73 % |
| flat spool drum / height | 4.3 / 7.8 mm | 4.9 / 8.4 mm | 5.4 / 8.9 mm (was 7.0 / 10.5) |

- `spool_context` gives the flat drum this width from the route's channel (the compiler and
  the validator alike); without a channel in the route parameters, the cards' 6 mm (the
  template's standalone default, unchanged). The anchor dowel and every spool check pass at all
  three widths for both servos over the radius range (dowel 2 x 4 at r 7 to 7.2 mm, 2 x 5 above).
- The compile records the strip: the tendon's BOM row gets `section_mm` [w, t], and
  `channels.json` gets `strip_tendons` per finger (tendon index, channel, section). Both only for
  strip routes, so cord-route outputs are unchanged.
- The validator keeps its 4 mm floor (`TENDON_MIN_CHANNEL`), which is the 3.3 mm strip.

## What the finger's stiffness does

- Segments, roots, tips and the return strip are unchanged, so the passive joint stiffness and
  the antagonist's return moment are as before.
- The strip's own flexural rigidity E w t^3 / 12 drops from 43.9 to 24.1 to 32.2 N mm2 (E 26 MPa,
  `hardware/calibration/params.yaml`, a default, not measured): negligible against the segments
  either way.
- What changes is the tendon's axial stiffness EA, from 234 N to 129 N (4 mm channel) to 172 N
  (5 mm). With the servo holding, a tip load is resisted in series with the tendon's stretch,
  so the finger's stiffness against it scales with EA (55 to 73 % of the 6 mm strip's); at the
  same pull the strip stretches more: at the XL330 stall pull over a 7 mm spool (74 N, palm-fit
  entry) 57 % strain at 3.3 mm and 43 % at 4.4 mm (32 % for 6 mm); at the median 12.75 mm spool
  (41 N) 32 % and 24 % (18 %). These strains are high for TPU 95A in any of the three widths;
  the cards' strip was already an elastic tendon. The anchor hole leaves 0.65 mm of strip each
  side of the 2 mm dowel at 3.3 mm (1.2 mm at 4.4 mm): the strip's end needs a widened tab or a
  smaller pin, a coupon item.

## Cord routes unchanged

Eight `tests/fixtures/*.json` designs compiled whole on main (c95fad9) and on this branch, with
every template call's parameters recorded: for the cord routes the parameters of all 269 parts,
the BOM and `channels.json` are identical and every B-rep volume is equal. 249 of the 269 STLs are
byte-identical; the other 20 (vertebra segments and pad_core tips) also differ between two runs
of main itself (16 of 148 parts on two fixtures, the tessellation is not reproducible run to run
for those templates), and their templates (`vertebra.py`, the pad_core class in `tips.py`) are
untouched. The STL bytes are thus as identical as main is to itself. With the routes turned into
4.5 mm strips the only geometry change is the 19 spools (narrower drum).

Blind stream (seed 1001, 2,000 draws): no `derive` change, 0 design_ids changed, validity
1,973 (98.65 %) with or without this item.

## Tests

`tests/grammar/test_strip_channel.py` (26): widths at 4, 4.5, 5 and 7 mm and none in a cord
channel; over 21 channels in 4 to 5 mm the strip's diagonal + play fits and the next 0.1 mm does
not; `spool_context` follows the channel; derived strip spools at seed 1001 take their route's
width; a compiled strip design has the narrower flat drum, the BOM section, `strip_tendons` in
`channels.json` and every segment tendon port wide enough; a cord design carries neither.
`tests/cad/test_spool_pulley.py`: the compiled strip spool's height now follows the 4.5 mm
channel's strip.

## For others (the orchestrator passes these on)

- MJCF (sim-engineer): the spool moment arm for a strip is r + t / 2 (`SpoolCAD.dims()["r_eff"]`,
  spool entry); if the tendon is to be elastic, its stiffness is E w t / L with the section from
  `strip_section_mm(channel_mm)` (or the BOM row's `section_mm`); the moment arm in the channel
  is the channel centre, unchanged.
- Readiness: a rule that the strip's diagonal + 2 x 0.15 mm fits every tendon port it passes
  (`channels.json` `strip_tendons` against the ports' `diameter_mm`); and the strain at the
  servo's stall pull as a warning.
- Calibration (Task 18 fit classes): the 0.15 mm play, a strip coupon (pull through a 4 mm
  printed channel over 30 degree joints, anchor tear-out at 3.3 mm).
- A `jamming_string` chain ignores the route's channel (its bead hole is sized from
  `string_mm`), so a strip on a bead chain has no channel at all; a grammar rule (no strip on a
  bead chain) is a separate question.
