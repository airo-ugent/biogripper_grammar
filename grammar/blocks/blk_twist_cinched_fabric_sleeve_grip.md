---
id: blk_twist_cinched_fabric_sleeve_grip
name: Twist-cinched fabric sleeve grip
organism: none (fabric-tube gripper; the device part is a sleeve closed at its distal
  end and twisted about a core)
structure: A tubular sleeve of low-stretch fabric, closed at the far end and slipped
  over a rotating core carried by the fingers, with an elastic or foam-padded variant.
  Rotating the core twists one rim of the tube relative to the other.
function: Envelops a soft, fragile object (a blackberry on the vine) with near-uniform
  pressure instead of a point pinch, detaches it, and releases it again by reversing
  the twist; reported at 82 percent detach and 95 percent release success.
mechanism: 'Twisting an inextensible tube shortens and narrows it, so the stored torsion
  is spent closing the circumference evenly around whatever is inside - contact pressure
  is distributed over the whole envelope rather than concentrated at two pads. Sleeve
  extensibility is the design knob: the authors built three, foam padding, spandex
  and food-safe cotton cheesecloth, differing in elasticity and compressibility, and
  compared them on damage and success rate. Release is the reverse rotation, which
  makes it a media-change mechanism: a fouled wipe sleeve comes off by untwisting.'
bio_scale_mm:
- 15.0
- 60.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
parameters:
- name: sleeve material class
  min: null
  max: null
  unit: category
  note: foam padding, spandex and cotton cheesecloth in the source, i.e. an extensibility
    sweep from stretchy to inextensible; the abstract is the only text I had, no moduli
    given
- name: sleeve inextensional diameter
  min: null
  max: null
  unit: mm
  note: not in the abstract; set by the object to be enveloped, verify in the PDF
- name: sleeve length
  min: null
  max: null
  unit: mm
  note: not in the abstract
- name: applied twist angle
  min: null
  max: null
  unit: deg
  note: the closure input; not quantified in the abstract, and it is what a template
    would sweep
- name: twist rate
  min: null
  max: null
  unit: rev/s
  note: motor-driven; not in the abstract
- name: core-to-sleeve friction pairing
  min: null
  max: null
  unit: dimensionless
  note: 'implicit: the core must not slip inside the sleeve or no tension builds'
references:
- doi: 10.1109/lra.2024.3505813
  arxiv: '2403.17099'
  title: 'Berry Twist: a Twisting-Tube Soft Robotic Gripper for Blackberry Harvesting'
  year: 2024
  resolved: true
tags:
- wrap
- grasp
- conform
- capture
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'MERGE candidate with blk_twist_to_wrap_inextensible_fabric_sleeve (same paper)
  and it sits next to blk_twist_stored_into_a_helical_wrap and blk_hook_and_loop_cinch_strap_joint.
  The new content is only the sleeve-material sweep (foam padding / spandex / cheesecloth)
  as the parameter a template should span, plus the untwist-to-release direction,
  which is what makes it usable as a wiping-media quick-change: slip a microfibre
  or foam sleeve over a printed helical core, cinch it by rotating the core against
  a held distal rim, and reverse to dump the dirty medium. Evidence is weak: abstract
  only, no full text supplied for this hit, and neither print process nor a single
  dimension is stated, so both evidence lists are empty and the parameter values are
  null; a curator should pull the PDF before this goes near a template. A printed
  version I would try is a PETG or TPU helical mandrel carrying a replaceable real
  cloth sleeve, or a print-in-place tubular TPU mesh in the spirit of blk_fdm_printed_tpu_woven_fabric_skin
  - that is my extrapolation, not the source''s. Actuation is motorized twisting,
  so it satisfies batch-3 criterion 2. bio_scale_mm [15, 60] is my estimate of the
  device and fruit scale (no size in the abstract) and print_scale_mm [40, 90] one
  finger-length sleeve on the host gripper; both flagged as unsourced. Seed m002,
  source arXiv.'
provenance:
  query: fabric gripper
  seed: m002
  source: arxiv
  worker: m002
  batch: 3
---

# Twist-cinched fabric sleeve grip

Organism: none (fabric-tube gripper; the device part is a sleeve closed at its distal end and twisted about a core).

Structure. A tubular sleeve of low-stretch fabric, closed at the far end and slipped over a rotating core carried by the fingers, with an elastic or foam-padded variant. Rotating the core twists one rim of the tube relative to the other.

Function. Envelops a soft, fragile object (a blackberry on the vine) with near-uniform pressure instead of a point pinch, detaches it, and releases it again by reversing the twist; reported at 82 percent detach and 95 percent release success.

Mechanism. Twisting an inextensible tube shortens and narrows it, so the stored torsion is spent closing the circumference evenly around whatever is inside - contact pressure is distributed over the whole envelope rather than concentrated at two pads. Sleeve extensibility is the design knob: the authors built three, foam padding, spandex and food-safe cotton cheesecloth, differing in elasticity and compressibility, and compared them on damage and success rate. Release is the reverse rotation, which makes it a media-change mechanism: a fouled wipe sleeve comes off by untwisting.

Scale: organism 15 to 60 mm; proposed brick 40 to 90 mm.

References:
- Berry Twist: a Twisting-Tube Soft Robotic Gripper for Blackberry Harvesting (2024), doi:10.1109/lra.2024.3505813

Notes. MERGE candidate with blk_twist_to_wrap_inextensible_fabric_sleeve (same paper) and it sits next to blk_twist_stored_into_a_helical_wrap and blk_hook_and_loop_cinch_strap_joint. The new content is only the sleeve-material sweep (foam padding / spandex / cheesecloth) as the parameter a template should span, plus the untwist-to-release direction, which is what makes it usable as a wiping-media quick-change: slip a microfibre or foam sleeve over a printed helical core, cinch it by rotating the core against a held distal rim, and reverse to dump the dirty medium. Evidence is weak: abstract only, no full text supplied for this hit, and neither print process nor a single dimension is stated, so both evidence lists are empty and the parameter values are null; a curator should pull the PDF before this goes near a template. A printed version I would try is a PETG or TPU helical mandrel carrying a replaceable real cloth sleeve, or a print-in-place tubular TPU mesh in the spirit of blk_fdm_printed_tpu_woven_fabric_skin - that is my extrapolation, not the source's. Actuation is motorized twisting, so it satisfies batch-3 criterion 2. bio_scale_mm [15, 60] is my estimate of the device and fruit scale (no size in the abstract) and print_scale_mm [40, 90] one finger-length sleeve on the host gripper; both flagged as unsourced. Seed m002, source arXiv.
