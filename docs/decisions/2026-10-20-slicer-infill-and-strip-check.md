# 2026-10-20: per-part infill reaches the slicer; the validator checks the return strip

Dispatched by the orchestrator on 2026-10-20 09:20 to close two gaps of this week's notes:
`docs/decisions/2026-10-20-pad_plain-split.md` ("`infill_pct` reaches the mass, the MJCF
density and the benches today, not the slicer") and `docs/decisions/2026-10-20-parameter-ranges.md`
("The return strip is the one brick the compiler checks with parameters the validator cannot
know"). No template geometry and no parameter range changes. Open to change by Francis and the
cad-engineer.

## 1. Infill to the slicer

- `PartRecord.slicer` (in `compile.json`): process-profile overrides from the brick parameters
  the design sets explicitly, mapped by `SLICER_PARAMS` (`biogripper/compiler/cad/base.py`):
  `infill_pct` -> `sparse_infill_density`, and `wall_loops` -> `wall_loops` reserved for a
  brick that gains a wall count. The brick default is not passed: a part without a setting
  prints with its material profile (TPU 95A 8 %), so existing designs print as before. The mass
  model and the MJCF take an absent `infill_pct` as 15 %; that mismatch predates this entry and
  is left for Francis and the sim-engineer (one line in `slicer_settings` would pass the
  default too, at the cost of changing every default print).
- `biogripper slice` groups parts by material and settings (`group_tag`: `tpu95a-infill30`),
  writes one derived process profile per group into its profile overlay and slices each group
  onto its own plates. Per-object settings on one plate were tried and do not work through the
  CLI (docs/kit/printing.md, "Per-part slicer settings").
- Calibration coupons built from a brick's own parameters (`coupons._rec`, segments and tips)
  carry the coupon's `infill_pct` the same way; `coupons_cli.plate_contents` groups as the
  wrapper does.
- Check (first finger, tip and vertebrae at one value): the 12-part TPU group plate 14.43 g at
  10 %, 19.99 g at 60 %; `f0_seg00` 3.27 g and 5.27 g.

## 2. Return strip in the validator

- `links.antagonist_context(f, reg, ctx)` lays out the chain (root, segments, tip) from the
  effective parameters of `effective.brick_contexts`, through the functions the compiler now
  also calls (`links.link_part`, moved from `assemble._link_part`, `links.segment_length`,
  `links.chain_links`, `links.antagonist_params`). Templates' `pin_holes` are analytic; no part
  is built (0.85 ms per three-finger design, against 0.09 ms without).
- `brick_contexts(..., antagonists=True)` adds the antagonist's `length_mm`, `rise_mm` and
  `yoke_in_mm`, so `validate` runs `ReturnStripCAD.check` with the compiler's parameters and
  reports its message (`finger <i> antagonist: brick_geometry: return_strip: ...`). The
  validator skips it with `geometry=False`.
- The bed-length check (`bed_length_errors`) reads the compiled strip length when known: the
  blind metre-long strip (2ea185969dba) now reads 1008 mm (hole span + 2 x 3 mm), not the
  998 mm chain.
- What the template check can catch today: a hole under 1.0 mm above the contact face (cuts the
  crossbar) and a yoke narrower than the 6 mm strip. The yoke cheeks are a constant 1.2 mm
  (`STRIP_CHEEK_T_MM`), so no design can thin them below 0.8 mm; the strip length limit is the
  material's nozzle area on the diagonal (about 450 mm), not a fixed 250 mm.
- Tests: `tests/grammar/test_strip_context.py` (the validator's strip parameters equal the
  compiler's on seven fixtures; a tip pin moved to 0.5 mm under the dorsal face gives the same
  message in `validate` and `compile`).

## Orchestrator's note (2026-10-20 09:42)

Merged. On the default mismatch (mass model and MJCF assume 15 % infill when a design sets none,
the TPU profile prints at 8 %): the model follows the print, not the other way round. The next
pass on `biogripper/grammar/effective.py` makes the mass model and the MJCF read the material
profile's infill from `hardware/print-profiles/materials.yaml` when the design carries no
`infill_pct`, so every default print and its model agree; no print setting changes.
