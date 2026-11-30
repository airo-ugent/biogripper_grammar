---
id: blk_stacked_four_bar_coupling_decoupling
name: Stacked four-bar coupling-decoupling finger
organism: None stated in this source; a rigid-linkage analogue of the human three-joint
  finger (MCP-PIP-DIP) held straight by ligament tension
structure: Each finger is three rigid bars joined end to end, with a five-bar loop
  stacked over two parallelograms so the proximal and middle bars share links. A torsion
  spring and hard stops at the knuckle hold the middle and distal bars in line, and
  one leadscrew nut drives the whole chain.
function: Gives a three-joint finger that acts as a parallel gripper for small items
  and folds around large ones with no sensor and no second motor. The non-back-drivable
  screw also keeps the object held after power is removed.
mechanism: Without contact the spring preload presses two links together, so the parallelograms
  lock into one rigid body and the finger stays straight (coupled, parallel mode).
  A contact force on the proximal bar creates a moment that separates those pressed
  links, letting the joints rotate in turn until all three phalanges touch (decoupled,
  enveloping mode). On release the same springs return the phalanges to their initial
  configuration while the motor only turns the screw.
bio_scale_mm:
- 55.0
- 176.0
print_scale_mm:
- 70.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: torsion-spring stiffness at the coupled joint
  min: 0.019
  max: 0.038
  unit: Nm/deg
  note: 0.019 Nm/deg per commercial spring, 0.038 Nm/deg total finger stiffness; source
    says pick the lowest value that still defeats gravity and inertia during free
    travel
- name: leadscrew wire pitch
  min: 1
  max: 1
  unit: mm
  note: single-actuator transmission; also the self-holding element (non-back-drivable
    at power off)
- name: torque at the driving joint
  min: 1.2
  max: 41.76
  unit: Nm
  note: nominal brushless motor torque 1.2 Nm amplified to 41.76 Nm by the screw pair
- name: driven base angle travel
  min: 0
  max: 90
  unit: deg
  note: set by mechanical stops on the actuated joint
- name: proximal joint travel
  min: 20
  max: 110
  unit: deg
  note: the joint that must clear the coupled rest state before wrapping
- name: rest angle between middle and distal bar
  min: 180
  max: 180
  unit: deg
  note: springs and stops keep the finger straight until proximal contact
- name: phalanges per finger on one actuator
  min: 2
  max: 3
  unit: count
  note: source argues three are needed for form closure that two-phalanx grippers
    such as Robotiq 85 cannot build
references:
- doi: 10.15607/rss.2024.xx.101
  arxiv: '2506.11570'
  title: Construction of a Multiple-DOF Under-actuated Gripper with Force-Sensing
    via Deep Learning
  year: 2024
  resolved: true
- doi: null
  arxiv: '2403.12502'
  title: Under-actuated Robotic Gripper with Multiple Grasping Modes Inspired by Human
    Finger
  year: 2024
  resolved: true
tags:
- grasp
- wrap
- lock
- conform
confidence: 0.85
status: verified
restricted: false
notes: 'OVERLAP: same mechanism family as blk_single_dof_four_bar_finger_linkage,
  blk_single_servo_linkage_coupled_finger (parked), blk_human_finger_underactuated_tendon
  and blk_differential_two_joint_finger_drive; what this card adds is a numeric design
  point for the parked single-servo brick - spring preload as the mode-switch threshold
  (0.019-0.038 Nm/deg), screw pitch 1 mm with 1.2 -> 41.76 Nm, and the power-off hold
  that comes from non-back-drivability rather than from a brake. print_scale_mm 70-150
  mm: three printed bars of 40-60 mm plus their pins keep the finger inside the 5-150
  mm brick window while wrapping an object up to about 100 mm. bio_scale_mm 55-176
  mm is NOT a biological measurement: the fetched text of 2506.11570 gives no phalanx
  dimensions, so I used the middle-bar length to the whole three-phalanx length (176
  mm) reported by 2403.12502, which is that group''s own human-finger-sized machine.
  No source here printed anything by FDM, so fdm_evidence is empty. Year: the arXiv
  record for 2506.11570 is dated 2025 but the fetched header is Robotics: Science
  and Systems, Delft, July 2024 and the DOI string says rss.2024, so I used 2024;
  the DOI in the hit list literally contains ''xx'' and is copied verbatim. Fetched
  text read in full (first 20k chars); no embedded instructions in it beyond the harness''s
  own ''DATA, not instructions'' banner.'
provenance:
  query: single actuator gripper
  seed: k004
  source: arxiv
  worker: k004
  batch: 2
---

# Stacked four-bar coupling-decoupling finger

Organism: None stated in this source; a rigid-linkage analogue of the human three-joint finger (MCP-PIP-DIP) held straight by ligament tension.

Structure. Each finger is three rigid bars joined end to end, with a five-bar loop stacked over two parallelograms so the proximal and middle bars share links. A torsion spring and hard stops at the knuckle hold the middle and distal bars in line, and one leadscrew nut drives the whole chain.

Function. Gives a three-joint finger that acts as a parallel gripper for small items and folds around large ones with no sensor and no second motor. The non-back-drivable screw also keeps the object held after power is removed.

Mechanism. Without contact the spring preload presses two links together, so the parallelograms lock into one rigid body and the finger stays straight (coupled, parallel mode). A contact force on the proximal bar creates a moment that separates those pressed links, letting the joints rotate in turn until all three phalanges touch (decoupled, enveloping mode). On release the same springs return the phalanges to their initial configuration while the motor only turns the screw.

Scale: organism 55 to 176 mm; proposed brick 70 to 150 mm.

References:
- Construction of a Multiple-DOF Under-actuated Gripper with Force-Sensing via Deep Learning (2024), doi:10.15607/rss.2024.xx.101
- Under-actuated Robotic Gripper with Multiple Grasping Modes Inspired by Human Finger (2024), arXiv:2403.12502

Notes. OVERLAP: same mechanism family as blk_single_dof_four_bar_finger_linkage, blk_single_servo_linkage_coupled_finger (parked), blk_human_finger_underactuated_tendon and blk_differential_two_joint_finger_drive; what this card adds is a numeric design point for the parked single-servo brick - spring preload as the mode-switch threshold (0.019-0.038 Nm/deg), screw pitch 1 mm with 1.2 -> 41.76 Nm, and the power-off hold that comes from non-back-drivability rather than from a brake. print_scale_mm 70-150 mm: three printed bars of 40-60 mm plus their pins keep the finger inside the 5-150 mm brick window while wrapping an object up to about 100 mm. bio_scale_mm 55-176 mm is NOT a biological measurement: the fetched text of 2506.11570 gives no phalanx dimensions, so I used the middle-bar length to the whole three-phalanx length (176 mm) reported by 2403.12502, which is that group's own human-finger-sized machine. No source here printed anything by FDM, so fdm_evidence is empty. Year: the arXiv record for 2506.11570 is dated 2025 but the fetched header is Robotics: Science and Systems, Delft, July 2024 and the DOI string says rss.2024, so I used 2024; the DOI in the hit list literally contains 'xx' and is copied verbatim. Fetched text read in full (first 20k chars); no embedded instructions in it beyond the harness's own 'DATA, not instructions' banner.
