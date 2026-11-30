---
id: blk_cable_lifted_magnetic_chain_bending
name: Cable-lifted magnetic chain bending sheet
organism: None in source (NdFeB sphere-elastomer magneto-elastica composite); the
  gait analogy is caterpillar (Lepidoptera) two-anchor inching
structure: A printed TPU planar body holding a fixed chain of 10 mm NdFeB spheres
  at 14 mm centre-to-centre spacing, plus four groups of movable spheres that ride
  in printed frame tracks above and below the sheet's neutral plane (5.5 mm moment
  arm). Servo-driven cables on a 15 mm winch radius lift the movable spheres inside
  those tracks.
function: Arching and flattening on demand lets the unit act as an inching body, and
  the same embedded spheres hold it against curved ferromagnetic surfaces so it crawls
  upside-down without any suction or peeling gait; reported inverted speeds are 2.17
  mm/s on a ceiling and 3.40 mm/s on a freeform ferromagnetic surface. Units dock
  into linear, parallel and triangular patterns and a damaged unit is swapped rather
  than the whole body.
mechanism: Attraction between neighbouring spheres (3.29 N at the 4 mm surface gap)
  puts the lower face in axial compression and the upper face in tension, giving a
  0.187 N-m bending moment that curls the flat printed sheet to a measured 95 mm radius.
  Lifting a sphere above the neutral plane grows the centre distance as sqrt(d0^2
  + h^2) and the dipole force falls off as d^-4, so a 10 mm lift drops the resultant
  moment to 0.116 N-m and the unit flattens and extends 15 mm (162 mm at 20 deg of
  motor rotation, 170 mm at 35 deg). Releasing the cable lets magnetic attraction
  pull the spheres back down through their tracks and the unit recovers its curved
  state passively; 0.0216 N-m per sphere and 0.087 N-m for four fit inside a 0.16
  N-m servo.
bio_scale_mm:
- 95.0
- 170.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence: []
other_print_evidence:
- MERE actuator cell printed as a TPU elastomer planar body with embedded NdFeB spheres,
  inlay method not detailed; the source says only 'a 3D printing method' and never
  names FDM or filament, Hu 2025
actuation:
- tendon
- servo
- passive
parameters:
- name: magnet sphere diameter
  min: 10
  max: 10
  unit: mm
  note: single reported size; remanence 1.1 T, moment 0.459 A.m2
- name: sphere centre-to-centre spacing
  min: 14
  max: 14
  unit: mm
  note: surface-to-surface gap 4 mm; sets the 3.29 N attraction
- name: vertical lift of movable sphere
  min: 0
  max: 10
  unit: mm
  note: track travel; force decays as d^-4 with this height
- name: moment arm to neutral plane
  min: 5.5
  max: 5.5
  unit: mm
  note: governs sheet thickness and the bending moment
- name: curved-state radius
  min: 95
  max: 95
  unit: mm
  note: measured arc of the self-curved flat sheet
- name: unit elongation
  min: 0
  max: 15
  unit: mm
  note: 162 mm at 20 deg and 170 mm at 35 deg of servo rotation
- name: winch radius
  min: 15
  max: 15
  unit: mm
  note: converts motor angle to lift height
- name: servo torque
  min: 0.087
  max: 0.16
  unit: N.m
  note: 0.087 N.m computed for four spheres, 0.16 N.m supplied at 5 V
references:
- doi: 10.3390/mi16080855
  arxiv: null
  title: A Soft Reconfigurable Inverted Climbing Robot Based on Magneto-Elastica-Reinforced
    Elastomer
  year: 2025
  resolved: true
tags:
- conform
- adhere
- lock
confidence: 0.55
status: verified
restricted: false
notes: 'Off the assigned class on purpose: this hit set contains no FDM-printed bristle,
  hook or scraper evidence at all, and this source never names its printing process,
  so the print evidence sits in other_print_evidence rather than fdm_evidence. No
  organism dimension is reported, so bio_scale_mm is the printed unit''s own reported
  geometry (95 mm curved radius to 170 mm extended length), not a biological measurement;
  print_scale_mm shortens the cell to a finger segment and keeps the sphere count
  at two or three chain pairs, accepting that halving sphere diameter and spacing
  cuts the pairwise attraction to about a quarter. Overlap: adjacent to blk_pretensioned_tension_only_spine_chain
  (an attraction chain setting body shape) and blk_sliding_spine_carrier_on_printed_spring
  (a carrier sliding in printed tracks); the difference is that the carrier here is
  a magnet that does the work, so the printed track must also react 3.29 N pulls and
  survive repeated magnet impact - I would print the tracks thicker than the sheet
  and post-insert the spheres. Best use is a cleaning tool that must hold on steel
  or tile backing with no vacuum lines. Its own introduction names ''spiny grippers''
  as the competing inverted-climbing route (their ref [33]) - a lead worth a dedicated
  microspine seed, but no id or DOI reaches me here. Only Sections 1 to 3.1 were available
  (the text file is capped at 20,000 characters), so the fabrication section and all
  figures are unread.'
