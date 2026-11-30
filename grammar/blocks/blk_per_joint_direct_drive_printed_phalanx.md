---
id: blk_per_joint_direct_drive_printed_phalanx
name: Per-joint direct-drive printed phalanx
organism: Vertebrata (digit hinge joints, abstracted; human interphalangeal chain)
structure: Each finger segment carries its own small servo on the hinge axis, and
  the printed links are symmetric yokes that bolt directly to the motor hubs, so three
  flexion motors sit daisy-chained down one digit.
function: Every joint is commanded to a position independently, which gives anthropomorphic
  curl with simple control and lets a failed joint be swapped in about five minutes
  instead of shipping the hand away.
mechanism: Putting the actuator in the joint removes tendon friction and routing loss,
  and the servos' torque limiting makes each hinge backdrivable, so a contact stops
  the joint rather than stalling it against the object. The link geometry is designed
  to distribute force and torque symmetrically across the motor axes, which the authors
  credit for motor longevity; the resulting hand cycles open and closed in about 1.03
  s and lifted bucket loads up to 9 kg with zero failures.
bio_scale_mm:
- 25.0
- 45.0
print_scale_mm:
- 40.0
- 70.0
fdm_evidence:
- ISyHand finger linkages (per-joint yokes and cable-routing shells), Fillamentum
  CPE HG100 filament; stated robust in Onyx, PCTG, PLA, PLA+ and flexible TPU, Richardson
  2025
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: flexion DoF per digit
  min: 3
  max: 3
  unit: DoF
  note: three fingers and a thumb, three XL330-M288-T servos each
- name: total joint servos
  min: 18
  max: 18
  unit: motors
  note: 12x XL330-M288-T plus 6x XC330-M288-T for 18 articulated DoF
- name: hand mass
  min: 620
  max: 620
  unit: g
  note: printed structure plus 18 servos
- name: lifted payload
  min: 3
  max: 9
  unit: kg
  note: power grasp at maximum motor torque, increased in 0.5 kg steps, five repeats,
    zero failures
- name: open-close cycle
  min: 1.032
  max: 1.032
  unit: s
  note: ten full open-close cycles in 10.32 s while camera-teleoperated
- name: per-joint repair time
  min: 202
  max: 446
  unit: s
  note: 3:22 index distal joint to 7:26 outer palm joint, mean 5:08 over five joints
- name: link symmetry
  min: null
  max: null
  unit: design rule
  note: links distribute load evenly across motor axes to cut asymmetric loading;
    no numeric value given
references:
- doi: null
  arxiv: '2509.26236'
  title: 'ISyHand: A Dexterous Multi-finger Robot Hand with an Articulated Palm'
  year: 2025
  resolved: true
tags:
- grasp
- conform
confidence: 0.75
status: merged
restricted: false
notes: 'OVERLAP: this is the printed precedent the library brick dxl_joint is waiting
  for (that brick already lists blk_joint_level_direct_drive_servo_finger and blk_backdrivable_low_ratio_joint_module
  as sources, status pending_drawing, decision D7) and it also backs blk_muscle_tendon_series_elastic_joint''s
  abstraction. Adds: a concrete filament material list for a printed per-joint yoke,
  plus measured cycle time, payload and repair numbers. The FDM part of this card
  is the printed hinge yoke and bearing bosses only; the torque-limiting backdrivability
  comes from the commercial servo and cannot be printed, so a TPU or PETG brick version
  should pair this geometry with a compliant return element (library return_strip)
  rather than claim backdrivability. bio_scale_mm 25-45 mm is one human phalanx-plus-joint,
  derived from the source statement that its 255 mm hand is about 50% larger than
  an average adult male hand; print_scale_mm is one printed link of the 255 mm build
  scaled down to a cobot finger.'
provenance:
  query: ISyHand
  seed: v013
  source: arxiv
  worker: v013
  batch: 2
---

# Per-joint direct-drive printed phalanx

Organism: Vertebrata (digit hinge joints, abstracted; human interphalangeal chain).

Structure. Each finger segment carries its own small servo on the hinge axis, and the printed links are symmetric yokes that bolt directly to the motor hubs, so three flexion motors sit daisy-chained down one digit.

Function. Every joint is commanded to a position independently, which gives anthropomorphic curl with simple control and lets a failed joint be swapped in about five minutes instead of shipping the hand away.

Mechanism. Putting the actuator in the joint removes tendon friction and routing loss, and the servos' torque limiting makes each hinge backdrivable, so a contact stops the joint rather than stalling it against the object. The link geometry is designed to distribute force and torque symmetrically across the motor axes, which the authors credit for motor longevity; the resulting hand cycles open and closed in about 1.03 s and lifted bucket loads up to 9 kg with zero failures.

Scale: organism 25 to 45 mm; proposed brick 40 to 70 mm.

FDM evidence:
- ISyHand finger linkages (per-joint yokes and cable-routing shells), Fillamentum CPE HG100 filament; stated robust in Onyx, PCTG, PLA, PLA+ and flexible TPU, Richardson 2025

References:
- ISyHand: A Dexterous Multi-finger Robot Hand with an Articulated Palm (2025), arXiv:2509.26236

Notes. OVERLAP: this is the printed precedent the library brick dxl_joint is waiting for (that brick already lists blk_joint_level_direct_drive_servo_finger and blk_backdrivable_low_ratio_joint_module as sources, status pending_drawing, decision D7) and it also backs blk_muscle_tendon_series_elastic_joint's abstraction. Adds: a concrete filament material list for a printed per-joint yoke, plus measured cycle time, payload and repair numbers. The FDM part of this card is the printed hinge yoke and bearing bosses only; the torque-limiting backdrivability comes from the commercial servo and cannot be printed, so a TPU or PETG brick version should pair this geometry with a compliant return element (library return_strip) rather than claim backdrivability. bio_scale_mm 25-45 mm is one human phalanx-plus-joint, derived from the source statement that its 255 mm hand is about 50% larger than an average adult male hand; print_scale_mm is one printed link of the 255 mm build scaled down to a cobot finger.
