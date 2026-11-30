---
id: blk_passive_finger_convergence_from_splayed
name: Passive finger convergence from splayed knuckles
organism: Homo sapiens (metacarpal arch and knuckle row)
structure: 'In a human palm the four metacarpals sit on a concave transverse arch
  that originates at the carpometacarpal row, so the knuckles are not parallel but
  fan outward and cup inward. Ruka copies this without any abduction joint: each finger
  hinge is fixed to the palm at a splay rotation plus a second rotation that follows
  the knuckle curve, the palm and knuckle faces are made concave, and the fingers
  are turned slightly toward one another at the root.'
function: The arch lets the knuckle row spread when the hand opens and close into
  a cup when it closes, which is what gives a power grasp its wrap-around contact
  geometry around large or irregular objects.
mechanism: 'Morphological computation: the desired adduction is built into the orientation
  of fixed revolute axes instead of into a degree of freedom. Fingers diverge laterally
  in the open pose purely as a geometric consequence of the splay, and the same offsets
  make them converge as the shared flexor tendon curls them, so one tendon per finger
  still produces an arching, cupping close. Because the hinges are rigid pin joints
  on metal dowels rather than compliant mounts, the convergence is repeatable and
  does not add slack to the tendon-to-joint mapping.'
bio_scale_mm:
- 80.0
- 105.0
print_scale_mm:
- 18.0
- 35.0
fdm_evidence:
- Finger joints, palm, wrist and motor base of the Ruka tendon-driven hand, PLA on
  a Bambu Lab X1C filament printer, Zorin and Guzey 2025
other_print_evidence:
- Structural parts of Ruka-v2 (including the knuckle modules) 3D printed, filament
  and process not stated, Liu and Hu 2026
actuation:
- passive
- tendon
- servo
parameters:
- name: finger_flexion_ROM
  min: 85
  max: 140
  unit: deg
  note: Human MCP requirement 85 deg vs 140 deg reached by Ruka (Table II of the 2025
    paper); a printed root mount should clear the human value
- name: knuckle_splay_angle
  min: null
  max: null
  unit: deg
  note: Only the direction is reported (outward spread in the open hand); the 2025
    paper gives no numeric splay angle, so sweep it in the template
- name: knuckle_arch_second_rotation
  min: null
  max: null
  unit: deg
  note: Rotation that reproduces the knuckle curve coming from the CMC row; value
    not reported
- name: finger_inward_twist_at_root
  min: null
  max: null
  unit: deg
  note: Slight inward rotation of neighbouring fingers that enhances the concave knuckle
    line; value not reported
- name: palm_and_knuckle_facing_curvature
  min: null
  max: null
  unit: mm radius
  note: Reported only qualitatively as a concave curvature applied to palm and knuckles
- name: abduction_actuators_per_finger
  min: 0
  max: 0
  unit: count
  note: 'Zero for this variant: convergence is entirely geometric, which is the point
    of the brick'
- name: hinge_type
  min: null
  max: null
  unit: '-'
  note: Rigid dowel pin hinge chosen over compliance for repeatability; printed knuckle
    body plus off-the-shelf metal dowel
references:
- doi: null
  arxiv: '2504.13165'
  title: 'RUKA: Rethinking the Design of Humanoid Hands with Learning'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2603.26660'
  title: 'Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction
    for Robot Learning'
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.85
status: verified
restricted: false
notes: 'Overlap: blk_human_metacarpophalangeal_knuckle_joint, blk_primate_mcp_two_axis_differential_joint,
  blk_human_mcp_joint_lateral_compliant_finger and blk_finger_root already cover the
  knuckle joint itself; the new content here is the zero-actuator recipe (fixed skewed
  root axes plus concave palm facing) and printed evidence in PLA on a Bambu X1C,
  which no existing brick carries from this source. The 2026 paper reaches the same
  behaviour actively (knuckle module), recorded as a separate card. Neither paper
  states a millimetre dimension, so bio_scale_mm is my estimate for the span of an
  adult human metacarpal row and print_scale_mm is one printed per-finger root mount;
  the same brick as a single four-knuckle arch plate would be 60-100 mm.'
provenance:
  query: RUKA tendon hand
  seed: v010
  source: arxiv
  worker: v010
  batch: 2
---

# Passive finger convergence from splayed knuckles

Organism: Homo sapiens (metacarpal arch and knuckle row).

Structure. In a human palm the four metacarpals sit on a concave transverse arch that originates at the carpometacarpal row, so the knuckles are not parallel but fan outward and cup inward. Ruka copies this without any abduction joint: each finger hinge is fixed to the palm at a splay rotation plus a second rotation that follows the knuckle curve, the palm and knuckle faces are made concave, and the fingers are turned slightly toward one another at the root.

Function. The arch lets the knuckle row spread when the hand opens and close into a cup when it closes, which is what gives a power grasp its wrap-around contact geometry around large or irregular objects.

Mechanism. Morphological computation: the desired adduction is built into the orientation of fixed revolute axes instead of into a degree of freedom. Fingers diverge laterally in the open pose purely as a geometric consequence of the splay, and the same offsets make them converge as the shared flexor tendon curls them, so one tendon per finger still produces an arching, cupping close. Because the hinges are rigid pin joints on metal dowels rather than compliant mounts, the convergence is repeatable and does not add slack to the tendon-to-joint mapping.

Scale: organism 80 to 105 mm; proposed brick 18 to 35 mm.

FDM evidence:
- Finger joints, palm, wrist and motor base of the Ruka tendon-driven hand, PLA on a Bambu Lab X1C filament printer, Zorin and Guzey 2025

Other print evidence (not FDM):
- Structural parts of Ruka-v2 (including the knuckle modules) 3D printed, filament and process not stated, Liu and Hu 2026

References:
- RUKA: Rethinking the Design of Humanoid Hands with Learning (2025), arXiv:2504.13165
- Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction for Robot Learning (2026), arXiv:2603.26660

Notes. Overlap: blk_human_metacarpophalangeal_knuckle_joint, blk_primate_mcp_two_axis_differential_joint, blk_human_mcp_joint_lateral_compliant_finger and blk_finger_root already cover the knuckle joint itself; the new content here is the zero-actuator recipe (fixed skewed root axes plus concave palm facing) and printed evidence in PLA on a Bambu X1C, which no existing brick carries from this source. The 2026 paper reaches the same behaviour actively (knuckle module), recorded as a separate card. Neither paper states a millimetre dimension, so bio_scale_mm is my estimate for the span of an adult human metacarpal row and print_scale_mm is one printed per-finger root mount; the same brick as a single four-knuckle arch plate would be 60-100 mm.
