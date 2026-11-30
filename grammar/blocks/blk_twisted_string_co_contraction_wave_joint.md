---
id: blk_twisted_string_co_contraction_wave_joint
name: Twisted-string co-contraction wave joint
organism: 'Homo sapiens (finger metacarpophalangeal knuckle: flexion-extension plus
  abduction-adduction)'
structure: 'One compliant joint whose body is a parametric wave-shaped shell acting
  as a universal joint, driven by three tendons: two independently tensioned ones
  for asymmetric bending and stiffness, and a third for flexion-extension, with the
  stiffness channel using twisted string actuation.'
function: The knuckle gets its two-axis reach and its pose-dependent stiffness from
  antagonistic muscle-tendon pairs; the printed joint gives a compact base joint,
  demonstrated at the root of a wearable supernumerary finger, with a larger workspace
  than a single-axis hinge.
mechanism: Tensioning the antagonistic pair squeezes and preloads the wave shell,
  so joint stiffness and mobility are modulated together the way co-contraction does
  in a limb, while the third tendon curls the joint. Analytical modelling and numerical
  simulation characterise the kinematics, statics and the stiffness modulation, and
  a prototype is tested as the base joint of a supernumerary finger.
bio_scale_mm:
- 15.0
- 45.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
parameters:
- name: joint DoF
  min: 3
  max: 3
  unit: count
  note: flexion-extension, abduction-adduction and stiffness modulation
- name: tendon count
  min: 3
  max: 3
  unit: count
  note: two for asymmetric bending and stiffness, one for flexion-extension
- name: wave amplitude
  min: 1
  max: 6
  unit: mm
  note: not in the abstract; my proposal for a knuckle-scale parametric shell
- name: wave wavelength
  min: 5
  max: 20
  unit: mm
  note: not in the abstract; one or two periods across the joint
- name: shell wall thickness
  min: 1
  max: 4
  unit: mm
  note: not in the abstract; the variable that sets passive compliance in TPU
- name: twisted string pitch
  min: 2
  max: 10
  unit: mm
  note: not in the abstract; twist pitch of the string bundle that the stiffness tendon
    is wound into
- name: stiffness modulation ratio
  min: null
  max: null
  unit: x
  note: the abstract claims significant modulation but reports no ratio to me
references:
- doi: 10.1109/icra57385.2026.11697524
  arxiv: null
  title: A Parametric Wave-Structured 3-DoF Compliant Joint with Tunable Stiffness
  year: 2026
  resolved: true
tags:
- stiffen
- conform
- reach
- grasp
- wrap
confidence: 0.45
status: verified
restricted: false
notes: 'Abstract only - no text_file for this hit, and the abstract states no dimensions,
  materials or print process, so both print lists are empty and every geometric parameter
  is my proposal, flagged as such. Overlap: sits in the dxl_joint brick family and
  touches blk_abducting_finger_root_hinge, blk_balanced_two_tendon_stiffness_control,
  blk_antagonistic_co_contraction_finger, blk_human_metacarpophalangeal_knuckle_joint
  and blk_compliant_rolling_contact_finger_joint; it is kept because it puts a third,
  dedicated stiffness channel on a two-axis knuckle and because twisted string actuation
  is a servo-driven alternative to air for our gripper. Real doubts: fabrication is
  unstated, the demonstration is a wearable supernumerary finger rather than a gripper,
  and the wave-geometry parameters would have to be rediscovered by printing.'
provenance:
  query: topologically interlocked structure tunable stiffness tendon
  seed: j020
  source: s2
  worker: j020
  batch: 3
---

# Twisted-string co-contraction wave joint

Organism: Homo sapiens (finger metacarpophalangeal knuckle: flexion-extension plus abduction-adduction).

Structure. One compliant joint whose body is a parametric wave-shaped shell acting as a universal joint, driven by three tendons: two independently tensioned ones for asymmetric bending and stiffness, and a third for flexion-extension, with the stiffness channel using twisted string actuation.

Function. The knuckle gets its two-axis reach and its pose-dependent stiffness from antagonistic muscle-tendon pairs; the printed joint gives a compact base joint, demonstrated at the root of a wearable supernumerary finger, with a larger workspace than a single-axis hinge.

Mechanism. Tensioning the antagonistic pair squeezes and preloads the wave shell, so joint stiffness and mobility are modulated together the way co-contraction does in a limb, while the third tendon curls the joint. Analytical modelling and numerical simulation characterise the kinematics, statics and the stiffness modulation, and a prototype is tested as the base joint of a supernumerary finger.

Scale: organism 15 to 45 mm; proposed brick 20 to 45 mm.

References:
- A Parametric Wave-Structured 3-DoF Compliant Joint with Tunable Stiffness (2026), doi:10.1109/icra57385.2026.11697524

Notes. Abstract only - no text_file for this hit, and the abstract states no dimensions, materials or print process, so both print lists are empty and every geometric parameter is my proposal, flagged as such. Overlap: sits in the dxl_joint brick family and touches blk_abducting_finger_root_hinge, blk_balanced_two_tendon_stiffness_control, blk_antagonistic_co_contraction_finger, blk_human_metacarpophalangeal_knuckle_joint and blk_compliant_rolling_contact_finger_joint; it is kept because it puts a third, dedicated stiffness channel on a two-axis knuckle and because twisted string actuation is a servo-driven alternative to air for our gripper. Real doubts: fabrication is unstated, the demonstration is a wearable supernumerary finger rather than a gripper, and the wave-geometry parameters would have to be rediscovered by printing.
