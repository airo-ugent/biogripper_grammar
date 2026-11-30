---
id: blk_concrete_scraping_radula_rasp_ribbon
name: Concrete-scraping radula rasp ribbon
organism: Euhadra peliomphala (land snail), radula (rasping tongue) on its odontophore
  ribbon
structure: A tongue-like ribbon of regularly aligned conical projections, each tooth
  a curved cone with a defined rake face and about 60 deg inclusive tip angle, set
  26-40 um apart across a working width under 1 mm, and renewed continuously from
  a posterior radula sac as the worn front is digested away. The ribbon rides over
  a curved odontophore, so its working line is an arc with a radius below 1 mm, not
  a flat plane.
function: Scrapes hard concrete so the snail can ingest calcium carbonate for shell
  maintenance, making this a mineral-on-mineral rasp rather than a biofilm rake. Worn
  teeth stay sharp and pointed because old teeth are replaced by new short, rounded
  ones from the radula sac.
mechanism: 'Each tooth works as an oblique wedge: a large rake angle with a large
  back face cuts with low force, while a small rake angle with a small back face raises
  stress and wears faster. Cutting force per tooth stays in the tens of microneutons
  only because the load is shared over 444 to 648 active teeth, and multi-objective
  optimisation over stress and cutting force reproduces the real tooth shape. The
  ribbon is driven reciprocally at 1.4-3.1 mm/s while the animal feeds forward at
  0.1 mm/s.'
bio_scale_mm:
- 0.8
- 1.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
parameters:
- name: rake_angle_deg
  min: 10
  max: 69.7
  unit: deg
  note: the real radula value is 22 deg; large rake angle with large back face minimises
    cutting force, small rake angle minimises stress, and the animal sits between
    them
- name: tooth_inclusive_angle_deg
  min: 28.1
  max: 68.8
  unit: deg
  note: tooth angle 1 and tooth angle 2 measured on the real radula; 2 alpha = 60
    deg in the force model
- name: tooth_height_um
  min: 15
  max: 69.7
  unit: um
  note: real radula 35 um; use 1-4 mm at print scale (about x100)
- name: tooth_gap_um
  min: 26
  max: 40
  unit: um
  note: spacing between adjacent radular projections, from microscope measurement
- name: grinding_radius_mm
  min: 0.152
  max: 0.655
  unit: mm
  note: D/2, the radius of curvature of the working rasp; the argument for printing
    the rasp curved, not flat
- name: cutting_depth_mm
  min: 0.514
  max: 1.22
  unit: mm
  note: cutting depth from eating traces; treat as stroke engagement of the whole
    ribbon, not one tooth
- name: radula_speed_mm_s
  min: 1.43
  max: 3.12
  unit: mm/s
  note: reciprocating ribbon speed; feeding speed 0.1 mm/s, grinding width 0.8-1.0
    mm, effective tooth number 444-648
- name: friction_coefficient
  min: 0.2
  max: 0.2
  unit: '-'
  note: mu = 0.2, taken equal to wood on wood because the radula works wet with mucus,
    the same case for wetting a printed TPU rasp face
references:
- doi: 10.1038/s41598-018-36397-x
  arxiv: null
  title: Design factors for determining the radula shape of Euhadra Peliomphala
  year: 2019
  resolved: true
tags:
- scrape
- clean
- conform
- lock
confidence: 0.65
status: verified
restricted: false
notes: 'Full text read. MEASURED VALUES with units: tooth gap 26.0-40.0 um; grinding
  radius D/2 0.152-0.655 mm; cutting depth 0.514-1.220 mm; radula moving speed 1.43-3.12
  mm/s; feeding speed 0.1 mm/s; grinding width (mouth width) 0.8-1.0 mm; effective
  tooth number 648 (specimen A) and 444 (specimen B); tangential grinding force 1.03e-2
  to 2.87e-2 N; vertical grinding force 5.52e-3 to 1.087e-2 N; per-tooth tangential
  cutting force 2.10e-5 to 6.47e-5 N; per-tooth vertical cutting force 0.851e-5 to
  2.18e-5 N; whole-rasp vertical force 1.33 N estimated vs 1.06 N by FEA; tangential
  3.31 N estimated vs 5.81 N full-radula FEA vs 3.27 N cone FEA; coefficient of friction
  0.2; optimised radula shape rake angle 22 deg, tooth angle 1 = 50 deg, tooth angle
  2 = 60 deg, tooth height 35 um, conic round parameters 0.6 and 0.4. OPTIMISATION:
  the two-objective stress plus cutting-force solution was closest to the real radula
  (normalised distance 0.329); across the four objectives the all-objective run cut
  cutting force by 36.3%, stress by 84.2%, abrasion by 56.6% and volume by 7.31%,
  so stress dominated the shape. Radula material: calcium carbonate, chitin and protein,
  with a lamellar microstructure. The grinding energy ratio Cp (N per mm2) is defined
  in an appendix that fell outside the fetched text. NO PRINT OF ANY KIND (microscope
  CAD plus FEA), so both evidence lists are empty. PRINT SCALE 40 by 80 mm: chosen
  so a printed tooth 2-4 mm tall stands to the brick in the same ratio as the 35 um
  tooth stands to the 0.8-1.0 mm wide snail rasp, keeping the whole rasp proportional;
  the authors themselves point at designing a scraping mechanism such as a lathe.
  Brick idea: a curved (radius 8-20 mm) reciprocated PETG or TPU rasp strip with an
  advancing replaceable band, copying the radula-sac renewal. OVERLAP: pad_bristle
  (toothed array) and tip_nail_scoop (hard scraping edge on a soft backing); it differs
  from both by giving a measured cutting-force versus stress trade-off and a working
  radius of curvature.'
