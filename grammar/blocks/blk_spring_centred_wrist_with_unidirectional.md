---
id: blk_spring_centred_wrist_with_unidirectional
name: Spring-centred wrist with unidirectional step lock
organism: Vertebrate forelimb (human wrist); grasp-phase impedance switching, abstracted
structure: A spherical joint between a proximal and a distal frame wrapped by one
  external compression spring, plus a hemispherical plate whose concentric, progressively
  inclined grooves converge on a central plug-hole, engaged by a spring-preloaded
  pin riding a lead screw.
function: Keeps the effector soft enough to be pushed into posture against a wall,
  shelf or bowl rim while reaching, then hardens into a stable load-bearing joint
  as soon as the grasp starts, with no extra command and no work done by the actuator.
mechanism: The single spring is calibrated to just counteract gravity on the payload,
  so the joint deflects only when it is pressed against an external surface; its large
  torsional stiffness also suppresses rotation about the wrist axis. Driving the pin
  forward engages the inclined grooves, which permit stepping from a peripheral (more
  bent) position toward the centre but not outward, so the lock is unidirectional
  and a bent posture can be captured; if the wrist drifts back to neutral the pin
  walks in and latches in the plug-hole. The pin's internal preload spring is what
  lets it climb from step to step instead of jamming on a land.
bio_scale_mm:
- 38.0
- 50.0
print_scale_mm:
- 50.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
- host_jaw
parameters:
- name: compliant-mode flexural stiffness
  min: 60
  max: 100
  unit: mN*m/deg
  note: nominal 80 mN*m/deg, chosen to match a commercial Multi-Flex wrist and to
    hold the payload against gravity so the joint only bends when pushed against a
    surface
- name: compliance travel
  min: 20
  max: 30
  unit: deg per direction
  note: spherical joint gives +/-30 deg in flexion/extension and radial/ulnar deviation;
    locking steps span 20 deg to 0 deg
- name: lock step angle
  min: 2.5
  max: 5
  unit: deg
  note: 5 deg in the prototype; smaller steps cost switching time
- name: number of locking positions
  min: 3
  max: 5
  unit: count
  note: five hemispherical plate positions from 20 deg to neutral in the prototype
- name: pin preload spring rate
  min: 0.4
  max: 0.8
  unit: N/mm
  note: 0.6 N/mm, 4 mm travel, 2.4 N peak push/pull force; this is what lets the pin
    walk to more central steps
- name: mode switch time
  min: 1.0
  max: 2.0
  unit: s
  note: 1.5 s at 4 mm/s; must be at most the jaw-closing time or the pin latches past
    neutral in a suboptimal step
- name: unit outer diameter
  min: 38
  max: 50
  unit: mm
  note: prototype 38 mm diameter x 48.5 mm long; commercial 1-2-DoF wrists median
    50 mm diameter, median length 38 mm
- name: switching energy
  min: 0.05
  max: 3
  unit: W
  note: 3 W only while transitioning, 0.05 W idle - quasi-passive, so power is spent
    on the mode change, not on holding
references:
- doi: 10.1109/lra.2022.3208692
  arxiv: null
  title: A 2-Degree-of-Freedom Quasi-Passive Prosthetic Wrist With Two Levels of Compliance
  year: 2023
  resolved: true
- doi: 10.1186/s12984-026-02007-5
  arxiv: null
  title: 'Multidimensional evaluation of a two-level-of-compliance quasi-passive prosthetic
    wrist: functional, biomechanical, cognitive and user-experience outcomes in trans-radial
    limb loss'
  year: 2026
  resolved: true
