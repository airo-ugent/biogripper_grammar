---
id: blk_differential_link_straight_line_wrap
name: Differential-link straight-line wrap finger
organism: none surveyed (engineered modified Hoecken linkage; the source claims no
  organism)
structure: A two-finger underactuated gripper that keeps the straight-line guidance
  of a Hoecken linkage but replaces one of its members with differential links working
  against a spring mechanism, with a double-parallelogram arrangement holding the
  fingertips parallel during conventional pinching. The prototype uses one linear
  actuator per finger, although the design is stated to run from a single linear actuator.
function: It performs linear parallel pinching for thin and normal objects and switches
  mid-stroke to an adaptive envelope, so that on hitting an obstacle one finger wraps
  inward instead of stopping, which the authors report as improved stability on irregular
  or thin objects across a wide range of geometries.
mechanism: The differential spring pair holds both fingers on the parallel straight-line
  path while the two sides are balanced; contact on one side overcomes the spring
  bias and reconfigures that side's link set, converting the remaining closure travel
  into inward wrap with no additional actuator. The authors characterise the switch
  with kinematic modelling, force analysis, simulated grasping forces and spring-opening
  behaviour against geometric parameters.
bio_scale_mm:
- 200.0
- 200.0
print_scale_mm:
- 90.0
- 150.0
fdm_evidence: []
other_print_evidence:
- Hoecken-D gripper prototype, PLA-based 3D printing (the abstract names PLA but not
  the process), Guo and Zhang 2025
actuation:
- other
- passive
- servo
parameters:
- name: linear pinching span
  min: 120
  max: 200
  unit: mm
  note: prototype approximately 200 mm; 120 mm is my scale-down for a brick, not a
    source value
- name: differential spring preload
  min: null
  max: null
  unit: N
  note: sets the contact force at which one finger switches from pinch to inward wrap;
    not given in the abstract
- name: differential link length (replaces one Hoecken member)
  min: null
  max: null
  unit: mm
  note: the defining member of the mechanism; not reported
- name: double-parallelogram side link ratio
  min: null
  max: null
  unit: ratio
  note: keeps the fingertip parallel during pinching; not reported
- name: stroke fraction at the wrap transition
  min: null
  max: null
  unit: fraction of span
  note: the abstract says mid-stroke; no value
references:
- doi: null
  arxiv: '2510.13553'
  title: 'Hoecken-D Hand: A Novel Robotic Hand for Linear Parallel Pinching and Self-Adaptive
    Grasping'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2510.13535'
  title: A Novel Robot Hand with Hoeckens Linkages and Soft Phalanges for Scooping
    and Self-Adaptive Grasping in Environmental Constraints
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- conform
- capture
confidence: 0.6
status: verified
restricted: false
notes: 'Same group and same straight-line family as the Hoeckens pinch-to-scoop card;
  kept separate because the triggering element differs (force-biased differential
  links and one-sided wrap, versus a displacement idle-stroke stopper and an outward
  scoop tilt). Overlaps blk_peaucellier_straight_line_pinch_joint and blk_single_servo_linkage_coupled_finger
  (parked); the curator may merge this into the straight-line card as a variant. Weak
  card: abstract only, no text_file was supplied for 2510.13553, so five of the parameters
  are empty and the sole dimension is the span. PLA-based printing is placed in other_print_evidence,
  not fdm_evidence, because the source never says FDM or filament (no-inference rule).
  bio_scale_mm [200,200] is not a biological size: the prototype span is the only
  dimension reported, and there is no organism, so the interval is degenerate by necessity;
  print_scale_mm proposes scaling the linkage into the 150 mm brick ceiling, and any
  scale change requires re-tuning the differential spring preload.'
provenance:
  query: linkage underactuated hand
  seed: k003
  source: arxiv
  worker: k003
  batch: 2
---

# Differential-link straight-line wrap finger

Organism: none surveyed (engineered modified Hoecken linkage; the source claims no organism).

Structure. A two-finger underactuated gripper that keeps the straight-line guidance of a Hoecken linkage but replaces one of its members with differential links working against a spring mechanism, with a double-parallelogram arrangement holding the fingertips parallel during conventional pinching. The prototype uses one linear actuator per finger, although the design is stated to run from a single linear actuator.

Function. It performs linear parallel pinching for thin and normal objects and switches mid-stroke to an adaptive envelope, so that on hitting an obstacle one finger wraps inward instead of stopping, which the authors report as improved stability on irregular or thin objects across a wide range of geometries.

Mechanism. The differential spring pair holds both fingers on the parallel straight-line path while the two sides are balanced; contact on one side overcomes the spring bias and reconfigures that side's link set, converting the remaining closure travel into inward wrap with no additional actuator. The authors characterise the switch with kinematic modelling, force analysis, simulated grasping forces and spring-opening behaviour against geometric parameters.

Scale: organism 200 to 200 mm; proposed brick 90 to 150 mm.

Other print evidence (not FDM):
- Hoecken-D gripper prototype, PLA-based 3D printing (the abstract names PLA but not the process), Guo and Zhang 2025

References:
- Hoecken-D Hand: A Novel Robotic Hand for Linear Parallel Pinching and Self-Adaptive Grasping (2025), arXiv:2510.13553
- A Novel Robot Hand with Hoeckens Linkages and Soft Phalanges for Scooping and Self-Adaptive Grasping in Environmental Constraints (2025), arXiv:2510.13535

Notes. Same group and same straight-line family as the Hoeckens pinch-to-scoop card; kept separate because the triggering element differs (force-biased differential links and one-sided wrap, versus a displacement idle-stroke stopper and an outward scoop tilt). Overlaps blk_peaucellier_straight_line_pinch_joint and blk_single_servo_linkage_coupled_finger (parked); the curator may merge this into the straight-line card as a variant. Weak card: abstract only, no text_file was supplied for 2510.13553, so five of the parameters are empty and the sole dimension is the span. PLA-based printing is placed in other_print_evidence, not fdm_evidence, because the source never says FDM or filament (no-inference rule). bio_scale_mm [200,200] is not a biological size: the prototype span is the only dimension reported, and there is no organism, so the interval is degenerate by necessity; print_scale_mm proposes scaling the linkage into the 150 mm brick ceiling, and any scale change requires re-tuning the differential spring preload.
