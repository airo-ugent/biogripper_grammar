---
id: blk_hoecken_straight_line_pinch_finger
name: Hoecken straight-line pinch finger
organism: None surveyed (engineered linkage finger; the sources claim no biological
  analogue)
structure: 'Each finger is a modified Hoecken chain in which the first rocker is replaced
  by two differential links held closed by a tension spring against a mechanical stopper,
  with a proximal and a distal phalanx behind it. Two parallelograms copy the base
  attitude onto the fingertip: a ''virtual'' one through the closed differential pair,
  and a physical four-bar loop (Hoecken link 2, parallel link 1, parallel link 3,
  parallel link 4) that drives the distal phalanx.'
function: It closes its fingertips along an almost horizontal line at constant height,
  so the hand can pinch a thin or flat object lying on a surface without first lifting
  it. When one fingertip is blocked by a taller or irregular object, the same finger
  automatically reorients into a wrapping posture and supplies vertical support.
mechanism: Rotary input through the Hoecken chain maps to near-straight fingertip
  travel - the simulation gives a peak vertical deviation of 0.0164 of the design
  unit, printed as about 0.492 mm on a 220 mm reference length. While nothing is touched
  the spring-closed differential pair acts as one rigid link and the double parallelogram
  keeps the fingertips parallel. On contact the Hoecken output link stalls, so further
  input rotation opens the differential pair against the spring past the stopper;
  that angle change is transmitted through the parallelogram and rotates the distal
  phalanx inward into an enveloping grasp, with no sensor and no second actuator.
bio_scale_mm:
- 200.0
- 220.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence:
- Full-scale two-finger Hoecken-D hand with palm, PLA-based 3D printing, Guo & Zhang
  2025
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: parallel pinch span (fingertip to fingertip)
  min: 0
  max: 200
  unit: mm
  note: measured on the PLA prototype
- name: fingertip path straightness deviation
  min: 0.492
  max: 3.6
  unit: mm
  note: source prints '0.0164 units (about 0.492 mm on the length of 220 mm)'; 0.0164
    x 220 = 3.6 mm, so the bracket spans both readings of the unit length (implied
    unit ~30 mm)
- name: linkage reference length
  min: 220
  max: 220
  unit: mm
  note: the only absolute length that survived extraction
- name: flat sheet thickness grasped
  min: 0.5
  max: 2
  unit: mm
  note: pure parallel pinching mostly failed here from alignment; the wrap mode recovered
    it
- name: box width grasped
  min: 40
  max: 110
  unit: mm
  note: parallel-pinching range
- name: cylinder diameter wrapped
  min: 60
  max: 100
  unit: mm
  note: bottles 50-80 mm; mid-stroke enveloping succeeded 60-100 mm, above that the
    opening span ran out
- name: differential torsion-spring stiffness and preload
  min: null
  max: null
  unit: N*mm/rad
  note: named in Table II and set 'to avoid premature mode switching'; the numeric
    value did not survive the HTML-to-text extraction (only row labels remain)
- name: linear actuators per hand
  min: 1
  max: 2
  unit: count
  note: one linear actuator can drive both fingers; the prototype used one per finger
    for compactness
- name: fingers per palm
  min: 2
  max: 2
  unit: count
  note: symmetrical pair on a common palm
references:
- doi: 10.1109/robio66223.2025.11377904
  arxiv: '2510.13553'
  title: 'Hoecken-D Hand: A Novel Robotic Hand for Linear Parallel Pinching and Self-Adaptive
    Grasping'
  year: 2025
  resolved: true
- doi: 10.1109/icarm58088.2023.10218939
  arxiv: null
  title: A Robot Gripper with Differential and Hoeckens Linkages for Straight Parallel
    Pinch and Self-Adaptive Grasp
  year: 2023
  resolved: true
tags:
- grasp
- wrap
- conform
- wipe
confidence: 0.78
status: parked
restricted: false
notes: 'OVERLAP: strongest near-duplicate of blk_single_dof_four_bar_finger_linkage
  (the batch-1 start point named in brief gap 2) and it competes with blk_peaucellier_straight_line_pinch_joint
  for the same ''straight-line fingertip'' role - the curator should merge the straight-line
  family (this card + cards 2 and 4 below) into one template with a linkage-family
  parameter. It adds what those bricks lack: a PLA-built full-scale finger, the quantified
  straightness deviation, the 0-200 mm span, and the object-size bands that the mode
  switch actually bought. The spring-stopper pair also overlaps blk_lockable_differential_pose_hold,
  blk_differential_two_joint_finger_drive and blk_one_way_tendon_clutch_isometric_hold
  - here the differential is a mode switch, not a pose lock. SCALES: no organism exists,
  so bio_scale_mm records the source''s own machine sizes (200 mm span, 220 mm reference
  length) rather than a body part; print_scale_mm 60-150 mm is my proposal - scale
  the 220 mm prototype down to a cobot finger that fits the 5-150 mm brick window
  and an RQ85/DG2F-class palm, keeping link ratios constant so the straight-line locus
  is unchanged by scale (the spring threshold is NOT scale-invariant and must be retuned,
  or the metal tension spring replaced by a printed TPU leaf). EVIDENCE: the source
  says ''PLA-based 3D printing'' without naming FDM explicitly; PLA is a filament
  so it is recorded under fdm_evidence, flagged here. No servo model named (class
  gap 1 asks for one) - only ''motor'' and ''linear actuator''. Joint type: all revolute
  pins plus one slider-crank pair; no flexure hinges. The percentage success rates
  in the experiments paragraph were lost in extraction (the numerals are missing from
  the fetched text). The intro also names Chebyshev, Hart+parallelogram (fully passive
  finger) and rack-crank-slider straight-line fingers as alternatives, but those are
  citations only, so they are not listed as references here. Possible duplicate arrival:
  seed f03 in this same batch queries ''Hoeckens linkages scooping''.'
