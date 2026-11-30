# 2026-10-20: batch-3 merge variants in the templates

Bricks: `jamming_string` and `ratchet` (one parameter each, geometry added); `pad_bristle`,
`route`, `tip_bistable`, `flexure`, `pad_microspine`, `log_spiral`, `wrist`, `pad_scales` (YAML
comment only, no parameter or geometry change). `pad_plain` and `pad_tread` have their own
entries (`2026-10-20-pad_plain-split.md`, `2026-10-20-pad_tread-template.md`). Decided by the
cad-engineer (Opus) on the orchestrator's dispatch of 2026-10-20 06:25, from the merges in
`docs/decisions/2026-10-20-promotions-batch-03.md`; open to change by Francis and the
brick-curator. Written by the cad-engineer, no Qwen code. `wrist` gets a comment line only.

## Implemented

| Brick | Change | Cards | Parameters after |
|---|---|---|---|
| `jamming_string` | `collar` none \| tpu (default none): a TPU 95A washer on the string between each pair of beads (parts `c00`...), as wide as the bead flat, 0.2 mm thinner than the gap between the flats, printed flat (`proximal_down`); beads keep `material`; no washer (and a "reduced to fit" warning) where the gap is under 1.0 mm or the ring wall under 0.8 mm | blk_tension_jammed_compliant_tpu_knuckle, blk_tendon_jammed_compliant_bead_hinge (Westermann 2025) | 6 |
| `ratchet` | `release` none \| cable_pawl (default none): two 0.6 mm slits through the pawl block's slot roof free a tongue that carries the pawl tooth (rooted 1.5 mm behind the proximal face, free at the distal face); a 2.6 x 2.0 mm eyelet boss with a 1.0 mm cross hole on its free end takes a release cable (BOM `ratchet_release_cable`, nylon 0.7, 300 mm) | blk_resettable_perching_tendon_lock_ratchet (Broers and Armanini 2024) | 4 |

Defaults reproduce the old parts exactly (`tests/cad/test_merge_variants.py`). The validator's
part count (`effective.parts_of`) counts the collars (pinned to `parts()` in
`tests/cad/test_assemble.py`). A default collar string adds `bead_count - 1` parts per
segment: an eight-bead segment goes from 8 to 15 parts, so the 60-part budget caps collar
designs early.

The collar thickness rule: Westermann's collars are 83A and bear load from the first newton;
ours are 95A with 0.2 mm of rest slack, so the beads slide freely until the string closes the
slack. The coupon `js_b8_collar` (PLA beads, TPU collars, `coupons.py` extras) reports the
stiffness gain per newton of tension against `js_b8`. The release: `ratchet_release` (PETG)
measures the release force on the hanging scale (source 1.6 to 2.6 N with an aluminium wheel)
and the hold force with the cable slack.

## Recorded, not implemented (open variants)

- **`jamming_string` `spacer` sprung_hinge and `offset_deg` 0 | 90** (blk_tendon_jammed_vertebral_bead_column,
  blk_sprung_bead_chain_that_tendon_jams; Walker and Giorgio-Serchi 2024). Two TPU posts per
  bead pair, on a hinge line across the string, pressed into sockets in the facing flats, the
  post pair turned 90 deg at alternate joints for `offset_deg: 90`. It does not fit the brick:
  the bead flats are 2.1 to 6.3 mm across over the bead range (4 to 12 mm spheres cut to
  0.85 d), and two 1.8 mm sockets with 0.8 mm walls beside a 1.0 mm string channel need about
  6.2 mm, so only the largest beads hold them; the source's beads are 26 x 38 mm blocks, and
  separate posts add 2 (n - 1) parts per segment. It needs block beads, which is a different
  template (or a `bead_shape` choice), and the curator's view on the part budget.
- **`route` `guide` screwed_node** (blk_bolted_cable_guide_nodes_on_tendon): guides screwed on the
  outside of each segment need screw bosses on every segment family; `RouteCAD` is a BOM liner
  and the channels are cut in the segments. Open, with the segment templates.
- **`route` neutral-line routing** (blk_neutral_line_tendon_precompression): distal tendons down
  the proximal segments' axis, breaking out at their own segment. A compiler routing rule
  (`effective.segment_context`, the channel placement), not a route parameter; it pairs with
  the jamming strings and goes to whoever owns the routing.
