---
id: blk_compact_pivot_stephenson_ii_finger
name: Compact-pivot Stephenson-II finger linkage
organism: Homo sapiens (four natural human grasping postures)
structure: A Stephenson-II six-bar finger exoskeleton whose hinge points are selected
  from the solution region that four prescribed grasp postures admit, ranked by a
  proposed spatial-compactness criterion on the pivot layout. The rigid linkage runs
  alongside a soft pad in a rigid-soft parallel hand, so the finger mechanism stays
  inside the envelope of a parallel-jaw gripper.
function: Keeps a three-joint finger mechanism short and narrow as sensors and actuators
  inflate wearable and gripper-mounted hardware, which otherwise pushes the pivots
  outside the palm or glove and ruins the fit. Tight pivot placement is what lets
  a linkage finger live inside a compact end-effector.
mechanism: Solution-region synthesis combined with single-value mapping of the Burmester
  curve gives the whole family of link geometries that carry the fingertip through
  the four natural grasp positions. The compactness index then picks the family member
  whose hinge points cluster closest together, which shortens the links and pulls
  the drive toward the base instead of out along the finger. Kinematics and dynamics
  simulation plus gripping experiments on the assembled parallel hand check the selected
  geometry.
bio_scale_mm:
- 70.0
- 100.0
print_scale_mm:
- 55.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
parameters:
- name: prescribed grasp postures fitted
  min: 4
  max: 4
  unit: count
  note: four natural grasping positions used as the synthesis task (Liang 2024)
- name: linkage degrees of freedom
  min: 1
  max: 1
  unit: count
  note: Stephenson-II six-bar, one motor
- name: topology choice
  min: null
  max: null
  unit: null
  note: Stephenson-II here vs Watt-I in Zhao 2024 - the two 1-DoF six-bar topologies
    are the template's first fork
- name: pivot-cluster span
  min: null
  max: null
  unit: mm
  note: the compactness criterion is defined in the paper but not quantified in the
    abstract; a template should minimise the bounding box of the seven hinge axes
- name: longest link length
  min: null
  max: null
  unit: mm
  note: shorter links where the compactness index is minimised; no number in the abstract
- name: finger length of the printed brick
  min: 55
  max: 90
  unit: mm
  note: 'my proposal: below the 70-120 mm of the anthropomorphic six-bar because compact
    pivot placement is the point of this brick'
references:
- doi: 10.1109/lra.2024.3354625
  arxiv: null
  title: Visual Representation of the Compactness of a Stephenson-II Six-Bar Linkage
    Exoskeleton Using Solution Region Synthesis Theory
  year: 2024
  resolved: true
- doi: 10.3390/act13070256
  arxiv: null
  title: Trajectory Synthesis and Linkage Design of Single-Degree-of-Freedom Finger
    Rehabilitation Device
  year: 2024
  resolved: true
tags:
- grasp
- reach
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: same single-servo linkage-finger family as the first two cards; this
  one contributes a DESIGN RULE (where to put the pivots) rather than a new joint
  layout, so it should merge with them as a template-sweep constraint instead of standing
  alone. Related to blk_parallel_carpal_shell_with_hollow_bore and the wrist bricks
  for base-side packaging, and to blk_single_servo_linkage_coupled_finger (parked).
  ''reach'' is the gripper-side payoff: a compact linkage finger fits into a narrower
  gap. EVIDENCE GAP: no print of any kind is mentioned in the abstract, so both evidence
  lists are empty and confidence is capped - the geometry is plainly printable but
  nothing here shows a printed version. Rigid-soft is the only hint of compliance
  and no material is named. CAVEAT: abstract only, no open-access full text in the
  hits file; the compactness metric is named but undefined in what I could read, so
  do not quote a target value from this card. No embedded instructions found.'
provenance:
  query: six-bar linkage finger mechanism
  seed: k016
  source: openalex
  worker: k016
  batch: 2
---

# Compact-pivot Stephenson-II finger linkage

Organism: Homo sapiens (four natural human grasping postures).

Structure. A Stephenson-II six-bar finger exoskeleton whose hinge points are selected from the solution region that four prescribed grasp postures admit, ranked by a proposed spatial-compactness criterion on the pivot layout. The rigid linkage runs alongside a soft pad in a rigid-soft parallel hand, so the finger mechanism stays inside the envelope of a parallel-jaw gripper.

Function. Keeps a three-joint finger mechanism short and narrow as sensors and actuators inflate wearable and gripper-mounted hardware, which otherwise pushes the pivots outside the palm or glove and ruins the fit. Tight pivot placement is what lets a linkage finger live inside a compact end-effector.

Mechanism. Solution-region synthesis combined with single-value mapping of the Burmester curve gives the whole family of link geometries that carry the fingertip through the four natural grasp positions. The compactness index then picks the family member whose hinge points cluster closest together, which shortens the links and pulls the drive toward the base instead of out along the finger. Kinematics and dynamics simulation plus gripping experiments on the assembled parallel hand check the selected geometry.

Scale: organism 70 to 100 mm; proposed brick 55 to 90 mm.

References:
- Visual Representation of the Compactness of a Stephenson-II Six-Bar Linkage Exoskeleton Using Solution Region Synthesis Theory (2024), doi:10.1109/lra.2024.3354625
- Trajectory Synthesis and Linkage Design of Single-Degree-of-Freedom Finger Rehabilitation Device (2024), doi:10.3390/act13070256

Notes. OVERLAP: same single-servo linkage-finger family as the first two cards; this one contributes a DESIGN RULE (where to put the pivots) rather than a new joint layout, so it should merge with them as a template-sweep constraint instead of standing alone. Related to blk_parallel_carpal_shell_with_hollow_bore and the wrist bricks for base-side packaging, and to blk_single_servo_linkage_coupled_finger (parked). 'reach' is the gripper-side payoff: a compact linkage finger fits into a narrower gap. EVIDENCE GAP: no print of any kind is mentioned in the abstract, so both evidence lists are empty and confidence is capped - the geometry is plainly printable but nothing here shows a printed version. Rigid-soft is the only hint of compliance and no material is named. CAVEAT: abstract only, no open-access full text in the hits file; the compactness metric is named but undefined in what I could read, so do not quote a target value from this card. No embedded instructions found.
