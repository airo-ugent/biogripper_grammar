---
id: blk_adjustable_coupling_ratio_linkage_finger
name: Adjustable coupling-ratio linkage finger
organism: Homo sapiens (humanoid finger; both sources state the human-hand kinematic
  target)
structure: 'A three-phalanx finger in which the bar that couples the joints can be
  re-proportioned while it works: one design embeds an adjustable-length tendon in
  the closing linkage, the other adds a second worm-geared input whose pushing blocks
  bear on spring-preloaded coupler bars, with two limit blocks holding the rest pose.'
function: One finger can pinch parallel, curl its distal joints faster than the proximal
  one for a tapered object, or hand a stalled phalanx's stroke to the joints behind
  it, and the operator picks which by setting the speed ratio of the two inputs instead
  of changing parts.
mechanism: The flexion path is a function of the closing bar's length and of which
  bar the input engages first, so trimming that bar in mid-stroke remaps how the joints
  share the rotation. Preload holds each coupler just off its stop at rest, a contact
  angle set by spring stretch, which is what makes a purely geometric mode switch
  possible; worm stages hold the chosen posture with no power. The published mode
  selection is a lookup on commanded motor speed rather than on measured contact,
  so adaptivity is programmed before it is felt.
bio_scale_mm:
- 60.0
- 160.0
print_scale_mm:
- 55.0
- 130.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- tendon
- passive
parameters:
- name: phalanges
  min: 3
  max: 3
  unit: count
  note: both designs
- name: coupling_linkages
  min: 4
  max: 4
  unit: count
  note: the MCG finger's four bars, driven through two worm stages
- name: preloaded_springs
  min: 3
  max: 3
  unit: count
  note: one per coupling, and they set the rest contact angles
- name: limit_blocks
  min: 2
  max: 2
  unit: count
  note: define which bar stalls first, hence the mode
- name: grasping_modes
  min: 3
  max: 6
  unit: count
  note: three in the adjustable-tendon finger (shape-adaptive, coupled-adaptive, variable
    coupling-adaptive), six plus combinations in the MCG finger
- name: motor_speed_states
  min: 2
  max: 3
  unit: count
  note: stop, half voltage and full voltage in the MCG mode table; the tendon version
    uses a linkage-to-tendon speed ratio instead
- name: closure_geometry_condition
  min: null
  max: null
  unit: null
  note: reported as two coupler bars of equal length and the fourth bar equal to the
    sum of the proximal and middle phalanges, i.e. a parallelogram-type proportion
    a template can hold as a constraint rather than a free size
- name: proximal_to_distal_ratio
  min: 1.0
  max: 2.0
  unit: null
  note: the coupling mode turns the distal phalanx faster by a scalar stated to be
    greater than one; no upper bound given, 2.0 proposed from the finger's own joint
    limits
references:
- doi: 10.3390/app13095550
  arxiv: null
  title: Multi-Mode Compound Grasping Robot Finger Driven by Linkage
  year: 2023
  resolved: true
- doi: 10.3390/biomimetics8030316
  arxiv: null
  title: Design of a Multi-Mode Mechanical Finger Based on Linkage and Tendon Fusion
    Transmission
  year: 2023
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Fails the seed''s premise: both designs use two actuators, so this is not
  a single-servo finger, and it is recorded because a re-proportionable closed chain
  is exactly what a one-DXL brick would want to reach with a printed cam in place
  of the second motor. Evidence is uneven: the Dong and Zhang text was read to its
  mode table, the Biomimetics hit at abstract level only, and no material or print
  process appears in what was available, so both print-evidence lists are empty. bio_scale_mm
  is a proposed humanoid finger span, not a source measurement. Overlap: sits on top
  of blk_single_dof_four_bar_finger_linkage and blk_single_servo_linkage_coupled_finger
  (both fixed ratio) and on blk_differential_two_joint_finger_drive (fixed split);
  new here are the closure geometry condition, the spring-preloaded block sequencing,
  and the mode-by-speed table. Doubt: an adjustable-length member in a closed chain
  needs a low-backlash take-up, and a printed PLA spool will creep under grasp load,
  so the length trim is better set between grasps than during one.'
provenance:
  query: single motor multi-finger gripper linkage
  seed: k014
  source: openalex
  worker: k014
  batch: 2
---

# Adjustable coupling-ratio linkage finger

Organism: Homo sapiens (humanoid finger; both sources state the human-hand kinematic target).

Structure. A three-phalanx finger in which the bar that couples the joints can be re-proportioned while it works: one design embeds an adjustable-length tendon in the closing linkage, the other adds a second worm-geared input whose pushing blocks bear on spring-preloaded coupler bars, with two limit blocks holding the rest pose.

Function. One finger can pinch parallel, curl its distal joints faster than the proximal one for a tapered object, or hand a stalled phalanx's stroke to the joints behind it, and the operator picks which by setting the speed ratio of the two inputs instead of changing parts.

Mechanism. The flexion path is a function of the closing bar's length and of which bar the input engages first, so trimming that bar in mid-stroke remaps how the joints share the rotation. Preload holds each coupler just off its stop at rest, a contact angle set by spring stretch, which is what makes a purely geometric mode switch possible; worm stages hold the chosen posture with no power. The published mode selection is a lookup on commanded motor speed rather than on measured contact, so adaptivity is programmed before it is felt.

Scale: organism 60 to 160 mm; proposed brick 55 to 130 mm.

References:
- Multi-Mode Compound Grasping Robot Finger Driven by Linkage (2023), doi:10.3390/app13095550
- Design of a Multi-Mode Mechanical Finger Based on Linkage and Tendon Fusion Transmission (2023), doi:10.3390/biomimetics8030316

Notes. Fails the seed's premise: both designs use two actuators, so this is not a single-servo finger, and it is recorded because a re-proportionable closed chain is exactly what a one-DXL brick would want to reach with a printed cam in place of the second motor. Evidence is uneven: the Dong and Zhang text was read to its mode table, the Biomimetics hit at abstract level only, and no material or print process appears in what was available, so both print-evidence lists are empty. bio_scale_mm is a proposed humanoid finger span, not a source measurement. Overlap: sits on top of blk_single_dof_four_bar_finger_linkage and blk_single_servo_linkage_coupled_finger (both fixed ratio) and on blk_differential_two_joint_finger_drive (fixed split); new here are the closure geometry condition, the spring-preloaded block sequencing, and the mode-by-speed table. Doubt: an adjustable-length member in a closed chain needs a low-backlash take-up, and a printed PLA spool will creep under grasp load, so the length trim is better set between grasps than during one.
