---
id: blk_clock_spring_as_the_tendon_antagonist
name: Clock spring as the tendon antagonist
organism: Homo sapiens (wrist abduction-adduction joint; the spiral spring substitutes
  for the antagonist muscle group)
structure: A preloaded spiral torsional clock spring fixed between the joint shaft
  and a rotating housing that doubles as the cable lever arm, with a single 1 mm braided-steel
  Bowden tendon wrapping tangentially on that housing. The printed base module carries
  the spring, needle-roller bearings, a tubular cable guide and an absolute magnetic
  encoder, while motor, gearbox and controller sit proximally.
function: Winds the joint one way under motor power and returns it passively when
  the motor is reversed or disengaged, keeping the tendon taut through the whole range
  of motion so a single-cable axis behaves like an antagonistic one. For a gripper
  it is a one-motor yaw wrist that never goes slack and holds its rest pose unpowered.
mechanism: Cable tension F acting on lever arm r gives joint torque, and the same
  rotation winds the spring, which comes back as a restoring torque proportional to
  angle plus pretension. The pretension angle, set by a counted number of pre-winding
  turns at assembly, establishes a baseline torque above static friction, which is
  what removes slack and backlash and fixes the neutral pose. Because the biomechanical
  model showed a nearly constant torque demand across the joint range, a constant-force
  clock spring was selected and three neighbouring stiffnesses were offered to absorb
  user variability.
bio_scale_mm:
- 76.9
- 197.1
print_scale_mm:
- 60.0
- 120.0
fdm_evidence:
- WristExo dorsal hand brace, single-axis wrist joint and base module, PLA and PLA
  carbon fibre printed on a Flashforge Creator 4, Khan 2026
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: clock spring stiffness
  min: 10.66
  max: 13.2
  unit: N·mm/deg
  note: three off-the-shelf variants tested (10.66, 11.71, 13.2); simulation-derived
    nominal was 12.32 N·mm/deg
- name: spring pretension
  min: null
  max: null
  unit: turns
  note: wound a set number of turns before the housing is fixed; baseline torque tau_pre
    = k * theta_pre; value not stated
- name: tendon diameter
  min: 1
  max: 1
  unit: mm
  note: high-strength low-stretch braided steel cable in a low-friction Bowden sheath
- name: joint assistive torque
  min: 0
  max: 0.5
  unit: N·m
  note: 0.5 N·m design target, stated as sufficient for most activities of daily living
- name: range of motion
  min: 30
  max: 44
  unit: deg
  note: designed for 30 deg abduction and 44 deg adduction; population means 79-81
    deg total Ab-Ad (24 deg abduction, 55-57 deg adduction)
- name: distal moving mass
  min: 0
  max: 250
  unit: g
  note: target for the wrist module, enabling the tendon and spring to be relocated
    proximally
- name: motor reduction
  min: 128
  max: 128
  unit: :1
  note: planetary gearhead on a 22 mm DC motor driving the winding capstan
- name: lever arm radius
  min: null
  max: null
  unit: mm
  note: housing radius sets torque from cable tension and the cable wraps tangentially;
    no value in the text
references:
- doi: null
  arxiv: '2604.20893'
  title: Design, Modelling and Experimental Evaluation of a Tendon-driven Wrist Abduction-Adduction
    Mechanism for an upper limb exoskeleton
  year: 2026
  resolved: true
tags:
- reach
- stiffen
- grasp
- wipe
confidence: 0.75
status: merged
restricted: false
notes: 'OVERLAP: the same architecture as blk_spring_return_single_tendon_wrist (listed
  under the wrist brick) and blk_tarsal_chain_with_torsion_spring_return; an alternative
  to blk_four_line_antagonist_wrist_gimbal. It earns a card because it is the only
  hit in this seed with real FDM evidence (materials and printer both named) and because
  it hands over a stiffness-selection method the library lacks: derive the spring
  rate from a modelled near-constant torque demand across the joint range, then tune
  only the pretension turns to set the rest pose, shipping one stiffness step above
  and below for user variability. bio_scale_mm is the source''s own anthropometric
  basis (5th-95th percentile adult hand, mean lengths 179.3-197.1 mm, breadths 76.9-89.7
  mm). print_scale_mm 60-120 mm is the envelope of the printed base module plus brace
  on an adult wrist. Caveats: the spring is an off-the-shelf steel clock spring, not
  printed, and a printed TPU spiral of the same envelope would store far less torque,
  so a brick version should keep a metal spring or accept a much softer return; the
  paper reports only lightweight 3D-printed polymers with no TPU, and five able-bodied
  participants, so its torques are assistive, not gripping.'
provenance:
  query: antagonistic stiffness tendon
  seed: j005
  source: arxiv
  worker: j005
  batch: 3
---

# Clock spring as the tendon antagonist

Organism: Homo sapiens (wrist abduction-adduction joint; the spiral spring substitutes for the antagonist muscle group).

Structure. A preloaded spiral torsional clock spring fixed between the joint shaft and a rotating housing that doubles as the cable lever arm, with a single 1 mm braided-steel Bowden tendon wrapping tangentially on that housing. The printed base module carries the spring, needle-roller bearings, a tubular cable guide and an absolute magnetic encoder, while motor, gearbox and controller sit proximally.

Function. Winds the joint one way under motor power and returns it passively when the motor is reversed or disengaged, keeping the tendon taut through the whole range of motion so a single-cable axis behaves like an antagonistic one. For a gripper it is a one-motor yaw wrist that never goes slack and holds its rest pose unpowered.

Mechanism. Cable tension F acting on lever arm r gives joint torque, and the same rotation winds the spring, which comes back as a restoring torque proportional to angle plus pretension. The pretension angle, set by a counted number of pre-winding turns at assembly, establishes a baseline torque above static friction, which is what removes slack and backlash and fixes the neutral pose. Because the biomechanical model showed a nearly constant torque demand across the joint range, a constant-force clock spring was selected and three neighbouring stiffnesses were offered to absorb user variability.

Scale: organism 76.9 to 197.1 mm; proposed brick 60 to 120 mm.

FDM evidence:
- WristExo dorsal hand brace, single-axis wrist joint and base module, PLA and PLA carbon fibre printed on a Flashforge Creator 4, Khan 2026

References:
- Design, Modelling and Experimental Evaluation of a Tendon-driven Wrist Abduction-Adduction Mechanism for an upper limb exoskeleton (2026), arXiv:2604.20893

Notes. OVERLAP: the same architecture as blk_spring_return_single_tendon_wrist (listed under the wrist brick) and blk_tarsal_chain_with_torsion_spring_return; an alternative to blk_four_line_antagonist_wrist_gimbal. It earns a card because it is the only hit in this seed with real FDM evidence (materials and printer both named) and because it hands over a stiffness-selection method the library lacks: derive the spring rate from a modelled near-constant torque demand across the joint range, then tune only the pretension turns to set the rest pose, shipping one stiffness step above and below for user variability. bio_scale_mm is the source's own anthropometric basis (5th-95th percentile adult hand, mean lengths 179.3-197.1 mm, breadths 76.9-89.7 mm). print_scale_mm 60-120 mm is the envelope of the printed base module plus brace on an adult wrist. Caveats: the spring is an off-the-shelf steel clock spring, not printed, and a printed TPU spiral of the same envelope would store far less torque, so a brick version should keep a metal spring or accept a much softer return; the paper reports only lightweight 3D-printed polymers with no TPU, and five able-bodied participants, so its torques are assistive, not gripping.
