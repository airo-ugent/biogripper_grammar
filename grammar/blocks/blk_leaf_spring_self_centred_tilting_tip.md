---
id: blk_leaf_spring_self_centred_tilting_tip
name: Leaf-spring self-centred tilting tip terrace
organism: None (engineered passive tip platform in the same Kan et al. 2020 fingertip;
  no biological model named)
structure: 'The load-bearing centre of that morphing fingertip taken as a part on
  its own: a rigid terrace disc carried on a ball joint at the centre of the fingertip,
  connected to the surrounding facet arms through compliant rotational shafts, each
  of which contains a leaf spring. Two orthogonal rotations are left unactuated, and
  the spring set is the only thing that decides where the terrace sits.'
function: 'The contact face follows the object instead of the controller: the terrace
  tilts to the pose the contact position and force ask for, and returns to neutral
  whenever the load is removed, giving the fingertip tolerance to positioning error
  and to grasp-force residuals while it presses on a curved surface.'
mechanism: Off-centre contact produces a moment about the ball joint; the terrace
  rotates until that moment balances the summed deformation moments of the two leaf
  springs, i.e. until total strain energy is minimal. With the motors held still the
  terrace still moves on its two redundant axes, and with no contact it settles into
  a pose whose normal bisects the two opposite facets, so the neutral state is self-restoring.
  The same springs also stabilize the otherwise under-actuated facet structure.
bio_scale_mm:
- 25.0
- 45.0
print_scale_mm:
- 25.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: unactuated tilt degrees of freedom
  min: 2
  max: 2
  unit: count
  note: 'reported: two redundant DoFs, one on each axis, in the fingertip'
- name: tilt range
  min: null
  max: null
  unit: deg
  note: not reported; bounded by the ball-socket wrap and by spring travel
- name: leaf-spring centering stiffness
  min: null
  max: null
  unit: N*m/rad
  note: 'the one real design knob: it sets how far the face tips under a given contact
    offset and how hard it snaps back to neutral'
- name: ball joint diameter
  min: null
  max: null
  unit: mm
  note: not reported; sized here at 8-16 mm inside the proposed 25-45 mm tip module
- name: terrace diameter
  min: null
  max: null
  unit: mm
  note: not reported
references:
- doi: null
  arxiv: '2010.04931'
  title: Origami-based Shape Morphing Fingertip to Enhance Grasping Stability and
    Dexterity
  year: 2020
  resolved: true
tags:
- conform
- wipe
- grasp
confidence: 0.6
status: verified
restricted: false
notes: 'SPLIT FROM THE SAME PAPER as the morphing-skin card on purpose: the ball-joint-plus-leaf-spring
  terrace is a usable brick without any of the origami facets or servos, and is the
  only part of that fingertip relevant to wiping a convex 63 mm pipe or an inside
  corner, because it puts two-axis tip compliance at the contact instead of at the
  wrist. OVERLAP: nearest bricks are wrist_cross_flexure and flexure (both engineered
  compliant hinges, and both at joint scale) and blk_asymmetric_insect_knee_compliance
  (direction-dependent joint-parallel compliance); what this adds is strain-energy
  self-centring of a free two-axis tip platform, so the tilt is set by the contact
  rather than by an actuator, plus the source''s explicit claim of tolerance to regulating
  residuals and grasping errors. A printed version is one PETG or TPU part: a socket,
  a stem, and thin-walled leaf springs in the shafts; a ball can be a stock part or
  printed. No print evidence is claimed anywhere on this card - the accessible 20,000-character
  excerpt never reaches the hardware section, and the equations lost their symbols
  in text extraction, so all values are null except the two redundant DoFs. bio_scale_mm
  is the proposed module envelope, not an organism measurement. Confidence 0.6 is
  printability of the geometry, not mechanism proof; a coupon should be load-tilt
  tested (offset force versus tilt angle) before promotion. Consider merging with
  blk_joint_level_direct_drive_servo_finger or with the wrist family rather than opening
  a new tip slot.'
provenance:
  query: pointed fingertip
  seed: c004
  source: arxiv
  worker: c004
  batch: 2
---

# Leaf-spring self-centred tilting tip terrace

Organism: None (engineered passive tip platform in the same Kan et al. 2020 fingertip; no biological model named).

Structure. The load-bearing centre of that morphing fingertip taken as a part on its own: a rigid terrace disc carried on a ball joint at the centre of the fingertip, connected to the surrounding facet arms through compliant rotational shafts, each of which contains a leaf spring. Two orthogonal rotations are left unactuated, and the spring set is the only thing that decides where the terrace sits.

Function. The contact face follows the object instead of the controller: the terrace tilts to the pose the contact position and force ask for, and returns to neutral whenever the load is removed, giving the fingertip tolerance to positioning error and to grasp-force residuals while it presses on a curved surface.

Mechanism. Off-centre contact produces a moment about the ball joint; the terrace rotates until that moment balances the summed deformation moments of the two leaf springs, i.e. until total strain energy is minimal. With the motors held still the terrace still moves on its two redundant axes, and with no contact it settles into a pose whose normal bisects the two opposite facets, so the neutral state is self-restoring. The same springs also stabilize the otherwise under-actuated facet structure.

Scale: organism 25 to 45 mm; proposed brick 25 to 45 mm.

References:
- Origami-based Shape Morphing Fingertip to Enhance Grasping Stability and Dexterity (2020), arXiv:2010.04931

Notes. SPLIT FROM THE SAME PAPER as the morphing-skin card on purpose: the ball-joint-plus-leaf-spring terrace is a usable brick without any of the origami facets or servos, and is the only part of that fingertip relevant to wiping a convex 63 mm pipe or an inside corner, because it puts two-axis tip compliance at the contact instead of at the wrist. OVERLAP: nearest bricks are wrist_cross_flexure and flexure (both engineered compliant hinges, and both at joint scale) and blk_asymmetric_insect_knee_compliance (direction-dependent joint-parallel compliance); what this adds is strain-energy self-centring of a free two-axis tip platform, so the tilt is set by the contact rather than by an actuator, plus the source's explicit claim of tolerance to regulating residuals and grasping errors. A printed version is one PETG or TPU part: a socket, a stem, and thin-walled leaf springs in the shafts; a ball can be a stock part or printed. No print evidence is claimed anywhere on this card - the accessible 20,000-character excerpt never reaches the hardware section, and the equations lost their symbols in text extraction, so all values are null except the two redundant DoFs. bio_scale_mm is the proposed module envelope, not an organism measurement. Confidence 0.6 is printability of the geometry, not mechanism proof; a coupon should be load-tilt tested (offset force versus tilt angle) before promotion. Consider merging with blk_joint_level_direct_drive_servo_finger or with the wrist family rather than opening a new tip slot.
