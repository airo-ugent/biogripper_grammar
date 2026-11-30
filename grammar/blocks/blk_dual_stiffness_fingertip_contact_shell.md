---
id: blk_dual_stiffness_fingertip_contact_shell
name: Dual-stiffness fingertip contact shell
organism: Homo sapiens (human fingertip pulp over the distal phalanx)
structure: A soft, fluid- and fat-filled pulp chamber sits under the contact skin
  of the fingertip and is bounded behind by the rigid distal phalanx, so only the
  contact-facing side is compliant. The stiffness change is local to the tip and confined
  to the patch that actually meets the object.
function: Lets the finger press hard on a small soft object while spreading contact
  pressure over a larger conforming area, so the object is held without bruising or
  puncture. The same arrangement lets the pad shear and mould around curvature during
  a pinch.
mechanism: A rigid carrier holds the joint-side structure while a thin low-modulus
  shell occupies only the contact face, so bending load is taken by the compliant
  layer and the neutral axis stays in the stiff body. Under normal load the shell
  flattens and widens the contact patch instead of transmitting a point load. The
  printed gripper makes the same split with two materials on one machine, TPU 95A
  at the fingertip and PLA elsewhere, rather than with a true modulus gradient.
bio_scale_mm:
- 7.0
- 12.0
print_scale_mm:
- 20.0
- 40.0
fdm_evidence:
- TPU 95A compliant fingertip region restricted to the fruit-contact zone on a rigid
  PLA two-jaw body, cherry tomato harvesting gripper, Bhourji et al. 2026
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: grip normal force
  min: 3.47
  max: 4.37
  unit: N
  note: 3.92 +/- 0.45 N peak normal force measured on a human index finger during
    gripping (arXiv 2610.18160); this is the load the shell must spread
- name: contact von Mises stress
  min: 0.24
  max: 0.24
  unit: MPa
  note: FEA maximum under the 3.92 N load, reported as below the cherry tomato skin
    bruising threshold
- name: compliant shell hardness
  min: 95
  max: 95
  unit: Shore A
  note: TPU 95A used for the printed fingertip region
- name: contact patch width
  min: 25
  max: 35
  unit: mm
  note: set by the handled fruit diameter, 30.25 +/- 1.30 mm in the source; the compliant
    region must cover it
references:
- doi: null
  arxiv: '2610.18160'
  title: Force Sensor-Based Picking Pattern Analysis and Two-Jaw Gripper Design for
    Cherry Tomato Robotic Harvesting in Greenhouse
  year: 2026
  resolved: true
tags:
- grasp
- conform
- capture
confidence: 0.8
status: verified
restricted: false
notes: 'OVERLAP: repeats the mechanism of existing card blk_human_fingertip_dual_stiffness_pad
  and of brick pad_plain; its contribution is a printed FDM instance of the concept
  (TPU 95A region on a PLA body) plus a measured force ceiling and an FEA stress number.
  OVERLAP also with blk_graded_density_printed_joint_carrier and blk_modulus_graded_fingertip_skin_stack,
  which reach the same gradient by density/modulus grading instead of a two-material
  region. print_scale_mm chosen from the handled object (30 mm fruit) plus a margin;
  no printed part dimensions are reported. bio_scale_mm is NOT reported by this source;
  7-12 mm is an adult fingertip pad taken as background and should be treated as unverified.
  Doubt: the excerpt does not say whether the TPU and PLA were printed in one multimaterial
  job or as separate bonded parts.'
provenance:
  query: Dynamixel gripper
  seed: v001
  source: arxiv
  worker: v001
  batch: 2
---

# Dual-stiffness fingertip contact shell

Organism: Homo sapiens (human fingertip pulp over the distal phalanx).

Structure. A soft, fluid- and fat-filled pulp chamber sits under the contact skin of the fingertip and is bounded behind by the rigid distal phalanx, so only the contact-facing side is compliant. The stiffness change is local to the tip and confined to the patch that actually meets the object.

Function. Lets the finger press hard on a small soft object while spreading contact pressure over a larger conforming area, so the object is held without bruising or puncture. The same arrangement lets the pad shear and mould around curvature during a pinch.

Mechanism. A rigid carrier holds the joint-side structure while a thin low-modulus shell occupies only the contact face, so bending load is taken by the compliant layer and the neutral axis stays in the stiff body. Under normal load the shell flattens and widens the contact patch instead of transmitting a point load. The printed gripper makes the same split with two materials on one machine, TPU 95A at the fingertip and PLA elsewhere, rather than with a true modulus gradient.

Scale: organism 7 to 12 mm; proposed brick 20 to 40 mm.

FDM evidence:
- TPU 95A compliant fingertip region restricted to the fruit-contact zone on a rigid PLA two-jaw body, cherry tomato harvesting gripper, Bhourji et al. 2026

References:
- Force Sensor-Based Picking Pattern Analysis and Two-Jaw Gripper Design for Cherry Tomato Robotic Harvesting in Greenhouse (2026), arXiv:2610.18160

Notes. OVERLAP: repeats the mechanism of existing card blk_human_fingertip_dual_stiffness_pad and of brick pad_plain; its contribution is a printed FDM instance of the concept (TPU 95A region on a PLA body) plus a measured force ceiling and an FEA stress number. OVERLAP also with blk_graded_density_printed_joint_carrier and blk_modulus_graded_fingertip_skin_stack, which reach the same gradient by density/modulus grading instead of a two-material region. print_scale_mm chosen from the handled object (30 mm fruit) plus a margin; no printed part dimensions are reported. bio_scale_mm is NOT reported by this source; 7-12 mm is an adult fingertip pad taken as background and should be treated as unverified. Doubt: the excerpt does not say whether the TPU and PLA were printed in one multimaterial job or as separate bonded parts.
