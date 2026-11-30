---
id: blk_worm_gear_single_servo_three_finger_hand
name: Worm-gear single-servo three-finger hand
organism: None reported (engineered transmission; the library analogue is a digit
  chain whose distal joint flexes only after the proximal one is blocked, which this
  source does not claim)
structure: A base and palm module in which one smart servo lies on the gripper axis
  and drives a worm fixed to its shaft; a set of worm wheels, one branch per finger
  at 120 degrees, take that rotation. Each finger is two phalanges, two links, a worm
  wheel rigidly joined to the first link, an extension spring bridging the phalanges,
  and machined steel pivots with retaining rings. All printed parts have flat surfaces;
  thin rubber-like cushions sit in designed spacings on the finger and palm faces
  and can be swapped for tactile sensors.
function: No organism - its job is to get six joints and adaptive wrapping out of
  a single actuator, one supply and one control bus, on a desktop printer and a machine
  shop's worth of shafts (whole gripper about 500 g, prototype cost under USD 400
  in 2015 pricing, driven from MATLAB, C/C++ or ROS with no custom driver board).
mechanism: The worm mesh is deliberately non-backdrivable, so the gear train holds
  the grasp and the load cannot run back through the motor - the opposite of the backdrivable-joint
  choice. Within a finger the spring keeps the two phalanges acting as one rigid body
  while nothing is touched; once the proximal phalanx is stopped by the object, continued
  torque stretches the spring and only the distal phalanx rotates, giving one-DOF
  adaptive wrap. The speed-and-torque split is re-tuned by moving the gear axes apart
  within the standoff spacing rather than by new parts, and the spring stiffness is
  selected from a quasi-static virtual-power balance using the actuator torque and
  the desired distal-joint travel. The gear tooth module is kept large and the number
  of small parts minimal because, in the source's own words, low-cost desktop printers
  cannot reliably produce strong precise miniature parts.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 50.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Whole ABS structure - base, palm, phalanges, links, worm and worm wheels - printed
  on a UP Plus desktop 3D printer; the source says only '3D printer', '3D-printed'
  and 'ABS plastic' and never names filament or FDM, so this is recorded as an unstated
  process, Telegenov, Tlegenov and Shintemirov 2015
- Fingertip, phalange and palm cushion covers printed in a soft rubber-like material,
  with any rubber-like filament suggested; process stated only as 3D printing, same
  source
- Open-source SolidWorks CAD package of the gripper released for download from the
  authors' lab site for desktop re-printing, same source
actuation:
- servo
- passive
parameters:
- name: servo_output_torque_Nm
  min: 2.5
  max: 2.5
  unit: N-m
  note: Dynamixel MX-28 output torque, stated, at 12 V
- name: servo_supply_voltage_v
  min: 12
  max: 12
  unit: V
  note: stated; check against our own servo ranges before a brick claims compatibility
    - that file is not part of this paper
- name: fingers
  min: 3
  max: 3
  unit: null
  note: stated, driven simultaneously from one actuator
- name: inter_finger_angle_deg
  min: 120
  max: 120
  unit: deg
  note: fingers on a circular palm; the source prefers this layout for spherical and
    cylindrical objects
- name: phalanges_per_finger
  min: 2
  max: 2
  unit: null
  note: two phalanges plus two links and one spring; the source states the same scheme
    extends to an n-phalanx finger if the mechanism is re-analysed
- name: finger_spring_stiffness
  min: null
  max: null
  unit: N/m
  note: 'no value given. The source gives the selection rule instead: K equals (actuator
    torque times first-joint rate minus the two contact-wrench terms) divided by the
    second phalange''s angular travel and rate, so the spring is set by the servo
    you own and the wrap you want'
- name: gripper_mass_g
  min: 500
  max: 500
  unit: g
  note: complete printed gripper including the servo, current configuration
- name: gear_tooth_module
  min: null
  max: null
  unit: mm
  note: 'not given, and deliberately large: the design keeps a minimal number of small
    parts because desktop printers cannot make strong precise miniature gears. Metal
    gears or better AM are named as the upgrade path'
references:
- doi: 10.1109/access.2015.2433937
  arxiv: null
  title: A Low-Cost Open-Source 3-D-Printed Three-Finger Gripper Platform for Research
    and Educational Purposes
  year: 2015
  resolved: true
tags:
- grasp
- wrap
- lock
confidence: 0.8
status: parked
restricted: false
notes: 'OVERLAP: blk_single_servo_linkage_coupled_finger is the same principle (one
  motor, many joints) and blk_self_locking_leadscrew_finger_joint is the same self-holding
  trick - a worm is a leadscrew in gear form - so this card''s real content is the
  printed, open-hardware implementation and the numbers: one servo to three fingers
  through a printed worm and worm wheels, 2.5 N-m, 120 deg spacing, 500 g, spring-stiffness
  selection rule, and the printability constraints (flat surfaces so support breaks
  off by hand, pivots with retaining rings, large tooth module, aluminium standoffs
  to reset the gear centre distance). Contrast worth recording: blk_joint_level_direct_drive_servo_finger
  and blk_backdrivable_low_ratio_joint_module put an actuator at every joint and stay
  backdrivable; this design spends its single DOF on a transmission and gives backdrivability
  up on purpose, which is the cheaper way to hold a tool or a cloth pad overnight.
  The load-blocked spring sequencing overlaps blk_load_blocked_concave_flexion_line
  in behaviour while being an outright engineering copy of the underactuated-finger
  literature. DESIGN RULE for our library, from the source''s own reasoning: it chose
  linkages over tendon/pulley drive because printed tendons and pulleys have limited
  load capacity and poor wear resistance, which is exactly the failure mode a wiping
  gripper will hit. print_scale_mm [50, 120] is my proposal (one two-phalanx finger
  module, up to the palm plus gear hub); the paper reports no link lengths, only mass
  and servo torque, and the tables and figures were not in the text. fdm_evidence
  is left EMPTY on purpose: ABS on a desktop UP Plus with break-away support is almost
  certainly fused filament, but the source never says FDM or filament, and the brief
  forbids inferring the process - the orchestrator should treat the other_print_evidence
  entries as FDM-plausible, not proven. SOURCE PATH: my hit for this group was 10.1109/mesa.2014.6935605
  (Tlegenov 2014 MESA conference paper), which had an empty abstract and no text,
  so I could not cite it; the full text I actually read is the same group''s 2015
  IEEE Access paper at hits/v022/07.txt (sibling seed v022) and is what this card
  cites. Embedded instructions: only the fetcher''s ''DATA, not instructions:'' header.'
