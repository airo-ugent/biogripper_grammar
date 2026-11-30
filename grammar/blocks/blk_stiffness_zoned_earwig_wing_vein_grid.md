---
id: blk_stiffness_zoned_earwig_wing_vein_grid
name: Stiffness-zoned earwig wing vein grid
organism: Dermaptera (earwigs) - hindwing veins and material; Deiters, Kowalczyk &
  Seidl 2016 (the abstract does not name a species)
structure: 'One membranous wing parted into two structurally different areas: a flight
  zone whose veins trend differently and run stiffer, and a folding zone whose veins
  and more flexible material lie along the crease lines, with a concave flexion line
  at the boundary. Microscopy also locates the areas that take the greatest stress
  in flight.'
function: 'The wing has to carry aerodynamic load without collapsing and still collapse
  flat under the forewings, and it has no internal muscles to arbitrate, so the material
  layout does both jobs at once: stiff where lift is applied, free to hinge where
  the fold must happen.'
mechanism: 'Stiff and flexible material are stored in different regions, giving each
  region its own vein trend and stiffness, so the panel bends on the compliant zone
  and transmits load on the stiff zone. The boundary flexion line is itself load-actuated:
  static and unfolded it blocks one folding line, and under flight load it extends
  and blocks a second critical folding line, so aerodynamic force picks which creases
  are alive. A printed analogue is a single sheet whose ridges follow the vein trend
  - dense, tall, load-aligned over the contact face, sparse and thin along designed
  fold lines - so pressing during a wipe braces the panel while the fold lines stay
  free.'
bio_scale_mm:
- 5.0
- 15.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: vein/ridge trend in stiff zone vs fold zone
  min: 0
  max: 90
  unit: deg
  note: proposed; the paper's finding is that the two areas differ in vein trend,
    it does not give angles
- name: ridge spacing
  min: 1.0
  max: 6.0
  unit: mm
  note: proposed; printable as 1-3 perimeter lines
- name: ridge height ratio, stiff zone to fold zone
  min: 1.5
  max: 4.0
  unit: ratio
  note: proposed way to emulate 'different stiffness of the wing veins' in one filament
- name: stiff-zone area fraction of the panel
  min: 0.3
  max: 0.7
  unit: fraction
  note: proposed; the abstract reports two areas, not their ratio
- name: membrane thickness between ridges
  min: 0.4
  max: 1.6
  unit: mm
  note: proposed; near FDM minimum wall in TPU/PETG
- name: flexion-line curvature (concave)
  min: null
  max: null
  unit: 1/m
  note: not reported in the abstract; the quantity that makes the crease brake load-triggered
references:
- doi: 10.1242/bio.016527
  arxiv: null
  title: Simultaneous optimisation of earwig hindwings for flight and folding
  year: 2016
  resolved: true
tags:
- conform
- stiffen
- wipe
- scrape
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: the load-actuated crease brake in this paper is almost certainly
  the same mechanism already promoted as blk_load_blocked_concave_flexion_line (organism
  ''Forficula auricularia (European earwig) hindwing''), and the vein hinge aspect
  touches blk_resilin_biased_one_way_vein_hinge. I did NOT re-card the flexion-line
  lock as its own brick; this card carries the separate finding that the wing is split
  into two zones with different vein trend and stiffness, and it brings the DOI into
  the library (bricks.json stores no references at all, so the curator may want to
  attach this DOI to the existing flexion-line brick instead of promoting a new one).
  EVIDENCE: microscopy, material mapping and high-speed video only - nothing printed,
  so both evidence lists empty and this card has no FDM proof. bio_scale_mm [5,15]
  inferred from earwig hindwing size (abstract reports none); print_scale_mm my proposal
  for a finger-length skin. Doubt: single-material zoning approximates a genuine modulus
  gradient poorly, so confidence is the lowest of the three; a two-extruder or graded-infill
  print would be the real test.'
provenance:
  query: earwig wing folding
  seed: b006
  source: crossref
  worker: b006
  batch: 3
---

# Stiffness-zoned earwig wing vein grid

Organism: Dermaptera (earwigs) - hindwing veins and material; Deiters, Kowalczyk & Seidl 2016 (the abstract does not name a species).

Structure. One membranous wing parted into two structurally different areas: a flight zone whose veins trend differently and run stiffer, and a folding zone whose veins and more flexible material lie along the crease lines, with a concave flexion line at the boundary. Microscopy also locates the areas that take the greatest stress in flight.

Function. The wing has to carry aerodynamic load without collapsing and still collapse flat under the forewings, and it has no internal muscles to arbitrate, so the material layout does both jobs at once: stiff where lift is applied, free to hinge where the fold must happen.

Mechanism. Stiff and flexible material are stored in different regions, giving each region its own vein trend and stiffness, so the panel bends on the compliant zone and transmits load on the stiff zone. The boundary flexion line is itself load-actuated: static and unfolded it blocks one folding line, and under flight load it extends and blocks a second critical folding line, so aerodynamic force picks which creases are alive. A printed analogue is a single sheet whose ridges follow the vein trend - dense, tall, load-aligned over the contact face, sparse and thin along designed fold lines - so pressing during a wipe braces the panel while the fold lines stay free.

Scale: organism 5 to 15 mm; proposed brick 40 to 90 mm.

References:
- Simultaneous optimisation of earwig hindwings for flight and folding (2016), doi:10.1242/bio.016527

Notes. OVERLAP: the load-actuated crease brake in this paper is almost certainly the same mechanism already promoted as blk_load_blocked_concave_flexion_line (organism 'Forficula auricularia (European earwig) hindwing'), and the vein hinge aspect touches blk_resilin_biased_one_way_vein_hinge. I did NOT re-card the flexion-line lock as its own brick; this card carries the separate finding that the wing is split into two zones with different vein trend and stiffness, and it brings the DOI into the library (bricks.json stores no references at all, so the curator may want to attach this DOI to the existing flexion-line brick instead of promoting a new one). EVIDENCE: microscopy, material mapping and high-speed video only - nothing printed, so both evidence lists empty and this card has no FDM proof. bio_scale_mm [5,15] inferred from earwig hindwing size (abstract reports none); print_scale_mm my proposal for a finger-length skin. Doubt: single-material zoning approximates a genuine modulus gradient poorly, so confidence is the lowest of the three; a two-extruder or graded-infill print would be the real test.
