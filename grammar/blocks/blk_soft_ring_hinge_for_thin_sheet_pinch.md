---
id: blk_soft_ring_hinge_for_thin_sheet_pinch
name: Soft ring hinge for thin-sheet pinch
organism: none (hybrid two-finger gripper; the device part is a fingertip revolute
  joint wrapped in a soft ring)
structure: A rigid revolute joint at each fingertip, with a soft elastic ring moulded
  around it so the joint is both a load-bearing hinge and a compliant inflatable cuff;
  the pad beyond the ring is free to fold about the hinge.
function: Lets a two-finger gripper take hold of a deformable thin object - paper
  or fabric - lying flat on a surface, approaching more like a fingertip roll than
  a flat clamp; reported to cut the gripping distance by up to eight times against
  a rigid finger.
mechanism: Pressurising the ring deflects the soft cuff about the rigid hinge, so
  the fingertip curls onto the edge of the sheet instead of pressing its face down,
  and the rigid joint keeps the pinch force that a purely soft finger loses. Unpressurised,
  the ring is the passive lateral compliance that lets the pad conform to a curved
  or tilted sheet as contact is made. Stiffness and travel are set together by the
  ring wall and the pressure, one element doing the jobs of joint, spring and actuator.
bio_scale_mm:
- 15.0
- 25.0
print_scale_mm:
- 15.0
- 35.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- passive
- host_jaw
parameters:
- name: ring wall thickness
  min: null
  max: null
  unit: mm
  note: not in the abstract; the joint-stiffness knob
- name: ring annulus diameter
  min: null
  max: null
  unit: mm
  note: not in the abstract
- name: joint position along finger
  min: null
  max: null
  unit: mm
  note: not in the abstract; sets how much pad is free to fold
- name: fingertip deflection
  min: null
  max: null
  unit: deg
  note: not quantified in the abstract
- name: supply pressure
  min: null
  max: null
  unit: kPa
  note: not quantified in the abstract
- name: grip-distance reduction
  min: 8
  max: 8
  unit: x
  note: reduces the gripping distance by up to eightfold versus a rigid gripper, the
    only hard number in the abstract
references:
- doi: null
  arxiv: '2410.05789'
  title: Hybrid Gripper with Passive Pneumatic Soft Joints for Grasping Deformable
    Thin Objects
  year: 2024
  resolved: true
- doi: null
  arxiv: '2110.10035'
  title: A Soft-Rigid Hybrid Gripper with Lateral Compliance and Dexterous In-hand
    Manipulation
  year: 2021
  resolved: true
tags:
- grasp
- conform
- capture
- wipe
confidence: 0.5
status: verified
restricted: false
notes: Overlaps blk_hybrid_compliant_revolute_flexure_joint and blk_reinforced_hinge_phalange_hybrid_joint
  (both verified) and blk_slip_on_soft_fingertip_sleeve, so likely a merge onto dxl_joint
  or pad_plain. Kept because it is the only hit in this seed that addresses the stated
  task 'picking a flat cloth off a tile' by geometry at the fingertip joint rather
  than by suction or pins. Abstract only - no full text was prefetched - so no dimensions
  and no print evidence; every parameter but the eightfold distance reduction is null,
  which is honest but weak. Second reference (arXiv 2110.10035) is the same soft-at-the-joint
  strategy at the metacarpophalangeal knuckle, with lateral passive compliance and
  a demonstrated pass of a soft towel between two grippers; it is already the basis
  of blk_human_metacarpophalangeal_knuckle_joint, so it is cited as a comparator only.
  As built this card is pneumatic, failing batch-3 criterion 2; the printable form
  I propose is the same rigid PETG hinge with a passive TPU 95A annulus that the host
  jaw deflects, i.e. compliance rather than actuation, which is why passive and host_jaw
  are listed. bio_scale_mm [15, 25] is the size of the human distal fingertip joint
  the source observes as its model (a rough anatomical order, not a measured value
  from this paper); print_scale_mm [15, 35] is one printed fingertip segment with
  an integral hinge and cuff. Seed m002, source arXiv.
provenance:
  query: fabric gripper
  seed: m002
  source: arxiv
  worker: m002
  batch: 3
---

# Soft ring hinge for thin-sheet pinch

Organism: none (hybrid two-finger gripper; the device part is a fingertip revolute joint wrapped in a soft ring).

Structure. A rigid revolute joint at each fingertip, with a soft elastic ring moulded around it so the joint is both a load-bearing hinge and a compliant inflatable cuff; the pad beyond the ring is free to fold about the hinge.

Function. Lets a two-finger gripper take hold of a deformable thin object - paper or fabric - lying flat on a surface, approaching more like a fingertip roll than a flat clamp; reported to cut the gripping distance by up to eight times against a rigid finger.

Mechanism. Pressurising the ring deflects the soft cuff about the rigid hinge, so the fingertip curls onto the edge of the sheet instead of pressing its face down, and the rigid joint keeps the pinch force that a purely soft finger loses. Unpressurised, the ring is the passive lateral compliance that lets the pad conform to a curved or tilted sheet as contact is made. Stiffness and travel are set together by the ring wall and the pressure, one element doing the jobs of joint, spring and actuator.

Scale: organism 15 to 25 mm; proposed brick 15 to 35 mm.

References:
- Hybrid Gripper with Passive Pneumatic Soft Joints for Grasping Deformable Thin Objects (2024), arXiv:2410.05789
- A Soft-Rigid Hybrid Gripper with Lateral Compliance and Dexterous In-hand Manipulation (2021), arXiv:2110.10035

Notes. Overlaps blk_hybrid_compliant_revolute_flexure_joint and blk_reinforced_hinge_phalange_hybrid_joint (both verified) and blk_slip_on_soft_fingertip_sleeve, so likely a merge onto dxl_joint or pad_plain. Kept because it is the only hit in this seed that addresses the stated task 'picking a flat cloth off a tile' by geometry at the fingertip joint rather than by suction or pins. Abstract only - no full text was prefetched - so no dimensions and no print evidence; every parameter but the eightfold distance reduction is null, which is honest but weak. Second reference (arXiv 2110.10035) is the same soft-at-the-joint strategy at the metacarpophalangeal knuckle, with lateral passive compliance and a demonstrated pass of a soft towel between two grippers; it is already the basis of blk_human_metacarpophalangeal_knuckle_joint, so it is cited as a comparator only. As built this card is pneumatic, failing batch-3 criterion 2; the printable form I propose is the same rigid PETG hinge with a passive TPU 95A annulus that the host jaw deflects, i.e. compliance rather than actuation, which is why passive and host_jaw are listed. bio_scale_mm [15, 25] is the size of the human distal fingertip joint the source observes as its model (a rough anatomical order, not a measured value from this paper); print_scale_mm [15, 35] is one printed fingertip segment with an integral hinge and cuff. Seed m002, source arXiv.
