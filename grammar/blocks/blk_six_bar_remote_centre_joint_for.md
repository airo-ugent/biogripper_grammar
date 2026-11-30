---
id: blk_six_bar_remote_centre_joint_for
name: Six-bar remote-centre joint for phalanges
organism: Homo sapiens (finger MCP, PIP and DIP joints tracked by the exoskeleton)
structure: A finger-joint module in which a six-bar linkage produces a remote centre
  of motion that acts as an equivalent revolute joint, combined with two prismatic
  joints to form a closed loop together with the anatomical joint it drives. Three
  identical modules sit on one finger (MCP, PIP, DIP), and their drive modules are
  kept off the finger and reach each joint through a Bowden cable and hose.
function: In the person, these hinge-and-roll joints curl the phalanges around objects
  while the instantaneous centre of rotation shifts slightly through the range. Matching
  that moving centre lets a ringed mechanism flex the finger without interference
  and without putting translational force on the phalanges at any configuration.
mechanism: The bars are proportioned so the linkage's fixed rotation centre falls
  on the anatomical axis, and the two sliding joints absorb the residual offset as
  that axis migrates, which turns an open brace into a one-degree-of-freedom closed
  loop that includes the finger itself. Each joint is driven independently by its
  own motor, so the module can follow a measured anatomical trajectory rather than
  a prescribed arc. The concept was checked in simulation against a real finger trajectory,
  shown to accommodate two adjacent phalanges at all configurations, and then tested
  on 14 healthy subjects.
bio_scale_mm:
- 20.0
- 60.0
print_scale_mm:
- 30.0
- 75.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- tendon
- passive
parameters:
- name: bars_in_rcm_linkage
  min: 6
  max: 6
  unit: count
  note: six-bar equivalent revolute joint per the abstract
- name: prismatic_joints_per_module
  min: 2
  max: 2
  unit: count
  note: the pair that absorbs axis migration and closes the loop
- name: actuated_joints_per_finger
  min: 3
  max: 3
  unit: count
  note: MCP, PIP and DIP, each flexion/extension driven individually
- name: motors_per_finger
  min: 3
  max: 3
  unit: count
  note: one per joint, all off the finger; servo model NOT named in the source
- name: phalanges_spanned_per_module
  min: 2
  max: 2
  unit: count
  note: 'the validated load path: two adjacent phalanges at all configurations'
- name: joint_module_closed_loop_dof
  min: 1
  max: 1
  unit: dof
  note: one anatomical DOF per module once the loop is closed through the joint
- name: joint_module_span
  min: 30
  max: 75
  unit: mm
  note: NOT from the source; chosen so two printed bars plus two sliders clear an
    XM430 case envelope (28.5 x 46.5 x 34 mm, hardware/servos.yaml) at our 20-50 mm
    dxl_joint pitch
- name: axis_migration_clearance
  min: null
  max: null
  unit: mm
  note: not reported; this is the number the prismatic pair must be sized for and
    the first thing to recover from the thesis PDF
references:
- doi: 10.58837/chula.the.2014.1487
  arxiv: null
  title: DESIGN AND DEVELOPMENT OF A ROBOTIC FINGER EXOSKELETON FOR REHABILITATION
  year: 2014
  resolved: true
- doi: 10.59247/csol.v2i1.40
  arxiv: null
  title: Implementation of PID Control for Angular Position Control of Dynamixel Servo
    Motor
  year: 2024
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.5
status: rejected
restricted: false
notes: 'OVERLAP: nearest existing cards are blk_single_dof_four_bar_finger_linkage
  (verified; Homo sapiens MCP-IP chain replaced by rigid bars) and blk_single_servo_linkage_coupled_finger
  (parked), plus dxl_joint''s source card blk_human_metacarpophalangeal_knuckle_joint.
  What this adds over the four-bar family is the closed loop with the host joint and
  the two prismatic members: the four-bar gives a path, this gives a coincident rotation
  centre and explicitly removes translational force on the link, which is what a printed
  finger that must press evenly on a concave bowl or an inside corner needs. It is
  also a one-servo-per-joint candidate source card for dxl_joint (family segment,
  pending_drawing). EVIDENCE QUALITY: abstract only - this hit has no text_file in
  batch-02/hits/v034.json, so nothing is measured here. No print evidence of any kind
  is claimed by the source (it says only ''prototype''), so both evidence lists are
  empty by the no-inference rule; the printability argument is a plain mechanical
  one: rigid bars, pin bosses and a slider pair print as-is in PLA or PETG at 30-75
  mm, with the sliding pairs the only wear concern. bio_scale_mm [20, 60] is my estimate
  for one phalanx up to the two-phalanx span a module bridges; the source reports
  no anatomical dimensions. print_scale_mm is derived from hardware/servos.yaml, not
  from the paper. Servo caveat (second reference, 10.59247/csol.v2i1.40): it reports
  Dynamixel position control needing a re-tuned PID (Kp 0.01000, Ki 0.02703, Kd 0.00005)
  to hit a 75 deg setpoint, with angle stable over 11.00-12.00 V and a stated overheating
  tendency - relevant because the RCM benefit assumes the joint can be positioned
  compliantly, whereas our Dynamixels are 288.4-353.5:1 and not backdrivable, so a
  servo rigidly in a closed kinematic loop will fight the axis-migration clearance
  unless that slider pair or a printed TPU shear element carries the mismatch. Years:
  the Crossref records returned year=null; 2014 and 2023 are read off the DOI strings
  10.58837/chula.the.2014.1487 and the record''s own year field respectively. Scout
  speculation, NOT in the source, do not card it: if the object being grasped replaces
  the anatomical link, the same closed loop becomes an object-conforming grasp.'
