---
id: blk_worm_rack_spring_stop_grasp_respan
name: Worm-rack spring-stop grasp-respan sequencer
organism: None reported (a power-splitting transmission; the biological principle
  it shares with the library is one input driving two actions selected by a passive
  threshold, as in blk_ratchet / avian tendon lock)
structure: One motor turns a worm and worm gear, then a gear train spread over three
  shaft planes whose outputs mesh with an in-line rack pair, one tooth-down and one
  tooth-up, that slides the whole finger base sideways. A slotted block at the finger
  base limits that travel and a tension spring between base and palm holds the base
  still until the fingers can no longer rotate.
function: From one continuous motor rotation the gripper flexes its fingers first
  and only then spreads or narrows them, changing the grasp envelope with no second
  motor, sensor or controller state. Three fingers arranged crosswise on each side
  share that single power line, and the base position is held when the motor is idle.
mechanism: While a finger can still flex, that branch has the lower resistance, so
  the rack set merely translates relative to the output gears and the spring is not
  disturbed. When the driven linkage reaches its rotation limit the torque climbs
  past the spring preload, the rack pair drags the base along its slide rail to the
  new span, and the slotted block stops it at the far end. The worm stage is self-locking,
  so the span cannot back-drive, and the gears are sized so the three output gears
  turn at equal absolute angular speed and both finger banks close symmetrically.
bio_scale_mm:
- 29.0
- 85.0
print_scale_mm:
- 50.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: worm stage reduction
  min: 15
  max: 15
  unit: :1
  note: gear set overall amplifies the motor torque thirtyfold
- name: torque in the drive line
  min: 6.6
  max: 198
  unit: Nm
  note: proServo-planet PP08D nominal 6.6 Nm, 198 Nm after the gear set
- name: motor speed
  min: 120
  max: 120
  unit: rpm
  note: sets the respan time; the same shaft does the grasping
- name: gear size per module
  min: 15
  max: 30
  unit: teeth
  note: g = 15 teeth per module, G = 30 teeth per module; the g/G pairing is what
    makes the two banks mirror each other
- name: rack pair arrangement
  min: null
  max: null
  unit: configuration
  note: one rack tooth-down (R) and one tooth-up (r) installed in line and meshing
    with G and g; the opposed teeth are what reverse the direction on the far side.
    Pitch not reported
- name: respan threshold spring preload
  min: null
  max: null
  unit: N
  note: tension spring between finger base and palm sets the torque at which grasping
    stops and respanning starts; no value given - this is the key knob to template
    and to measure
- name: base travel limit
  min: null
  max: null
  unit: mm
  note: fixed by the slotted block; the far-right end is where the sequence reverses
references:
- doi: null
  arxiv: '2403.12502'
  title: Under-actuated Robotic Gripper with Multiple Grasping Modes Inspired by Human
    Finger
  year: 2024
  resolved: true
tags:
- grasp
- lock
- reach
- capture
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: shares its principle with blk_gear_shifted_stepped_stiffness_spring,
  blk_spring_centred_wrist_with_unidirectional, blk_lockable_differential_pose_hold
  and blk_beetle_wing_over_centre_self_locking (all one-input, load-selected routing).
  What is new here is that the sequenced second action translates the finger base,
  i.e. it changes the grasp envelope rather than a joint angle, which is the library''s
  only ''span as a mechanical state'' idea. No organism and no biological claim in
  the source, so the organism field records the engineering analogue; the card is
  kept because the printed brick would be a base-translation module and because it
  carries real transmission numbers. bio_scale_mm 29-85 mm is the span of linkage
  bar lengths in that paper''s Table I, used as the machine''s scale since no organism
  size is reported. print_scale_mm 50-120 mm is the printed carrier-plus-rack module
  that a finger bolt to, sized to stay inside a 150 mm envelope with the finger removed.
  Confidence 0.55: printed PETG racks work, but a self-locking printed worm has low
  efficiency and the threshold spring is unreported, so the sequence point would have
  to be characterised. Cards 2 and 3 are two mechanisms of one machine (arXiv 2403.12502)
  and could be merged at triage. Fetched text read in full (first 20k chars); no embedded
  instructions beyond the harness banner.'
provenance:
  query: single actuator gripper
  seed: k004
  source: arxiv
  worker: k004
  batch: 2
---

# Worm-rack spring-stop grasp-respan sequencer

Organism: None reported (a power-splitting transmission; the biological principle it shares with the library is one input driving two actions selected by a passive threshold, as in blk_ratchet / avian tendon lock).

Structure. One motor turns a worm and worm gear, then a gear train spread over three shaft planes whose outputs mesh with an in-line rack pair, one tooth-down and one tooth-up, that slides the whole finger base sideways. A slotted block at the finger base limits that travel and a tension spring between base and palm holds the base still until the fingers can no longer rotate.

Function. From one continuous motor rotation the gripper flexes its fingers first and only then spreads or narrows them, changing the grasp envelope with no second motor, sensor or controller state. Three fingers arranged crosswise on each side share that single power line, and the base position is held when the motor is idle.

Mechanism. While a finger can still flex, that branch has the lower resistance, so the rack set merely translates relative to the output gears and the spring is not disturbed. When the driven linkage reaches its rotation limit the torque climbs past the spring preload, the rack pair drags the base along its slide rail to the new span, and the slotted block stops it at the far end. The worm stage is self-locking, so the span cannot back-drive, and the gears are sized so the three output gears turn at equal absolute angular speed and both finger banks close symmetrically.

Scale: organism 29 to 85 mm; proposed brick 50 to 120 mm.

References:
- Under-actuated Robotic Gripper with Multiple Grasping Modes Inspired by Human Finger (2024), arXiv:2403.12502

Notes. OVERLAP: shares its principle with blk_gear_shifted_stepped_stiffness_spring, blk_spring_centred_wrist_with_unidirectional, blk_lockable_differential_pose_hold and blk_beetle_wing_over_centre_self_locking (all one-input, load-selected routing). What is new here is that the sequenced second action translates the finger base, i.e. it changes the grasp envelope rather than a joint angle, which is the library's only 'span as a mechanical state' idea. No organism and no biological claim in the source, so the organism field records the engineering analogue; the card is kept because the printed brick would be a base-translation module and because it carries real transmission numbers. bio_scale_mm 29-85 mm is the span of linkage bar lengths in that paper's Table I, used as the machine's scale since no organism size is reported. print_scale_mm 50-120 mm is the printed carrier-plus-rack module that a finger bolt to, sized to stay inside a 150 mm envelope with the finger removed. Confidence 0.55: printed PETG racks work, but a self-locking printed worm has low efficiency and the threshold spring is unreported, so the sequence point would have to be characterised. Cards 2 and 3 are two mechanisms of one machine (arXiv 2403.12502) and could be merged at triage. Fetched text read in full (first 20k chars); no embedded instructions beyond the harness banner.
