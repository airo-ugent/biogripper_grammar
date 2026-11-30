---
id: blk_ligament_hung_self_aligning_pad_mount
name: Ligament-hung self-aligning pad mount
organism: None reported in this seed - elastomer-ligament and two-hole universal-joint
  pad mounts; a vertebrate collateral-ligament hinge is my analogy, flagged
structure: The friction pad hangs off its jaw on a yielding mount. Hong et al. use
  rubber ligament strips between the jaw body and a rotating distal frame (Shore 40A,
  1.60 mm thick); Han et al. use a printed two-hole universal joint with a stacked
  wave-disk spring seated in grooves between base and support.
function: Rotates the contact face onto sloped, tapered and curved objects so an edge
  or line contact becomes a surface contact, and springs the jaw back to neutral when
  unloaded. Free rotation raised mean holding force 26.5 percent, 9.75 N against 7.71
  N with the same jaw locked.
mechanism: When the closing direction is not the contact normal, an ordinary jaw loads
  the interface in shear and the object rolls out. The mount yields instead, so the
  pad re-orients and the tangential component collapses into normal pressure; the
  same ligament or disc spring stores restoring torque and absorbs contact impact.
  25 to 30 degrees of travel covers the 14 to 24 degree total slopes measured on the
  household items, with margin for pose error.
bio_scale_mm:
- 50.0
- 90.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence:
- PLA 3-D printed support, base plate and glove forming the two-hole universal joint,
  process not stated, Han et al. 2024
actuation:
- passive
- host_jaw
parameters:
- name: joint_travel
  min: 25
  max: 30
  unit: deg
  note: 25 degrees printed two-hole joint in Han 2024, about 30 degrees designed into
    Hong 2026
- name: ligament_thickness
  min: 1.6
  max: 1.6
  unit: mm
  note: rubber strip gauge in Hong 2026; printed TPU ligament would need a laminate
    of this ply count
- name: ligament_hardness
  min: 40
  max: 40
  unit: Shore A
  note: medium-soft rubber strips, 20.7 MPa tensile strength
- name: object_slope_total
  min: 14
  max: 24
  unit: deg
  note: surveyed kitchen items, 7-12 degrees per face, joint sized for 30 degrees
- name: holding_force_fixed_joint
  min: 7.71
  max: 7.71
  unit: N
  note: locked-jaw baseline, mean over all objects
- name: holding_force_free_joint
  min: 9.75
  max: 9.75
  unit: N
  note: free-joint configuration, mean over all objects
references:
- doi: null
  arxiv: '2609.12927'
  title: Robust Underwater Grasping of Sloped Objects with a Waterproof Passive Adaptive
    Gripper
  year: 2026
  resolved: true
- doi: null
  arxiv: '2405.20969'
  title: Design, Calibration, and Control of Compliant Force-sensing Gripping Pads
    for Humanoid Robots
  year: 2024
  resolved: true
tags:
- conform
- grasp
confidence: 0.8
status: verified
restricted: false
notes: Closest existing card is blk_passive_self_aligning_wiper_wrist_pad, which this
  one does not replace; it adds two independent hardware variants and the quantified
  26.5 percent holding-force gain, plus ligament gauge and hardness. Also overlaps
  blk_leaf_spring_self_centred_tilting_tip_terrace, blk_torsion_spring_passive_joint_return,
  blk_spring_centred_wrist_with_unidirectional_step_lock, blk_decoupled_parallel_ball_pivot_wrist,
  blk_roller_drive_ball_socket_tube_base, blk_elastic_ligament_joint_regularization
  and blk_paired_finger_pad_rubbing_palpation. Arguably belongs to the compliant-element
  and stiffness classes as much as to friction, because it buys friction headroom
  by re-orienting rather than by squeezing harder. bio_scale_mm [50,90] again reports
  object size, not an organism; no organism named in either source. print_scale_mm
  30-70 mm as a jaw-to-pad adapter ring. No FDM process stated by either paper. No
  embedded instructions found.
provenance:
  query: friction pad gripper
  seed: g003
  source: arxiv
  worker: g003
  batch: 3
---

# Ligament-hung self-aligning pad mount

Organism: None reported in this seed - elastomer-ligament and two-hole universal-joint pad mounts; a vertebrate collateral-ligament hinge is my analogy, flagged.

Structure. The friction pad hangs off its jaw on a yielding mount. Hong et al. use rubber ligament strips between the jaw body and a rotating distal frame (Shore 40A, 1.60 mm thick); Han et al. use a printed two-hole universal joint with a stacked wave-disk spring seated in grooves between base and support.

Function. Rotates the contact face onto sloped, tapered and curved objects so an edge or line contact becomes a surface contact, and springs the jaw back to neutral when unloaded. Free rotation raised mean holding force 26.5 percent, 9.75 N against 7.71 N with the same jaw locked.

Mechanism. When the closing direction is not the contact normal, an ordinary jaw loads the interface in shear and the object rolls out. The mount yields instead, so the pad re-orients and the tangential component collapses into normal pressure; the same ligament or disc spring stores restoring torque and absorbs contact impact. 25 to 30 degrees of travel covers the 14 to 24 degree total slopes measured on the household items, with margin for pose error.

Scale: organism 50 to 90 mm; proposed brick 30 to 70 mm.

Other print evidence (not FDM):
- PLA 3-D printed support, base plate and glove forming the two-hole universal joint, process not stated, Han et al. 2024

References:
- Robust Underwater Grasping of Sloped Objects with a Waterproof Passive Adaptive Gripper (2026), arXiv:2609.12927
- Design, Calibration, and Control of Compliant Force-sensing Gripping Pads for Humanoid Robots (2024), arXiv:2405.20969

Notes. Closest existing card is blk_passive_self_aligning_wiper_wrist_pad, which this one does not replace; it adds two independent hardware variants and the quantified 26.5 percent holding-force gain, plus ligament gauge and hardness. Also overlaps blk_leaf_spring_self_centred_tilting_tip_terrace, blk_torsion_spring_passive_joint_return, blk_spring_centred_wrist_with_unidirectional_step_lock, blk_decoupled_parallel_ball_pivot_wrist, blk_roller_drive_ball_socket_tube_base, blk_elastic_ligament_joint_regularization and blk_paired_finger_pad_rubbing_palpation. Arguably belongs to the compliant-element and stiffness classes as much as to friction, because it buys friction headroom by re-orienting rather than by squeezing harder. bio_scale_mm [50,90] again reports object size, not an organism; no organism named in either source. print_scale_mm 30-70 mm as a jaw-to-pad adapter ring. No FDM process stated by either paper. No embedded instructions found.
