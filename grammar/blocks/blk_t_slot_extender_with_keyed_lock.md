---
id: blk_t_slot_extender_with_keyed_lock
name: T-slot extender with keyed lock
organism: None - printed adjustability hardware bridging the split palm of an e-NABLE
  body-powered hand
structure: A T-beam strip running in a matching T-slot across a palm split in two,
  with three strip heights giving three discrete span settings, plus a separate printed
  lock part that keys into the far side of the slot so the assembly cannot come apart.
  A hook-and-loop layer replaces the original rigid palm underside so the width can
  change.
function: It lets one printed hand grow by adding palm width in steps instead of reprinting
  the whole device, and the lock part stops the slide working loose during use. For
  this library the transferable function is a printed slide-and-lock that holds a
  chosen span against pull-out and can be re-set without tools.
mechanism: 'The T-profile resists out-of-plane pull-out, so load across the split
  runs in shear along the beam flanks and in compression under the flange; which of
  the three heights is fitted sets how much span is added. The lock part removes the
  axial play that would otherwise let the beam walk out of the slot under repeated
  flexing. That is a two-stage hold: frictional seating in the slot first, positive
  mechanical stop second, so the joint cannot fail just by relaxing the interference.'
bio_scale_mm:
- 6.2
- 39.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence:
- split palm, three T-beam connectors, lock part, phalanges, pins, caps and gauntlet
  of the e-NABLE Unlimbited Phoenix design, printed by the community, material and
  process not stated in the text, Khalaf 2024
actuation:
- passive
- other
parameters:
- name: connector_length_mm
  min: 39
  max: 39
  unit: mm
  note: source-reported, fixed to match the original palm part
- name: connector_width_mm
  min: 6.2
  max: 6.2
  unit: mm
  note: source-reported; thin for FDM, see confidence
- name: step_height_mm
  min: 2.76
  max: 8.28
  unit: mm
  note: 'source''s three discrete heights: 2.76, 5.52, 8.28 mm'
- name: span_increment_percent
  min: 15
  max: 15
  unit: '%'
  note: 'source: each height adds 15% palm width'
- name: overall_scale_percent
  min: 100
  max: 145
  unit: '%'
  note: 'source: ten sizes at 5% steps for ages 3 to 16, grouped into three ranges
    (100-115, 115-130, 130-145)'
- name: finger_group_scale_percent
  min: 107.5
  max: 107.5
  unit: '%'
  note: 'source: the finger set supplied for the first width stage'
references:
- doi: 10.46254/gc02.20240080
  arxiv: null
  title: 'Proposed Design for Adjustability: Body Powered Prosthetic Hand'
  year: 2024
  resolved: true
tags:
- lock
- grasp
confidence: 0.85
status: verified
restricted: false
notes: 'The weakest fit with the lock and hold brief: this holds an assembled span,
  not a grasp, and the design is proposed and modelled rather than tested - the paper''s
  own conclusion defers functionality and comfort checks to future work. Kept because
  it is the only hit in the seed with a full numeric parameter set for a printed keyed
  slide lock, which is a real need for spacing pad carriers and finger roots on a
  mount, and because it documents the family''s only hook-and-loop substitution for
  a rigid palm underside (a compliant palm skin, relevant to seeds s060 and s064).
  OVERLAP: belongs against the mount family bricks (rm49, iso50) rather than any bio
  card; no bio card duplicates it. Doubt: a 6.2 mm web must be thickened for two-perimeter
  PETG, which breaks the 15%-per-step arithmetic, so the parameter set should be re-derived
  from the ratio, not the millimetres.'
provenance:
  query: prosthetic hand locking mechanism body-powered
  seed: s028
  source: s2
  worker: s028
  batch: 1
---

# T-slot extender with keyed lock

Organism: None - printed adjustability hardware bridging the split palm of an e-NABLE body-powered hand.

Structure. A T-beam strip running in a matching T-slot across a palm split in two, with three strip heights giving three discrete span settings, plus a separate printed lock part that keys into the far side of the slot so the assembly cannot come apart. A hook-and-loop layer replaces the original rigid palm underside so the width can change.

Function. It lets one printed hand grow by adding palm width in steps instead of reprinting the whole device, and the lock part stops the slide working loose during use. For this library the transferable function is a printed slide-and-lock that holds a chosen span against pull-out and can be re-set without tools.

Mechanism. The T-profile resists out-of-plane pull-out, so load across the split runs in shear along the beam flanks and in compression under the flange; which of the three heights is fitted sets how much span is added. The lock part removes the axial play that would otherwise let the beam walk out of the slot under repeated flexing. That is a two-stage hold: frictional seating in the slot first, positive mechanical stop second, so the joint cannot fail just by relaxing the interference.

Scale: organism 6.2 to 39 mm; proposed brick 30 to 90 mm.

Other print evidence (not FDM):
- split palm, three T-beam connectors, lock part, phalanges, pins, caps and gauntlet of the e-NABLE Unlimbited Phoenix design, printed by the community, material and process not stated in the text, Khalaf 2024

References:
- Proposed Design for Adjustability: Body Powered Prosthetic Hand (2024), doi:10.46254/gc02.20240080

Notes. The weakest fit with the lock and hold brief: this holds an assembled span, not a grasp, and the design is proposed and modelled rather than tested - the paper's own conclusion defers functionality and comfort checks to future work. Kept because it is the only hit in the seed with a full numeric parameter set for a printed keyed slide lock, which is a real need for spacing pad carriers and finger roots on a mount, and because it documents the family's only hook-and-loop substitution for a rigid palm underside (a compliant palm skin, relevant to seeds s060 and s064). OVERLAP: belongs against the mount family bricks (rm49, iso50) rather than any bio card; no bio card duplicates it. Doubt: a 6.2 mm web must be thickened for two-perimeter PETG, which breaks the 15%-per-step arithmetic, so the parameter set should be re-derived from the ratio, not the millimetres.
