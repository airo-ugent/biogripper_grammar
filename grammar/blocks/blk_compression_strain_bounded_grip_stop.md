---
id: blk_compression_strain_bounded_grip_stop
name: Compression-strain-bounded grip stop
organism: None reported (servo-gripper controller on stiffness-graded printed TPU
  bodies; the library's biological anchor is the Golgi tendon organ force limiter)
structure: 'No anatomy: the unit is a servo-driven jaw pair with compliant pads, read
  only through the jaw encoder and the motor-effort register (current in simulation,
  the Feetech load register on hardware), with no tactile or force-torque sensor.
  Its test bodies, standing in for fruit, are stiffness-graded 3D-printed TPU cubes.'
function: It holds produce securely across the several-fold spread of compression
  stiffness that ripeness causes within one species, by regulating deformation instead
  of force, so the same setting spans firm and soft objects. On the printed TPU cubes
  it matched a fixed-force baseline's grasp success at roughly half the grip force
  and cut soft-object damage from 100% to 40%; in simulation it held at least 98%
  grasp at 0% damage across medium-to-firm stiffnesses.
mechanism: Contact is latched once the effort signal stays above a threshold set from
  the measured free-closing noise for a run of consecutive ticks; force is then estimated
  linearly from effort and strain as that force divided by (a lower bound on object
  stiffness times the object's size). A proportional law closes the jaw while the
  estimate sits below the user's strain bound and lets the command fall to zero above
  it, clipping rather than reversing an overshoot, and during the lift any arm-joint
  yield that lowers the estimate re-closes the jaw. Because the detection latch itself
  spends compression in proportion to closing speed, speed is an explicit throughput-gentleness
  knob that bounds the smallest attainable strain from below.
bio_scale_mm:
- 20.0
- 60.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Stiffness-graded TPU cubes used as surrogate fruit, plus the LeRobot SO-ARM101 printed
  gripper it is simulated on (print process unstated), Shuto & Vargas 2026
actuation:
- servo
parameters:
- name: compression-strain bound
  min: null
  max: null
  unit: '% of object size'
  note: the certified damage limit an operator sets; the paper's HTML extraction stripped
    every inline-math number, so no value is quoted
- name: stiffness lower bound
  min: null
  max: null
  unit: N/m
  note: one per-application constant set to the softest produce in the target ripeness
    range; value stripped
- name: object contact size
  min: null
  max: null
  unit: mm
  note: per-object-class prior the stop threshold scales with; value stripped
- name: closing speed
  min: null
  max: null
  unit: mm/s
  note: detection spends compression linearly in speed, so this is the throughput-gentleness
    knob
- name: contact threshold above free-closing noise
  min: null
  max: null
  unit: multiple of noise
  note: value stripped; an amplitude detector is used because a rate detector fails
    on soft objects
- name: printed pad/compliance stiffness grade
  min: null
  max: null
  unit: N/m
  note: 'the printable knob: graded TPU bodies span the fruit stiffness range the
    brick must be certified over'
references:
- doi: null
  arxiv: '2608.23983'
  title: Sensorless damage-safe grasping
  year: 2026
  resolved: true
- doi: null
  arxiv: '2510.18127'
  title: 'ANGEL: A Novel Gripper for Versatile and Light-touch Fruit Harvesting'
  year: 2025
  resolved: true
tags:
- grasp
- conform
- capture
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: blk_golgi_tendon_organ_current_based_force and blk_golgi_tendon_organ_series_elastic_force
  already cover reading force from motor current, and ANGEL (arXiv 2510.18127) closes
  on a current set-point with no sensor; this card''s new move is bounding strain
  rather than force, which makes the limit size-scaling and interpretable, and it
  comes with printed graded-TPU evidence. WEAK FIELDS: every parameter is null because
  the fetched text lost its inline maths (numeric values render as blanks), and both
  scale fields are my assumptions for a fruit-sized object on a cobot jaw, not source
  numbers. DOUBT: the printed artifact reproduces only the compliant side of the mechanism
  - the certified stop is firmware - hence the middling confidence; a follow-up should
  read the PDF''s sections 4.2 and 6 directly for the strain-bound range, stiffness
  bounds and closing speeds.'
provenance:
  query: printed gripper servo
  seed: v009
  source: arxiv
  worker: v009
  batch: 2
---

# Compression-strain-bounded grip stop

Organism: None reported (servo-gripper controller on stiffness-graded printed TPU bodies; the library's biological anchor is the Golgi tendon organ force limiter).

Structure. No anatomy: the unit is a servo-driven jaw pair with compliant pads, read only through the jaw encoder and the motor-effort register (current in simulation, the Feetech load register on hardware), with no tactile or force-torque sensor. Its test bodies, standing in for fruit, are stiffness-graded 3D-printed TPU cubes.

Function. It holds produce securely across the several-fold spread of compression stiffness that ripeness causes within one species, by regulating deformation instead of force, so the same setting spans firm and soft objects. On the printed TPU cubes it matched a fixed-force baseline's grasp success at roughly half the grip force and cut soft-object damage from 100% to 40%; in simulation it held at least 98% grasp at 0% damage across medium-to-firm stiffnesses.

Mechanism. Contact is latched once the effort signal stays above a threshold set from the measured free-closing noise for a run of consecutive ticks; force is then estimated linearly from effort and strain as that force divided by (a lower bound on object stiffness times the object's size). A proportional law closes the jaw while the estimate sits below the user's strain bound and lets the command fall to zero above it, clipping rather than reversing an overshoot, and during the lift any arm-joint yield that lowers the estimate re-closes the jaw. Because the detection latch itself spends compression in proportion to closing speed, speed is an explicit throughput-gentleness knob that bounds the smallest attainable strain from below.

Scale: organism 20 to 60 mm; proposed brick 20 to 60 mm.

Other print evidence (not FDM):
- Stiffness-graded TPU cubes used as surrogate fruit, plus the LeRobot SO-ARM101 printed gripper it is simulated on (print process unstated), Shuto & Vargas 2026

References:
- Sensorless damage-safe grasping (2026), arXiv:2608.23983
- ANGEL: A Novel Gripper for Versatile and Light-touch Fruit Harvesting (2025), arXiv:2510.18127

Notes. OVERLAP: blk_golgi_tendon_organ_current_based_force and blk_golgi_tendon_organ_series_elastic_force already cover reading force from motor current, and ANGEL (arXiv 2510.18127) closes on a current set-point with no sensor; this card's new move is bounding strain rather than force, which makes the limit size-scaling and interpretable, and it comes with printed graded-TPU evidence. WEAK FIELDS: every parameter is null because the fetched text lost its inline maths (numeric values render as blanks), and both scale fields are my assumptions for a fruit-sized object on a cobot jaw, not source numbers. DOUBT: the printed artifact reproduces only the compliant side of the mechanism - the certified stop is firmware - hence the middling confidence; a follow-up should read the PDF's sections 4.2 and 6 directly for the strain-bound range, stiffness bounds and closing speeds.
