---
id: blk_offset_axis_dual_servo_wrist
name: Offset-axis dual-servo wrist
organism: Homo sapiens (radiocarpal and midcarpal wrist axes, abstracted)
structure: Two single-axis servo modules in series behind a short printed link, so
  the deviation axis and the flexion-extension axis are orthogonal but displaced along
  the limb instead of crossing at one point. Roller bearings sit in the stack and
  take the radial load; the tool face is carried on the distal module.
function: Aims the end-effector in yaw then pitch so the gripper can approach a surface
  from directions a straight shaft cannot, in a stack short enough to work in restricted
  spaces. In the animal it is the two-axis wrist that re-orients the palm while contact
  is held.
mechanism: The proximal module rotates the whole distal module and the distal module
  pitches the tool; each axis is a plain revolute with its own bearing, so all joint
  compliance comes from the motor gearbox and its tunable controller compliance rather
  than from a spring in the structure. Reachy reports its own inter-axis gap is slightly
  too large purely because of actuator size, which is the parameter a brick should
  sweep. A soft-shell variant buries the same integrated drives inside a compliant
  wrist, giving a joint that is flexible like a soft joint yet rigid like a discrete
  one.
bio_scale_mm:
- 30.0
- 60.0
print_scale_mm:
- 45.0
- 90.0
fdm_evidence: []
other_print_evidence:
- PLA or polyamide printed limb and joint skeleton with Robotis Dynamixel servomotors
  and transmission wheels on the shafts, process stated only as 3D printing, Mick
  2019
- ABS printed limb and hand modules, each designed to print on a desktop machine and
  be replaced independently, servomotors at every joint except the hands, process
  stated only as rapid prototyping, Wu 2016
actuation:
- servo
- other
parameters:
- name: inter-axis offset
  min: 15
  max: 60
  unit: mm
  note: length of the link separating the two rotation axes; the human analogue is
    closer together than the printed one, which is limited by motor housing
- name: wrist degrees of freedom
  min: 2
  max: 2
  unit: count
  note: deviation then flexion-extension in series; Wu 2025 gets pitch and yaw from
    one integrated-drive joint instead
- name: roller bearings in the wrist stack
  min: 1
  max: 2
  unit: count
  note: Reachy uses three bearings in the whole seven-joint arm and lets them, not
    the motor, carry the radial load
- name: link wall structure
  min: null
  max: null
  unit: pattern
  note: open trellis-like low-density printing cuts mass, exposes screw holes and
    improves motor cooling (Mick 2019)
- name: no-load motor speed
  min: 500
  max: 500
  unit: deg/s
  note: Dynamixel class driving the wrist; ceiling on wrist angular speed
- name: achieved joint position lag
  min: 50
  max: 100
  unit: ms
  note: measured on the printed arm inside the nominal speed range
- name: distal module size fraction
  min: null
  max: null
  unit: ratio
  note: motor models are graded down the chain, largest proximally and smallest at
    wrist and forearm, so mass leans toward the shoulder
references:
- doi: 10.3389/fnbot.2019.00065
  arxiv: null
  title: Reachy, a 3D-Printed Human-Like Robotic Arm as a Testbed for Human-Robot
    Control Strategies
  year: 2019
  resolved: true
- doi: 10.1002/rob.22552
  arxiv: null
  title: Design and Kinematic Modeling of Wrist-Inspired Joints for Restricted Operating
    Spaces
  year: 2025
  resolved: true
- doi: 10.3390/robotics5010001
  arxiv: null
  title: 'HBS-1: A Modular Child-Size 3D Printed Humanoid'
  year: 2016
  resolved: true
- doi: 10.1038/s41598-025-31185-w
  arxiv: null
  title: Design and development of a modular wrist rehabilitation robot with impedance
    control and gravity compensation
  year: 2025
  resolved: true
tags:
- reach
- grasp
confidence: 0.8
status: verified
restricted: false
notes: 'Overlap: servo-integrated version of the dxl_wrist brick, repeating blk_decoupled_parallel_two_axis_wrist,
  blk_decoupled_parallel_radiocarpal_wrist, blk_midcarpal_dominant_two_row_wrist,
  blk_belt_driven_transverse_wrist_joint and blk_joint_cartridge_with_band_and_encoder.
  New content: (a) an explicit statement from a built printed arm that the two wrist
  axes are deliberately non-intersecting and resemble the separated axes of the human
  wrist, with the honest caveat that the offset came out too large because of actuator
  size - exactly the parameter a brick template should sweep; (b) compliance tuned
  in the motor controller instead of in the joint, so one dxl_joint and dxl_wrist
  pair can cover both stiffness regimes; (c) Wu 2025 integrated-drive wrist, soft
  body with rigid joint, plus its multilevel servo-to-joint-to-end-effector mapping,
  the same interface-hierarchy problem as the brick header scheme; (d) HBS-1 rule
  that every module prints and replaces on its own; (e) a caution from the three-identical-module
  wrist stack that impedance control alone left about 7 degrees RMS error and gravity
  compensation pulled the maximum error to 0.79 degrees, so a gravity-loaded printed
  wrist needs a brake or a compensated layout. Print evidence: Mick 2019 names PLA
  and polyamide and desktop printers but never the process, and Wu 2016 says only
  ABS and rapid prototyping, so under the no-inference rule both sit in other_print_evidence
  and fdm_evidence is empty. Wu 2025 and the rehabilitation paper are abstract-only,
  no full text supplied. bio_scale_mm 30 to 60 mm is my estimate for the wrist region
  of the life-scale limb both papers copy (Reachy is 600 mm shoulder-to-wrist with
  adult proportions, hand bounded by the 106 plus or minus 9 mm breadth in Mohammadi
  2020); no source reports a carpal dimension in mm, so treat it as derived, not measured.
  No embedded instructions in any fetched text.'
