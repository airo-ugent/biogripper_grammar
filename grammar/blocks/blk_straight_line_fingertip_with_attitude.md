---
id: blk_straight_line_fingertip_with_attitude
name: Straight-line fingertip with attitude hold
organism: none (engineered straight-line linkage; the sources compare only to other
  grippers)
structure: A Peaucellier-type inversion cell reduced from eight bars to five, in series
  with two identical parallelograms stacked between the drive crank and the fingertip
  pad, with sliders at two nodes and a tension spring across them.
function: Drives a pinch pair, or a pad holding a cloth, straight in and straight
  out instead of along the arc a hinge traces, and keeps the pad face parallel to
  its partner and normal to the target through the whole stroke.
mechanism: Geometric inversion in the cell maps the crank's circular path onto a straight
  line, so the tracing vertex translates while its orientation stays fixed; the two
  serial parallelograms copy the base attitude onto the pad so nothing rotates. The
  bars stay in axial load, which holds the pressing force nearly normal and nearly
  constant on a flat tile or a concave bowl. A tension spring between the two sliding
  joints is what stops gravity drooping the sliders and spoiling the line, and the
  mode switch to enveloping is added elsewhere in the finger, not by the cell.
bio_scale_mm:
- 200.0
- 220.0
print_scale_mm:
- 50.0
- 140.0
fdm_evidence: []
other_print_evidence:
- Hoecken straight-line linkage plus double parallelogram in a two-finger hand, PLA
  (process stated only as 'PLA-based 3D printing'), Guo & Zhang 2025 (arXiv:2510.13553)
actuation:
- servo
- passive
- host_jaw
parameters:
- name: fingertip_path_deviation_mm
  min: 0.492
  max: 0.492
  unit: mm
  note: 'Hoecken-D simulation: maximum vertical deviation of the tracing point from
    the straight line; the straightness budget a printed cell must beat'
- name: mechanism_length_mm
  min: 220.0
  max: 220.0
  unit: mm
  note: the length the 0.492 mm deviation is quoted against, i.e. about 0.2% of span
- name: deviation_fraction_of_unit
  min: 0.0164
  max: 0.0164
  unit: null
  note: same deviation stated as 0.0164 of the model's unit length; implies a 30 mm
    unit, so the unit and the 220 mm figure need checking in the PDF
- name: cell_bar_count
  min: 5.0
  max: 8.0
  unit: null
  note: classical Peaucellier 8-bar down to the topology-optimized 5-bar OPL / five-component
    Semi-Peaucellier cell (both 2025 papers); SP-Diff also says 'seven-bar', so count
    the joints in the drawing
- name: parallelogram_count
  min: 2.0
  max: 2.0
  unit: null
  note: two serially connected geometrically identical parallelograms eliminate pad
    rotation
- name: pinching_span_mm
  min: 0.0
  max: 200.0
  unit: mm
  note: measured on the PLA prototype
- name: slider_retention_spring_preload_N
  min: null
  max: null
  unit: N
  note: SP-Diff runs a tension spring between links l7 and l8 specifically against
    gravity drift; value not extracted
- name: pin_bore_mm
  min: 3.0
  max: 6.0
  unit: mm
  note: proposed; printed pivot bore or M3/M4 pin - the tolerance-carrying feature
    at this scale
references:
- doi: 10.1109/icarm65671.2025.11293470
  arxiv: null
  title: 'Peaucellier Gripper: A Novel Underactuated Gripper for Linear Pinching and
    Self-adaptive Grasp with the Peaucellier Linkage'
  year: 2025
  resolved: true
- doi: 10.1109/robio66223.2025.11377904
  arxiv: '2510.13553'
  title: 'Hoecken-D Hand: A Novel Robotic Hand for Linear Parallel Pinching and Self-Adaptive
    Grasping'
  year: 2025
  resolved: true
- doi: 10.1109/case58245.2025.11163785
  arxiv: '2510.16524'
  title: Semi-Peaucellier Linkage and Differential Mechanism for Linear Pinching and
    Self-Adaptive Grasping
  year: 2025
  resolved: true
- doi: 10.1109/icarm58088.2023.10218939
  arxiv: null
  title: A Robot Gripper with Differential and Hoeckens Linkages for Straight Parallel
    Pinch and Self-Adaptive Grasp
  year: 2023
  resolved: true
- doi: 10.1109/icarm58088.2023.10218851
  arxiv: null
  title: A Straight Parallel Grasping and Self-Adaptive Gripper with Differential
    and Watt Linkages
  year: 2023
  resolved: true
