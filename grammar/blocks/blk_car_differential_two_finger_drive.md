---
id: blk_car_differential_two_finger_drive
name: Car-differential two-finger drive
organism: none (automotive gear differential applied to a gripper; no organism named
  in the sources)
structure: A gear differential in the palm - in the SP-Diff realisation a planetary
  stage and a worm-plus-spur input train - whose two outputs go to the two fingers
  through a parallelogram, so one motor feeds both fingers through rotating gears
  instead of through bars.
function: Closes both fingers straight and evenly, lets the free finger take up the
  whole input when its partner is blocked, and keeps unexpected fingertip contact
  from loading the motor, which is the passive disturbance rejection claimed in the
  ICRA title.
mechanism: With equal resistance on both outputs the differential splits the input
  speed evenly; blocking one output routes its share of rotation to the other, so
  the hand self-adapts by gearing rather than by programme. Because the gear pair
  cannot hold a torque difference, a disturbance at a fingertip turns the other output
  instead of reflecting back into the motor. In the SP-Diff transmission the motor
  drives a worm set into an active gear, the active gear engages a passive gear that
  swings an actuation rod, and the arc of that rod is converted into straight travel
  of the second phalanx, so the parallel and the adaptive strokes share one motor.
bio_scale_mm:
- 100.0
- 200.0
print_scale_mm:
- 80.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: finger_length_mm
  min: 80.0
  max: 150.0
  unit: mm
  note: proposed for a cobot finger on this transmission; no dimension is given in
    the sources
- name: inputs_to_fingers
  min: 1.0
  max: 1.0
  unit: null
  note: one motor input split across two finger outputs
- name: fingertip_normal_force_N
  min: 1.0
  max: 20.0
  unit: N
  note: SP-Diff normal-force range in its maximum-mass model
- name: gear_module_mm
  min: 0.4
  max: 1.0
  unit: mm
  note: proposed; the printed limit for spur gears in this size class, no value in
    the sources
- name: differential_output_ratio
  min: null
  max: null
  unit: :1
  note: SP-Diff names a planetary stage and active/passive gears but gives no ratio
    in the text I read
- name: pivot_bore_mm
  min: 3.0
  max: 6.0
  unit: mm
  note: proposed; M3/M4 axle or printed bushing, as in blk_single_servo_linkage_coupled_finger
references:
- doi: 10.1109/icra48506.2021.9561725
  arxiv: null
  title: An Underactuated Gripper based on Car Differentials for Self-Adaptive Grasping
    with Passive Disturbance Rejection
  year: 2021
  resolved: true
- doi: 10.1109/case58245.2025.11163785
  arxiv: '2510.16524'
  title: Semi-Peaucellier Linkage and Differential Mechanism for Linear Pinching and
    Self-Adaptive Grasping
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.45
status: verified
restricted: false
notes: 'The primary reference is one of this seed''s own hits and has NO abstract
  and no full text anywhere in the batch (crossref record only, 11 citing papers),
  so its mechanism paragraph is a reading of the title plus what a car differential
  mechanically is; the SP-Diff paper supplies the only concrete gear-train detail
  and it is a different build. That is the main weakness of this card and why its
  confidence is the lowest of the set - a maintainer should read the ICRA 2021 PDF
  (Lu, Wang, Zhang, Chen) before promotion. No source in this card printed anything,
  so both evidence lists are empty. Performance claims worth keeping if the card survives:
  SP-Diff reports 30% less Z-axis recalibration than arc-trajectory grippers (its
  straight-line fingertip is the reason) and a 37.5% cut in component count against
  the classical Peaucellier cell. Print risks I would flag to the template: a worm
  stage is self-locking and non-backdrivable, which kills the disturbance rejection
  the card is for, and printed worms wear; backlash in a printed differential spoils
  the even split. Relevance is gap 6 of the brief (holding media under contact disturbance),
  since a blocked finger is absorbed by gearing instead of by the servo. Prior art
  named in passing by SP-Diff: Robotiq''s differential linkage for adaptive parallel
  grasping (no bibliographic record in what I read, so not cited). Overlaps with card
  1 (linkage differential instead of gear differential) - the curator may merge both
  into one dxl_joint variant.'
provenance:
  query: underactuated linkage gripper self-adaptive
  seed: k012
  source: crossref
  worker: k012
  batch: 2
---

# Car-differential two-finger drive

Organism: none (automotive gear differential applied to a gripper; no organism named in the sources).

Structure. A gear differential in the palm - in the SP-Diff realisation a planetary stage and a worm-plus-spur input train - whose two outputs go to the two fingers through a parallelogram, so one motor feeds both fingers through rotating gears instead of through bars.

Function. Closes both fingers straight and evenly, lets the free finger take up the whole input when its partner is blocked, and keeps unexpected fingertip contact from loading the motor, which is the passive disturbance rejection claimed in the ICRA title.

Mechanism. With equal resistance on both outputs the differential splits the input speed evenly; blocking one output routes its share of rotation to the other, so the hand self-adapts by gearing rather than by programme. Because the gear pair cannot hold a torque difference, a disturbance at a fingertip turns the other output instead of reflecting back into the motor. In the SP-Diff transmission the motor drives a worm set into an active gear, the active gear engages a passive gear that swings an actuation rod, and the arc of that rod is converted into straight travel of the second phalanx, so the parallel and the adaptive strokes share one motor.

Scale: organism 100 to 200 mm; proposed brick 80 to 150 mm.

References:
- An Underactuated Gripper based on Car Differentials for Self-Adaptive Grasping with Passive Disturbance Rejection (2021), doi:10.1109/icra48506.2021.9561725
- Semi-Peaucellier Linkage and Differential Mechanism for Linear Pinching and Self-Adaptive Grasping (2025), doi:10.1109/case58245.2025.11163785

Notes. The primary reference is one of this seed's own hits and has NO abstract and no full text anywhere in the batch (crossref record only, 11 citing papers), so its mechanism paragraph is a reading of the title plus what a car differential mechanically is; the SP-Diff paper supplies the only concrete gear-train detail and it is a different build. That is the main weakness of this card and why its confidence is the lowest of the set - a maintainer should read the ICRA 2021 PDF (Lu, Wang, Zhang, Chen) before promotion. No source in this card printed anything, so both evidence lists are empty. Performance claims worth keeping if the card survives: SP-Diff reports 30% less Z-axis recalibration than arc-trajectory grippers (its straight-line fingertip is the reason) and a 37.5% cut in component count against the classical Peaucellier cell. Print risks I would flag to the template: a worm stage is self-locking and non-backdrivable, which kills the disturbance rejection the card is for, and printed worms wear; backlash in a printed differential spoils the even split. Relevance is gap 6 of the brief (holding media under contact disturbance), since a blocked finger is absorbed by gearing instead of by the servo. Prior art named in passing by SP-Diff: Robotiq's differential linkage for adaptive parallel grasping (no bibliographic record in what I read, so not cited). Overlaps with card 1 (linkage differential instead of gear differential) - the curator may merge both into one dxl_joint variant.
