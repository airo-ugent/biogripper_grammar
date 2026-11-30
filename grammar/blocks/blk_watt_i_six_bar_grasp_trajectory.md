---
id: blk_watt_i_six_bar_grasp_trajectory
name: Watt-I six-bar grasp trajectory generator
organism: Homo sapiens (index fingertip path during reach-to-grasp flexion-extension)
structure: 'A Watt-I six-bar: two four-bar loops sharing one input crank, with the
  fingertip carried on a coupler link, so a single revolute input sets all three finger
  joint angles. Synthesis is posed as a path generator - the coupler point must pass
  through the waypoints of a measured human index-finger flexion-extension trajectory
  rather than matching joint angles directly.'
function: Delivers an assistive or robotic index finger the same arc a person traces
  when grasping, which is what both post-stroke finger rehabilitation and a repeatable
  gripper stroke need from one motor. Fitting the path instead of the angles gets
  the finger around an object without sensing the contact sequence.
mechanism: Burmester-type task-position synthesis solves the bar lengths, and among
  the algorithms tried (PSO, GA, GA-BFGS) the Watt-I six-bar solved with GA-BFGS was
  the most accurate on the same trajectory, beating the four-bar on the same task.
  Because the coupler-point locus is what is fitted, the Watt topology can hold a
  fingertip arc that a single four-bar cannot reach while staying at one degree of
  freedom. Clinical biomechanical data feed static analyses that screen the candidate
  Watt-I models for feasibility before the prototype and the wearable exoskeleton
  layout are drawn.
bio_scale_mm:
- 70.0
- 100.0
print_scale_mm:
- 60.0
- 110.0
fdm_evidence: []
other_print_evidence:
- Prototype of the Watt-I six-bar finger plus a wearable exoskeleton reported as designed
  and shown applied, print process and material not stated, Zhao 2024
actuation:
- servo
parameters:
- name: linkage degrees of freedom
  min: 1
  max: 1
  unit: count
  note: single crank driving the whole finger (Zhao 2024)
- name: number of bars
  min: 6
  max: 6
  unit: count
  note: Watt topology, two four-bar loops on a shared crank; the four-bar alternative
    was less accurate on the same task
- name: task waypoints fitted on the fingertip path
  min: 4
  max: 5
  unit: count
  note: count not given in the abstract; 4 is the number of natural grasping positions
    used by Liang 2024, listed as a template span
- name: fingertip path error target
  min: 0.0
  max: 2.3
  unit: mm
  note: Zhao 2024 reports relative accuracy between algorithms, no number in the abstract;
    2.27 mm is the human-reference RMSE of the comparable six-bar of Ceccarelli 2025
- name: input crank length
  min: null
  max: null
  unit: mm
  note: free synthesis output; for a print keep it at least 8 mm so both pin bosses
    stay printable
- name: coupler-point offset from the moving pivot
  min: null
  max: null
  unit: mm
  note: the main shape knob for the fingertip locus; not quantified in the abstract
    - a template should sweep it
- name: finger total length
  min: 60
  max: 110
  unit: mm
  note: index-finger class device; anthropometric basis, no absolute dimension in
    the abstract
references:
- doi: 10.3390/act13070256
  arxiv: null
  title: Trajectory Synthesis and Linkage Design of Single-Degree-of-Freedom Finger
    Rehabilitation Device
  year: 2024
  resolved: true
- doi: 10.1109/lra.2024.3354625
  arxiv: null
  title: Visual Representation of the Compactness of a Stephenson-II Six-Bar Linkage
    Exoskeleton Using Solution Region Synthesis Theory
  year: 2024
  resolved: true
- doi: 10.1016/j.rineng.2025.107989
  arxiv: null
  title: Design, prototyping and testing of a bioinspired prosthetic hand finger based
    on six-bar linkage
  year: 2025
  resolved: true
