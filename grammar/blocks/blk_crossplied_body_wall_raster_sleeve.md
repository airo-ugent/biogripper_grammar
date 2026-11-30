---
id: blk_crossplied_body_wall_raster_sleeve
name: Crossplied body-wall raster sleeve
organism: Oligochaeta hydrostat body wall (Lumbricus terrestris) and Mammalia dermis;
  abstracted crossed-fibre tunic
structure: A worm body wall and the dermis of mammalian skin are both stacks of fibre
  plies laid at crossed angles over a soft matrix, closed on the outside by a continuous
  cuticle or epidermal sheet that behaves like a shell. A printed sleeve copies that
  layout directly as alternating raster plies plus perimeter contours.
function: The crossed plies let the wall stretch, bend and twist a long way without
  splitting while still transmitting pressure and muscle loads that shorten or stiffen
  the segment.
mechanism: 'Stepping each layer by 90 degrees, or by plus/minus 45 degrees, ties every
  raster to the ply beneath it, so a load applied across the local fibre direction
  cannot open the part along its own lines: alternating 0-90 and 45-135 schedules
  reached 11.06-12.44 MPa at 809-896 percent elongation with essentially the same
  stiffness in both. A unidirectional 90-degree raster with no shells lost about a
  third of its strength to intra-layer line separation, and the same orientation recovered
  parity (15.17 MPa, above the 0-degree part at 14.48 MPa) once two contour lines
  anchored the raster ends. Raster angle changed almost nothing below roughly 100
  percent strain, and stress relaxation under a 70 percent hold for 6 h was set by
  the presence of outlines rather than by the ply schedule - so the ply schedule buys
  damage tolerance and direction, not stiffness.'
bio_scale_mm:
- 5.0
- 25.0
print_scale_mm:
- 30.0
- 120.0
fdm_evidence:
- Alternating and unidirectional raster ISO 37 Type 2 and DIN 53504 S3A tensile bars
  plus 60 x 60 x 2 mm plates, polyether TPU Filaflex 70A, Bruere 2023
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: alternating ply pair
  min: 0
  max: 135
  unit: deg
  note: 0-90 and 45-135 both worked and behaved alike (Bruere 2023)
- name: unidirectional raster angle to load
  min: 0
  max: 90
  unit: deg
  note: 90 deg without contour lines cost 33.8-34.4 percent of strength; with two
    lines the penalty vanished (Bruere 2023)
- name: contour lines
  min: 2
  max: 2
  unit: '-'
  note: the single most decisive setting for a soft sleeve; more outlines are reported
    elsewhere to keep improving tensile strength (cited inside Bruere 2023, not read)
- name: layer thickness
  min: 0.2
  max: 0.38
  unit: mm
  note: first layer 0.15-0.30 mm, then 0.1-0.2 mm (Bruere 2023)
- name: print speed
  min: 10
  max: 15
  unit: mm/s
  note: slow speeds needed to stop soft-filament buckling and under-extrusion; the
    Bowden feed still cost 11 percent strength scatter (Bruere 2023)
- name: extrusion flow
  min: 106
  max: 110
  unit: '%'
  note: 110 percent on the first layer, 106 percent after (Bruere 2023)
- name: infill
  min: 100
  max: 100
  unit: '%'
  note: all coupons solid; porosity as a stiffness knob is untested here
- name: secant modulus at 50 percent strain
  min: 3.77
  max: 4.69
  unit: MPa
  note: nearly angle-independent, so sleeve stiffness must come from geometry, not
    raster angle (Bruere 2023)
references:
- doi: 10.1007/s40964-023-00418-7
  arxiv: null
  title: The influence of printing parameters on the mechanical properties of 3D printed
    TPU-based elastomers
  year: 2023
  resolved: true
- doi: 10.29137/ijerad.1855607
  arxiv: null
  title: Effect of Extruder Type, Shore Hardness, and Infill Ratio on the Mechanical
    Properties of FDM Manufactured TPU Parts
  year: 2026
  resolved: true
- doi: 10.1108/rpj-07-2022-0221
  arxiv: null
  title: Investigation on the mechanical performance of mono-material vs multi-material
    interface geometries using fused filament fabrication
  year: 2023
  resolved: true
