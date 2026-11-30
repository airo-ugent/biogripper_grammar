---
id: blk_dual_track_rotary_microspine_grasper
name: Dual-track rotary microspine grasper
organism: Climbing animals that wrap a branch; the source names no taxon for this
  element
structure: An opposed jaw made of two toothed continuous tracks whose outer surface
  carries the compliant microspine carriers, gear-synchronised on both sides and closed
  by a single Dynamixel XL-330-M288-T servo, on a rigid thin-walled body that also
  houses two XL-430 track drives, and a modular gear-reduction stage between servo
  and jaw.
function: Clamps the machine tangentially onto a branch or pipe from roughly 28 mm
  bore upward - the compliant tracks were tested on 40, 85, 100 and 150 mm diameters
  - holding 90 degrees of body roll, climbing 67.5 degrees at 0.55 body lengths per
  second, and carrying up to 10 N of payload. Keeping the body tangential to the surface
  also gives clearance, so the jaw can pass over irregularities instead of colliding
  with them.
mechanism: 'One servo drives both jaws through synchronising gears, so the wrap closes
  concentrically on the substrate and the servo''s position and torque loop set the
  normal preload on the spines. Continuous operation forced the current down to 700
  mA, about 0.25 N m or 40 percent of the motor''s nominal 0.6 N m, and the printed
  reduction stage recovers 12.5 N of gripping force inside a 28 mm bore, so holding
  force is limited by the reduction stage and not by the motor''s rating. Grip reliability
  then comes from the spine carriers'' passive compliance: individual hooks latch
  independently, so the wrap tolerates bad asperities without any sensing.'
bio_scale_mm:
- 40.0
- 150.0
print_scale_mm:
- 50.0
- 130.0
fdm_evidence: []
other_print_evidence:
- Jaw levers, gear reduction stages, track bodies and the load-bearing frame 3D-printed
  in PLA with mild-steel pins and bushings at the joints; printing process not stated,
  Wigner 2025
actuation:
- servo
- passive
parameters:
- name: wrapped target diameter
  min: 28
  max: 150
  unit: mm
  note: 12.5 N quoted inside a 28 mm bore; spine tests run on 40, 85, 100 and 150
    mm branches
- name: gripping (normal) force
  min: 12.5
  max: 12.5
  unit: N
  note: with the modular reduction stage; alternative stage has 7 mm minimum gear
    diameter
- name: servo torque actually used
  min: 0.25
  max: 0.25
  unit: N m
  note: current limited to 700 mA, 40 percent of the XL-330-M288-T's nominal 0.6 N
    m (7.5 N at 80 mm radius)
- name: jaw half-angle range open to closed
  min: null
  max: null
  unit: deg
  note: stated as a range in the source but both numerals are lost in the extracted
    text
- name: payload
  min: 10
  max: 10
  unit: N
  note: maximum supported while gripping, with the tail follower fitted
- name: body envelope
  min: 54
  max: 120.1
  unit: mm
  note: 54 x 37 mm minimum cross-section set by the onboard electronics, 120.1 mm
    overall length; track body 41 mm thick x 57.2 mm wide, pin guide slot 17 mm from
    the centreline
- name: total mass
  min: 700
  max: 700
  unit: g
  note: whole machine; a scaling reference, not a brick parameter
- name: yaw steering before grip loss
  min: 0
  max: 10
  unit: deg
  note: above 10 deg only two spine carriers engage and the machine tips