provenance:
  query: 3D printed microspine array climbing robot
  seed: p012
  source: s2
  worker: p012
  batch: 3
---

# Cable-lifted magnetic chain bending sheet

Organism: None in source (NdFeB sphere-elastomer magneto-elastica composite); the gait analogy is caterpillar (Lepidoptera) two-anchor inching.

Structure. A printed TPU planar body holding a fixed chain of 10 mm NdFeB spheres at 14 mm centre-to-centre spacing, plus four groups of movable spheres that ride in printed frame tracks above and below the sheet's neutral plane (5.5 mm moment arm). Servo-driven cables on a 15 mm winch radius lift the movable spheres inside those tracks.

Function. Arching and flattening on demand lets the unit act as an inching body, and the same embedded spheres hold it against curved ferromagnetic surfaces so it crawls upside-down without any suction or peeling gait; reported inverted speeds are 2.17 mm/s on a ceiling and 3.40 mm/s on a freeform ferromagnetic surface. Units dock into linear, parallel and triangular patterns and a damaged unit is swapped rather than the whole body.

Mechanism. Attraction between neighbouring spheres (3.29 N at the 4 mm surface gap) puts the lower face in axial compression and the upper face in tension, giving a 0.187 N-m bending moment that curls the flat printed sheet to a measured 95 mm radius. Lifting a sphere above the neutral plane grows the centre distance as sqrt(d0^2 + h^2) and the dipole force falls off as d^-4, so a 10 mm lift drops the resultant moment to 0.116 N-m and the unit flattens and extends 15 mm (162 mm at 20 deg of motor rotation, 170 mm at 35 deg). Releasing the cable lets magnetic attraction pull the spheres back down through their tracks and the unit recovers its curved state passively; 0.0216 N-m per sphere and 0.087 N-m for four fit inside a 0.16 N-m servo.

Scale: organism 95 to 170 mm; proposed brick 60 to 120 mm.

Other print evidence (not FDM):
- MERE actuator cell printed as a TPU elastomer planar body with embedded NdFeB spheres, inlay method not detailed; the source says only 'a 3D printing method' and never names FDM or filament, Hu 2025

References:
- A Soft Reconfigurable Inverted Climbing Robot Based on Magneto-Elastica-Reinforced Elastomer (2025), doi:10.3390/mi16080855

Notes. Off the assigned class on purpose: this hit set contains no FDM-printed bristle, hook or scraper evidence at all, and this source never names its printing process, so the print evidence sits in other_print_evidence rather than fdm_evidence. No organism dimension is reported, so bio_scale_mm is the printed unit's own reported geometry (95 mm curved radius to 170 mm extended length), not a biological measurement; print_scale_mm shortens the cell to a finger segment and keeps the sphere count at two or three chain pairs, accepting that halving sphere diameter and spacing cuts the pairwise attraction to about a quarter. Overlap: adjacent to blk_pretensioned_tension_only_spine_chain (an attraction chain setting body shape) and blk_sliding_spine_carrier_on_printed_spring (a carrier sliding in printed tracks); the difference is that the carrier here is a magnet that does the work, so the printed track must also react 3.29 N pulls and survive repeated magnet impact - I would print the tracks thicker than the sheet and post-insert the spheres. Best use is a cleaning tool that must hold on steel or tile backing with no vacuum lines. Its own introduction names 'spiny grippers' as the competing inverted-climbing route (their ref [33]) - a lead worth a dedicated microspine seed, but no id or DOI reaches me here. Only Sections 1 to 3.1 were available (the text file is capped at 20,000 characters), so the fabrication section and all figures are unread.
