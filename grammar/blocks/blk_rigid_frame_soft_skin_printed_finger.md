---
id: blk_rigid_frame_soft_skin_printed_finger
name: Rigid-frame soft-skin printed finger body
organism: None named by the sources - one printed hand body combining a rigid thermoplastic
  with an elastomeric one (engineering mechanism)
structure: 'The hand frame and its compliant surface come from two materials in the
  same additively manufactured build: ABS for the stiff parts and TPU where the fingers
  must bend, on a 380 mm, 560 g hand that also carries a printed tank for the muscles
  and coolers. The abstract does not say where the interface sits, whether the two
  materials are deposited in one run or in successive runs, or whether a bond is mechanical
  or adhesive.'
function: It lets the load-carrying geometry stay stiff enough to transmit an actuator
  pull while only the hinge and contact regions are soft, so a finger can both hold
  a grasp load and conform, without an assembled cover or a bonded-on pad.
mechanism: 'The stiff phase carries membrane and bending load over the link, the soft
  phase localises strain at the joint and at the contact face, and the two are continuous
  through the print, so force crosses the interface in shear over a printed boundary
  instead of through a fastener. Contrast: the same group''s earlier hand printed
  soft TPU only and got its joint compliance from the material alone, so the rigid/soft
  split is the later build''s change.'
bio_scale_mm:
- 40.0
- 120.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence:
- ABS and TPU additively manufactured together in one robotic hand; process, layer
  order and interface not stated in the abstract, Singh et al. 2022
actuation:
- passive
- other
parameters:
- name: hand_length_mm
  min: 380
  max: 380
  unit: mm
  note: ABS+TPU build including the muscle housing tank (Singh 2022)
- name: hand_mass_g
  min: 560
  max: 560
  unit: g
  note: same build; the earlier TPU-only hand weighed 235 g (Deng 2020)
- name: skin_thickness_mm
  min: 1.2
  max: 5
  unit: mm
  note: proposed; TPU overlayer or hinge band between ABS members
- name: frame_wall_perimeters
  min: 3
  max: 8
  unit: null
  note: proposed; rigid perimeter count carrying the actuator load
- name: interface_overlap_length_mm
  min: 5
  max: 30
  unit: mm
  note: proposed; printed embedment length of the soft phase into the rigid phase,
    the parameter that decides whether the bond survives cycling
references:
- doi: 10.21014/acta_imeko.v11i3.1269
  arxiv: null
  title: Twisted and coiled polymer muscle actuated soft 3D printed robotic hand with
    Peltier cooler for drug delivery in medical management
  year: 2022
  resolved: true
- doi: 10.3390/act10010006
  arxiv: null
  title: A Soft 3D-Printed Robotic Hand Actuated by Coiled SMA
  year: 2020
  resolved: true
tags:
- conform
- grasp
confidence: 0.45
status: verified
restricted: false
notes: Written for gap 5 (TPU and PETG evidence where batch 1 proved only PLA), but
  the support is one abstract sentence about a ABS+TPU hand and it does not name the
  process, so I kept the claim to a material pair and put every geometry parameter
  as proposed - if the curator wants a real two-material TPU brick, this seed is not
  it and the print settings must come from a full text. Overlaps blk_graded_multi_material_compliant_finger_link,
  blk_graded_density_printed_joint_carrier, blk_human_finger_tri_layer_stiffness_gradient
  and, for the pad half, blk_mammalian_fingertip_digital_pulp and blk_primate_fingertip_rubber_contact_pad
  (rigid support under a soft contact layer), so treat it as a merge into the multi-material
  finger rather than a new brick. The Deng reference is cited only for the material
  contrast stated in mechanism; its own evidence line sits on the print-in-place joint
  card, not here, because it prints soft TPU alone. Better source for this card almost
  certainly exists in the hit list - 10.1109/icra57147.2024.10610016, 'Directly 3D
  Printed, Pneumatically Actuated Multi-Material Robotic Hand' (Matusik, Liu, Rus,
  ICRA 2024) - but it came back with an empty abstract, no oa_url and no text_file,
  so per the reference rule it is not cited on any card and should be escalated for
  a full-text pull. Confidence is low because the mechanism as written depends on
  an interface the source never describes. No embedded instruction found.
provenance:
  query: low-cost 3D printed robotic hand servo actuated
  seed: v033
  source: crossref
  worker: v033
  batch: 2
---

# Rigid-frame soft-skin printed finger body

Organism: None named by the sources - one printed hand body combining a rigid thermoplastic with an elastomeric one (engineering mechanism).

Structure. The hand frame and its compliant surface come from two materials in the same additively manufactured build: ABS for the stiff parts and TPU where the fingers must bend, on a 380 mm, 560 g hand that also carries a printed tank for the muscles and coolers. The abstract does not say where the interface sits, whether the two materials are deposited in one run or in successive runs, or whether a bond is mechanical or adhesive.

Function. It lets the load-carrying geometry stay stiff enough to transmit an actuator pull while only the hinge and contact regions are soft, so a finger can both hold a grasp load and conform, without an assembled cover or a bonded-on pad.

Mechanism. The stiff phase carries membrane and bending load over the link, the soft phase localises strain at the joint and at the contact face, and the two are continuous through the print, so force crosses the interface in shear over a printed boundary instead of through a fastener. Contrast: the same group's earlier hand printed soft TPU only and got its joint compliance from the material alone, so the rigid/soft split is the later build's change.

Scale: organism 40 to 120 mm; proposed brick 40 to 120 mm.

Other print evidence (not FDM):
- ABS and TPU additively manufactured together in one robotic hand; process, layer order and interface not stated in the abstract, Singh et al. 2022

References:
- Twisted and coiled polymer muscle actuated soft 3D printed robotic hand with Peltier cooler for drug delivery in medical management (2022), doi:10.21014/acta_imeko.v11i3.1269
- A Soft 3D-Printed Robotic Hand Actuated by Coiled SMA (2020), doi:10.3390/act10010006

Notes. Written for gap 5 (TPU and PETG evidence where batch 1 proved only PLA), but the support is one abstract sentence about a ABS+TPU hand and it does not name the process, so I kept the claim to a material pair and put every geometry parameter as proposed - if the curator wants a real two-material TPU brick, this seed is not it and the print settings must come from a full text. Overlaps blk_graded_multi_material_compliant_finger_link, blk_graded_density_printed_joint_carrier, blk_human_finger_tri_layer_stiffness_gradient and, for the pad half, blk_mammalian_fingertip_digital_pulp and blk_primate_fingertip_rubber_contact_pad (rigid support under a soft contact layer), so treat it as a merge into the multi-material finger rather than a new brick. The Deng reference is cited only for the material contrast stated in mechanism; its own evidence line sits on the print-in-place joint card, not here, because it prints soft TPU alone. Better source for this card almost certainly exists in the hit list - 10.1109/icra57147.2024.10610016, 'Directly 3D Printed, Pneumatically Actuated Multi-Material Robotic Hand' (Matusik, Liu, Rus, ICRA 2024) - but it came back with an empty abstract, no oa_url and no text_file, so per the reference rule it is not cited on any card and should be escalated for a full-text pull. Confidence is low because the mechanism as written depends on an interface the source never describes. No embedded instruction found.
