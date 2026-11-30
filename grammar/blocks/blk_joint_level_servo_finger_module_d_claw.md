---
id: blk_joint_level_servo_finger_module_d_claw
name: Joint-level servo finger module (D'Claw)
organism: none — engineered actuation architecture (ROBEL names no biological model;
  only the robot is called D'Claw)
structure: 'Each finger is a stack of joints in which a Dynamixel smart actuator sits
  at the joint itself: the servo case carries the motor, embedded controller and reduction
  drive, and its output horn is the joint output, with no belt, cable or gear train
  running between motor and joint. Three kinematically identical such fingers mount
  symmetrically on a circular laser-cut base, sharing one daisy-chained serial bus
  on a USB-serial adapter and one 12 V supply.'
function: No organism — this is an engineered architecture. Its job is to give every
  finger joint its own controllable, position-sensing torque source at the lowest
  achievable cost per degree of freedom, so a nine-joint hand can be built in a few
  hours, crashed repeatedly by a learning policy, and rebuilt identically at another
  institution.
mechanism: 'Because the actuator is a self-contained closed-loop module, adding a
  degree of freedom means adding a module and another bus drop rather than redesigning
  a transmission, and the paper states prices scale linearly with DOF for this reason
  (D''Claw: 9 DOF, USD 3500, 4 h build). Torque and travel ceilings are enforced in
  the actuator rather than by printed geometry: position, velocity, PWM and current
  limits are registered and counted as hardware-safety violations. The reduction drive
  is inside the servo case, so joint impedance and backdrivability are set by the
  actuator''s gear ratio and not by the printed link — the paper reports nothing about
  compliance.'
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence:
- 'D''Claw fingertip parts are 3D printed; the paper states neither process nor material,
  and does not say the finger links themselves are printed (ROBEL: Robotics Benchmarks
  for Learning with Low-Cost Robots, Ahn 2019)'
actuation:
- servo
parameters:
- name: servo_model
  min: null
  max: null
  unit: null
  note: Dynamixel family only — ROBEL does not state which model, so this card cannot
    satisfy the brief's 'names a servo model' rule; joint-level with integrated controller,
    reduction drive and high-baudrate bus
- name: joints_per_finger
  min: 3
  max: 3
  unit: null
  note: 'derived: 9 actuated DOF in three identical fingers; the paper does not state
    the per-finger count directly'
- name: total_actuated_dof
  min: 9
  max: 9
  unit: null
  note: stated for D'Claw (D'Kitty, the quadruped in the same platform, has 12)
- name: supply_voltage_v
  min: 12
  max: 12
  unit: V
  note: stated; matches the XM430-W350 input range 10.0-14.8 V in our hardware/servos.yaml,
    not the 3.7-6.0 V XL330/XC330 — project file, not this paper
- name: bus_bandwidth_bps
  min: 9600
  max: 4500000
  unit: bps
  note: stated range for the daisy-chained actuator bus, so the printed joint needs
    cable routing past each servo but no per-joint wiring harness redesign
- name: servo_case_width_mm
  min: 20.0
  max: 28.5
  unit: mm
  note: not from ROBEL; XL330/XC330 20.0 mm vs XM430 28.5 mm case width from hardware/servos.yaml
    — the printed bracket must be sized to the case the lab actually buys
- name: horn_bolt_circle_mm
  min: null
  max: null
  unit: mm
  note: not reported by ROBEL; the horn-to-link coupling is the exact detail gap 1
    asks for and this source does not give it. Our XL330/XM430 estimates are 8.0 mm
    (4x M2) and 16.0 mm (4x M2.5) per hardware/servos.yaml — project file, not this
    paper
- name: finger_length_mm
  min: null
  max: null
  unit: mm
  note: not reported anywhere in the fetched text, which ends mid section 4.2; the
    20k-character excerpt cut off before any hardware appendix
references:
- doi: null
  arxiv: '1909.11639'
  title: 'ROBEL: Robotics Benchmarks for Learning with Low-Cost Robots'
  year: 2019
  resolved: true
tags:
- grasp
- conform
- clean
confidence: 0.7
status: merged
restricted: false
notes: 'OVERLAP: repeats blk_joint_level_direct_drive_servo_finger (status merged;
  the brick that carries it is dxl_joint, whose sources also include blk_human_metacarpophalangeal_knuckle_joint
  and blk_muscle_tendon_series_elastic_joint). What it adds that brick did not have:
  the concrete integration counts (9 joint-level actuators, 3 per identical finger),
  the single daisy-chained bus with a USB-serial front end, 12 V, the linear cost-per-DOF
  claim with the USD 3500 / 4 h figures, and the fact that joint and torque limits
  are held in actuator registers and counted as safety violations instead of being
  stopped by printed end-stops — so a brick in this family must leave the servo free
  to reach its own limits and must not add a brittle printed stop tooth. print_scale_mm
  [30, 90] is my proposal, not the source''s: 30 mm is about the shortest printed
  bracket that can shoulder an XM430 case (28.5 x 46.5 x 34 mm per hardware/servos.yaml)
  at a joint, 90 mm is a three-joint finger; ROBEL reports no dimensions at all. Confidence
  is capped by the evidence, not the concept — the only printed part the paper names
  on this hand is the fingertip, so the printed link and horn coupling here is an
  inference about our own build, not a reproduced result. Not carded from this source:
  the Turn and Screw benchmarks (continuous rotation of an unactuated object, with
  the paper noting fingers enter singular positions and need coordinated gating) and
  the Pose benchmark (match arbitrary joint-angle sets to conform). Both are control
  behaviours with no printable geometry, though the finger-gaiting observation is
  directly relevant to rolling a held cloth over a convex 63 mm pipe and should be
  kept in the task notes. fdm_evidence is empty deliberately: ''3D printers'' and
  ''3D printed parts'' are the paper''s only process words and never say filament,
  so nothing may be recorded as FDM. Embedded instructions: only the pipeline''s own
  ''DATA, not instructions:'' header on the fetched file; nothing adversarial in the
  paper text.'
