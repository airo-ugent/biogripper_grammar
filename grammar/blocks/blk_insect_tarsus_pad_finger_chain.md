---
id: blk_insect_tarsus_pad_finger_chain
name: Insect tarsus pad finger chain
organism: Insecta tarsus (the source names no family or species; the gripper is stated
  to be based on the insect tarsus)
structure: A real tarsus is a chain of short sub-segments joined by compliant cuticular
  membranes, carrying pretarsal claws and, in many taxa, soft adhesive pads everted
  when claw load rises. The printed replica is a one-piece five-segment finger whose
  segments are linked by compliant notch joints, with a string drawn through it and
  adhesive pads attached on its faces.
function: 'The insect flexes the chain at every notch, hooking roughness with claws
  and wetting smooth surfaces with pads, so it holds both without a pump. The gripper
  does the same job in one print: it grasps objects of different shape and size and
  the added pads firm up the hold on smooth ones.'
mechanism: Elastic strain energy stored in the bent TPU segments returns the finger
  to open when the string slackens, so no separate spring is needed and the whole
  finger prints as one part. Bending localises at the notches, which stand in for
  the arthrodial membranes between tarsal sub-segments, and the compliant construction
  is what lets the design be scaled up and down. The pads hold by conformal contact
  rather than vacuum; in general insect pads also drain a surfactant film to make
  wet contact, but this source only says commercial adhesive pads were attached and
  improved firmness.
bio_scale_mm:
- 0.5
- 10.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence:
- print-in-place tendon-actuated five-segment gripper (PiPTen), one piece of TPU,
  three sizes, Paderon et al. 2025
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: segments per finger
  min: 5
  max: 5
  unit: count
  note: five segments linked by compliant notch joints where bending occurs
- name: size variants printed
  min: 3
  max: 3
  unit: count
  note: the source scales the same design to three sizes and sorts objects by weight
    and size; it gives no dimensions in the abstract
- name: notch joint geometry
  min: null
  max: null
  unit: null
  note: unknown from the abstract; this is the compliance knob a template would sweep
- name: segment length
  min: null
  max: null
  unit: mm
  note: not reported
- name: pad coverage per segment
  min: null
  max: null
  unit: '%'
  note: not reported; the pads are stuck on, not printed
- name: tendon
  min: null
  max: null
  unit: null
  note: a string pulled by hand or actuator; material and diameter not reported
references:
- doi: 10.1109/robio66223.2025.11376158
  arxiv: null
  title: Print-in-Place Tendon-actuated Gripper Based on Insect Tarsus for Versatile
    Object Grasping
  year: 2025
  resolved: true
tags:
- adhere
- grasp
- conform
- capture
- wrap
confidence: 0.35
status: merged
restricted: false
notes: 'Overlap: the tarsal chain is well covered already (blk_compliant_insect_tarsal_wrist,
  blk_tarsal_chain_with_torsion_spring_return, blk_zoned_directional_tarsal_pads,
  blk_hornet_tarsal_chain_with_sawtooth_pads, blk_insect_claw_frictional_self_lock_on),
  and the adhesive pad is covered in principle by blk_beetle_hairy_tarsal_adhesive_pad
  and blk_tree_frog_wet_capillary_toe_pad. This card earns its place only as a printed-TPU
  datapoint for a five-notch print-in-place tarsus chain with self-return, which several
  of those bricks lack. Two real doubts: (1) the FDM evidence covers the CHAIN, not
  the adhesion; the pads are attached commercial adhesive, so this seed does not demonstrate
  a printed pad reproducing insect pad adhesion, which the class requires; (2) no
  species or family is named and the abstract gives no sizes, no notch geometry and
  no grasp numbers, so this is an abstract-only card at low confidence and the full
  text (no OA url in the hit list) should be fetched before promotion. bio_scale_mm
  0.5-10 mm is my general-knowledge estimate for an insect tarsus, not a reported
  figure; print_scale_mm 40-120 mm is my proposal for a scaled cobot finger, since
  the source''s three sizes are unquantified.'
provenance:
  query: soft TPU 85A printed gripper pad friction
  seed: g016
  source: s2
  worker: g016
  batch: 3
---

# Insect tarsus pad finger chain

Organism: Insecta tarsus (the source names no family or species; the gripper is stated to be based on the insect tarsus).

Structure. A real tarsus is a chain of short sub-segments joined by compliant cuticular membranes, carrying pretarsal claws and, in many taxa, soft adhesive pads everted when claw load rises. The printed replica is a one-piece five-segment finger whose segments are linked by compliant notch joints, with a string drawn through it and adhesive pads attached on its faces.

Function. The insect flexes the chain at every notch, hooking roughness with claws and wetting smooth surfaces with pads, so it holds both without a pump. The gripper does the same job in one print: it grasps objects of different shape and size and the added pads firm up the hold on smooth ones.

Mechanism. Elastic strain energy stored in the bent TPU segments returns the finger to open when the string slackens, so no separate spring is needed and the whole finger prints as one part. Bending localises at the notches, which stand in for the arthrodial membranes between tarsal sub-segments, and the compliant construction is what lets the design be scaled up and down. The pads hold by conformal contact rather than vacuum; in general insect pads also drain a surfactant film to make wet contact, but this source only says commercial adhesive pads were attached and improved firmness.

Scale: organism 0.5 to 10 mm; proposed brick 40 to 120 mm.

FDM evidence:
- print-in-place tendon-actuated five-segment gripper (PiPTen), one piece of TPU, three sizes, Paderon et al. 2025

References:
- Print-in-Place Tendon-actuated Gripper Based on Insect Tarsus for Versatile Object Grasping (2025), doi:10.1109/robio66223.2025.11376158

Notes. Overlap: the tarsal chain is well covered already (blk_compliant_insect_tarsal_wrist, blk_tarsal_chain_with_torsion_spring_return, blk_zoned_directional_tarsal_pads, blk_hornet_tarsal_chain_with_sawtooth_pads, blk_insect_claw_frictional_self_lock_on), and the adhesive pad is covered in principle by blk_beetle_hairy_tarsal_adhesive_pad and blk_tree_frog_wet_capillary_toe_pad. This card earns its place only as a printed-TPU datapoint for a five-notch print-in-place tarsus chain with self-return, which several of those bricks lack. Two real doubts: (1) the FDM evidence covers the CHAIN, not the adhesion; the pads are attached commercial adhesive, so this seed does not demonstrate a printed pad reproducing insect pad adhesion, which the class requires; (2) no species or family is named and the abstract gives no sizes, no notch geometry and no grasp numbers, so this is an abstract-only card at low confidence and the full text (no OA url in the hit list) should be fetched before promotion. bio_scale_mm 0.5-10 mm is my general-knowledge estimate for an insect tarsus, not a reported figure; print_scale_mm 40-120 mm is my proposal for a scaled cobot finger, since the source's three sizes are unquantified.
