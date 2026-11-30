---
id: blk_motor_in_finger_micro_closed_loop_six
name: Motor-in-finger micro closed-loop six-bar
organism: None reported (micro robot finger; the source gives a machine, not an animal)
structure: 'A miniature robot finger built as one closed-loop six-bar linkage with
  a linear ultrasonic motor mounted on the finger itself: the stator is a cuboid about
  2 mm on a side, among the smallest linear motors reported, and it drives the crank
  of the loop directly.'
function: Micro hands normally place their actuators far from the end effectors to
  keep the fingers small, which costs controllability and dexterity; carrying a 2
  mm linear motor inside the finger buys several distinct finger motions in a confined
  space, and the roughly 7.75 mN output is enough to handle tiny objects.
mechanism: The stator's linear ultrasonic stroke is fed into the crank of a closed
  six-bar loop, so one input fixes every joint angle and the finger flexes as a unit
  with no remote transmission. Linkage kinematics are scale-free, so the same bar
  ratios that work at finger size work at a few millimetres, where tendons, sheaths
  and gears become hard to assemble and align.
bio_scale_mm:
- 2.0
- 4.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence:
- Closed-loop six-bar miniature finger built by micro fabrication, process not stated
  as filament, Izuhara 2018
actuation:
- other
- servo
parameters:
- name: stator cuboid edge
  min: 2.0
  max: 2.5
  unit: mm
  note: reported as approximately 2 mm on a side; sets the smallest realisable joint
    pitch in the scaled-down direction
- name: motor output force
  min: 7.75
  max: 7.75
  unit: mN
  note: prototype output at low voltage; the abstract labels it torque but quotes
    mN
- name: bars in the closed loop
  min: 6
  max: 6
  unit: count
  note: one closed six-bar loop, 1 DoF
- name: brick length at printable scale
  min: 15
  max: 40
  unit: mm
  note: 'my proposal, not the source''s: the loop geometry scales freely, so print
    the narrow-gaps version at 15-40 mm where 1.5 mm pins and a 0.4 mm nozzle still
    resolve the joints'
- name: actuator-to-finger distance
  min: 0
  max: 5
  unit: mm
  note: 'the design variable of interest: this card argues for on-finger drive instead
    of a remote tendon run'
references:
- doi: 10.1109/iros.2018.8594098
  arxiv: null
  title: Miniature Robot Finger Using a Micro Linear Ultrasonic Motor and a Closed-Loop
    Linkage
  year: 2018
  resolved: true
- doi: 10.1115/detc1992-0227
  arxiv: null
  title: Optimal Design of a Six-Bar Linkage for an Anthropomorphic Three-Jointed
    Finger Mechanism
  year: 1992
  resolved: true
tags:
- reach
- grasp
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'NOT ZOOLOGICAL: organism is honestly empty - this is a robot-only card, precedent
  for which exists in the library (e.g. the bristle-bot and engineered-lock cards).
  WHAT IS BRICK-WORTHY: the closed-loop 1-DoF layout at small scale with the actuator
  carried on the finger, which is the version of this seed that suits cleaning narrow
  gaps and recesses; the ultrasonic motor itself is NOT reproducible in FDM and confidence
  is capped for that reason. bio_scale_mm 2-4 is the reported stator size only - the
  paper''s abstract gives no dimension for the finger itself, so the functional-unit
  size is under-reported here. print_scale_mm 15-40 is my scale-up proposal so a 0.4
  mm nozzle print keeps at least 1.5 mm pin diameters; a 5 mm print of this loop is
  kinematically fine but joints wear out. OTHER PRINT EVIDENCE is ''micro fabrication'',
  unstated process, so it is not in fdm_evidence under the no-inference rule. OVERLAP:
  contrasts with blk_joint_level_direct_drive_servo_finger (servo at every joint)
  and with the tendon-route bricks (blk_route, blk_annular_pulley_tendon_trochlea),
  which are exactly the remote-drive solution this card avoids. No embedded instructions
  found.'
provenance:
  query: six-bar linkage finger mechanism
  seed: k016
  source: openalex
  worker: k016
  batch: 2
---

# Motor-in-finger micro closed-loop six-bar

Organism: None reported (micro robot finger; the source gives a machine, not an animal).

Structure. A miniature robot finger built as one closed-loop six-bar linkage with a linear ultrasonic motor mounted on the finger itself: the stator is a cuboid about 2 mm on a side, among the smallest linear motors reported, and it drives the crank of the loop directly.

Function. Micro hands normally place their actuators far from the end effectors to keep the fingers small, which costs controllability and dexterity; carrying a 2 mm linear motor inside the finger buys several distinct finger motions in a confined space, and the roughly 7.75 mN output is enough to handle tiny objects.

Mechanism. The stator's linear ultrasonic stroke is fed into the crank of a closed six-bar loop, so one input fixes every joint angle and the finger flexes as a unit with no remote transmission. Linkage kinematics are scale-free, so the same bar ratios that work at finger size work at a few millimetres, where tendons, sheaths and gears become hard to assemble and align.

Scale: organism 2 to 4 mm; proposed brick 15 to 40 mm.

Other print evidence (not FDM):
- Closed-loop six-bar miniature finger built by micro fabrication, process not stated as filament, Izuhara 2018

References:
- Miniature Robot Finger Using a Micro Linear Ultrasonic Motor and a Closed-Loop Linkage (2018), doi:10.1109/iros.2018.8594098
- Optimal Design of a Six-Bar Linkage for an Anthropomorphic Three-Jointed Finger Mechanism (1992), doi:10.1115/detc1992-0227

Notes. NOT ZOOLOGICAL: organism is honestly empty - this is a robot-only card, precedent for which exists in the library (e.g. the bristle-bot and engineered-lock cards). WHAT IS BRICK-WORTHY: the closed-loop 1-DoF layout at small scale with the actuator carried on the finger, which is the version of this seed that suits cleaning narrow gaps and recesses; the ultrasonic motor itself is NOT reproducible in FDM and confidence is capped for that reason. bio_scale_mm 2-4 is the reported stator size only - the paper's abstract gives no dimension for the finger itself, so the functional-unit size is under-reported here. print_scale_mm 15-40 is my scale-up proposal so a 0.4 mm nozzle print keeps at least 1.5 mm pin diameters; a 5 mm print of this loop is kinematically fine but joints wear out. OTHER PRINT EVIDENCE is 'micro fabrication', unstated process, so it is not in fdm_evidence under the no-inference rule. OVERLAP: contrasts with blk_joint_level_direct_drive_servo_finger (servo at every joint) and with the tendon-route bricks (blk_route, blk_annular_pulley_tendon_trochlea), which are exactly the remote-drive solution this card avoids. No embedded instructions found.