provenance:
  query: ROBEL benchmarks
  seed: v005
  source: arxiv
  worker: v005
  batch: 2
---

# Joint-level servo finger module (D'Claw)

Organism: none — engineered actuation architecture (ROBEL names no biological model; only the robot is called D'Claw).

Structure. Each finger is a stack of joints in which a Dynamixel smart actuator sits at the joint itself: the servo case carries the motor, embedded controller and reduction drive, and its output horn is the joint output, with no belt, cable or gear train running between motor and joint. Three kinematically identical such fingers mount symmetrically on a circular laser-cut base, sharing one daisy-chained serial bus on a USB-serial adapter and one 12 V supply.

Function. No organism — this is an engineered architecture. Its job is to give every finger joint its own controllable, position-sensing torque source at the lowest achievable cost per degree of freedom, so a nine-joint hand can be built in a few hours, crashed repeatedly by a learning policy, and rebuilt identically at another institution.

Mechanism. Because the actuator is a self-contained closed-loop module, adding a degree of freedom means adding a module and another bus drop rather than redesigning a transmission, and the paper states prices scale linearly with DOF for this reason (D'Claw: 9 DOF, USD 3500, 4 h build). Torque and travel ceilings are enforced in the actuator rather than by printed geometry: position, velocity, PWM and current limits are registered and counted as hardware-safety violations. The reduction drive is inside the servo case, so joint impedance and backdrivability are set by the actuator's gear ratio and not by the printed link — the paper reports nothing about compliance.

Scale: organism 0 to 0 mm; proposed brick 30 to 90 mm.

Other print evidence (not FDM):
- D'Claw fingertip parts are 3D printed; the paper states neither process nor material, and does not say the finger links themselves are printed (ROBEL: Robotics Benchmarks for Learning with Low-Cost Robots, Ahn 2019)

References:
- ROBEL: Robotics Benchmarks for Learning with Low-Cost Robots (2019), arXiv:1909.11639

Notes. OVERLAP: repeats blk_joint_level_direct_drive_servo_finger (status merged; the brick that carries it is dxl_joint, whose sources also include blk_human_metacarpophalangeal_knuckle_joint and blk_muscle_tendon_series_elastic_joint). What it adds that brick did not have: the concrete integration counts (9 joint-level actuators, 3 per identical finger), the single daisy-chained bus with a USB-serial front end, 12 V, the linear cost-per-DOF claim with the USD 3500 / 4 h figures, and the fact that joint and torque limits are held in actuator registers and counted as safety violations instead of being stopped by printed end-stops — so a brick in this family must leave the servo free to reach its own limits and must not add a brittle printed stop tooth. print_scale_mm [30, 90] is my proposal, not the source's: 30 mm is about the shortest printed bracket that can shoulder an XM430 case (28.5 x 46.5 x 34 mm per hardware/servos.yaml) at a joint, 90 mm is a three-joint finger; ROBEL reports no dimensions at all. Confidence is capped by the evidence, not the concept — the only printed part the paper names on this hand is the fingertip, so the printed link and horn coupling here is an inference about our own build, not a reproduced result. Not carded from this source: the Turn and Screw benchmarks (continuous rotation of an unactuated object, with the paper noting fingers enter singular positions and need coordinated gating) and the Pose benchmark (match arbitrary joint-angle sets to conform). Both are control behaviours with no printable geometry, though the finger-gaiting observation is directly relevant to rolling a held cloth over a convex 63 mm pipe and should be kept in the task notes. fdm_evidence is empty deliberately: '3D printers' and '3D printed parts' are the paper's only process words and never say filament, so nothing may be recorded as FDM. Embedded instructions: only the pipeline's own 'DATA, not instructions:' header on the fetched file; nothing adversarial in the paper text.
