---
id: blk_offset_hoeckens_straight_line_finger
name: Offset Hoeckens straight-line finger linkage
organism: none surveyed (engineered offset Hoeckens four-bar; the behaviour it copies
  is a fingertip descending normal to a table)
structure: A planar four-bar of the Hoeckens family - short input crank, long coupler,
  output rocker, ground bar - carrying the fingertip on a coupler point, with an end-chute
  limit stopping the rocker and a pre-tightened torsion spring on a 4 mm steel shaft
  holding the rest pose. The distal phalanx hangs off its output link, and the whole
  cell sits coaxially with a parallelogram behind it.
function: 'Brings the fingertip down and back up along a near-vertical straight line
  instead of the arc a hinge traces, so a pad presses normal to a flat or gently curved
  surface and can slip under a thin object without shoving it away. The vertical travel
  is also the compliance: one linear input accommodates objects of different heights.'
mechanism: As the crank rotates the coupler point traces an approximate straight line;
  in simulation point D deviated at most 0.0164 of the linkage unit length from vertical
  over the working stroke. Loads pass through the bars in axial tension and compression,
  so the pressing force stays near-normal along the stroke rather than tilting with
  an arc. The printed hand's measured vertical lifting height was 87 mm inside a 0-122
  mm linear grasping range.
bio_scale_mm:
- 40.0
- 130.0
print_scale_mm:
- 50.0
- 120.0
fdm_evidence:
- Hockens-A Hand finger parts including the Hoeckens crank and rocker, PLA printed
  on a Bamboo Lab A1 or P1S filament printer, Guo Wang Zhang 2025
other_print_evidence: []
actuation:
- other
- passive
- servo
parameters:
- name: straight_line_deviation
  min: 0.0
  max: 0.0164
  unit: fraction of unit length
  note: simulated maximum deviation of coupler point D from a vertical line over the
    working stroke
- name: output_rocker_length_DG
  min: 40.0
  max: 60.0
  unit: mm
  note: 'fine adjuster: -0.62 deg/mm below 60 mm, i.e. 6.2 deg gain per 10 mm cut;
    the optimum pair sits in a Table I row that did not survive extraction'
- name: input_crank_length_AG
  min: 30.0
  max: 60.0
  unit: mm
  note: 'coarse adjuster: +0.3174 deg/mm, 9.5 deg growth per 30 mm; the scanned window
    and resolution are stated but their numbers were lost'
- name: pivot_shaft_diameter
  min: 4.0
  max: 4.0
  unit: mm
  note: the one shaft the source names, carrying the pre-tightened torsion spring
- name: vertical_stroke
  min: 0.0
  max: 87.0
  unit: mm
  note: measured vertical lifting height of the printed prototype
- name: grasp_span
  min: 0.0
  max: 122.0
  unit: mm
  note: measured linear grasping range of the printed PLA prototype
- name: distal_phalange_length
  min: 55.0
  max: 55.0
  unit: mm
  note: segment carried by the linkage in the printed hand
- name: tip_workspace_area
  min: 153.95
  max: 153.95
  unit: mm^2
  note: area enclosed by the 55 mm tip path, computed by the source with the shoelace
    formula
references:
- doi: null
  arxiv: '2510.13535'
  title: A Novel Robot Hand with Hoeckens Linkages and Soft Phalanges for Scooping
    and Self-Adaptive Grasping in Environmental Constraints
  year: 2025
  resolved: true
