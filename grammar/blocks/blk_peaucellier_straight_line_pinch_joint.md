---
id: blk_peaucellier_straight_line_pinch_joint
name: Peaucellier straight-line pinch joint
organism: none surveyed (engineered straight-line linkage)
structure: A Peaucellier-Lipkin cell, a rhombus of four equal bars hung from two longer
  grounding beams, driven by one servo crank, with the fingertip pad on the tracing
  vertex.
function: Drives a pinch pair or a wiping pad straight in and straight out, normal
  to the target, instead of along the arc a hinge joint traces.
mechanism: Geometric inversion in the cell maps the circular crank path onto an exact
  straight line, so the tip translates while its orientation stays fixed. Over that
  stroke the bars remain in axial load, which holds the pressing force nearly normal
  and nearly constant on a flat or gently curved surface. One servo therefore gives
  a guided linear pinch with no prismatic slide to print.
bio_scale_mm:
- 40.0
- 120.0
print_scale_mm:
- 45.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- host_jaw
parameters:
- name: rhombus_side_mm
  min: 20.0
  max: 45.0
  unit: mm
  note: proposed; the four equal bars of the inversion cell
- name: ground_beam_mm
  min: 40.0
  max: 90.0
  unit: mm
  note: proposed; the two beams to the fixed pivot, must stay longer than the rhombus
    side for the line to be exact
- name: stroke_mm
  min: 10.0
  max: 30.0
  unit: mm
  note: proposed; usable linear travel of the tracing vertex, largest where the line
    is flattest
- name: link_thickness_mm
  min: 3.0
  max: 6.0
  unit: mm
  note: proposed; PETG or PLA axial-loaded links
- name: pin_bore_mm
  min: 3.0
  max: 6.0
  unit: mm
  note: proposed; printed pivot bore
references:
- doi: 10.1109/icarm65671.2025.11293470
  arxiv: null
  title: 'Peaucellier Gripper: A Novel Underactuated Gripper for Linear Pinching and
    Self-adaptive Grasp with the Peaucellier Linkage'
  year: 2025
  resolved: true
tags:
- grasp
- wipe
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Only the ICARM 2025 title was available (no abstract, no full text in this
  seed), so the cell layout and the linear-pinch-plus-self-adaptive-grasp claim are
  read off the title and the textbook geometry of the linkage, not from measured data.
  Overlaps: it is an alternative joint for dxl_joint and competes with brick flexure
  for the same mounting slot; as a rigid cell it adds a behaviour neither has, namely
  orientation-preserving linear approach, which is what keeps a held cloth pad normal
  on a flat tile (S1) and what pinches a thin flat sheet (M1). Residual risk for a
  print: printed pivot backlash and rhombus side error break the exactness of the
  line, so a coupon should report out-of-line error in degrees and microns over the
  stroke before this is promoted. bio_scale_mm and print_scale_mm are both proposed
  envelope sizes for a gripper-scale cell, not source numbers. No source printed this
  mechanism, so both evidence lists are empty. No embedded instruction found.'
provenance:
  query: servo driven underactuated gripper linkage
  seed: s165
  source: crossref
  worker: s165
  batch: 1
---

# Peaucellier straight-line pinch joint

Organism: none surveyed (engineered straight-line linkage).

Structure. A Peaucellier-Lipkin cell, a rhombus of four equal bars hung from two longer grounding beams, driven by one servo crank, with the fingertip pad on the tracing vertex.

Function. Drives a pinch pair or a wiping pad straight in and straight out, normal to the target, instead of along the arc a hinge joint traces.

Mechanism. Geometric inversion in the cell maps the circular crank path onto an exact straight line, so the tip translates while its orientation stays fixed. Over that stroke the bars remain in axial load, which holds the pressing force nearly normal and nearly constant on a flat or gently curved surface. One servo therefore gives a guided linear pinch with no prismatic slide to print.

Scale: organism 40 to 120 mm; proposed brick 45 to 110 mm.

References:
- Peaucellier Gripper: A Novel Underactuated Gripper for Linear Pinching and Self-adaptive Grasp with the Peaucellier Linkage (2025), doi:10.1109/icarm65671.2025.11293470

Notes. Only the ICARM 2025 title was available (no abstract, no full text in this seed), so the cell layout and the linear-pinch-plus-self-adaptive-grasp claim are read off the title and the textbook geometry of the linkage, not from measured data. Overlaps: it is an alternative joint for dxl_joint and competes with brick flexure for the same mounting slot; as a rigid cell it adds a behaviour neither has, namely orientation-preserving linear approach, which is what keeps a held cloth pad normal on a flat tile (S1) and what pinches a thin flat sheet (M1). Residual risk for a print: printed pivot backlash and rhombus side error break the exactness of the line, so a coupon should report out-of-line error in degrees and microns over the stroke before this is promoted. bio_scale_mm and print_scale_mm are both proposed envelope sizes for a gripper-scale cell, not source numbers. No source printed this mechanism, so both evidence lists are empty. No embedded instruction found.