tags:
- grasp
- wipe
- conform
- capture
confidence: 0.7
status: verified
restricted: false
notes: 'Direct overlap: this is the printed-evidence and measured-parameter update
  to batch-1 blk_peaucellier_straight_line_pinch_joint (verified, confidence 0.6),
  which was written from the ICARM 2025 title alone and asked for exactly the missing
  number - ''a coupon should report out-of-line error in degrees and microns over
  the stroke''. That number is here: 0.492 mm deviation over 220 mm, so a 100 mm printed
  finger should hold order 0.2 mm and the template''s real limit is pivot bore play,
  not linkage geometry. It also adds the two straightness facts batch-1 lacked: 8-bar
  to 5-bar topology (Peaucellier Gripper abstract; SP-Diff says 37.5% fewer components)
  and the gravity-drift spring on the sliders, which is a printed-brick design requirement
  batch-1 did not know. Propose merge into that card rather than a new brick; target
  brick dxl_joint, alternative joint to flexure and rolling_contact. PROVENANCE: only
  the Peaucellier Gripper record is a k012 hit and its abstract also came from the
  sibling k009 cache; Liu & Zhang and Liang et al. 2023 came from the same cache,
  so the k009 worker covers them. Watt-finger abstract is worth noting for the task
  set - its straight parallel stage ''is able to grasp things of different sizes on
  the table'', i.e. a flat cloth, before contact triggers the adaptive stage.'
provenance:
  query: underactuated linkage gripper self-adaptive
  seed: k012
  source: crossref
  worker: k012
  batch: 2
---

# Straight-line fingertip with attitude hold

Organism: none (engineered straight-line linkage; the sources compare only to other grippers).

Structure. A Peaucellier-type inversion cell reduced from eight bars to five, in series with two identical parallelograms stacked between the drive crank and the fingertip pad, with sliders at two nodes and a tension spring across them.

Function. Drives a pinch pair, or a pad holding a cloth, straight in and straight out instead of along the arc a hinge traces, and keeps the pad face parallel to its partner and normal to the target through the whole stroke.

Mechanism. Geometric inversion in the cell maps the crank's circular path onto a straight line, so the tracing vertex translates while its orientation stays fixed; the two serial parallelograms copy the base attitude onto the pad so nothing rotates. The bars stay in axial load, which holds the pressing force nearly normal and nearly constant on a flat tile or a concave bowl. A tension spring between the two sliding joints is what stops gravity drooping the sliders and spoiling the line, and the mode switch to enveloping is added elsewhere in the finger, not by the cell.

Scale: organism 200 to 220 mm; proposed brick 50 to 140 mm.

Other print evidence (not FDM):
- Hoecken straight-line linkage plus double parallelogram in a two-finger hand, PLA (process stated only as 'PLA-based 3D printing'), Guo & Zhang 2025 (arXiv:2510.13553)

References:
- Peaucellier Gripper: A Novel Underactuated Gripper for Linear Pinching and Self-adaptive Grasp with the Peaucellier Linkage (2025), doi:10.1109/icarm65671.2025.11293470
- Hoecken-D Hand: A Novel Robotic Hand for Linear Parallel Pinching and Self-Adaptive Grasping (2025), doi:10.1109/robio66223.2025.11377904
- Semi-Peaucellier Linkage and Differential Mechanism for Linear Pinching and Self-Adaptive Grasping (2025), doi:10.1109/case58245.2025.11163785
- A Robot Gripper with Differential and Hoeckens Linkages for Straight Parallel Pinch and Self-Adaptive Grasp (2023), doi:10.1109/icarm58088.2023.10218939
- A Straight Parallel Grasping and Self-Adaptive Gripper with Differential and Watt Linkages (2023), doi:10.1109/icarm58088.2023.10218851

Notes. Direct overlap: this is the printed-evidence and measured-parameter update to batch-1 blk_peaucellier_straight_line_pinch_joint (verified, confidence 0.6), which was written from the ICARM 2025 title alone and asked for exactly the missing number - 'a coupon should report out-of-line error in degrees and microns over the stroke'. That number is here: 0.492 mm deviation over 220 mm, so a 100 mm printed finger should hold order 0.2 mm and the template's real limit is pivot bore play, not linkage geometry. It also adds the two straightness facts batch-1 lacked: 8-bar to 5-bar topology (Peaucellier Gripper abstract; SP-Diff says 37.5% fewer components) and the gravity-drift spring on the sliders, which is a printed-brick design requirement batch-1 did not know. Propose merge into that card rather than a new brick; target brick dxl_joint, alternative joint to flexure and rolling_contact. PROVENANCE: only the Peaucellier Gripper record is a k012 hit and its abstract also came from the sibling k009 cache; Liu & Zhang and Liang et al. 2023 came from the same cache, so the k009 worker covers them. Watt-finger abstract is worth noting for the task set - its straight parallel stage 'is able to grasp things of different sizes on the table', i.e. a flat cloth, before contact triggers the adaptive stage.
