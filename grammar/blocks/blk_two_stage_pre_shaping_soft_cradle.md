---
id: blk_two_stage_pre_shaping_soft_cradle
name: Two-stage pre-shaping soft cradle
organism: None reported by the source (the finger shape is inspired by the handed-shearing
  auxetic actuator; the handled objects are fruit and vegetables)
structure: 'Three soft fingers mounted on linear guides, driven by two separate motors:
  the first slides the fingers apart or together to bracket the object size, the second
  closes them. The finger shells are pre-shaped so their contact face already matches
  the object before the squeeze starts.'
function: 'It holds produce firmly while keeping the surface load low enough not to
  bruise it, and needs far less positioning accuracy than a rigid or partly compliant
  jaw. For a cleaning tool this is the hold-a-wet-sponge branch of the problem: cradle
  the compliant body at even pressure instead of pinching it.'
mechanism: Pre-shaping grows the contact patch before force grows, so pressure spreads
  over the whole cradle instead of concentrating at the fingertips; under matched
  load the authors' finite-element comparison found markedly better pressure uniformity
  and grasp stability than plain passive compliance. The self-centring comes from
  the slide geometry, so no tactile sensing is required to place a soft object repeatably.
  Compliance is kept for impact and shape error, while the sizing stage prevents the
  over-crush that a plain wrap grasp on a sponge produces.
bio_scale_mm:
- 40.0
- 90.0
print_scale_mm:
- 45.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Fully functional prototype fabricated via additive manufacturing; the abstract names
  no process or material, so neither FDM nor resin can be claimed (Zhang 2026)
actuation:
- servo
- passive
parameters:
- name: pre-shape contact radius
  min: 20
  max: 60
  unit: mm
  note: proposed; should match the sponge or pad being carried, the source names no
    radius
- name: soft shell thickness
  min: 2
  max: 6
  unit: mm
  note: proposed; thick enough to spread load, thin enough to conform
- name: sizing slide travel
  min: 10
  max: 40
  unit: mm
  note: the first stage adapts to object size; no value in the abstract
- name: closure stroke
  min: 5
  max: 25
  unit: mm
  note: second stage, separate motor; proposed
- name: wrap angle per finger
  min: 90
  max: 180
  unit: deg
  note: proposed for a three-finger cradle around a compliant body
- name: auxetic cell size in the shell
  min: 4
  max: 12
  unit: mm
  note: proposed if the HSA-like rib is printed into the liner; source gives no cell
    size
- name: finger count
  min: 3
  max: 3
  unit: count
  note: 'stated: three-finger gripper'
references:
- doi: 10.1109/icra57385.2026.11696638
  arxiv: null
  title: Design and Validation of a Soft Self-Centering Gripper for Delicate Object
    Handling
  year: 2026
  resolved: true
tags:
- grasp
- conform
- wipe
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: the library already owns the auxetic contact idea in blk_handed_shearing_auxetic_twist_column,
  blk_auxetic_rib_conforming_contact_liner and blk_auxetic_lattice_orientation_tuned_caging,
  so this card''s only new element is the two-stage sequence (size first by sliding,
  then close) and the finite-element result that pre-shaping beats passive compliance
  on pressure uniformity. That result is the argument for a cradle rather than a pinch
  when the tool must hold a sponge. No organism, so bio_scale_mm is the handled object
  (produce), not a body part. Abstract only - this hit had no text_file - and the
  paper is dated 2026, so I could not check whether the prototype is FDM; the confidence
  penalty is for that unknown, not for printability of the shell.'
provenance:
  query: sponge grasp gripper compliant object
  seed: m010
  source: s2
  worker: m010
  batch: 3
---

# Two-stage pre-shaping soft cradle

Organism: None reported by the source (the finger shape is inspired by the handed-shearing auxetic actuator; the handled objects are fruit and vegetables).

Structure. Three soft fingers mounted on linear guides, driven by two separate motors: the first slides the fingers apart or together to bracket the object size, the second closes them. The finger shells are pre-shaped so their contact face already matches the object before the squeeze starts.

Function. It holds produce firmly while keeping the surface load low enough not to bruise it, and needs far less positioning accuracy than a rigid or partly compliant jaw. For a cleaning tool this is the hold-a-wet-sponge branch of the problem: cradle the compliant body at even pressure instead of pinching it.

Mechanism. Pre-shaping grows the contact patch before force grows, so pressure spreads over the whole cradle instead of concentrating at the fingertips; under matched load the authors' finite-element comparison found markedly better pressure uniformity and grasp stability than plain passive compliance. The self-centring comes from the slide geometry, so no tactile sensing is required to place a soft object repeatably. Compliance is kept for impact and shape error, while the sizing stage prevents the over-crush that a plain wrap grasp on a sponge produces.

Scale: organism 40 to 90 mm; proposed brick 45 to 90 mm.

Other print evidence (not FDM):
- Fully functional prototype fabricated via additive manufacturing; the abstract names no process or material, so neither FDM nor resin can be claimed (Zhang 2026)

References:
- Design and Validation of a Soft Self-Centering Gripper for Delicate Object Handling (2026), doi:10.1109/icra57385.2026.11696638

Notes. Overlap: the library already owns the auxetic contact idea in blk_handed_shearing_auxetic_twist_column, blk_auxetic_rib_conforming_contact_liner and blk_auxetic_lattice_orientation_tuned_caging, so this card's only new element is the two-stage sequence (size first by sliding, then close) and the finite-element result that pre-shaping beats passive compliance on pressure uniformity. That result is the argument for a cradle rather than a pinch when the tool must hold a sponge. No organism, so bio_scale_mm is the handled object (produce), not a body part. Abstract only - this hit had no text_file - and the paper is dated 2026, so I could not check whether the prototype is FDM; the confidence penalty is for that unknown, not for printability of the shell.
