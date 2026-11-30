---
id: blk_one_servo_drives_three_finger_joints
name: One servo drives three finger joints
organism: Homo sapiens finger (MCP, PIP, DIP joints) inside a Fin Ray shell
structure: 'A soft continuous finger shell with three embedded flexible living-hinge
  joints: the two distal joints are pulled by a tendon and the knuckle is a four-bar
  linkage coupled to the motor.'
function: Reproduces the human finger cascade in which one flexor action closes knuckle
  and both interphalangeal joints in sequence, so the pad wraps an object rather than
  pinching it.
mechanism: One servo pulls the tendon while the same motion rotates the four-bar knuckle,
  giving anthropomorphic joint sequencing from a single actuator, and the Fin Ray
  shell keeps contact pressure spread as the finger bends. Finite element parameter
  search sized the hinges and links before printing; the prototype is underactuated
  by design. Two such fingers in a parallel-jaw layout were compared with plain Fin
  Ray fingers while grasping nine objects at various heights.
bio_scale_mm:
- 40.0
- 100.0
print_scale_mm:
- 60.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Soft hybrid three-joint finger printed with compliant materials, materials and print
  process not named, Capsi-Morales 2025
actuation:
- servo
- tendon
- passive
parameters:
- name: joints per finger
  min: 3
  max: 3
  unit: count
  note: MCP, PIP and DIP in Capsi-Morales 2025
- name: servos per finger
  min: 1
  max: 1
  unit: count
  note: all three joints share one motor
- name: finger length
  min: 60
  max: 90
  unit: mm
  note: not stated by the source; chosen to sit next to the 100 mm Fin Ray finger
    on a cobot gripper
- name: living-hinge thickness
  min: null
  max: null
  unit: mm
  note: sized by their FEM parameter search; value not in the abstract
- name: four-bar link ratio at MCP
  min: null
  max: null
  unit: null
  note: the key variable for how much knuckle rotation one tendon pull yields
- name: tendon insertion point per joint
  min: null
  max: null
  unit: mm
  note: sets the DIP and PIP sequencing
references:
- doi: 10.1109/cbs65871.2025.11267540
  arxiv: null
  title: Design of a Soft Robotic Finger Inspired by the Fin Ray Effect with Anthropomorphic
    Features
  year: 2025
  resolved: true
tags:
- wrap
- grasp
- conform
confidence: 0.72
status: verified
restricted: false
notes: 'Overlap: three existing cards cover parts of this - blk_four_bar_knuckle_with_tendon_phalanges
  (four-bar knuckle with tendon phalanges), blk_single_servo_linkage_coupled_finger
  (one motor, several joints), blk_joint_level_direct_drive_servo_finger, plus blk_monolithic_compliant_jointed_soft_finger
  for the printed living-hinge shell. What this reference adds is all three combined
  in one printed Fin Ray shell, and a head-to-head against plain Fin Ray fingers over
  nine objects at several heights, which is the comparison our finger templates currently
  lack. No full text and no open-access url, so every geometric parameter is a placeholder
  until the IEEE text is obtained; the print evidence stays in other_print_evidence
  because the abstract says only 3D-printed with compliant materials. bio_scale_mm
  is the human finger span, not a figure the source reports.'
provenance:
  query: fin ray gripper servo actuated 3D printed TPU
  seed: v027
  source: s2
  worker: v027
  batch: 2
---

# One servo drives three finger joints

Organism: Homo sapiens finger (MCP, PIP, DIP joints) inside a Fin Ray shell.

Structure. A soft continuous finger shell with three embedded flexible living-hinge joints: the two distal joints are pulled by a tendon and the knuckle is a four-bar linkage coupled to the motor.

Function. Reproduces the human finger cascade in which one flexor action closes knuckle and both interphalangeal joints in sequence, so the pad wraps an object rather than pinching it.

Mechanism. One servo pulls the tendon while the same motion rotates the four-bar knuckle, giving anthropomorphic joint sequencing from a single actuator, and the Fin Ray shell keeps contact pressure spread as the finger bends. Finite element parameter search sized the hinges and links before printing; the prototype is underactuated by design. Two such fingers in a parallel-jaw layout were compared with plain Fin Ray fingers while grasping nine objects at various heights.

Scale: organism 40 to 100 mm; proposed brick 60 to 90 mm.

Other print evidence (not FDM):
- Soft hybrid three-joint finger printed with compliant materials, materials and print process not named, Capsi-Morales 2025

References:
- Design of a Soft Robotic Finger Inspired by the Fin Ray Effect with Anthropomorphic Features (2025), doi:10.1109/cbs65871.2025.11267540

Notes. Overlap: three existing cards cover parts of this - blk_four_bar_knuckle_with_tendon_phalanges (four-bar knuckle with tendon phalanges), blk_single_servo_linkage_coupled_finger (one motor, several joints), blk_joint_level_direct_drive_servo_finger, plus blk_monolithic_compliant_jointed_soft_finger for the printed living-hinge shell. What this reference adds is all three combined in one printed Fin Ray shell, and a head-to-head against plain Fin Ray fingers over nine objects at several heights, which is the comparison our finger templates currently lack. No full text and no open-access url, so every geometric parameter is a placeholder until the IEEE text is obtained; the print evidence stays in other_print_evidence because the abstract says only 3D-printed with compliant materials. bio_scale_mm is the human finger span, not a figure the source reports.
