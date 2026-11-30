---
id: blk_servo_drawn_wire_monolithic_tpu_gripper
name: Servo-drawn wire monolithic TPU gripper
organism: none surveyed (engineered monolithic compliant mechanism of several flexible
  links; the source's only biological framing is a service-robot hand for assisted
  pick-and-place)
structure: One printed piece forming two fingers and their flexible hinge links, so
  there are no pins, bearings or assembled joints, printed in TPU and pulled closed
  by a wire run from a servo motor. Two force sensors sit at the right and left ends
  of that piece, which is carried on a two-link arm printed in PLA and driven by three
  step motors plus an optional base-rotation servo.
function: Picks and lifts objects of differing size, shape and weight for assisted
  pick-and-place, with a stated maximum lifted mass of 200 g.
mechanism: 'The flexible links stand in for kinematic pairs: wire tension bends the
  fingers inward, and the stored elastic energy of the same monolithic body reopens
  them when the wire is released, so no return spring or second actuator is needed.
  Being one piece removes joint friction and backlash, which the authors name as the
  accuracy limit of rigid grippers. Grasp quality depends on fit rather than conformity
  alone, since the source reports better performance when object width approaches
  the gripper''s own width, which is why the tips are instrumented instead of force
  being predicted.'
bio_scale_mm:
- 80.0
- 150.0
print_scale_mm:
- 80.0
- 150.0
fdm_evidence:
- two-finger monolithic compliant gripper, TPU, Gutierrez 2020 (ASME DSCC; no Shore
  hardness, wall count or layer height reported)
- two-link robot arm body, PLA, Gutierrez 2020
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: finger count
  min: 2
  max: 2
  unit: count
  note: source design
- name: maximum lifted mass
  min: 0
  max: 200
  unit: g
  note: reported experimental ceiling across objects of differing size, shape and
    weight
- name: flexible links per finger
  min: 2
  max: 4
  unit: count
  note: the source says 'several flexible links' without a number; this span is my
    reading of a symmetric two-finger monolith
- name: gripper open width
  min: 40
  max: 120
  unit: mm
  note: NOT reported; sized so the sweep brackets widths near the gripper width, the
    condition the source says performs best
- name: object width to gripper width
  min: 0.6
  max: 1.0
  unit: ratio
  note: the source states the width-matching rule qualitatively; the ratio band is
    my parameterisation of it
- name: wire routing offset and pretension
  min: null
  max: null
  unit: mm
  note: not reported; the free variable a template should sweep, since it sets both
    closing torque and rest aperture
references:
- doi: 10.1115/dscc2020-3198
  arxiv: null
  title: Development of Wire Actuated Monolithic Soft Gripper Positioned by Robot
    Manipulator
  year: 2020
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.85
status: merged
restricted: false
notes: Overlaps blk_monolithic_compliant_jointed_soft_finger (bricks.json:2775), blk_monolithic_thickness_tiered_origami_fold
  (2793), blk_spiral_spring_monolithic_compliant_gripper (3909), and the passive return-strip
  brick. Its distinct contribution is printed evidence at system scale, TPU monolith
  and PLA arm on one machine, plus a quantified 200 g lift ceiling and the width-matching
  rule, which is directly usable as a sizing constraint for a finger library. No organism
  in this seed, so the card is kept as an engineering abstraction. Abstract only;
  I had no full text for this hit, so no sizes and no TPU hardness are available and
  print_scale_mm is my proposal.
provenance:
  query: 3D printed gripper Dynamixel XM430 servo mount
  seed: v018
  source: s2
  worker: v018
  batch: 2
---

# Servo-drawn wire monolithic TPU gripper

Organism: none surveyed (engineered monolithic compliant mechanism of several flexible links; the source's only biological framing is a service-robot hand for assisted pick-and-place).

Structure. One printed piece forming two fingers and their flexible hinge links, so there are no pins, bearings or assembled joints, printed in TPU and pulled closed by a wire run from a servo motor. Two force sensors sit at the right and left ends of that piece, which is carried on a two-link arm printed in PLA and driven by three step motors plus an optional base-rotation servo.

Function. Picks and lifts objects of differing size, shape and weight for assisted pick-and-place, with a stated maximum lifted mass of 200 g.

Mechanism. The flexible links stand in for kinematic pairs: wire tension bends the fingers inward, and the stored elastic energy of the same monolithic body reopens them when the wire is released, so no return spring or second actuator is needed. Being one piece removes joint friction and backlash, which the authors name as the accuracy limit of rigid grippers. Grasp quality depends on fit rather than conformity alone, since the source reports better performance when object width approaches the gripper's own width, which is why the tips are instrumented instead of force being predicted.

Scale: organism 80 to 150 mm; proposed brick 80 to 150 mm.

FDM evidence:
- two-finger monolithic compliant gripper, TPU, Gutierrez 2020 (ASME DSCC; no Shore hardness, wall count or layer height reported)
- two-link robot arm body, PLA, Gutierrez 2020

References:
- Development of Wire Actuated Monolithic Soft Gripper Positioned by Robot Manipulator (2020), doi:10.1115/dscc2020-3198

Notes. Overlaps blk_monolithic_compliant_jointed_soft_finger (bricks.json:2775), blk_monolithic_thickness_tiered_origami_fold (2793), blk_spiral_spring_monolithic_compliant_gripper (3909), and the passive return-strip brick. Its distinct contribution is printed evidence at system scale, TPU monolith and PLA arm on one machine, plus a quantified 200 g lift ceiling and the width-matching rule, which is directly usable as a sizing constraint for a finger library. No organism in this seed, so the card is kept as an engineering abstraction. Abstract only; I had no full text for this hit, so no sizes and no TPU hardness are available and print_scale_mm is my proposal.