tags:
- lock
- stiffen
- conform
- reach
- grasp
confidence: 0.65
status: verified
restricted: false
notes: 'Sizing: bio 38-50 mm from the anthropometric anchor in Cappello 2023. Print
  50-90 mm because the real device is 38 mm x 48.5 mm x 115 g and a printed brick
  must still clear the pin drive and an iso50 bolt circle. Overlap: behaviourally
  this sits on ratchet (avian tendon lock - same one-way engagement logic), intervertebral
  (form-closure lock) and jamming_string (switchable stiffness), and it is a source-card
  candidate for the empty wrist family alongside dxl_wrist. The transfer for this
  gripper is to drop the stepper and drive the pin from the host jaw''s own closing
  stroke (cam or tap off the tendon), which removes the 1.5 s lag and the electronics
  entirely - hence host_jaw in actuation. Evidence: the device was built and bench-characterised
  on an Instron (torque vs angle in both modes) and pilot-tested with an amputee,
  but the grooved plate was cut and the authors state conventional manufacturing with
  commercial off-the-shelf parts, so both evidence lists stay empty. Doubt: Braccili
  2026 found the benefit task-dependent - SHAP hand-functionality scores were 55.0
  in compliant-while-reaching vs 58.3 stiff, four of 26 items took +1.4 s (18-44 percent
  longer), while proximal compensations dropped only when deviation at grasp occurred;
  so keep step count and spring rate as template parameters rather than baked-in values.'
provenance:
  query: prosthetic wrist flexion passive compliant
  seed: s154
  source: s2
  worker: s154
  batch: 1
---

# Spring-centred wrist with unidirectional step lock

Organism: Vertebrate forelimb (human wrist); grasp-phase impedance switching, abstracted.

Structure. A spherical joint between a proximal and a distal frame wrapped by one external compression spring, plus a hemispherical plate whose concentric, progressively inclined grooves converge on a central plug-hole, engaged by a spring-preloaded pin riding a lead screw.

Function. Keeps the effector soft enough to be pushed into posture against a wall, shelf or bowl rim while reaching, then hardens into a stable load-bearing joint as soon as the grasp starts, with no extra command and no work done by the actuator.

Mechanism. The single spring is calibrated to just counteract gravity on the payload, so the joint deflects only when it is pressed against an external surface; its large torsional stiffness also suppresses rotation about the wrist axis. Driving the pin forward engages the inclined grooves, which permit stepping from a peripheral (more bent) position toward the centre but not outward, so the lock is unidirectional and a bent posture can be captured; if the wrist drifts back to neutral the pin walks in and latches in the plug-hole. The pin's internal preload spring is what lets it climb from step to step instead of jamming on a land.

Scale: organism 38 to 50 mm; proposed brick 50 to 90 mm.

References:
- A 2-Degree-of-Freedom Quasi-Passive Prosthetic Wrist With Two Levels of Compliance (2023), doi:10.1109/lra.2022.3208692
- Multidimensional evaluation of a two-level-of-compliance quasi-passive prosthetic wrist: functional, biomechanical, cognitive and user-experience outcomes in trans-radial limb loss (2026), doi:10.1186/s12984-026-02007-5

Notes. Sizing: bio 38-50 mm from the anthropometric anchor in Cappello 2023. Print 50-90 mm because the real device is 38 mm x 48.5 mm x 115 g and a printed brick must still clear the pin drive and an iso50 bolt circle. Overlap: behaviourally this sits on ratchet (avian tendon lock - same one-way engagement logic), intervertebral (form-closure lock) and jamming_string (switchable stiffness), and it is a source-card candidate for the empty wrist family alongside dxl_wrist. The transfer for this gripper is to drop the stepper and drive the pin from the host jaw's own closing stroke (cam or tap off the tendon), which removes the 1.5 s lag and the electronics entirely - hence host_jaw in actuation. Evidence: the device was built and bench-characterised on an Instron (torque vs angle in both modes) and pilot-tested with an amputee, but the grooved plate was cut and the authors state conventional manufacturing with commercial off-the-shelf parts, so both evidence lists stay empty. Doubt: Braccili 2026 found the benefit task-dependent - SHAP hand-functionality scores were 55.0 in compliant-while-reaching vs 58.3 stiff, four of 26 items took +1.4 s (18-44 percent longer), while proximal compensations dropped only when deviation at grasp occurred; so keep step count and spring rate as template parameters rather than baked-in values.
