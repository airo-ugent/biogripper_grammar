# 2026-10-21: `spool` flat pulley for the `tpu_strip` tendon

Brick: `spool` (`grammar/bricks/spool.yaml`, template `SpoolCAD` in
`biogripper/compiler/cad/actuator.py`). Geometry added (a `flat` drum) and two parameters added;
the `round` drum is unchanged. Decided by the cad-engineer (Opus) on the orchestrator's dispatch
of 2026-10-21, closing the Research Plan follow-up "the `spool` brick needs a flat-belt pulley
for the `tpu_strip` tendon" (`docs/research-plan.md`, from item 3 of the G1 list in
`docs/decisions/2026-10-15-promotions-batch-02.md`, cards blk_printed_tpu_flat_belt_finger_tendon
(34) and blk_flat_printed_tpu_strap_tendon (46)). Open to change by Francis and Remko (Task 26).
No Qwen code.

## Why

`route.tendon` offers `tpu_strip` (6 x 1.5 mm printed TPU strap, InstaGrasp), and 1,518 of
2,000 blind designs at seed 1001 carry at least one, but every spool was the cord drum: an 8 mm
drum with a 1.2 mm radial hole for a knot, which a 6 x 1.5 mm strip can neither enter nor be
anchored in. The strip needs a flat drum it can wind on in its own plane, guided at the sides,
and an anchor for its end.

## Parameters

| Parameter | Range | Default | Set by |
|---|---|---|---|
| `pulley` | round, flat | round | the compiler from the route's tendon (`effective.spool_context`: `flat` for `tpu_strip`, else `round`); a design may set it, a mismatch fails `check()` |
| `belt_clearance_mm` | 0.3 to 1.0 | 0.5 | flat only; side play of the strip each side between the flanges |

The strip's section is not a spool parameter: `effective.TPU_STRIP_MM` = (6.0, 1.5) mm (the
cards' as-built strip; the route has no strip parameters) reaches the template through the
compiler's context (`strip_w_mm`, `strip_t_mm`), in `assemble.compile_design` and in
`effective.brick_contexts` for the validator alike. `derive` draws neither new parameter
(`rules.SPOOL_CONTEXT_PARAMS`): the stream and the design JSON of a derived spool stay as they
were.

