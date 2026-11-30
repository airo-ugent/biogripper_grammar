---
id: blk_differential_growth_leaf_bending_zone
name: Differential-growth leaf bending zone
organism: Seedling petioles, hypocotyls and grass leaves (e.g. Arabidopsis thaliana)
structure: Instead of a localized joint, the organ carries an elongation zone whose
  two flanks keep different elongation rates, so curvature is spread over centimetres
  of tissue rather than one neck. A comparatively stiff epidermis and outer ground
  tissue wrap the growing core and convert the flank strain difference into whole-organ
  curvature.
function: It reorients a leaf or stem upward (hyponasty), rights an organ that has
  been pushed over, and escapes shading or mechanical disturbance. The bent shape
  is then held permanently with no further power input.
mechanism: A sustained strain difference between flanks accumulates as curvature in
  the growth zone, and because each tissue slice only strains a little, the total
  deflection can be large while local wall stress stays low. The printed analogue
  is a segment whose two sides differ in wall thickness, infill density or effective
  modulus, so the segment prefers a fixed curvature and wraps itself around a convex
  pipe or into an inside corner under the host jaw's push. Curvature bias and hinge
  localization are then two parameters of the same brick rather than two parts.
bio_scale_mm:
- 5.0
- 50.0
print_scale_mm:
- 25.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- other
parameters:
- name: preset_curvature
  min: 2
  max: 30
  unit: deg per 10 mm
  note: built-in bend rate from the flank asymmetry; proposed print range, not source-extracted
- name: segment_length
  min: 25
  max: 110
  unit: mm
  note: distributed-bend segment for a phalangeal brick
- name: flank_wall_thickness_ratio
  min: 1
  max: 3.5
  unit: ratio
  note: concave flank over convex flank
- name: infill_density_difference
  min: 0
  max: 40
  unit: '%'
  note: slicer-side way to impose the strain difference
- name: outer_skin_layers
  min: 1
  max: 4
  unit: perimeters
  note: the stiff epidermis analogue; controls how much the core can shear
- name: bend_direction
  min: 0
  max: 1
  unit: binary
  note: sign of the asymmetry, i.e. which way the segment curls
references:
- doi: 10.1105/tpc.114.133728
  arxiv: null
  title: Simultaneous Monitoring of Leaf Growth and Leaf Movement
  year: 2014
  resolved: true
- doi: 10.1186/s13007-016-0153-3
  arxiv: null
  title: 'The plant leaf movement analyzer (PALMA): a simple tool for the analysis
    of periodic cotyledon and leaf movement in Arabidopsis thaliana'
  year: 2017
  resolved: true
tags:
- wrap
- conform
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: shares ground with blk_log_spiral / taper (taper and curvature along
  a segment) and with flexure; the distinct content is that curvature is distributed
  and frozen instead of concentrated in a neck, so a template spans a curvature-gradient
  segment. Deliberately separated from the pulvinus card, which is a localized joint.
  Growth itself is not reproducible and is not claimed as actuation: only the permanent
  curvature bias is printed, then loaded by the host jaw or a tendon. EVIDENCE LIMIT:
  both references appear with empty abstract fields and no text_file, so this card
  is built on titles only and every parameter is a proposed print range rather than
  a source figure; confidence 0.6 reflects that. No print evidence in any hit.'
provenance:
  query: leaf hinge plant movement compliant
  seed: s204
  source: crossref
  worker: s204
  batch: 1
---

# Differential-growth leaf bending zone

Organism: Seedling petioles, hypocotyls and grass leaves (e.g. Arabidopsis thaliana).

Structure. Instead of a localized joint, the organ carries an elongation zone whose two flanks keep different elongation rates, so curvature is spread over centimetres of tissue rather than one neck. A comparatively stiff epidermis and outer ground tissue wrap the growing core and convert the flank strain difference into whole-organ curvature.

Function. It reorients a leaf or stem upward (hyponasty), rights an organ that has been pushed over, and escapes shading or mechanical disturbance. The bent shape is then held permanently with no further power input.

Mechanism. A sustained strain difference between flanks accumulates as curvature in the growth zone, and because each tissue slice only strains a little, the total deflection can be large while local wall stress stays low. The printed analogue is a segment whose two sides differ in wall thickness, infill density or effective modulus, so the segment prefers a fixed curvature and wraps itself around a convex pipe or into an inside corner under the host jaw's push. Curvature bias and hinge localization are then two parameters of the same brick rather than two parts.

Scale: organism 5 to 50 mm; proposed brick 25 to 110 mm.

References:
- Simultaneous Monitoring of Leaf Growth and Leaf Movement (2014), doi:10.1105/tpc.114.133728
- The plant leaf movement analyzer (PALMA): a simple tool for the analysis of periodic cotyledon and leaf movement in Arabidopsis thaliana (2017), doi:10.1186/s13007-016-0153-3

Notes. OVERLAP: shares ground with blk_log_spiral / taper (taper and curvature along a segment) and with flexure; the distinct content is that curvature is distributed and frozen instead of concentrated in a neck, so a template spans a curvature-gradient segment. Deliberately separated from the pulvinus card, which is a localized joint. Growth itself is not reproducible and is not claimed as actuation: only the permanent curvature bias is printed, then loaded by the host jaw or a tendon. EVIDENCE LIMIT: both references appear with empty abstract fields and no text_file, so this card is built on titles only and every parameter is a proposed print range rather than a source figure; confidence 0.6 reflects that. No print evidence in any hit.