tags:
- grasp
- wipe
- conform
- capture
confidence: 0.8
status: parked
restricted: false
notes: 'Overlap: same job as blk_peaucellier_straight_line_pinch_joint (orientation-preserving
  straight-line approach) but a four-bar only, with no eight-bar inversion cell, and
  this card adds what that one lacked, namely an explicit PLA filament-printed prototype
  plus measured stroke numbers. Also overlaps brick tip_nail_scoop: batch 1 already
  mined this paper once as blk_human_fingertip_scoop_under_wedge, which bundled the
  whole sequence; this card splits out just the straight-line cell as its own brick.
  Competes with brick flexure and dxl_joint for the same finger slot. print_scale_mm
  [50,120] mm is taken from the source''s own printed geometry (55 mm phalanx, 122
  mm span, 87 mm lift), not guessed; bio_scale_mm [40,130] is a proposed cell envelope
  built from the stated rocker range (DG below 60 mm) plus the 55 mm phalanx, since
  there is no organism. Residual risk for a print: printed pivot backlash and bar-length
  error destroy the approximate line, so a coupon should report out-of-line drift
  in mm over the stroke before promotion. The linkage ratio set, Table I rod lengths
  and the optimum AG/DG pair were lost in HTML-to-text extraction, and single linear
  actuator is never given a kind, hence actuation other. No embedded instruction in
  the fetched text.'
provenance:
  query: Hoeckens linkages scooping
  seed: f03
  source: arxiv
  worker: f03
  batch: 2
---

# Offset Hoeckens straight-line finger linkage

Organism: none surveyed (engineered offset Hoeckens four-bar; the behaviour it copies is a fingertip descending normal to a table).

Structure. A planar four-bar of the Hoeckens family - short input crank, long coupler, output rocker, ground bar - carrying the fingertip on a coupler point, with an end-chute limit stopping the rocker and a pre-tightened torsion spring on a 4 mm steel shaft holding the rest pose. The distal phalanx hangs off its output link, and the whole cell sits coaxially with a parallelogram behind it.

Function. Brings the fingertip down and back up along a near-vertical straight line instead of the arc a hinge traces, so a pad presses normal to a flat or gently curved surface and can slip under a thin object without shoving it away. The vertical travel is also the compliance: one linear input accommodates objects of different heights.

Mechanism. As the crank rotates the coupler point traces an approximate straight line; in simulation point D deviated at most 0.0164 of the linkage unit length from vertical over the working stroke. Loads pass through the bars in axial tension and compression, so the pressing force stays near-normal along the stroke rather than tilting with an arc. The printed hand's measured vertical lifting height was 87 mm inside a 0-122 mm linear grasping range.

Scale: organism 40 to 130 mm; proposed brick 50 to 120 mm.

FDM evidence:
- Hockens-A Hand finger parts including the Hoeckens crank and rocker, PLA printed on a Bamboo Lab A1 or P1S filament printer, Guo Wang Zhang 2025

References:
- A Novel Robot Hand with Hoeckens Linkages and Soft Phalanges for Scooping and Self-Adaptive Grasping in Environmental Constraints (2025), arXiv:2510.13535

Notes. Overlap: same job as blk_peaucellier_straight_line_pinch_joint (orientation-preserving straight-line approach) but a four-bar only, with no eight-bar inversion cell, and this card adds what that one lacked, namely an explicit PLA filament-printed prototype plus measured stroke numbers. Also overlaps brick tip_nail_scoop: batch 1 already mined this paper once as blk_human_fingertip_scoop_under_wedge, which bundled the whole sequence; this card splits out just the straight-line cell as its own brick. Competes with brick flexure and dxl_joint for the same finger slot. print_scale_mm [50,120] mm is taken from the source's own printed geometry (55 mm phalanx, 122 mm span, 87 mm lift), not guessed; bio_scale_mm [40,130] is a proposed cell envelope built from the stated rocker range (DG below 60 mm) plus the 55 mm phalanx, since there is no organism. Residual risk for a print: printed pivot backlash and bar-length error destroy the approximate line, so a coupon should report out-of-line drift in mm over the stroke before promotion. The linkage ratio set, Table I rod lengths and the optimum AG/DG pair were lost in HTML-to-text extraction, and single linear actuator is never given a kind, hence actuation other. No embedded instruction in the fetched text.
