---
id: blk_single_servo_interossei_stiffness_band
name: Single-servo interossei stiffness band
organism: Homo sapiens (palmar and dorsal interossei of the four fingers)
structure: One tendon line from a single forearm actuator that splits at a knot into
  a palmar limb and a dorsal limb at each finger, the two limbs looping around opposite
  sides of the knuckle, with ring-shaped tendon connectors at the branch points; the
  lines of four fingers are joined behind the hand so one motor loads all four knuckles
  at once. It is laid over machined-spring finger joints whose extra DOF are blocked
  by plates and cords.
function: Co-contracting the palmar and dorsal interossei in a human knuckle stiffens
  abduction/adduction, which is what lets a hand push with the side of a finger, turn
  a key or hold a lever, while a slack pair lets the fingertips settle onto an irregular
  object.
mechanism: Tightening both limbs preloads the joint from opposite sides, so the sideways
  rotational DOF becomes stiff without any torque being produced about it; released,
  the same DOF turns soft and the fingers bend along the object. The line cannot drive
  the joint, so stiffness and posture are set independently. Because four fingers
  share one line, the whole knuckle row switches stiffness as a single synergy from
  one servo.
bio_scale_mm:
- 60.0
- 110.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: knuckles served by one actuator
  min: 4.0
  max: 4.0
  unit: fingers
  note: the four MP joints share one wire run behind the hand
- name: tendon limbs per knuckle
  min: 2.0
  max: 2.0
  unit: limbs
  note: palmar and dorsal interossei equivalents, branched at a knot
- name: branch pre-tension in use
  min: 0.0
  max: 500.0
  unit: N
  note: tension of the variable-stiffness mechanism set to 500 N for the door-lock
    trial; the module is rated 50 kgf maximum
- name: actuators in the hand
  min: 8.0
  max: 8.0
  unit: motors
  note: three for a 2-DOF wrist, five for all fingers, because the forearm volume
    caps the count
- name: MP joint flexion stiffness of the hosted joint
  min: 664.0
  max: 664.0
  unit: deg/Nm as printed in the source
  note: source table; the switched DOF is abduction/adduction, not this one
- name: hand-held load at the switch
  min: 400.0
  max: 400.0
  unit: N
  note: the hand withstood 400 N hanging on a bar before a knot failed
- name: palm-width span of the shared line
  min: 60.0
  max: 110.0
  unit: mm
  note: not dimensioned in the source; taken from a human-scale palm (sibling hit
    reports 110 mm width)
references:
- doi: 10.1109/iros.2018.8594316
  arxiv: '2403.17452'
  title: Five-fingered Hand with Wide Range of Thumb Using Combination of Machined
    Springs and Variable Stiffness Joints
  year: 2018
  resolved: true
tags:
- stiffen
- grasp
- lock
- wipe
confidence: 0.8
status: verified
restricted: false
notes: 'Overlap: the same co-contraction principle as blk_antagonist_muscle_co_contraction_stiffening,
  blk_antagonistic_co_contraction_finger and blk_human_limb_antagonistic_biarticular_stiffness_control,
  and the same split-line routing as blk_non_stretch_branching_tendon_coupling and
  blk_bifurcated_tendon_wrap_cascade_with_shared_sheath; what it adds is the ratio
  - one actuator stiffening four knuckles at once - plus the load numbers the stiff
  version held (400 N on a bar, 500 N branch pre-tension) and a printed-brick reading
  of the knot and ring connectors as printed eyelets and a TPU loop. No print evidence:
  wires are Dyneema with knots, actuators are commercial bone-muscle modules. bio_scale_mm
  is the palm-row width spanning four knuckles, inferred for a human hand (the source
  gives none); print_scale_mm is a palm-width band brick sized to sit behind a cobot
  gripper''s four fingers. Confidence is high because the brick is a cord, two printed
  guide loops and a pre-load, all printable in PETG and TPU. Known limit worth carrying
  into the template: with one actuator per finger pair this hand could not do the
  Cutkosky light-tool, thumb-index or thumb-3-finger grasps, because those need two
  fingers on one line to flex differently - a stiffness band is fine, a shared posture
  line is not.'
provenance:
  query: four-bar finger
  seed: k002
  source: arxiv
  worker: k002
  batch: 2
---

# Single-servo interossei stiffness band

Organism: Homo sapiens (palmar and dorsal interossei of the four fingers).

Structure. One tendon line from a single forearm actuator that splits at a knot into a palmar limb and a dorsal limb at each finger, the two limbs looping around opposite sides of the knuckle, with ring-shaped tendon connectors at the branch points; the lines of four fingers are joined behind the hand so one motor loads all four knuckles at once. It is laid over machined-spring finger joints whose extra DOF are blocked by plates and cords.

Function. Co-contracting the palmar and dorsal interossei in a human knuckle stiffens abduction/adduction, which is what lets a hand push with the side of a finger, turn a key or hold a lever, while a slack pair lets the fingertips settle onto an irregular object.

Mechanism. Tightening both limbs preloads the joint from opposite sides, so the sideways rotational DOF becomes stiff without any torque being produced about it; released, the same DOF turns soft and the fingers bend along the object. The line cannot drive the joint, so stiffness and posture are set independently. Because four fingers share one line, the whole knuckle row switches stiffness as a single synergy from one servo.

Scale: organism 60 to 110 mm; proposed brick 60 to 120 mm.

References:
- Five-fingered Hand with Wide Range of Thumb Using Combination of Machined Springs and Variable Stiffness Joints (2018), doi:10.1109/iros.2018.8594316

Notes. Overlap: the same co-contraction principle as blk_antagonist_muscle_co_contraction_stiffening, blk_antagonistic_co_contraction_finger and blk_human_limb_antagonistic_biarticular_stiffness_control, and the same split-line routing as blk_non_stretch_branching_tendon_coupling and blk_bifurcated_tendon_wrap_cascade_with_shared_sheath; what it adds is the ratio - one actuator stiffening four knuckles at once - plus the load numbers the stiff version held (400 N on a bar, 500 N branch pre-tension) and a printed-brick reading of the knot and ring connectors as printed eyelets and a TPU loop. No print evidence: wires are Dyneema with knots, actuators are commercial bone-muscle modules. bio_scale_mm is the palm-row width spanning four knuckles, inferred for a human hand (the source gives none); print_scale_mm is a palm-width band brick sized to sit behind a cobot gripper's four fingers. Confidence is high because the brick is a cord, two printed guide loops and a pre-load, all printable in PETG and TPU. Known limit worth carrying into the template: with one actuator per finger pair this hand could not do the Cutkosky light-tool, thumb-index or thumb-3-finger grasps, because those need two fingers on one line to flex differently - a stiffness band is fine, a shared posture line is not.