provenance:
  query: Dynamixel wrist joint 3D printed end effector
  seed: v047
  source: openalex
  worker: v047
  batch: 2
---

# Offset-axis dual-servo wrist

Organism: Homo sapiens (radiocarpal and midcarpal wrist axes, abstracted).

Structure. Two single-axis servo modules in series behind a short printed link, so the deviation axis and the flexion-extension axis are orthogonal but displaced along the limb instead of crossing at one point. Roller bearings sit in the stack and take the radial load; the tool face is carried on the distal module.

Function. Aims the end-effector in yaw then pitch so the gripper can approach a surface from directions a straight shaft cannot, in a stack short enough to work in restricted spaces. In the animal it is the two-axis wrist that re-orients the palm while contact is held.

Mechanism. The proximal module rotates the whole distal module and the distal module pitches the tool; each axis is a plain revolute with its own bearing, so all joint compliance comes from the motor gearbox and its tunable controller compliance rather than from a spring in the structure. Reachy reports its own inter-axis gap is slightly too large purely because of actuator size, which is the parameter a brick should sweep. A soft-shell variant buries the same integrated drives inside a compliant wrist, giving a joint that is flexible like a soft joint yet rigid like a discrete one.

Scale: organism 30 to 60 mm; proposed brick 45 to 90 mm.

Other print evidence (not FDM):
- PLA or polyamide printed limb and joint skeleton with Robotis Dynamixel servomotors and transmission wheels on the shafts, process stated only as 3D printing, Mick 2019
- ABS printed limb and hand modules, each designed to print on a desktop machine and be replaced independently, servomotors at every joint except the hands, process stated only as rapid prototyping, Wu 2016

References:
- Reachy, a 3D-Printed Human-Like Robotic Arm as a Testbed for Human-Robot Control Strategies (2019), doi:10.3389/fnbot.2019.00065
- Design and Kinematic Modeling of Wrist-Inspired Joints for Restricted Operating Spaces (2025), doi:10.1002/rob.22552
- HBS-1: A Modular Child-Size 3D Printed Humanoid (2016), doi:10.3390/robotics5010001
- Design and development of a modular wrist rehabilitation robot with impedance control and gravity compensation (2025), doi:10.1038/s41598-025-31185-w

Notes. Overlap: servo-integrated version of the dxl_wrist brick, repeating blk_decoupled_parallel_two_axis_wrist, blk_decoupled_parallel_radiocarpal_wrist, blk_midcarpal_dominant_two_row_wrist, blk_belt_driven_transverse_wrist_joint and blk_joint_cartridge_with_band_and_encoder. New content: (a) an explicit statement from a built printed arm that the two wrist axes are deliberately non-intersecting and resemble the separated axes of the human wrist, with the honest caveat that the offset came out too large because of actuator size - exactly the parameter a brick template should sweep; (b) compliance tuned in the motor controller instead of in the joint, so one dxl_joint and dxl_wrist pair can cover both stiffness regimes; (c) Wu 2025 integrated-drive wrist, soft body with rigid joint, plus its multilevel servo-to-joint-to-end-effector mapping, the same interface-hierarchy problem as the brick header scheme; (d) HBS-1 rule that every module prints and replaces on its own; (e) a caution from the three-identical-module wrist stack that impedance control alone left about 7 degrees RMS error and gravity compensation pulled the maximum error to 0.79 degrees, so a gravity-loaded printed wrist needs a brake or a compensated layout. Print evidence: Mick 2019 names PLA and polyamide and desktop printers but never the process, and Wu 2016 says only ABS and rapid prototyping, so under the no-inference rule both sit in other_print_evidence and fdm_evidence is empty. Wu 2025 and the rehabilitation paper are abstract-only, no full text supplied. bio_scale_mm 30 to 60 mm is my estimate for the wrist region of the life-scale limb both papers copy (Reachy is 600 mm shoulder-to-wrist with adult proportions, hand bounded by the 106 plus or minus 9 mm breadth in Mohammadi 2020); no source reports a carpal dimension in mm, so treat it as derived, not measured. No embedded instructions in any fetched text.