provenance:
  query: radula inspired robot
  seed: c016
  source: openalex
  worker: c016
  batch: 4
---

# Concrete-scraping radula rasp ribbon

Organism: Euhadra peliomphala (land snail), radula (rasping tongue) on its odontophore ribbon.

Structure. A tongue-like ribbon of regularly aligned conical projections, each tooth a curved cone with a defined rake face and about 60 deg inclusive tip angle, set 26-40 um apart across a working width under 1 mm, and renewed continuously from a posterior radula sac as the worn front is digested away. The ribbon rides over a curved odontophore, so its working line is an arc with a radius below 1 mm, not a flat plane.

Function. Scrapes hard concrete so the snail can ingest calcium carbonate for shell maintenance, making this a mineral-on-mineral rasp rather than a biofilm rake. Worn teeth stay sharp and pointed because old teeth are replaced by new short, rounded ones from the radula sac.

Mechanism. Each tooth works as an oblique wedge: a large rake angle with a large back face cuts with low force, while a small rake angle with a small back face raises stress and wears faster. Cutting force per tooth stays in the tens of microneutons only because the load is shared over 444 to 648 active teeth, and multi-objective optimisation over stress and cutting force reproduces the real tooth shape. The ribbon is driven reciprocally at 1.4-3.1 mm/s while the animal feeds forward at 0.1 mm/s.

Scale: organism 0.8 to 1 mm; proposed brick 40 to 80 mm.

References:
- Design factors for determining the radula shape of Euhadra Peliomphala (2019), doi:10.1038/s41598-018-36397-x

Notes. Full text read. MEASURED VALUES with units: tooth gap 26.0-40.0 um; grinding radius D/2 0.152-0.655 mm; cutting depth 0.514-1.220 mm; radula moving speed 1.43-3.12 mm/s; feeding speed 0.1 mm/s; grinding width (mouth width) 0.8-1.0 mm; effective tooth number 648 (specimen A) and 444 (specimen B); tangential grinding force 1.03e-2 to 2.87e-2 N; vertical grinding force 5.52e-3 to 1.087e-2 N; per-tooth tangential cutting force 2.10e-5 to 6.47e-5 N; per-tooth vertical cutting force 0.851e-5 to 2.18e-5 N; whole-rasp vertical force 1.33 N estimated vs 1.06 N by FEA; tangential 3.31 N estimated vs 5.81 N full-radula FEA vs 3.27 N cone FEA; coefficient of friction 0.2; optimised radula shape rake angle 22 deg, tooth angle 1 = 50 deg, tooth angle 2 = 60 deg, tooth height 35 um, conic round parameters 0.6 and 0.4. OPTIMISATION: the two-objective stress plus cutting-force solution was closest to the real radula (normalised distance 0.329); across the four objectives the all-objective run cut cutting force by 36.3%, stress by 84.2%, abrasion by 56.6% and volume by 7.31%, so stress dominated the shape. Radula material: calcium carbonate, chitin and protein, with a lamellar microstructure. The grinding energy ratio Cp (N per mm2) is defined in an appendix that fell outside the fetched text. NO PRINT OF ANY KIND (microscope CAD plus FEA), so both evidence lists are empty. PRINT SCALE 40 by 80 mm: chosen so a printed tooth 2-4 mm tall stands to the brick in the same ratio as the 35 um tooth stands to the 0.8-1.0 mm wide snail rasp, keeping the whole rasp proportional; the authors themselves point at designing a scraping mechanism such as a lathe. Brick idea: a curved (radius 8-20 mm) reciprocated PETG or TPU rasp strip with an advancing replaceable band, copying the radula-sac renewal. OVERLAP: pad_bristle (toothed array) and tip_nail_scoop (hard scraping edge on a soft backing); it differs from both by giving a measured cutting-force versus stress trade-off and a working radius of curvature.