Range and default of `belt_clearance_mm`: TPU 95A prints wide (the `pad_miura` key note; about
0.1 to 0.2 mm per side on the H2D's TPU profile, to be measured) and the PLA flange faces of an
axis-vertical part are within about 0.1 mm, so under 0.3 mm a wide strip binds on the flanges.
Above 1.0 mm a 6 mm strip can skew by more than atan(2 / 6) = 18 degrees across the drum and
wind onto its own edge. 0.5 mm gives a 7.0 mm drum, 1 mm narrower than the cord drum, so the
flat spool (10.5 mm) is no taller than the round one (11.5 mm) the palm-fit bay sizing assumed.

## Geometry (`pulley: flat`)

Same frame and horn interface as the round drum: horn side -Z, 2 mm horn flange, the servo's
horn bolt circle and screw bores (`kit.servo`: XL330 four M2 on 8 mm, XM430 four M2.5 on 16 mm),
the 4.5 mm centre bore, the same counterbore rule (`bolt circle / 2 + counterbore / 2 + 0.8 mm
<= spool_radius_mm`, else the same error).

- **Drum**: `spool_radius_mm` (the strip's inner face), width strip width + 2
  `belt_clearance_mm`. The strip's centre line sits at r + t / 2 (`dims()["r_eff"]`, 10.75 mm
  at the default r 10 mm): the moment arm for the pull.
- **Flanges** (flanged, not crowned): lips `FLANGE_MM` + strip thickness = 3.5 mm over the drum,
  so one full wrap of strip stays 2 mm under the lip, as the cord does on the round drum. A
  crown centres an open belt running between two pulleys; this strip ends on the drum and winds
  on itself, where flanges guide it and a crown would make the radius vary across the strip.
  An estimate, not a measurement: a full curl of 30 degrees per joint at the route's largest
  offset (6 mm) over 11 joints takes 35 mm of strip, under one turn at r 7 mm (44 mm), so the
  strip should not wind over its own anchor; the coupon checks it.
- **Anchor**: a radial blind 2 mm hole at mid-width, 45 degrees from the screws (the farthest
  from both neighbours), for a 2 mm steel dowel through a hole in the strip's end (or the
  strip's own push-fit pin, as InstaGrasp anchors it), sunk 0.2 mm under the strip's outer
  face. Depth: the radial room down to where the hole keeps 0.8 mm (PLA/PETG `min_wall_mm`) to
  the centre bore and to every screw bore, at most 4 mm; dowel length floor(room + t - 0.2)
  mm. The counterbores stop 0.8 mm above the hole (from the horn face: 2 mm flange + half the
  drum + 1 mm pin radius + 0.8 mm = 7.3 mm at the defaults), so beside the hole only the screw
  bore runs: on the XL330 a full-depth counterbore would leave 1.5 mm of room at r 7.2 mm, the
  stopped one 3.4 mm. The horn screws are longer (grip 7.3 mm against 2.0 mm on the round
  drum, so M2 x 10 rather than M2 x 4 or 5 on the XL330; at Task 26 with the horn drawing).
  `check()`: an error under 2.0 mm of engagement (one pin diameter); none occurs in the YAML
  range for either servo (XL330 at r 7.0 mm: 3.17 mm of room, a 2.7 mm hole, dowel 2 x 4;
  from r 7.8 mm, and on the XM430 from r 7 mm: 3.95 to 4 mm, a 3.7 mm hole, dowel 2 x 5).
- **Checks**: `pulley: round` with a `tpu_strip` tendon, or `flat` with a cord, fails
  `brick_geometry` (only reachable by an explicit design parameter, since the context sets the
  matching pulley).
- **Hardware**: one BOM row `spool_anchor_pin` (`steel_dowel_2x<len>`) for a flat spool; none
  for a round one, as before.

At the defaults (XL330, r 10 mm): 27 mm across the flanges (round 24 mm), 10.5 mm tall, 3,705
mm3 (round 3,314 mm3); r 15 mm 8,213 against 8,038 mm3.

## Round drum unchanged

`SpoolCAD.dims` returns the same dimensions for `round` (three keys added: `pulley`, `drum_h`,
`r_eff`) and `build` runs the same code. Checked byte for byte (sha256 of the exported STL,
before at 90c0536 and after): 24 grid spools (XL330, XC330, XM430 at r 5, 7, 7.2, 8.5, 10, 11.5,
12.75, 15 mm, the round context keys added after) and the 19 spool parts of the eight
`tests/fixtures/*.json` designs compiled whole (all nylon routes, so all round): 43 of 43
identical. The blind stream at seed 1001 (2,000 draws): 2,000 of 2,000 design_ids identical,
validity 93.5 % before and after, no spool error among the rejections, with 1,518 designs now
compiling flat spools for their strip tendons.

## Tests

`tests/cad/test_spool_pulley.py` (63): YAML parameters; the context per tendon kind; the round
drum's STL bytes do not change with the context keys (both servos); flat drum valid single
solid with its bounding box within 0.3 mm over 2 servos x 6 radii x 3 clearances; watertight
STL; anchor depth >= 2 mm and 0.8 mm walls to the centre and screw bores over the radius range,
counterbore floor; the anchor hole is cut (point probes); dowel rows and every check message; a
strip design compiles a flat, watertight spool with the dowel row and validates without spool
errors, a cord design stays round with no dowel, and explicit mismatches fail `validate`;
`derive` writes no pulley parameter. Existing `tests/cad/test_templates.py` (spool box and horn
pattern at the YAML defaults, round) and `tests/cad/test_coupler.py` (the coupler's spool, round)
pass unchanged.

## Not done, for others

- MJCF (sim-engineer): the spool's moment arm for a strip tendon is r + t / 2
  (`SpoolCAD.dims()["r_eff"]`), not `spool_radius_mm`; `build_mjcf` and `readiness` still use
  the radius.
- The route's channel for a strip is a round hole of 4 to 5 mm (`ROUTE_CHANNEL_MM`,
  validator `TENDON_MIN_CHANNEL`), which a 6 x 1.5 mm strip does not pass (its diagonal is
  6.2 mm). Either the strip is narrower than the cards' 6 mm (with 0.15 mm play a 4 mm channel
  passes at most 3.4 x 1.5 mm, a 5 mm channel 4.5 x 1.5 mm) or the channel becomes a slot: a `route` question
  (cad-engineer, with an entry); the drum follows `TPU_STRIP_MM` either way.
- No calibration coupon yet for the flat drum (anchor pull-out, strip tracking over 1,000
  cycles); the spool has no coupon family (`coupons.SKIP_PARTS`).
- Pretension (`pretension_mm`) and the closed `loop` drive from the same G1 item stay open.
