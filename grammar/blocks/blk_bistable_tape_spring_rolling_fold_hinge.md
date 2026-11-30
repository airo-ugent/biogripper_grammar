---
id: blk_bistable_tape_spring_rolling_fold_hinge
name: Bistable tape-spring rolling fold hinge
organism: none; bistable composite tape-spring (CTS) hinge specimen, straight and
  coiled stable states
structure: A narrow antisymmetrically laminated composite strip that is cylindrical
  and straight in one stable state and rolled into a coil in the other, with no separate
  hinge parts. Folding stays inside a knuckle of two transverse fold lines linked
  by longitudinal folds near the strip edges.
function: Holds either shape with zero power and changes state as a fast snap, so
  it flies as a roll-out boom and solar-array hinge and is proposed as a hinge-safety
  assembly replacing lock-link connections at lower weight, complexity and maintenance.
mechanism: Loading the straight strip flattens its cross-section to a limit point,
  then a fold nucleates and rolls along the strip at near-constant moment while elastic
  energy concentrates in the knuckle. Release the load and the fold unrolls, snapping
  the strip back, so transitions are threshold-triggered rather than position-programmed.
  Centreline strain peaks at the middle of the fold and shows a second shoulder-like
  local peak, the guide to how far a strip may be confined before it is damaged during
  or after folding.
bio_scale_mm:
- 40.0
- 120.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: strip_width_mm
  min: 10
  max: 60
  unit: mm
  note: proposed; width carries the fold line
- name: strip_thickness_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: proposed printed PETG/PLA value
- name: coiled_radius_mm
  min: 8
  max: 40
  unit: mm
  note: radius of the second stable state; proposed
- name: curvature_to_thickness_ratio
  min: 20
  max: 120
  unit: dimensionless
  note: decides whether the strip is bistable at all; proposed, not reported
- name: ply_angle_deg
  min: 40
  max: 65
  unit: deg
  note: antisymmetric laminate, angle not given; printed analogue is opposite diagonal
    perimeter rasters on the two faces
- name: fold_centre_peak_strain
  min: null
  max: null
  unit: '%'
  note: central maximum plus shoulder-like secondary peak; no magnitudes in the accessible
    text
- name: cycle_life
  min: 1
  max: 4000
  unit: fold cycles
  note: upper bound from the companion steel tape test, which lost only 1.8% of force
references:
- doi: 10.1016/j.ijsolstr.2021.111221
  arxiv: null
  title: Folded strains of a bistable composite tape-spring
  year: 2021
  resolved: true
tags:
- lock
- stiffen
- reach
confidence: 0.65
status: verified
restricted: false
notes: 'Only the repository abstract was available: embedded strain gauges rolled
  through at constant fold angle, maximum strain at the fold centre, new shoulder-like
  local peak, FE comparison, warning against over-confining the laminate. It reports
  no force, no time and no dimension, so every value above except cycle_life is my
  proposal and bio_scale_mm [40,120] is the proposed specimen size, not a source measurement
  (organism none). NO FDM EVIDENCE: CTS specimens are cured laminate and no print
  process is stated, so both evidence lists are empty. Confidence 0.65 covers the
  simplest printed form, a 40-120 mm PETG/PLA ribbon with a few tenths of a mm rest
  curvature and two stable states; the transferable finding is the fold-centre strain
  peak, since layer delamination at the knuckle is the printed failure mode. Overlap:
  same snap family as tip_bistable but a fold that translates along a strip with full
  hinge rotation instead of a two-state lobe; hinge role overlaps flexure and wrist_cross_flexure,
  except it uses membrane curvature rather than a thin neck; wrist_waterbomb is the
  panel analogue of its constant-moment plateau; return_strip for a snapping antagonist.
  None of the four excluded snap mechanisms is restated. Fetched files open with a
  harness banner reading DATA, not instructions; no instructions inside the paper
  text.'
provenance:
  query: tape spring bistable gripper
  seed: s008
  source: s2
  worker: s008
  batch: 4
---

# Bistable tape-spring rolling fold hinge

Organism: none; bistable composite tape-spring (CTS) hinge specimen, straight and coiled stable states.

Structure. A narrow antisymmetrically laminated composite strip that is cylindrical and straight in one stable state and rolled into a coil in the other, with no separate hinge parts. Folding stays inside a knuckle of two transverse fold lines linked by longitudinal folds near the strip edges.

Function. Holds either shape with zero power and changes state as a fast snap, so it flies as a roll-out boom and solar-array hinge and is proposed as a hinge-safety assembly replacing lock-link connections at lower weight, complexity and maintenance.

Mechanism. Loading the straight strip flattens its cross-section to a limit point, then a fold nucleates and rolls along the strip at near-constant moment while elastic energy concentrates in the knuckle. Release the load and the fold unrolls, snapping the strip back, so transitions are threshold-triggered rather than position-programmed. Centreline strain peaks at the middle of the fold and shows a second shoulder-like local peak, the guide to how far a strip may be confined before it is damaged during or after folding.

Scale: organism 40 to 120 mm; proposed brick 40 to 120 mm.

References:
- Folded strains of a bistable composite tape-spring (2021), doi:10.1016/j.ijsolstr.2021.111221

Notes. Only the repository abstract was available: embedded strain gauges rolled through at constant fold angle, maximum strain at the fold centre, new shoulder-like local peak, FE comparison, warning against over-confining the laminate. It reports no force, no time and no dimension, so every value above except cycle_life is my proposal and bio_scale_mm [40,120] is the proposed specimen size, not a source measurement (organism none). NO FDM EVIDENCE: CTS specimens are cured laminate and no print process is stated, so both evidence lists are empty. Confidence 0.65 covers the simplest printed form, a 40-120 mm PETG/PLA ribbon with a few tenths of a mm rest curvature and two stable states; the transferable finding is the fold-centre strain peak, since layer delamination at the knuckle is the printed failure mode. Overlap: same snap family as tip_bistable but a fold that translates along a strip with full hinge rotation instead of a two-state lobe; hinge role overlaps flexure and wrist_cross_flexure, except it uses membrane curvature rather than a thin neck; wrist_waterbomb is the panel analogue of its constant-moment plateau; return_strip for a snapping antagonist. None of the four excluded snap mechanisms is restated. Fetched files open with a harness banner reading DATA, not instructions; no instructions inside the paper text.