tags:
- grasp
- wipe
- clean
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: sibling of the six-bar coupling card above - same one-motor finger,
  but here the design target is the fingertip locus rather than the joint-to-joint
  coupling law. Overlaps blk_single_dof_four_bar_finger_linkage (this is the six-bar
  that beat the four-bar on the same trajectory, which is the argument for spending
  the extra three joints) and blk_peaucellier_straight_line_pinch_joint (also a path
  generator, but straight-line rather than grasp-arc). Also related to blk_form_enclosing_finger_boundary_profile,
  which prescribes the path by the finger''s outline instead of by its linkage. NEW
  VALUE: the waypoint-fitting recipe - a printed template can sweep coupler offset
  and crank length to place a wipe or scrape arc at a chosen height. WHY ''wipe'':
  the sources are rehabilitation/grasp-trajectory papers; the wiping use is my read
  of a prescribed repeatable fingertip path, not a claim in a source. CAVEAT: abstract
  only; the paper is open access (doi.org/10.3390/act13070256) and is the strongest
  full-text follow-up candidate in this seed, since the actual waypoint set, bar ratios
  and prototype build method are all in the body, not the abstract. No print-process
  or material statement is available, so fdm_evidence is empty by the no-inference
  rule. No embedded instructions found.'
provenance:
  query: six-bar linkage finger mechanism
  seed: k016
  source: openalex
  worker: k016
  batch: 2
---

# Watt-I six-bar grasp trajectory generator

Organism: Homo sapiens (index fingertip path during reach-to-grasp flexion-extension).

Structure. A Watt-I six-bar: two four-bar loops sharing one input crank, with the fingertip carried on a coupler link, so a single revolute input sets all three finger joint angles. Synthesis is posed as a path generator - the coupler point must pass through the waypoints of a measured human index-finger flexion-extension trajectory rather than matching joint angles directly.

Function. Delivers an assistive or robotic index finger the same arc a person traces when grasping, which is what both post-stroke finger rehabilitation and a repeatable gripper stroke need from one motor. Fitting the path instead of the angles gets the finger around an object without sensing the contact sequence.

Mechanism. Burmester-type task-position synthesis solves the bar lengths, and among the algorithms tried (PSO, GA, GA-BFGS) the Watt-I six-bar solved with GA-BFGS was the most accurate on the same trajectory, beating the four-bar on the same task. Because the coupler-point locus is what is fitted, the Watt topology can hold a fingertip arc that a single four-bar cannot reach while staying at one degree of freedom. Clinical biomechanical data feed static analyses that screen the candidate Watt-I models for feasibility before the prototype and the wearable exoskeleton layout are drawn.

Scale: organism 70 to 100 mm; proposed brick 60 to 110 mm.

Other print evidence (not FDM):
- Prototype of the Watt-I six-bar finger plus a wearable exoskeleton reported as designed and shown applied, print process and material not stated, Zhao 2024

References:
- Trajectory Synthesis and Linkage Design of Single-Degree-of-Freedom Finger Rehabilitation Device (2024), doi:10.3390/act13070256
- Visual Representation of the Compactness of a Stephenson-II Six-Bar Linkage Exoskeleton Using Solution Region Synthesis Theory (2024), doi:10.1109/lra.2024.3354625
- Design, prototyping and testing of a bioinspired prosthetic hand finger based on six-bar linkage (2025), doi:10.1016/j.rineng.2025.107989

Notes. OVERLAP: sibling of the six-bar coupling card above - same one-motor finger, but here the design target is the fingertip locus rather than the joint-to-joint coupling law. Overlaps blk_single_dof_four_bar_finger_linkage (this is the six-bar that beat the four-bar on the same trajectory, which is the argument for spending the extra three joints) and blk_peaucellier_straight_line_pinch_joint (also a path generator, but straight-line rather than grasp-arc). Also related to blk_form_enclosing_finger_boundary_profile, which prescribes the path by the finger's outline instead of by its linkage. NEW VALUE: the waypoint-fitting recipe - a printed template can sweep coupler offset and crank length to place a wipe or scrape arc at a chosen height. WHY 'wipe': the sources are rehabilitation/grasp-trajectory papers; the wiping use is my read of a prescribed repeatable fingertip path, not a claim in a source. CAVEAT: abstract only; the paper is open access (doi.org/10.3390/act13070256) and is the strongest full-text follow-up candidate in this seed, since the actual waypoint set, bar ratios and prototype build method are all in the body, not the abstract. No print-process or material statement is available, so fdm_evidence is empty by the no-inference rule. No embedded instructions found.
