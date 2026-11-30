---
id: blk_dual_mode_graded_stiffness_pinch_tip
name: Dual-mode graded-stiffness pinch tip
organism: Homo sapiens (thumb-versus-finger pinch cited as the grasping primitive);
  the source builds a robot and is not an anatomy study
structure: A compact two-finger pinch gripper printed as one part from two materials
  whose local ratio is set voxel by voxel, so the body is soft where it deforms and
  hard where it carries load. Each tip can pinch by spreading apart (abduction) or
  closing together (adduction).
function: Pinch reaches small, dense objects that an enveloping grasp cannot get to,
  and the two modes let the same tip work from either side of a target in a confined
  space without damaging it.
mechanism: Density-based topology optimization searches the trade-off between required
  deformation and gripping force, and the printing strategy realises the result as
  a graded mix of a soft and a hard ink. The compliant regions conform while the stiff
  backbone reacts the load, and the tip can be mounted on a hyper-redundant arm that
  first navigates a narrow space and then fetches small objects from it. An array
  of the same tips grasps dense objects in a single process.
bio_scale_mm:
- 12.0
- 25.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Multimaterial pinch gripper built with a customized voxel 3-D printing strategy
  that controls the local mixing ratio of soft and hard inks (no filament process
  stated), Chen et al. 2025
actuation:
- other
parameters:
- name: constituent materials
  min: 2
  max: 2
  unit: count
  note: optimised design 'mainly contains two materials'
- name: pinch deformation modes
  min: 2
  max: 2
  unit: count
  note: abduction and adduction from one body
- name: local soft-to-hard mixing ratio
  min: null
  max: null
  unit: '%'
  note: the print control variable; values not reported in the abstract
- name: tip working envelope
  min: null
  max: null
  unit: mm
  note: described as compact for confined spaces; no dimension given
- name: payload or gripping force
  min: null
  max: null
  unit: N
  note: reported only as beating the single-material design
- name: array spacing for collective grasp
  min: null
  max: null
  unit: mm
  note: '''an array of the designed grippers'' in one process; no count or pitch'
references:
- doi: 10.1109/tmech.2024.3422485
  arxiv: null
  title: Multimaterial Soft Gripper Design With Dual-Mode Pinches for Grasping in
    Confined Spaces
  year: 2025
  resolved: true
tags:
- grasp
- conform
- reach
- capture
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: blk_human_fingertip_pulp_pad_for_pinch, blk_soft_fingertip_pulp_thin_sheet_pinch
  and blk_thumb_index_snap_pinch_for_limp_sheets hold the pinch biology and soft-pad
  compliance; what is new is the graded two-material body, the same tip pinching in
  abduction and adduction, and the voxel-print evidence. Framed as a printed robot
  build rather than a human-hand anatomy card, per the batch-2 brief''s steer. FDM
  translation is a dual-nozzle TPU95A plus PETG layup with soft-inside, hard-outside
  intent, which is a real but unproven stand-in for continuous ink mixing - hence
  0.55. Abstract only: no full text, no dimensions, forces or print settings, so most
  parameters are null placeholders that a template could later fill. bio_scale_mm
  is the width of a human fingertip pad, not a measurement from this source.'
provenance:
  query: gripper confined space narrow clearance printed
  seed: c011
  source: s2
  worker: c011
  batch: 2
---

# Dual-mode graded-stiffness pinch tip

Organism: Homo sapiens (thumb-versus-finger pinch cited as the grasping primitive); the source builds a robot and is not an anatomy study.

Structure. A compact two-finger pinch gripper printed as one part from two materials whose local ratio is set voxel by voxel, so the body is soft where it deforms and hard where it carries load. Each tip can pinch by spreading apart (abduction) or closing together (adduction).

Function. Pinch reaches small, dense objects that an enveloping grasp cannot get to, and the two modes let the same tip work from either side of a target in a confined space without damaging it.

Mechanism. Density-based topology optimization searches the trade-off between required deformation and gripping force, and the printing strategy realises the result as a graded mix of a soft and a hard ink. The compliant regions conform while the stiff backbone reacts the load, and the tip can be mounted on a hyper-redundant arm that first navigates a narrow space and then fetches small objects from it. An array of the same tips grasps dense objects in a single process.

Scale: organism 12 to 25 mm; proposed brick 20 to 60 mm.

Other print evidence (not FDM):
- Multimaterial pinch gripper built with a customized voxel 3-D printing strategy that controls the local mixing ratio of soft and hard inks (no filament process stated), Chen et al. 2025

References:
- Multimaterial Soft Gripper Design With Dual-Mode Pinches for Grasping in Confined Spaces (2025), doi:10.1109/tmech.2024.3422485

Notes. Overlap: blk_human_fingertip_pulp_pad_for_pinch, blk_soft_fingertip_pulp_thin_sheet_pinch and blk_thumb_index_snap_pinch_for_limp_sheets hold the pinch biology and soft-pad compliance; what is new is the graded two-material body, the same tip pinching in abduction and adduction, and the voxel-print evidence. Framed as a printed robot build rather than a human-hand anatomy card, per the batch-2 brief's steer. FDM translation is a dual-nozzle TPU95A plus PETG layup with soft-inside, hard-outside intent, which is a real but unproven stand-in for continuous ink mixing - hence 0.55. Abstract only: no full text, no dimensions, forces or print settings, so most parameters are null placeholders that a template could later fill. bio_scale_mm is the width of a human fingertip pad, not a measurement from this source.