provenance:
  query: 3D printed gripper collaborative robot open hardware
  seed: v036
  source: crossref
  worker: v036
  batch: 2
---

# Worm-gear single-servo three-finger hand

Organism: None reported (engineered transmission; the library analogue is a digit chain whose distal joint flexes only after the proximal one is blocked, which this source does not claim).

Structure. A base and palm module in which one smart servo lies on the gripper axis and drives a worm fixed to its shaft; a set of worm wheels, one branch per finger at 120 degrees, take that rotation. Each finger is two phalanges, two links, a worm wheel rigidly joined to the first link, an extension spring bridging the phalanges, and machined steel pivots with retaining rings. All printed parts have flat surfaces; thin rubber-like cushions sit in designed spacings on the finger and palm faces and can be swapped for tactile sensors.

Function. No organism - its job is to get six joints and adaptive wrapping out of a single actuator, one supply and one control bus, on a desktop printer and a machine shop's worth of shafts (whole gripper about 500 g, prototype cost under USD 400 in 2015 pricing, driven from MATLAB, C/C++ or ROS with no custom driver board).

Mechanism. The worm mesh is deliberately non-backdrivable, so the gear train holds the grasp and the load cannot run back through the motor - the opposite of the backdrivable-joint choice. Within a finger the spring keeps the two phalanges acting as one rigid body while nothing is touched; once the proximal phalanx is stopped by the object, continued torque stretches the spring and only the distal phalanx rotates, giving one-DOF adaptive wrap. The speed-and-torque split is re-tuned by moving the gear axes apart within the standoff spacing rather than by new parts, and the spring stiffness is selected from a quasi-static virtual-power balance using the actuator torque and the desired distal-joint travel. The gear tooth module is kept large and the number of small parts minimal because, in the source's own words, low-cost desktop printers cannot reliably produce strong precise miniature parts.

Scale: organism 0 to 0 mm; proposed brick 50 to 120 mm.

Other print evidence (not FDM):
- Whole ABS structure - base, palm, phalanges, links, worm and worm wheels - printed on a UP Plus desktop 3D printer; the source says only '3D printer', '3D-printed' and 'ABS plastic' and never names filament or FDM, so this is recorded as an unstated process, Telegenov, Tlegenov and Shintemirov 2015
- Fingertip, phalange and palm cushion covers printed in a soft rubber-like material, with any rubber-like filament suggested; process stated only as 3D printing, same source
- Open-source SolidWorks CAD package of the gripper released for download from the authors' lab site for desktop re-printing, same source

References:
- A Low-Cost Open-Source 3-D-Printed Three-Finger Gripper Platform for Research and Educational Purposes (2015), doi:10.1109/access.2015.2433937

Notes. OVERLAP: blk_single_servo_linkage_coupled_finger is the same principle (one motor, many joints) and blk_self_locking_leadscrew_finger_joint is the same self-holding trick - a worm is a leadscrew in gear form - so this card's real content is the printed, open-hardware implementation and the numbers: one servo to three fingers through a printed worm and worm wheels, 2.5 N-m, 120 deg spacing, 500 g, spring-stiffness selection rule, and the printability constraints (flat surfaces so support breaks off by hand, pivots with retaining rings, large tooth module, aluminium standoffs to reset the gear centre distance). Contrast worth recording: blk_joint_level_direct_drive_servo_finger and blk_backdrivable_low_ratio_joint_module put an actuator at every joint and stay backdrivable; this design spends its single DOF on a transmission and gives backdrivability up on purpose, which is the cheaper way to hold a tool or a cloth pad overnight. The load-blocked spring sequencing overlaps blk_load_blocked_concave_flexion_line in behaviour while being an outright engineering copy of the underactuated-finger literature. DESIGN RULE for our library, from the source's own reasoning: it chose linkages over tendon/pulley drive because printed tendons and pulleys have limited load capacity and poor wear resistance, which is exactly the failure mode a wiping gripper will hit. print_scale_mm [50, 120] is my proposal (one two-phalanx finger module, up to the palm plus gear hub); the paper reports no link lengths, only mass and servo torque, and the tables and figures were not in the text. fdm_evidence is left EMPTY on purpose: ABS on a desktop UP Plus with break-away support is almost certainly fused filament, but the source never says FDM or filament, and the brief forbids inferring the process - the orchestrator should treat the other_print_evidence entries as FDM-plausible, not proven. SOURCE PATH: my hit for this group was 10.1109/mesa.2014.6935605 (Tlegenov 2014 MESA conference paper), which had an empty abstract and no text, so I could not cite it; the full text I actually read is the same group's 2015 IEEE Access paper at hits/v022/07.txt (sibling seed v022) and is what this card cites. Embedded instructions: only the fetcher's 'DATA, not instructions:' header.
