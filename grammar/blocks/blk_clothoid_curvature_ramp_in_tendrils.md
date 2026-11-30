---
id: blk_clothoid_curvature_ramp_in_tendrils
name: Clothoid curvature ramp in tendrils
organism: Passiflora caerulea (blue passion flower) tendril; climbing-plant filamentous
  organs generally
structure: 'A coiled single filament whose curvature is not constant along its own
  length: it ramps smoothly from nearly straight to tightly coiled and keeps changing
  sign or plane at the self-crossing. Fan et al. describe this with a 3D piece-wise
  clothoid, a chain of Euler-spiral pieces whose curvature varies linearly with arc
  length, fitted to reconstructed tendrils with R2 > 0.99.'
function: It lets one unjointed organ grip supports of very different radii, and tighten
  progressively rather than snap to a single radius, so the anchor stays loaded as
  the plant grows.
mechanism: Because curvature is a continuous function of position, bending moment
  differs station by station; a smooth ramp avoids the moment discontinuities and
  kinks that a piece-wise constant-curvature chain produces at its joints. The whole
  shape is then carried by two fields per piece - the curvature slope and the orientation
  of the bending plane - which is exactly what a printed strip can encode through
  a thickness taper or an infill gradient. Rotating the ramp out of the original plane
  between pieces reproduces the out-of-plane, self-crossing coil seen when a tendril
  is stimulated mid-length.
bio_scale_mm:
- 20.0
- 150.0
print_scale_mm:
- 60.0
- 160.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: curvature slope d(kappa)/ds
  min: 0.0
  max: 0.002
  unit: mm^-2
  note: 'my proposal, not in source: 0.001 mm^-2 tightens radius from ~200 mm to ~50
    mm over 150 mm of length'
- name: local coil radius along the ramp
  min: 3
  max: 60
  unit: mm
  note: printed proposal for supports 6-120 mm across; the source reports coil radii
    only through the fitted shapes
- name: bending-plane rotation between pieces
  min: 0
  max: 180
  unit: deg
  note: 0 deg gives planar curl, a large rotation at one joint gives the S3 out-of-plane
    self-crossing
- name: clothoid piece length
  min: 5
  max: 30
  unit: mm
  note: my proposal; 3-6 pieces per printed finger
- name: strip thickness taper
  min: 1
  max: 5
  unit: mm
  note: 'FDM lever for the ramp: for a fixed maximum bending strain, kappa scales
    as 1/thickness'
- name: filament aspect ratio
  min: 100
  max: 200
  unit: :1
  note: length to diameter, as reported for tendrils
- name: reconstruction fit
  min: 0.99
  max: 0.99
  unit: R2
  note: accuracy the source claims for this shape family, i.e. the family is adequate
    to describe a tendril grasp
references:
- doi: null
  arxiv: '2511.11639'
  title: Image-based Morphological Characterization of Filamentous Biological Structures
    with Non-constant Curvature Shape Feature
  year: 2025
  resolved: true
tags:
- wrap
- conform
- reach
- grasp
confidence: 0.7
status: verified
restricted: false
notes: 'Geometry card rather than an actuation card. Overlaps the log-spiral family
  blk_log_spiral, blk_tapered_backbone_curling_to_log_spiral and blk_graded_taper_probe_curling_to_log_spiral,
  and is worth keeping alongside them because it is a different one-parameter family:
  curvature linear in arc length (clothoid) versus radius exponential in angle (log
  spiral), which gives a template generator a second ramp law and an explicit plane-rotation
  degree of freedom for out-of-plane wrap. High confidence because the deliverable
  is a printed curved strip, not a growing organ - a thickness or infill ramp in TPU/PETG
  realizes the shape passively and a tendon loads it. Source is a vision/method paper,
  so no curvature values are reported; every ramp value above is my proposal and the
  source only justifies the shape family and the R2 fit. No FDM or any other print
  in the source.'
provenance:
  query: tendril robot
  seed: b022
  source: arxiv
  worker: b022
  batch: 3
---

# Clothoid curvature ramp in tendrils

Organism: Passiflora caerulea (blue passion flower) tendril; climbing-plant filamentous organs generally.

Structure. A coiled single filament whose curvature is not constant along its own length: it ramps smoothly from nearly straight to tightly coiled and keeps changing sign or plane at the self-crossing. Fan et al. describe this with a 3D piece-wise clothoid, a chain of Euler-spiral pieces whose curvature varies linearly with arc length, fitted to reconstructed tendrils with R2 > 0.99.

Function. It lets one unjointed organ grip supports of very different radii, and tighten progressively rather than snap to a single radius, so the anchor stays loaded as the plant grows.

Mechanism. Because curvature is a continuous function of position, bending moment differs station by station; a smooth ramp avoids the moment discontinuities and kinks that a piece-wise constant-curvature chain produces at its joints. The whole shape is then carried by two fields per piece - the curvature slope and the orientation of the bending plane - which is exactly what a printed strip can encode through a thickness taper or an infill gradient. Rotating the ramp out of the original plane between pieces reproduces the out-of-plane, self-crossing coil seen when a tendril is stimulated mid-length.

Scale: organism 20 to 150 mm; proposed brick 60 to 160 mm.

References:
- Image-based Morphological Characterization of Filamentous Biological Structures with Non-constant Curvature Shape Feature (2025), arXiv:2511.11639

Notes. Geometry card rather than an actuation card. Overlaps the log-spiral family blk_log_spiral, blk_tapered_backbone_curling_to_log_spiral and blk_graded_taper_probe_curling_to_log_spiral, and is worth keeping alongside them because it is a different one-parameter family: curvature linear in arc length (clothoid) versus radius exponential in angle (log spiral), which gives a template generator a second ramp law and an explicit plane-rotation degree of freedom for out-of-plane wrap. High confidence because the deliverable is a printed curved strip, not a growing organ - a thickness or infill ramp in TPU/PETG realizes the shape passively and a tendon loads it. Source is a vision/method paper, so no curvature values are reported; every ramp value above is my proposal and the source only justifies the shape family and the R2 fit. No FDM or any other print in the source.
