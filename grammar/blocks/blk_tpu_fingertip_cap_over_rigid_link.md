---
id: blk_tpu_fingertip_cap_over_rigid_link
name: TPU fingertip cap over rigid link
organism: None reported - soft printed rubber fingertips fitted to a rigid printed
  anthropomorphic hand
structure: 'Two separate filament prints assembled: a hard palm and finger links that
  carry the loads, and soft rubber fingertips in flexible filament that slip over
  the tips. The paper attributes this to being able to print soft flexible filaments
  such as Ninjaflex directly, and names both the hard palm and the soft fingertips
  among the printed parts.'
function: 'It gives the tips a compliant, high-grip contact surface for power and
  precision grasps while leaving the structure rigid and the tip itself a consumable:
  damage is repaired by reprinting a part on a standard ~250 USD printer in-house
  instead of sending the hand away. For cleaning duty the same removable cap is where
  a pad, bristle array or media mount would live.'
mechanism: The elastomer shell flattens and shears against the object, so the contact
  conforms to local curvature and the shear component of the grip is carried by soft
  tissue rather than by joint torque, while the rigid link behind it takes the bending.
  The stiffness contrast is achieved by assembly of two prints, not by multi-extrusion,
  which is what makes it reproducible on a single-nozzle machine.
bio_scale_mm:
- 12.0
- 22.0
print_scale_mm:
- 15.0
- 30.0
fdm_evidence:
- LEAP Hand soft rubber fingertips printed directly in Ninjaflex flexible filament
  on a commodity extrusion printer - Shaw 2023
other_print_evidence: []
actuation:
- passive
- servo
- host_jaw
parameters:
- name: cap_wall_thickness
  min: 1
  max: 3
  unit: mm
  note: proposed; no wall dimension in the text read
- name: cap_coverage_length_on_tip
  min: 10
  max: 25
  unit: mm
  note: proposed; bounded by the distal link length
- name: tip_outer_radius_of_curvature
  min: 6
  max: 12
  unit: mm
  note: proposed for a fingertip that must contact a 63 mm convex pipe and a concave
    bowl
- name: slip_sleeve_retention_length
  min: 8
  max: 15
  unit: mm
  note: proposed; the cap is a separate print so it needs a shoulder or sleeve to
    stay on under shear
- name: filament_type
  min: null
  max: null
  unit: null
  note: Ninjaflex TPU named for the soft parts; the palm/link filament and the hardness
    are not stated in the text read, so do NOT use this card as the batch-2 Shore
    95A evidence
references:
- doi: null
  arxiv: '2309.06440'
  title: 'LEAP Hand: Low-Cost, Efficient, and Anthropomorphic Hand for Robot Learning'
  year: 2023
  resolved: true
tags:
- grasp
- conform
- wipe
- clean
confidence: 0.9
status: merged
restricted: false
notes: 'OVERLAP: a printed-cap variant of pad_plain (its sources blk_mammalian_fingertip_digital_pulp
  and blk_heel_pad_compartmented_lattice) and of blk_human_palmar_pad_with_foam_core
  behind the pad_pocket brick; the new content is a resolved filament-extrusion print
  of a soft tip on a hard printed finger and the two-part-slip-cap architecture, which
  is what the grammar needs if a tip brick is to be field-replaceable. Weakest evidence
  on the card: no force, friction coefficient, durometer or print setting appears
  in the 20k-character excerpt, so confidence rests on the mechanical argument that
  a thin TPU shell over a rigid link prints and works, not on a measurement. print_scale_mm
  is my proposal: the source gives no tip dimension, only that the hand is larger
  than a human hand; bio_scale_mm is an estimate for a human fingertip pad.'
provenance:
  query: LEAP Hand
  seed: v003
  source: arxiv
  worker: v003
  batch: 2
---

# TPU fingertip cap over rigid link

Organism: None reported - soft printed rubber fingertips fitted to a rigid printed anthropomorphic hand.

Structure. Two separate filament prints assembled: a hard palm and finger links that carry the loads, and soft rubber fingertips in flexible filament that slip over the tips. The paper attributes this to being able to print soft flexible filaments such as Ninjaflex directly, and names both the hard palm and the soft fingertips among the printed parts.

Function. It gives the tips a compliant, high-grip contact surface for power and precision grasps while leaving the structure rigid and the tip itself a consumable: damage is repaired by reprinting a part on a standard ~250 USD printer in-house instead of sending the hand away. For cleaning duty the same removable cap is where a pad, bristle array or media mount would live.

Mechanism. The elastomer shell flattens and shears against the object, so the contact conforms to local curvature and the shear component of the grip is carried by soft tissue rather than by joint torque, while the rigid link behind it takes the bending. The stiffness contrast is achieved by assembly of two prints, not by multi-extrusion, which is what makes it reproducible on a single-nozzle machine.

Scale: organism 12 to 22 mm; proposed brick 15 to 30 mm.

FDM evidence:
- LEAP Hand soft rubber fingertips printed directly in Ninjaflex flexible filament on a commodity extrusion printer - Shaw 2023

References:
- LEAP Hand: Low-Cost, Efficient, and Anthropomorphic Hand for Robot Learning (2023), arXiv:2309.06440

Notes. OVERLAP: a printed-cap variant of pad_plain (its sources blk_mammalian_fingertip_digital_pulp and blk_heel_pad_compartmented_lattice) and of blk_human_palmar_pad_with_foam_core behind the pad_pocket brick; the new content is a resolved filament-extrusion print of a soft tip on a hard printed finger and the two-part-slip-cap architecture, which is what the grammar needs if a tip brick is to be field-replaceable. Weakest evidence on the card: no force, friction coefficient, durometer or print setting appears in the 20k-character excerpt, so confidence rests on the mechanical argument that a thin TPU shell over a rigid link prints and works, not on a measurement. print_scale_mm is my proposal: the source gives no tip dimension, only that the hand is larger than a human hand; bio_scale_mm is an estimate for a human fingertip pad.
