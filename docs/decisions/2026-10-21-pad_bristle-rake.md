# 2026-10-21: `pad_bristle` rake (batch-4 merges)

Brick: `pad_bristle` (family tip, status `template`), template `PadBristleCAD` in
`biogripper/compiler/cad/tips.py`. Decided by the cad-engineer (Opus) on the orchestrator's
dispatch of 2026-10-21, from the merges in `docs/decisions/2026-10-21-promotions-batch-04.md`
(section "pad_bristle (6)" and "Merge variants"). Open to change by Francis and the
brick-curator. Written by the cad-engineer, no Qwen code.

## Changes

| Change | Cards | After |
|---|---|---|
| new parameter `rake_deg` 0 to 40, default 0 | blk_backward_raked_bristle_friction_diode (rank 1: earthworm ventral setae, 45 deg in Zhou 2017, TPU A70 setae-like feet in Das 2025), blk_raked_fdm_bristle_legs_vibration_drive (rank 17: raked PLA legs clipped into angled grooves) | 6 parameters |
| rule: bristle force about 1/L^3 in `bristle_h_mm` | blk_length_tuned_flat_bristle_field (rank 7: 10 against 11.5 mm free length turns a field from soft to hard) | YAML note |
| rule: the coupon records layer height and print speed | blk_layer_height_tuned_tpu_95a_bristle (rank 13: as-printed TPU 95A 60.9 to 74.6 Shore A by settings) | coupon inspection |
| sources only | blk_anchor_drop_printed_hairline_pile (rank 9), blk_z_lift_drawn_upright_printed_hair (rank 11): toolpath routes, not parameters | none |

The clipped-in separate legs of rank 17 are not adopted: the brick is one TPU 95A part.

## Geometry

- **Lean**: the bristle tips lean toward the proximal end (-X) by `rake_deg` from the face
  normal. A stroke distal-first drags them tips trailing (they bend over and glide); the
  proximal return stroke meets them tips first (they dig in), the one-way drag of the setae that
  rakes debris out of a corner on the way back.
- **Construction**: each bristle is the `bristle_d_mm` circle at its root, 0.05 mm inside the
  base, swept along the lean to the tip plane, so every print layer (orientation `bristles_up`)
  is the same circle shifted by `layer height x tan(rake)`, the tips are flat at `bristle_h_mm`
  and the overhang is `rake_deg` from vertical: 40 at most against the brick's 50 degrees (the
  curator's reason for the range). The bristle crosses the base top at its root position.
- **Field**: the roots move distally by `bristle_h_mm tan(rake_deg)` so every tip stays over the
  pad inside the 0.5 mm end margins; the rows are counted on the shortened field. Where not even
  one row fits (short pads with tall bristles: 8 mm pad, 8 mm bristles at 40 deg), the rake is
  reduced to fit and `check()` says so (a validator warning): `rake(p)` gives the asked and the
  built rake. Bounding box unchanged: length x width x (base + `bristle_h_mm`).
- **Slenderness**: the existing check (over 8) now uses `bristle_h_mm / (bristle_d_mm
  cos^2 rake_deg)`: a leaning bristle is longer by 1/cos and, in the lean plane, thinner by cos
  (the printed layer is the full circle, the section across the axis is not). At the defaults
  (5 mm over 0.8 mm) 20 deg passes and 40 deg fails (10.6); 3 mm bristles pass at 40 deg.
- **`rake_deg` 0** runs the old code path: the upright cylinders, byte for byte (STL hashes of
  the defaults and every range end equal before and after).

Mass at the defaults (16 mm, 0.8 mm bristles 5 mm high at 2 mm pitch): 1.63 g at 0 deg, 1.61 g
at 20 deg, 1.59 g at 40 deg (fewer rows on the shortened field).

## Coupon

`hardware/calibration/coupons.yaml` `coupons.pad_bristle` (test `tip_drag`): `bristle_rake00`,
`bristle_rake20` (held out), `bristle_rake40`, all with 3 mm bristles so the 40 deg lean passes
the slenderness check. Inspection: the lean against a protractor, tips free, the slice's layer
height and speed and a Shore A reading of a TPU puck from the same plate. Drag at 5 N on
microfibre and the dry tile, 20 mm each way, three repeats; report the anisotropy
(proximal-first over distal-first), expected above 1 at 20 and 40 deg and about 1 at 0. Corner
test: 1 g of ground coffee in the inside-corner fixture, one return stroke, mass removed. Accept:
reported to the curator; `rake_deg` stays if the anisotropy at 20 or 40 deg is above 1.2.

## Checks run

- `tests/cad/test_merge_variants_b4.py`: range and default; `rake_deg` 0 equals the field
  without the parameter (volume and faces) with a clean check; rakes 10, 20, 40 on 8, 16 and 30
  mm pads (one valid solid, bounding box, built rake equals the asked one, distal tip row at
  the root row less `bristle_h_mm tan(rake)`, proximal tips inside the margin); the
  reduced-to-fit warning and its build; the slenderness rule at 20 and 40 deg; a watertight
  40 deg STL.
- `tests/cad/test_templates.py`: `pad_bristle` builds while `template`, defaults clean.

## What the bench needs (sim-engineer)

The tips bench places the bristle-tip contact cells from the parameters; with `rake_deg` > 0
they move proximally by `bristle_h_mm tan(rake_deg)` with the roots shifted distally (`rake(p)`
gives the built rake; the row count follows `build`). MuJoCo friction is isotropic, so the
friction-diode anisotropy is a coupon number; a directional friction model, or a lateral
compliance that differs by direction, is the sim-engineer's choice.