provenance:
  query: self-adaptive linkage finger parallel grasp servo
  seed: k009
  source: s2
  worker: k009
  batch: 2
---

# Hoecken straight-line pinch finger

Organism: None surveyed (engineered linkage finger; the sources claim no biological analogue).

Structure. Each finger is a modified Hoecken chain in which the first rocker is replaced by two differential links held closed by a tension spring against a mechanical stopper, with a proximal and a distal phalanx behind it. Two parallelograms copy the base attitude onto the fingertip: a 'virtual' one through the closed differential pair, and a physical four-bar loop (Hoecken link 2, parallel link 1, parallel link 3, parallel link 4) that drives the distal phalanx.

Function. It closes its fingertips along an almost horizontal line at constant height, so the hand can pinch a thin or flat object lying on a surface without first lifting it. When one fingertip is blocked by a taller or irregular object, the same finger automatically reorients into a wrapping posture and supplies vertical support.

Mechanism. Rotary input through the Hoecken chain maps to near-straight fingertip travel - the simulation gives a peak vertical deviation of 0.0164 of the design unit, printed as about 0.492 mm on a 220 mm reference length. While nothing is touched the spring-closed differential pair acts as one rigid link and the double parallelogram keeps the fingertips parallel. On contact the Hoecken output link stalls, so further input rotation opens the differential pair against the spring past the stopper; that angle change is transmitted through the parallelogram and rotates the distal phalanx inward into an enveloping grasp, with no sensor and no second actuator.

Scale: organism 200 to 220 mm; proposed brick 60 to 150 mm.

FDM evidence:
- Full-scale two-finger Hoecken-D hand with palm, PLA-based 3D printing, Guo & Zhang 2025

References:
- Hoecken-D Hand: A Novel Robotic Hand for Linear Parallel Pinching and Self-Adaptive Grasping (2025), doi:10.1109/robio66223.2025.11377904
- A Robot Gripper with Differential and Hoeckens Linkages for Straight Parallel Pinch and Self-Adaptive Grasp (2023), doi:10.1109/icarm58088.2023.10218939

Notes. OVERLAP: strongest near-duplicate of blk_single_dof_four_bar_finger_linkage (the batch-1 start point named in brief gap 2) and it competes with blk_peaucellier_straight_line_pinch_joint for the same 'straight-line fingertip' role - the curator should merge the straight-line family (this card + cards 2 and 4 below) into one template with a linkage-family parameter. It adds what those bricks lack: a PLA-built full-scale finger, the quantified straightness deviation, the 0-200 mm span, and the object-size bands that the mode switch actually bought. The spring-stopper pair also overlaps blk_lockable_differential_pose_hold, blk_differential_two_joint_finger_drive and blk_one_way_tendon_clutch_isometric_hold - here the differential is a mode switch, not a pose lock. SCALES: no organism exists, so bio_scale_mm records the source's own machine sizes (200 mm span, 220 mm reference length) rather than a body part; print_scale_mm 60-150 mm is my proposal - scale the 220 mm prototype down to a cobot finger that fits the 5-150 mm brick window and an RQ85/DG2F-class palm, keeping link ratios constant so the straight-line locus is unchanged by scale (the spring threshold is NOT scale-invariant and must be retuned, or the metal tension spring replaced by a printed TPU leaf). EVIDENCE: the source says 'PLA-based 3D printing' without naming FDM explicitly; PLA is a filament so it is recorded under fdm_evidence, flagged here. No servo model named (class gap 1 asks for one) - only 'motor' and 'linear actuator'. Joint type: all revolute pins plus one slider-crank pair; no flexure hinges. The percentage success rates in the experiments paragraph were lost in extraction (the numerals are missing from the fetched text). The intro also names Chebyshev, Hart+parallelogram (fully passive finger) and rack-crank-slider straight-line fingers as alternatives, but those are citations only, so they are not listed as references here. Possible duplicate arrival: seed f03 in this same batch queries 'Hoeckens linkages scooping'.