tags:
- conform
- wrap
- grasp
- stiffen
confidence: 0.85
status: verified
restricted: false
notes: Overlaps blk_dermal_collagen_ply_laminae (bricks.json:1372), blk_crossed_helical_fibre_wrap_magic_angle,
  blk_crossed_oblique_bands_of_octopus_arm, blk_elephant_trunk_cross_hatched_muscle
  and blk_interlacing_lattice_with_viscoelastic_infll (id blk_interlacing_lattice_with_viscoelastic).
  Those carry the biology; this card contributes the only quantitative printed evidence
  in this batch for what a cross-ply actually does to a soft FFF part, plus the counter-intuitive
  result that a perimeter shell, not the ply angle, carries the load. 'tendon' actuation
  is my proposal; the sources are materials-only. bio_scale_mm 5-25 mm is a worm segment
  as an unsourced estimate; print_scale_mm 30-120 mm is a finger sleeve sized to a
  cobot finger, not taken from a printed build in the paper. Bruere's material was
  70A, softer than the 95A the library defaults to - the ranking of settings should
  transfer, the absolute stress (9.75-15.17 MPa) will not.
provenance:
  query: TPU 95A mechanical properties fused filament fabrication
  seed: t024
  source: openalex
  worker: t024
  batch: 2
---

# Crossplied body-wall raster sleeve

Organism: Oligochaeta hydrostat body wall (Lumbricus terrestris) and Mammalia dermis; abstracted crossed-fibre tunic.

Structure. A worm body wall and the dermis of mammalian skin are both stacks of fibre plies laid at crossed angles over a soft matrix, closed on the outside by a continuous cuticle or epidermal sheet that behaves like a shell. A printed sleeve copies that layout directly as alternating raster plies plus perimeter contours.

Function. The crossed plies let the wall stretch, bend and twist a long way without splitting while still transmitting pressure and muscle loads that shorten or stiffen the segment.

Mechanism. Stepping each layer by 90 degrees, or by plus/minus 45 degrees, ties every raster to the ply beneath it, so a load applied across the local fibre direction cannot open the part along its own lines: alternating 0-90 and 45-135 schedules reached 11.06-12.44 MPa at 809-896 percent elongation with essentially the same stiffness in both. A unidirectional 90-degree raster with no shells lost about a third of its strength to intra-layer line separation, and the same orientation recovered parity (15.17 MPa, above the 0-degree part at 14.48 MPa) once two contour lines anchored the raster ends. Raster angle changed almost nothing below roughly 100 percent strain, and stress relaxation under a 70 percent hold for 6 h was set by the presence of outlines rather than by the ply schedule - so the ply schedule buys damage tolerance and direction, not stiffness.

Scale: organism 5 to 25 mm; proposed brick 30 to 120 mm.

FDM evidence:
- Alternating and unidirectional raster ISO 37 Type 2 and DIN 53504 S3A tensile bars plus 60 x 60 x 2 mm plates, polyether TPU Filaflex 70A, Bruere 2023

References:
- The influence of printing parameters on the mechanical properties of 3D printed TPU-based elastomers (2023), doi:10.1007/s40964-023-00418-7
- Effect of Extruder Type, Shore Hardness, and Infill Ratio on the Mechanical Properties of FDM Manufactured TPU Parts (2026), doi:10.29137/ijerad.1855607
- Investigation on the mechanical performance of mono-material vs multi-material interface geometries using fused filament fabrication (2023), doi:10.1108/rpj-07-2022-0221

Notes. Overlaps blk_dermal_collagen_ply_laminae (bricks.json:1372), blk_crossed_helical_fibre_wrap_magic_angle, blk_crossed_oblique_bands_of_octopus_arm, blk_elephant_trunk_cross_hatched_muscle and blk_interlacing_lattice_with_viscoelastic_infll (id blk_interlacing_lattice_with_viscoelastic). Those carry the biology; this card contributes the only quantitative printed evidence in this batch for what a cross-ply actually does to a soft FFF part, plus the counter-intuitive result that a perimeter shell, not the ply angle, carries the load. 'tendon' actuation is my proposal; the sources are materials-only. bio_scale_mm 5-25 mm is a worm segment as an unsourced estimate; print_scale_mm 30-120 mm is a finger sleeve sized to a cobot finger, not taken from a printed build in the paper. Bruere's material was 70A, softer than the 95A the library defaults to - the ranking of settings should transfer, the absolute stress (9.75-15.17 MPa) will not.
