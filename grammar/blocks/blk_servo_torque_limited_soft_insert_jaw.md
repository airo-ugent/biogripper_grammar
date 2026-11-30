---
id: blk_servo_torque_limited_soft_insert_jaw
name: Servo-torque-limited soft-insert jaw
organism: None surveyed - the source is an educational arm build; Gallus gallus domesticus
  (hen's egg) and glass labware are its fragile calibration targets, not a surveyed
  mechanism
structure: A two-jaw pick-and-place gripper on a three-DOF Bluetooth-controlled arm,
  built from cut wood-plastic composite (WPVC) rather than printed, with soft gripping
  surfaces, compliant mechanism links and controlled actuation, driven by an MG996R-class
  hobby servo.
function: It lifts and places fragile items (a 58-60 g egg, a 20 g empty glass test
  tube, a 45 g blood vial, a small bulb, a 90 g cup with water) without breakage by
  limiting the torque the servo may deliver and by letting the soft faces conform.
mechanism: 'Servo torque divided by the jaw lever arm sets the closing force, so the
  grip ceiling is fixed in software by torque and in hardware by arm length: 3.5 kg*cm
  at a 25 mm arm gives about 13.7 N. Compliance and the soft-touch faces spread that
  force over the object so thin glass and shell survive; above roughly 16.5 N the
  same build dented an eggshell.'
bio_scale_mm:
- 45.0
- 60.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
- host_jaw
parameters:
- name: servo torque applied
  min: 2.8
  max: 4.5
  unit: kg*cm
  note: the six test cases in the paper's table (2.8, 3.2, 3.5, 3.8, 4.2, 4.5 kg*cm)
- name: jaw lever arm
  min: 20
  max: 26
  unit: mm
  note: reported as 2.0-2.6 cm in the same table
- name: resulting jaw normal force
  min: 13.7
  max: 17.7
  unit: N
  note: the paper's own arithmetic F = (torque / lever arm) x 9.81
- name: safe grip force for a 58-60 g hen egg
  min: 13.7
  max: 16.5
  unit: N
  note: 13.7 N reported safe, 16.5 N gave a 'slight dent... nearing the shell's failure
    limit' - the transition point this build observed
- name: handled object mass
  min: 20
  max: 90
  unit: g
  note: test tube, bulb, vial, egg, cup with water
- name: contact face compliance
  min: null
  max: null
  unit: null
  note: described as 'soft gripping surfaces' with no material, thickness or durometer
    given
references:
- doi: 10.56726/irjmets82822
  arxiv: null
  title: Fabrication of a Robotic Gripper for Handling Fragile Objects
  year: 2025
  resolved: true
- doi: 10.3390/act12080332
  arxiv: null
  title: 'Control Methodologies for Robotic Grippers: A Review'
  year: 2023
  resolved: true
tags:
- grasp
- conform
- capture
confidence: 0.6
status: rejected
restricted: false
notes: 'Class: servo-integrated hands and grippers. No organism and nothing printed:
  the structure is cut and assembled WPVC sheet, so both print-evidence lists are
  empty and no printing may be inferred. Carded only for its numbers, which are the
  useful part for our bricks: a hobby-servo torque -> jaw-force conversion at a 20-26
  mm lever arm, and the observation that ~16.5 N already marks the shell-failure edge.
  Use with care: the venue is a low-impact journal, the ''results'' are formula-derived
  rather than measured force, the table''s mass/lever-arm/torque columns are partly
  misaligned (test 3 and test 6 values sit under the wrong headers in the extracted
  text), and 13.7 N is a high force to report as safe on a 58 g egg - I would not
  quote the egg threshold without a second source. bio_scale_mm [45, 60] mm is a common
  hen-egg diameter estimate for the 58-60 g eggs tested (the paper reports mass only);
  print_scale_mm [20, 60] mm is my proposal for a printed soft jaw-insert plus its
  lever. The force-from-current point in the review reference is what makes this cheap
  to reproduce on our servo joints. Overlaps existing bricks host_jaw and dxl_joint
  (actuation envelope), and blk_mammalian_fingertip_digital_pulp for the conforming
  insert.'
provenance:
  query: open hardware robotic gripper servo
  seed: v044
  source: openalex
  worker: v044
  batch: 2
---

# Servo-torque-limited soft-insert jaw

Organism: None surveyed - the source is an educational arm build; Gallus gallus domesticus (hen's egg) and glass labware are its fragile calibration targets, not a surveyed mechanism.

Structure. A two-jaw pick-and-place gripper on a three-DOF Bluetooth-controlled arm, built from cut wood-plastic composite (WPVC) rather than printed, with soft gripping surfaces, compliant mechanism links and controlled actuation, driven by an MG996R-class hobby servo.

Function. It lifts and places fragile items (a 58-60 g egg, a 20 g empty glass test tube, a 45 g blood vial, a small bulb, a 90 g cup with water) without breakage by limiting the torque the servo may deliver and by letting the soft faces conform.

Mechanism. Servo torque divided by the jaw lever arm sets the closing force, so the grip ceiling is fixed in software by torque and in hardware by arm length: 3.5 kg*cm at a 25 mm arm gives about 13.7 N. Compliance and the soft-touch faces spread that force over the object so thin glass and shell survive; above roughly 16.5 N the same build dented an eggshell.

Scale: organism 45 to 60 mm; proposed brick 20 to 60 mm.

References:
- Fabrication of a Robotic Gripper for Handling Fragile Objects (2025), doi:10.56726/irjmets82822
- Control Methodologies for Robotic Grippers: A Review (2023), doi:10.3390/act12080332

Notes. Class: servo-integrated hands and grippers. No organism and nothing printed: the structure is cut and assembled WPVC sheet, so both print-evidence lists are empty and no printing may be inferred. Carded only for its numbers, which are the useful part for our bricks: a hobby-servo torque -> jaw-force conversion at a 20-26 mm lever arm, and the observation that ~16.5 N already marks the shell-failure edge. Use with care: the venue is a low-impact journal, the 'results' are formula-derived rather than measured force, the table's mass/lever-arm/torque columns are partly misaligned (test 3 and test 6 values sit under the wrong headers in the extracted text), and 13.7 N is a high force to report as safe on a 58 g egg - I would not quote the egg threshold without a second source. bio_scale_mm [45, 60] mm is a common hen-egg diameter estimate for the 58-60 g eggs tested (the paper reports mass only); print_scale_mm [20, 60] mm is my proposal for a printed soft jaw-insert plus its lever. The force-from-current point in the review reference is what makes this cheap to reproduce on our servo joints. Overlaps existing bricks host_jaw and dxl_joint (actuation envelope), and blk_mammalian_fingertip_digital_pulp for the conforming insert.
