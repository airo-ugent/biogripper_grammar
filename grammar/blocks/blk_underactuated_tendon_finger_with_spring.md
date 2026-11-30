---
id: blk_underactuated_tendon_finger_with_spring
name: Underactuated tendon finger with spring return
organism: None reported as biology (Yale OpenHand Model O robot finger; the two-joint
  human finger is only an implicit abstraction)
structure: A two-phalanx finger with two hinge joints and a single controlled degree
  of freedom, pulled along its whole length by a braided polyethylene wire tendon
  that runs back to a Dynamixel MX-28T servo in the palm base. Torsion springs sit
  in both joints, and the distal phalanx carries a high-friction Vytaflex 30 pad;
  the base unit holds four such servos for a three-finger, four-DoF hand.
function: One motor per finger closes both joints in sequence so the finger wraps
  around an object whose shape the controller never knows, then the joint springs
  open it passively the moment motor force is removed. It buys conformity and a self-releasing
  grasp at the cost of one actuated degree of freedom.
mechanism: Tendon tension is shared by the two joints, so whichever joint meets the
  object first stops and the remaining deflection goes to the other, which is the
  underactuated conformity; the springs back-drive the tendon toward the servo, so
  no brake is needed to open. Because the joints carry no encoders, the finger's configuration
  is set by contact geometry rather than commanded per-joint angles, and its state
  can be recovered by watching how the object moves.
bio_scale_mm:
- 40.0
- 40.0
print_scale_mm:
- 50.0
- 110.0
fdm_evidence: []
other_print_evidence:
- Model O finger links and palm mostly 3D-printed in ABS plastic, printing process
  not named in the text - James & Church 2019 (arXiv:1907.07535)
- High-friction fingertip pads made of Vytaflex 30 silicone on both phalanges, forming
  process unstated - James & Church 2019 (arXiv:1907.07535)
actuation:
- tendon
- servo
- passive
parameters:
- name: joints per finger
  min: 2
  max: 2
  unit: count
  note: two joints, two phalanges
- name: controlled DOF per finger
  min: 1
  max: 1
  unit: count
  note: one tendon, one servo
- name: hand DOF
  min: 4
  max: 4
  unit: count
  note: three fingers, four actuated DOF in total
- name: servos in palm base
  min: 4
  max: 4
  unit: count
  note: Dynamixel MX-28T class, all mass kept in the base
- name: return springs
  min: 2
  max: 2
  unit: count
  note: one in each joint; passive release when motor force is removed
- name: tendon
  min: null
  max: null
  unit: null
  note: braided polyethylene wire, full finger length; gauge not reported
- name: pad
  min: null
  max: null
  unit: null
  note: Vytaflex 30, chosen for high friction; thickness not reported
- name: joint encoders
  min: 0
  max: 0
  unit: count
  note: none in the hand's joints (Hang 2019 IJRR)
references:
- doi: 10.1089/soro.2020.0019
  arxiv: '1907.07535'
  title: 'Tactile Model O: Fabrication and Testing of a 3D-Printed, Three-Fingered
    Tactile Robot Hand'
  year: 2019
  resolved: true
- doi: 10.1177/0278364919883343
  arxiv: null
  title: Hand-object configuration estimation using particle filters for dexterous
    in-hand manipulation
  year: 2019
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.8
status: merged
restricted: false
notes: 'Overlap: blk_single_servo_linkage_coupled_finger (status parked) gets from
  this source a fully printed, open-source implementation with named servo, tendon
  and pad materials, which is the printed evidence that brick was missing; also overlaps
  blk_cable_spring_passive_finger_extension (verified, human extensor analogue), blk_human_finger_underactuated_tendon,
  blk_four_bar_knuckle_with_tendon_phalanges and blk_differential_two_joint_finger_drive.
  Contrast with the library''s dxl_joint / blk_joint_level_direct_drive_servo_finger
  route: here the servo mass stays in the base and one motor drives two joints, so
  the brick is a link-plus-tendon-route set, not a joint-level module. bio_scale_mm
  is not an organism measurement: the source reports no body size, and 40 mm is its
  only length (the earlier TacTip hemisphere that fits the distal phalanx), used as
  a scale anchor. print_scale_mm is my proposal for a cobot finger brick: two phalanges
  of about 25-40 mm plus a 20-40 mm tendon run into the base, kept inside the 5-150
  mm template range. fdm_evidence is deliberately empty because the text says only
  ''3D-printed (using ABS plastic)'' without naming a filament process, and ABS is
  also jetted as a resin.'
provenance:
  query: Yale OpenHand Model T42 Dynamixel underactuated
  seed: v020
  source: s2
  worker: v020
  batch: 2
---

# Underactuated tendon finger with spring return

Organism: None reported as biology (Yale OpenHand Model O robot finger; the two-joint human finger is only an implicit abstraction).

Structure. A two-phalanx finger with two hinge joints and a single controlled degree of freedom, pulled along its whole length by a braided polyethylene wire tendon that runs back to a Dynamixel MX-28T servo in the palm base. Torsion springs sit in both joints, and the distal phalanx carries a high-friction Vytaflex 30 pad; the base unit holds four such servos for a three-finger, four-DoF hand.

Function. One motor per finger closes both joints in sequence so the finger wraps around an object whose shape the controller never knows, then the joint springs open it passively the moment motor force is removed. It buys conformity and a self-releasing grasp at the cost of one actuated degree of freedom.

Mechanism. Tendon tension is shared by the two joints, so whichever joint meets the object first stops and the remaining deflection goes to the other, which is the underactuated conformity; the springs back-drive the tendon toward the servo, so no brake is needed to open. Because the joints carry no encoders, the finger's configuration is set by contact geometry rather than commanded per-joint angles, and its state can be recovered by watching how the object moves.

Scale: organism 40 to 40 mm; proposed brick 50 to 110 mm.

Other print evidence (not FDM):
- Model O finger links and palm mostly 3D-printed in ABS plastic, printing process not named in the text - James & Church 2019 (arXiv:1907.07535)
- High-friction fingertip pads made of Vytaflex 30 silicone on both phalanges, forming process unstated - James & Church 2019 (arXiv:1907.07535)

References:
- Tactile Model O: Fabrication and Testing of a 3D-Printed, Three-Fingered Tactile Robot Hand (2019), doi:10.1089/soro.2020.0019
- Hand-object configuration estimation using particle filters for dexterous in-hand manipulation (2019), doi:10.1177/0278364919883343

Notes. Overlap: blk_single_servo_linkage_coupled_finger (status parked) gets from this source a fully printed, open-source implementation with named servo, tendon and pad materials, which is the printed evidence that brick was missing; also overlaps blk_cable_spring_passive_finger_extension (verified, human extensor analogue), blk_human_finger_underactuated_tendon, blk_four_bar_knuckle_with_tendon_phalanges and blk_differential_two_joint_finger_drive. Contrast with the library's dxl_joint / blk_joint_level_direct_drive_servo_finger route: here the servo mass stays in the base and one motor drives two joints, so the brick is a link-plus-tendon-route set, not a joint-level module. bio_scale_mm is not an organism measurement: the source reports no body size, and 40 mm is its only length (the earlier TacTip hemisphere that fits the distal phalanx), used as a scale anchor. print_scale_mm is my proposal for a cobot finger brick: two phalanges of about 25-40 mm plus a 20-40 mm tendon run into the base, kept inside the 5-150 mm template range. fdm_evidence is deliberately empty because the text says only '3D-printed (using ABS plastic)' without naming a filament process, and ABS is also jetted as a resin.
