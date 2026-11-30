---
id: blk_spring_array_tpu_fingertip_pad
name: Spring-array TPU fingertip pad
organism: Mammalia digital pulp pad (my loose analogue only); the pad geometry is
  engineered
structure: A finger-pad face built as an ensemble of individual 0.4 mm thin printed
  sheets whose cross-section reads as a row of springs, carried on a 30 mm wide link.
  A push-fit pad adapter also takes a self-adhesive 6 mm foam strip when more friction
  is wanted.
function: It gives a soft, grippy contact surface from a hard, easy-to-print filament,
  so the pad holds YCB objects without any casting step. When a task slips, the same
  mount accepts a foam or cast pad in minutes instead of rebuilding the finger.
mechanism: Each thin sheet bends within the print plane, so the pad's compliance comes
  from geometry rather than from a softer durometer. Load is shared over many leaves,
  which lets the surface sink into curved objects and raise real contact area; the
  authors estimate their stock TPU at Shore 90A-95A, still far harder than the urethane
  it replaces.
bio_scale_mm:
- 0.4
- 30.0
print_scale_mm:
- 20.0
- 40.0
fdm_evidence:
- TPU finger pads formed from arrays of 0.4 mm thin sheets, printed from Amazon Basics
  TPU filament (estimated Shore 90A-95A) on a Prusa i3 MK3S against PLA finger links,
  Zhou & Spiers 2023
other_print_evidence:
- cast urethane finger pads on the Yale OpenHand Model T42, the moulded solution this
  printed pad stands in for (higher softness, therefore higher friction), Zhou & Spiers
  2023
actuation:
- passive
- host_jaw
parameters:
- name: sheet thickness
  min: 0.4
  max: 0.4
  unit: mm
  note: source value, the single strongest knob on pad softness for a fixed filament
- name: pad width along the link
  min: 20.0
  max: 30.0
  unit: mm
  note: source link is 30 mm wide; lower bound is my proposal for a narrower fingertip
    pad
- name: sheet count across the pad
  min: null
  max: null
  unit: count
  note: not stated; the array is described as a row of springs, so count is a free
    template variable
- name: TPU durometer
  min: 85.0
  max: 95.0
  unit: Shore A
  note: 90A-95A estimated for their bowden-printable spool; 85A is grippier but wants
    a direct-drive extruder
- name: add-on foam strip thickness
  min: 6.0
  max: 6.0
  unit: mm
  note: self-adhesive foam on the printed pad adapter measurably improved grasping
- name: pad mount
  min: null
  max: null
  unit: mm
  note: integral 3 mm push-fit pins into PLA slots, so pad swaps need no tools beyond
    pliers
references:
- doi: null
  arxiv: '2305.17029'
  title: 'InstaGrasp: An Entirely 3D Printed Adaptive Gripper with TPU Soft Elements
    and Minimal Assembly Time'
  year: 2023
  resolved: true
tags:
- grasp
- conform
- wipe
- clean
confidence: 0.85
status: merged
restricted: false
notes: Overlaps the pad_plain brick (blk_heel_pad_compartmented_lattice, blk_mammalian_fingertip_digital_pulp),
  blk_leaf_spring_passive_finger_base_mount, blk_human_fingertip_dual_stiffness_pad,
  blk_fingertip_pulp_septal_compartment_pad and blk_gradient_stiffness_frog_pad_micropillars;
  the addition is a printed evidence line saying geometry alone can buy compliance
  from a hard bowden-printable TPU, plus the honest counter-claim that cast urethane
  is still grippier. This is the cleanest route in the seed to a wipe/clean pad that
  survives hobby printing. bio_scale_mm spans one sheet to the whole pad on its 30
  mm link, and print_scale_mm is the fingertip pad I would print; the source reports
  no organism.
provenance:
  query: TPU printed gripper
  seed: t001
  source: arxiv
  worker: t001
  batch: 2
---

# Spring-array TPU fingertip pad

Organism: Mammalia digital pulp pad (my loose analogue only); the pad geometry is engineered.

Structure. A finger-pad face built as an ensemble of individual 0.4 mm thin printed sheets whose cross-section reads as a row of springs, carried on a 30 mm wide link. A push-fit pad adapter also takes a self-adhesive 6 mm foam strip when more friction is wanted.

Function. It gives a soft, grippy contact surface from a hard, easy-to-print filament, so the pad holds YCB objects without any casting step. When a task slips, the same mount accepts a foam or cast pad in minutes instead of rebuilding the finger.

Mechanism. Each thin sheet bends within the print plane, so the pad's compliance comes from geometry rather than from a softer durometer. Load is shared over many leaves, which lets the surface sink into curved objects and raise real contact area; the authors estimate their stock TPU at Shore 90A-95A, still far harder than the urethane it replaces.

Scale: organism 0.4 to 30 mm; proposed brick 20 to 40 mm.

FDM evidence:
- TPU finger pads formed from arrays of 0.4 mm thin sheets, printed from Amazon Basics TPU filament (estimated Shore 90A-95A) on a Prusa i3 MK3S against PLA finger links, Zhou & Spiers 2023

Other print evidence (not FDM):
- cast urethane finger pads on the Yale OpenHand Model T42, the moulded solution this printed pad stands in for (higher softness, therefore higher friction), Zhou & Spiers 2023

References:
- InstaGrasp: An Entirely 3D Printed Adaptive Gripper with TPU Soft Elements and Minimal Assembly Time (2023), arXiv:2305.17029

Notes. Overlaps the pad_plain brick (blk_heel_pad_compartmented_lattice, blk_mammalian_fingertip_digital_pulp), blk_leaf_spring_passive_finger_base_mount, blk_human_fingertip_dual_stiffness_pad, blk_fingertip_pulp_septal_compartment_pad and blk_gradient_stiffness_frog_pad_micropillars; the addition is a printed evidence line saying geometry alone can buy compliance from a hard bowden-printable TPU, plus the honest counter-claim that cast urethane is still grippier. This is the cleanest route in the seed to a wipe/clean pad that survives hobby printing. bio_scale_mm spans one sheet to the whole pad on its 30 mm link, and print_scale_mm is the fingertip pad I would print; the source reports no organism.
