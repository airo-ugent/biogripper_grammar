---
id: blk_twisted_string_tendon_muscle
name: Twisted string tendon muscle
organism: Vertebrata skeletal muscle-tendon unit (abstracted)
structure: Two parallel polymer cords clamped between a rotating end on the motor
  shaft and a fixed end on the load, so spinning one end winds the pair into a twisted
  bundle. In the reported hand a three-phalanx finger is pulled by cords through a
  tendon-spring transmission, with motor and cords held outside the finger.
function: 'It works as an artificial muscle: rotary motor motion becomes cord shortening
  and therefore tendon pull, with no spool, drum or capstan in the finger. The reported
  hand produces 7.4 N at the fingertip while the body weighs 335 g excluding motors,
  at about 1.2 times human hand size.'
mechanism: Twisting makes each cord wrap into a helix of growing radius, so its end-to-end
  length collapses; the transmission ratio is high enough that a small motor pulls
  with more than five times the force of a same-torque cable capstan. Contraction
  is strongly nonlinear and load-sensitive (tested over 0.1-4.2 kg), which the authors
  model with a dual hidden-layer back-propagation network instead of a geometric relation.
  The cord pair stays light and compliant, and can be routed in any direction, which
  is what removes the vertical motor mounting that a plain motor-tendon finger needs.
bio_scale_mm:
- 14.0
- 150.0
print_scale_mm:
- 12.0
- 60.0
fdm_evidence: []
other_print_evidence:
- TSA-driven five-finger anthropomorphic hand, 3D-printed resin materials, 335 g excluding
  motor, Zheng 2025
actuation:
- servo
- tendon
parameters:
- name: cord length
  min: 150
  max: 150
  unit: mm
  note: initial twisted-string length on the test bench, Zheng 2025
- name: inter-cord spacing
  min: 14
  max: 14
  unit: mm
  note: distance between the two strings, Zheng 2025
- name: cord diameter
  min: 0.5
  max: 1.0
  unit: mm
  note: both diameters tested for each of three materials, Zheng 2025
- name: cord elastic modulus
  min: 1.4
  max: 100
  unit: GPa
  note: nylon 1.4, UHMWPE 14, aramid 100 GPa, Zheng 2025
- name: tested load range
  min: 0.1
  max: 4.2
  unit: kg
  note: loads over which displacement was characterised, Zheng 2025
- name: maximum fingertip force
  min: 7.4
  max: 7.4
  unit: N
  note: reported for the finished hand, Zheng 2025
- name: hand body mass
  min: 335
  max: 335
  unit: g
  note: excluding motors, Zheng 2025
- name: force gain over cable capstan
  min: 5
  max: 5
  unit: x
  note: reported as output force exceeding a motor-tendon system by more than five
    times, Zheng 2025
references:
- doi: 10.3390/biomimetics10090621
  arxiv: null
  title: Data-Driven Twisted String Actuation for Lightweight and Compliant Anthropomorphic
    Dexterous Hands
  year: 2025
  resolved: true
tags:
- grasp
- wrap
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: drop-in alternative to brick `spool` (actuator family) - the twisting
  clamp replaces the drum and pulley and so pairs naturally with `dxl_joint`, whose
  horn can carry the rotating clamp. Mechanism is an artificial muscle abstracted
  from a vertebrate muscle-tendon unit, in the same spirit as the existing `jamming_string`
  brick whose organism is also abstracted. The only print evidence is resin, not filament,
  so fdm_evidence is empty and confidence is capped: the hand body printed in resin
  would need re-printing in TPU/PETG, and the 150 mm cord span is longer than any
  brick, so only the end clamps and guide eyes are printed parts. Nonlinearity with
  load is the known risk: displacement is not geometric once the cord twists under
  weight.'
provenance:
  query: anthropomorphic finger servo tendon combined actuation
  seed: s174
  source: s2
  worker: s174
  batch: 1
---

# Twisted string tendon muscle

Organism: Vertebrata skeletal muscle-tendon unit (abstracted).

Structure. Two parallel polymer cords clamped between a rotating end on the motor shaft and a fixed end on the load, so spinning one end winds the pair into a twisted bundle. In the reported hand a three-phalanx finger is pulled by cords through a tendon-spring transmission, with motor and cords held outside the finger.

Function. It works as an artificial muscle: rotary motor motion becomes cord shortening and therefore tendon pull, with no spool, drum or capstan in the finger. The reported hand produces 7.4 N at the fingertip while the body weighs 335 g excluding motors, at about 1.2 times human hand size.

Mechanism. Twisting makes each cord wrap into a helix of growing radius, so its end-to-end length collapses; the transmission ratio is high enough that a small motor pulls with more than five times the force of a same-torque cable capstan. Contraction is strongly nonlinear and load-sensitive (tested over 0.1-4.2 kg), which the authors model with a dual hidden-layer back-propagation network instead of a geometric relation. The cord pair stays light and compliant, and can be routed in any direction, which is what removes the vertical motor mounting that a plain motor-tendon finger needs.

Scale: organism 14 to 150 mm; proposed brick 12 to 60 mm.

Other print evidence (not FDM):
- TSA-driven five-finger anthropomorphic hand, 3D-printed resin materials, 335 g excluding motor, Zheng 2025

References:
- Data-Driven Twisted String Actuation for Lightweight and Compliant Anthropomorphic Dexterous Hands (2025), doi:10.3390/biomimetics10090621

Notes. Overlap: drop-in alternative to brick `spool` (actuator family) - the twisting clamp replaces the drum and pulley and so pairs naturally with `dxl_joint`, whose horn can carry the rotating clamp. Mechanism is an artificial muscle abstracted from a vertebrate muscle-tendon unit, in the same spirit as the existing `jamming_string` brick whose organism is also abstracted. The only print evidence is resin, not filament, so fdm_evidence is empty and confidence is capped: the hand body printed in resin would need re-printing in TPU/PETG, and the 150 mm cord span is longer than any brick, so only the end clamps and guide eyes are printed parts. Nonlinearity with load is the known risk: displacement is not geometric once the cord twists under weight.
