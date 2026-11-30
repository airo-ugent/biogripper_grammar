---
id: blk_spring_stopper_differential_wrap_switch
name: Spring-stopper differential wrap switch
organism: none surveyed (engineered differential link pair with tension spring and
  stopper; the source names no organism)
structure: Two printed links pivoted on the same knuckle, bridged by a tension spring
  and held closed and collinear by a printed stopper. Closed, the pair acts as a single
  rigid member of the Hoecken linkage; the fingertip link hangs from the far end of
  it.
function: Lets one actuator produce both a precision parallel pinch and, the moment
  the fingertip is blocked by something it cannot push aside, an inward wrap around
  that object, with no sensor and no second motor.
mechanism: Before contact the stopper holds the pair together, so crank rotation passes
  straight through to the fingertip. When the fingertip link is blocked, continued
  input torque rotates the driven link against the spring, spreading the pair and
  pulling the fingertip link back; that angle change propagates through the parallelogram
  and tips the distal phalanx inward into an enveloping posture. Spring preload and
  stiffness set the switching force, chosen high enough to avoid premature switching
  and low enough to engage at a useful contact force.
bio_scale_mm:
- 40.0
- 70.0
print_scale_mm:
- 40.0
- 70.0
fdm_evidence:
- differential links, parallelogram links, stopper and phalanges of the two-finger
  hand, PLA (source states only 'PLA-based 3D printing'), Guo & Zhang 2025 (arXiv
  2510.13553)
other_print_evidence: []
actuation:
- servo
- passive
- other
parameters:
- name: torsional spring stiffness
  min: null
  max: null
  unit: N mm/rad
  note: Table II symbol only; numerals absent from the extracted text
- name: spring preload
  min: null
  max: null
  unit: N mm
  note: set to prevent premature mode switching; value not legible in the fetched
    text
- name: stopper spread limit
  min: null
  max: null
  unit: deg
  note: angle the pair must open before the fingertip link retracts; not reported
    numerically
- name: spring opening angle
  min: null
  max: null
  unit: deg
  note: Fig. 10 plots it against preload and joint-1 torque; nonlinear, with stronger
    coupling at higher torque
- name: actuators
  min: 1
  max: 2
  unit: count
  note: one linear actuator can drive both fingers; the prototype used one per finger
    for compactness
- name: wrapped object diameter
  min: 50
  max: 100
  unit: mm
  note: bottles 50-80 mm tested; 60-100 mm cited for the enveloping mode; above the
    200 mm span the fingers cannot open round it
- name: distal phalanx inward rotation
  min: null
  max: null
  unit: deg
  note: claimed larger bottom-up rotation than a prior Hoecken-plus-differential design,
    no number given
references:
- doi: null
  arxiv: '2510.13553'
  title: 'Hoecken-D Hand: A Novel Robotic Hand for Linear Parallel Pinching and Self-Adaptive
    Grasping'
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.75
status: parked
restricted: false
notes: 'Overlaps blk_differential_two_joint_finger_drive and blk_lockable_differential_pose_hold
  (both verified) on using a differential to spread one input across two joints, and
  blk_whiffletree_tendon_differential for the same load-sharing idea. The new content
  is a rigid-link, spring-and-stopper differential that switches one finger between
  straight-line pinch and wrap, with a printed (PLA) prototype - the existing cards
  are tendon/rope differentials and none reports a print. Scale: the differential
  pair length is my figure-based estimate within the 220 mm finger, not a reported
  number, so print_scale_mm equals bio_scale_mm. Main doubt on reproducibility: the
  switch threshold depends on pivot friction, and printed pin hinges in FDM vary a
  lot, so a template should pair the spring with a printed bushing or a measured metal
  torsion spring and characterise the trigger force. The source also compares itself
  to a prior Hoecken/differential hand with a more complex multi-spring structure,
  but that reference''s bibliographic details were not in the text I read, so it is
  not cited.'
provenance:
  query: underactuated gripper printed
  seed: k005
  source: arxiv
  worker: k005
  batch: 2
---

# Spring-stopper differential wrap switch

Organism: none surveyed (engineered differential link pair with tension spring and stopper; the source names no organism).

Structure. Two printed links pivoted on the same knuckle, bridged by a tension spring and held closed and collinear by a printed stopper. Closed, the pair acts as a single rigid member of the Hoecken linkage; the fingertip link hangs from the far end of it.

Function. Lets one actuator produce both a precision parallel pinch and, the moment the fingertip is blocked by something it cannot push aside, an inward wrap around that object, with no sensor and no second motor.

Mechanism. Before contact the stopper holds the pair together, so crank rotation passes straight through to the fingertip. When the fingertip link is blocked, continued input torque rotates the driven link against the spring, spreading the pair and pulling the fingertip link back; that angle change propagates through the parallelogram and tips the distal phalanx inward into an enveloping posture. Spring preload and stiffness set the switching force, chosen high enough to avoid premature switching and low enough to engage at a useful contact force.

Scale: organism 40 to 70 mm; proposed brick 40 to 70 mm.

FDM evidence:
- differential links, parallelogram links, stopper and phalanges of the two-finger hand, PLA (source states only 'PLA-based 3D printing'), Guo & Zhang 2025 (arXiv 2510.13553)

References:
- Hoecken-D Hand: A Novel Robotic Hand for Linear Parallel Pinching and Self-Adaptive Grasping (2025), arXiv:2510.13553

Notes. Overlaps blk_differential_two_joint_finger_drive and blk_lockable_differential_pose_hold (both verified) on using a differential to spread one input across two joints, and blk_whiffletree_tendon_differential for the same load-sharing idea. The new content is a rigid-link, spring-and-stopper differential that switches one finger between straight-line pinch and wrap, with a printed (PLA) prototype - the existing cards are tendon/rope differentials and none reports a print. Scale: the differential pair length is my figure-based estimate within the 220 mm finger, not a reported number, so print_scale_mm equals bio_scale_mm. Main doubt on reproducibility: the switch threshold depends on pivot friction, and printed pin hinges in FDM vary a lot, so a template should pair the spring with a printed bushing or a measured metal torsion spring and characterise the trigger force. The source also compares itself to a prior Hoecken/differential hand with a more complex multi-spring structure, but that reference's bibliographic details were not in the text I read, so it is not cited.