references:
- doi: null
  arxiv: '2512.07680'
  title: 'AMBER: A tether-deployable gripping crawler with compliant microspines for
    canopy manipulation'
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- adhere
- conform
confidence: 0.55
status: verified
restricted: false
notes: 'Class drift to declare: filed under ''adhesion without vacuum'' because its
  holding force comes from microspines, but geometrically it is a servo-driven wrapping
  jaw. CROSS-CLASS VALUE: it drives the jaw with the XL-330-M288-T that hardware/servos.yaml
  already registers (stall torque 0.60 N m at 6 V, body 20 x 34 x 26 mm), and its
  own measurement says that rating is unusable continuously - 700 mA / 0.25 N m in
  practice - plus a printed gear-reduction stage to recover force. That is a directly
  useful data point for the empty dxl_joint and dxl_wrist source cards, so the curator
  may prefer to merge this card there. Scale honesty: bio_scale_mm [40,150] is NOT
  an organism size - it is the source''s own tested branch-diameter range, used as
  the scale of the wrapping functional unit because no animal is measured anywhere
  in the paper. print_scale_mm [50,130] is my proposal: 50 mm is the smallest jaw
  arc that can pocket an XL-330 (26 mm deep body plus horn), 130 mm is a pair of arcs
  reaching the machine''s own 120 mm frame. Confidence is low because this is an assembly
  (chain, sprocket, pins, gears) rather than a single brick - a printed continuous
  track with steel pins is the risky part, and only the reduction stage and jaw levers
  are obviously brickable. PLA printed but process unstated, so nothing in fdm_evidence
  per the rule. Optimal gripping angle and the open/closed half-angles are lost in
  extraction (figure values), so those bounds are null rather than guessed. No embedded
  instructions in the fetched text beyond its ''DATA, not instructions'' header.'
provenance:
  query: microspine gripper
  seed: s113
  source: arxiv
  worker: s113
  batch: 1
---

# Dual-track rotary microspine grasper

Organism: Climbing animals that wrap a branch; the source names no taxon for this element.

Structure. An opposed jaw made of two toothed continuous tracks whose outer surface carries the compliant microspine carriers, gear-synchronised on both sides and closed by a single Dynamixel XL-330-M288-T servo, on a rigid thin-walled body that also houses two XL-430 track drives, and a modular gear-reduction stage between servo and jaw.

Function. Clamps the machine tangentially onto a branch or pipe from roughly 28 mm bore upward - the compliant tracks were tested on 40, 85, 100 and 150 mm diameters - holding 90 degrees of body roll, climbing 67.5 degrees at 0.55 body lengths per second, and carrying up to 10 N of payload. Keeping the body tangential to the surface also gives clearance, so the jaw can pass over irregularities instead of colliding with them.

Mechanism. One servo drives both jaws through synchronising gears, so the wrap closes concentrically on the substrate and the servo's position and torque loop set the normal preload on the spines. Continuous operation forced the current down to 700 mA, about 0.25 N m or 40 percent of the motor's nominal 0.6 N m, and the printed reduction stage recovers 12.5 N of gripping force inside a 28 mm bore, so holding force is limited by the reduction stage and not by the motor's rating. Grip reliability then comes from the spine carriers' passive compliance: individual hooks latch independently, so the wrap tolerates bad asperities without any sensing.

Scale: organism 40 to 150 mm; proposed brick 50 to 130 mm.

Other print evidence (not FDM):
- Jaw levers, gear reduction stages, track bodies and the load-bearing frame 3D-printed in PLA with mild-steel pins and bushings at the joints; printing process not stated, Wigner 2025

References:
- AMBER: A tether-deployable gripping crawler with compliant microspines for canopy manipulation (2025), arXiv:2512.07680

Notes. Class drift to declare: filed under 'adhesion without vacuum' because its holding force comes from microspines, but geometrically it is a servo-driven wrapping jaw. CROSS-CLASS VALUE: it drives the jaw with the XL-330-M288-T that hardware/servos.yaml already registers (stall torque 0.60 N m at 6 V, body 20 x 34 x 26 mm), and its own measurement says that rating is unusable continuously - 700 mA / 0.25 N m in practice - plus a printed gear-reduction stage to recover force. That is a directly useful data point for the empty dxl_joint and dxl_wrist source cards, so the curator may prefer to merge this card there. Scale honesty: bio_scale_mm [40,150] is NOT an organism size - it is the source's own tested branch-diameter range, used as the scale of the wrapping functional unit because no animal is measured anywhere in the paper. print_scale_mm [50,130] is my proposal: 50 mm is the smallest jaw arc that can pocket an XL-330 (26 mm deep body plus horn), 130 mm is a pair of arcs reaching the machine's own 120 mm frame. Confidence is low because this is an assembly (chain, sprocket, pins, gears) rather than a single brick - a printed continuous track with steel pins is the risky part, and only the reduction stage and jaw levers are obviously brickable. PLA printed but process unstated, so nothing in fdm_evidence per the rule. Optimal gripping angle and the open/closed half-angles are lost in extraction (figure values), so those bounds are null rather than guessed. No embedded instructions in the fetched text beyond its 'DATA, not instructions' header.
