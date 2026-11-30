---
id: blk_x_differential_and_seesaw_finger_tree
name: X-differential and seesaw finger tree
organism: None surveyed (engineered differential linkage; the source names no organism)
structure: 'Four fingers fed by one actuator through an X-shaped differential coupler
  in the palm and two seesaw rockers: the X takes the single input and offers two
  outputs, each rocker handing one output to a pair of fingers. Pin joints throughout,
  no tendons, with the kinematics and statics of the gripper-object system derived
  for the design.'
function: Closes four fingertips on irregular flat objects, adapting to their shape
  and size, while holding the grasped object at the same position and posture relative
  to the gripper throughout the closure, which is what lets a fixture-to-fixture assembly
  run with no vision system and no six-axis force-torque sensor.
mechanism: The X is a force-summing coupler, so whichever side meets less resistance
  takes more travel and the closure self-balances over an uneven outline without control.
  Each rocker adds its own ratio and travel limit, giving more contact points than
  a two-finger jaw and a fingertip force that follows from the single actuator torque
  through the closed chain. Because the resulting grasp pose is repeatable, the arm
  only has to execute a predefined motion keyed to the known offset between the two
  fixtures.
bio_scale_mm:
- 70.0
- 140.0
print_scale_mm:
- 70.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: fingers
  min: 4
  max: 4
  unit: count
  note: 'source: single actuator, four-finger adaptive gripper'
- name: actuators
  min: 1
  max: 1
  unit: count
  note: the whole gripper; the paper states no actuator model
- name: differential_outputs
  min: 2
  max: 2
  unit: count
  note: two terminals of the X coupler, one per seesaw rocker
- name: contact_points
  min: 4
  max: 8
  unit: count
  note: proposed; the source says only more contact points than a fingertip grasp,
    without a number
- name: rocker_ratio
  min: null
  max: null
  unit: null
  note: each seesaw splits one output to two fingers; the ratio is set by where the
    pins sit, no value in the abstract
- name: grasping_force
  min: null
  max: null
  unit: N
  note: stated as controllable open-loop from the static model; no numeric force in
    the abstract
references:
- doi: 10.1109/tie.2023.3236083
  arxiv: null
  title: A Single-Actuator Four-Finger Adaptive Gripper for Robotic Assembly
  year: 2023
  resolved: true
tags:
- grasp
- conform
- capture
confidence: 0.75
status: verified
restricted: false
notes: 'Abstract-level evidence only: this hit had no text_file, so there are no link
  lengths, no materials and no process. The source states the gripper was fabricated
  and tested on a UR5 but not how, so both print-evidence lists are empty rather than
  guessed. bio_scale_mm and print_scale_mm are both proposals - the palm coupler and
  fingers of a gripper for flat irregular parts, sized to our 150 mm print ceiling.
  Overlap: this is the gripper-scale counterpart of blk_differential_two_joint_finger_drive
  (one finger, two joints) and blk_lockable_differential_pose_hold; nothing in the
  library yet sums forces across four fingers at the hub, so it pairs with brick palm
  as a mount rather than competing with a joint card. Task relevance is the carry
  half of the set - taking a 50 mL tube, a 90 mm dish or a spatula through a brush
  station, where a repeatable grasp pose under lateral disturbance matters more than
  wrap. Needs a full-text pull before it can become a template: criterion 1 rests
  on the plain mechanical argument that a four-bar plus two rockers prints in PLA
  or PETG with pinned bores, and the joints are then the wear point under scraping
  loads.'
provenance:
  query: single motor multi-finger gripper linkage
  seed: k014
  source: openalex
  worker: k014
  batch: 2
---

# X-differential and seesaw finger tree

Organism: None surveyed (engineered differential linkage; the source names no organism).

Structure. Four fingers fed by one actuator through an X-shaped differential coupler in the palm and two seesaw rockers: the X takes the single input and offers two outputs, each rocker handing one output to a pair of fingers. Pin joints throughout, no tendons, with the kinematics and statics of the gripper-object system derived for the design.

Function. Closes four fingertips on irregular flat objects, adapting to their shape and size, while holding the grasped object at the same position and posture relative to the gripper throughout the closure, which is what lets a fixture-to-fixture assembly run with no vision system and no six-axis force-torque sensor.

Mechanism. The X is a force-summing coupler, so whichever side meets less resistance takes more travel and the closure self-balances over an uneven outline without control. Each rocker adds its own ratio and travel limit, giving more contact points than a two-finger jaw and a fingertip force that follows from the single actuator torque through the closed chain. Because the resulting grasp pose is repeatable, the arm only has to execute a predefined motion keyed to the known offset between the two fixtures.

Scale: organism 70 to 140 mm; proposed brick 70 to 150 mm.

References:
- A Single-Actuator Four-Finger Adaptive Gripper for Robotic Assembly (2023), doi:10.1109/tie.2023.3236083

Notes. Abstract-level evidence only: this hit had no text_file, so there are no link lengths, no materials and no process. The source states the gripper was fabricated and tested on a UR5 but not how, so both print-evidence lists are empty rather than guessed. bio_scale_mm and print_scale_mm are both proposals - the palm coupler and fingers of a gripper for flat irregular parts, sized to our 150 mm print ceiling. Overlap: this is the gripper-scale counterpart of blk_differential_two_joint_finger_drive (one finger, two joints) and blk_lockable_differential_pose_hold; nothing in the library yet sums forces across four fingers at the hub, so it pairs with brick palm as a mount rather than competing with a joint card. Task relevance is the carry half of the set - taking a 50 mL tube, a 90 mm dish or a spatula through a brush station, where a repeatable grasp pose under lateral disturbance matters more than wrap. Needs a full-text pull before it can become a template: criterion 1 rests on the plain mechanical argument that a four-bar plus two rockers prints in PLA or PETG with pinned bores, and the joints are then the wear point under scraping loads.