- **`tip_bistable` `form` ribbon_pair** (blk_prestressed_ribbon_snap_pinch_cloth_cusp,
  blk_bistable_snap_pinch_gathers_fabric_cusp): two PETG ribbons pin-locked 20 to 40 mm of
  prestress apart, 15 mm wide, over an 86 mm span in the source. Our tip is 8 to 30 mm long, so
  the ribbon pair is a larger tip or a palm-level part, with radiused ribbon corners (cracking
  starts there) and a PETG ribbon coupon first. blk_flytrap_lobe_fdm_printed_in_tpe (0.90 to
  1.30 mm lobes) supports the `snap_n` thickness law (0.6 to 1.5 mm) as is.
- **`wrist` `return` clock_spring** (blk_clock_spring_as_the_tendon_antagonist): a clock spring
  needs a rotation axis with an arbor; `wrist` is a continuum stack of notched segments. It
  belongs to a pin-jointed wrist (none in the library yet) or to `dxl_wrist`'s output side.
- **`flexure` `monolithic`** (blk_print_in_place_notched_tarsal_chain, blk_insect_tarsus_pad_finger_chain):
  sources for the batch-2 open variant; one part for a run of segments needs a compiler change.

## Sources only (no change)

- `pad_bristle` (6): the string-drawn and bridged routes (a toolpath, not build123d geometry;
  a print-route question for the slicer wrapper), raster-steered TPU cantilevers (with
  `bristles_up` the layers lie across the bending direction: the coupon must check root
  fatigue), the gap-sized rule (envelope 1.25 to 1.71 times the gap, a composition rule for the
  inside-corner pair) and the softer-bristle rule (bounds `bristle_d_mm` against the cleaned
  surface; a task-level check).
- `pad_microspine` (2): sources for the pause-and-insert route and `steel_insert`.
- `log_spiral` (1), `pad_scales` (1): sources.

## Checks run

- `tests/cad/test_merge_variants.py` (9 tests): parameter counts at most eight for every brick
  touched today; the unchanged bricks keep their parameter sets; `jamming_string` defaults
  unchanged; collars per bead material (15 parts, size, TPU, orientation, compound length,
  watertight); the collar rule over the 2^3 corners of pitch, bead and string; the release
  pawl (single valid solid, eyelet height, BOM cable, watertight, both pitch ends, enum
  rejected), the tongue free at the distal end.
- `tests/cad/test_assemble.py` part-count cases for collars (built and not), the release pawl,
  `pad_tread` and `pad_core`.
- A scratch design (not a fixture; design 0fbc3daf3e43: a four-bead PLA jamming segment with TPU
  collars and five vertebrae, a PETG ratchet with the release after it, a taped pad_plain at 30 %
  infill): validator ok (warnings only), compile 31 parts, slice ok (collar 6.6 min 0.06 g, pawl
  8.3 min 0.27 g); BOM lists the cable and the tape. DfM fails on `f0_ratchet_strip` (0.28 mm),
  the unchanged strip's sharp saw-tooth crests; see the findings below. The release pawl's
  thinnest wall is 1.01 mm (the first eyelet, 2 x 1.6 mm, left 0.3 mm over the hole: it was
  enlarged before the commit).

## Findings outside these templates

- `RatchetCAD.strip` fails the DfM thickness check in every material (0.28 mm at the tooth
  crests); a ratchet design cannot pass DfM today. A crest land of 0.8 mm would fix it and is a
  ratchet geometry change for its own entry.
- `validate.finger_length_mm` sums `pitch_mm` (9 mm for an eight-bead jamming segment), while
  `chain_lengths_mm` and the compiler use `chain_length` (72 mm), so a finger of jamming strings
  is rejected as too short. The validator's owner should use `chain_lengths_mm` there.
- The four new sampled parameters of today (`pad_plain.infill_pct` and `skin`,
  `jamming_string.collar`, `ratchet.release`) shift the seeded blind stream: `sample_blind(4,
  1001)` now needs 10,319 rejected draws (1,457 on main; three-finger iso50 draws are valid at
  about 0.1 %), over the 2,000 x n cap, so `tests/search/test_budget.py::test_blind_count_rule_reproduces_the_old_budget`,
  `tests/agents/test_rounds.py::test_selection_checks` and `::test_cli_round`, and
  `tests/agents/test_swarm.py::test_propose_schema_escalation` fail. Dropping the four keys
  in memory reproduces main's four designs exactly. No geometry is wrong; the fix (a larger
  draw cap or new seeds in those tests) belongs to their owners. Collars also raise the share
  of blind draws over the 60-part cap (538 against 457 in 1,500 three-finger draws).