provenance:
  query: Dynamixel servo robotic finger design
  seed: v034
  source: crossref
  worker: v034
  batch: 2
---

# Six-bar remote-centre joint for phalanges

Organism: Homo sapiens (finger MCP, PIP and DIP joints tracked by the exoskeleton).

Structure. A finger-joint module in which a six-bar linkage produces a remote centre of motion that acts as an equivalent revolute joint, combined with two prismatic joints to form a closed loop together with the anatomical joint it drives. Three identical modules sit on one finger (MCP, PIP, DIP), and their drive modules are kept off the finger and reach each joint through a Bowden cable and hose.

Function. In the person, these hinge-and-roll joints curl the phalanges around objects while the instantaneous centre of rotation shifts slightly through the range. Matching that moving centre lets a ringed mechanism flex the finger without interference and without putting translational force on the phalanges at any configuration.

Mechanism. The bars are proportioned so the linkage's fixed rotation centre falls on the anatomical axis, and the two sliding joints absorb the residual offset as that axis migrates, which turns an open brace into a one-degree-of-freedom closed loop that includes the finger itself. Each joint is driven independently by its own motor, so the module can follow a measured anatomical trajectory rather than a prescribed arc. The concept was checked in simulation against a real finger trajectory, shown to accommodate two adjacent phalanges at all configurations, and then tested on 14 healthy subjects.

Scale: organism 20 to 60 mm; proposed brick 30 to 75 mm.

References:
- DESIGN AND DEVELOPMENT OF A ROBOTIC FINGER EXOSKELETON FOR REHABILITATION (2014), doi:10.58837/chula.the.2014.1487
- Implementation of PID Control for Angular Position Control of Dynamixel Servo Motor (2024), doi:10.59247/csol.v2i1.40

Notes. OVERLAP: nearest existing cards are blk_single_dof_four_bar_finger_linkage (verified; Homo sapiens MCP-IP chain replaced by rigid bars) and blk_single_servo_linkage_coupled_finger (parked), plus dxl_joint's source card blk_human_metacarpophalangeal_knuckle_joint. What this adds over the four-bar family is the closed loop with the host joint and the two prismatic members: the four-bar gives a path, this gives a coincident rotation centre and explicitly removes translational force on the link, which is what a printed finger that must press evenly on a concave bowl or an inside corner needs. It is also a one-servo-per-joint candidate source card for dxl_joint (family segment, pending_drawing). EVIDENCE QUALITY: abstract only - this hit has no text_file in batch-02/hits/v034.json, so nothing is measured here. No print evidence of any kind is claimed by the source (it says only 'prototype'), so both evidence lists are empty by the no-inference rule; the printability argument is a plain mechanical one: rigid bars, pin bosses and a slider pair print as-is in PLA or PETG at 30-75 mm, with the sliding pairs the only wear concern. bio_scale_mm [20, 60] is my estimate for one phalanx up to the two-phalanx span a module bridges; the source reports no anatomical dimensions. print_scale_mm is derived from hardware/servos.yaml, not from the paper. Servo caveat (second reference, 10.59247/csol.v2i1.40): it reports Dynamixel position control needing a re-tuned PID (Kp 0.01000, Ki 0.02703, Kd 0.00005) to hit a 75 deg setpoint, with angle stable over 11.00-12.00 V and a stated overheating tendency - relevant because the RCM benefit assumes the joint can be positioned compliantly, whereas our Dynamixels are 288.4-353.5:1 and not backdrivable, so a servo rigidly in a closed kinematic loop will fight the axis-migration clearance unless that slider pair or a printed TPU shear element carries the mismatch. Years: the Crossref records returned year=null; 2014 and 2023 are read off the DOI strings 10.58837/chula.the.2014.1487 and the record's own year field respectively. Scout speculation, NOT in the source, do not card it: if the object being grasped replaces the anatomical link, the same closed loop becomes an object-conforming grasp.
