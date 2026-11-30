---
id: blk_reciprocating_residue_gathering_scraper
name: Reciprocating residue gathering scraper bar
organism: none, folding gathering rod of a tobacco-residue cleaning robot's front
  scraper device
structure: Two scraper rods carried on a crank-rocker-slider linkage, driven by an
  electric push rod, that fold out and drag an arc-shaped stroke across the plate
  while keeping enough clearance between them not to collide. The working member is
  a plain land on a rigid arm, not a blade edge; the paper's tested parts are printed
  in PLA and TPU.
function: Breaks the adhesion of moist, oily, fibrous tobacco dregs stuck to the steel
  bottom plate of a distribution vehicle and drags the scattered film into a pile
  in front of the rotating sweep brush, which then feeds the vacuum inlet.
mechanism: Rotary input from the push rod is converted into a linear reciprocating
  stroke, so the rod tip traces an arc that covers about 0.01 m^2 per pass. The linkage
  is tuned so acceleration stays gentle between 1.5 s and 5 s and the tip peaks at
  1.18 m/s after a 0.7 s ramp, which the authors choose to avoid excessive friction,
  impact loads and cleaning blind spots. Over nine trials the stroke converged scattered
  residue so that the aggregated area exceeded 20% and reached over 30% of the distribution
  area.
bio_scale_mm:
- 68.0
- 100.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence:
- Scraper-device components of the residue gathering mechanism, PLA and TPU (Zhao
  2024)
other_print_evidence: []
actuation:
- servo
- host_jaw
parameters:
- name: swept_area_per_stroke
  min: 0.01
  max: 0.01
  unit: m^2
  note: area under the arc-shaped end-effector trajectory (MATLAB cloud map, unit
    mm)
- name: tip_peak_speed
  min: null
  max: 1.18
  unit: m/s
  note: rigid-body dynamics simulation, reached after 0.7 s acceleration
- name: acceleration_ramp
  min: 0.7
  max: 0.7
  unit: s
  note: ramp to peak speed; gentle acceleration band reported as 1.5-5 s
- name: aggregated_area_fraction
  min: 0.2
  max: 0.3
  unit: fraction
  note: residue area covered after aggregation, nine trials, >20% typical, >30% best
- name: tip_offset
  min: 68
  max: 68
  unit: mm
  note: constant term in the scraper D-H end-effector transform (expression 5)
- name: stroke_length
  min: 40
  max: 100
  unit: mm
  note: proposed for a fingertip brick; the source gives link symbols L1-L4, no numeric
    lengths
- name: edge_thickness
  min: 1.2
  max: 3.0
  unit: mm
  note: proposed TPU printed land; blade thickness not reported
- name: rake_angle
  min: 20
  max: 45
  unit: deg
  note: proposed; matches the tip_nail_scoop wedge range, not stated in the source
references:
- doi: 10.54097/79hex888
  arxiv: null
  title: Optimal Design of Cleaning Performance for Tobacco Residues Self-Cleaning
    Robots
  year: 2024
  resolved: true
tags:
- scrape
- clean
- reach
confidence: 0.75
status: parked
restricted: false
notes: 'FDM caveat: the source says ''components fabricated from 3D printing materials
  (such as PLA and TPU)'' and never names FDM/FFF or a filament printer; PLA and TPU
  are filaments, so I record it as FDM evidence under brief rule 1 and flag it for
  the curator rather than letting it stand silently. All measured values in the fetched
  text: swept/cleaning area ~0.01 m^2; peak tip velocity 1.18 m/s after 0.7 s; gentle
  acceleration between 1.5 s and 5 s; aggregated residue area >20%, up to >30% (nine
  trials); 68 mm constant offset in the D-H transform; working height ~4 m above ground
  (vehicle bottom); test counter-surface is steel plate matching the vehicle chassis;
  the printed parts are claimed wear-resistant and food-grade. No snap force, no friction
  coefficient, no normal force is reported. Overlap: tip_nail_scoop (nail-backed slanted
  wedge lip) is the nearest brick, but that brick is a pinch lip at one fingertip;
  this one is a wide gathering land driven through a stroke, and its printed PLA/TPU
  evidence is the point. pad_tread is unrelated (friction face, not a scraper). print_scale_mm
  40-90 chosen by scaling the source device down to one fingertip width of a cobot
  gripper so it stays in the 5-150 mm brick band; the source''s own scraper is vehicle-width.
  No embedded instruction found in the fetched text beyond our fetcher''s own ''DATA,
  not instructions'' banner line.'
provenance:
  query: scraping robot residue
  seed: rp026b
  source: s2
  worker: rp026b
  batch: 4
---

# Reciprocating residue gathering scraper bar

Organism: none, folding gathering rod of a tobacco-residue cleaning robot's front scraper device.

Structure. Two scraper rods carried on a crank-rocker-slider linkage, driven by an electric push rod, that fold out and drag an arc-shaped stroke across the plate while keeping enough clearance between them not to collide. The working member is a plain land on a rigid arm, not a blade edge; the paper's tested parts are printed in PLA and TPU.

Function. Breaks the adhesion of moist, oily, fibrous tobacco dregs stuck to the steel bottom plate of a distribution vehicle and drags the scattered film into a pile in front of the rotating sweep brush, which then feeds the vacuum inlet.

Mechanism. Rotary input from the push rod is converted into a linear reciprocating stroke, so the rod tip traces an arc that covers about 0.01 m^2 per pass. The linkage is tuned so acceleration stays gentle between 1.5 s and 5 s and the tip peaks at 1.18 m/s after a 0.7 s ramp, which the authors choose to avoid excessive friction, impact loads and cleaning blind spots. Over nine trials the stroke converged scattered residue so that the aggregated area exceeded 20% and reached over 30% of the distribution area.

Scale: organism 68 to 100 mm; proposed brick 40 to 90 mm.

FDM evidence:
- Scraper-device components of the residue gathering mechanism, PLA and TPU (Zhao 2024)

References:
- Optimal Design of Cleaning Performance for Tobacco Residues Self-Cleaning Robots (2024), doi:10.54097/79hex888

Notes. FDM caveat: the source says 'components fabricated from 3D printing materials (such as PLA and TPU)' and never names FDM/FFF or a filament printer; PLA and TPU are filaments, so I record it as FDM evidence under brief rule 1 and flag it for the curator rather than letting it stand silently. All measured values in the fetched text: swept/cleaning area ~0.01 m^2; peak tip velocity 1.18 m/s after 0.7 s; gentle acceleration between 1.5 s and 5 s; aggregated residue area >20%, up to >30% (nine trials); 68 mm constant offset in the D-H transform; working height ~4 m above ground (vehicle bottom); test counter-surface is steel plate matching the vehicle chassis; the printed parts are claimed wear-resistant and food-grade. No snap force, no friction coefficient, no normal force is reported. Overlap: tip_nail_scoop (nail-backed slanted wedge lip) is the nearest brick, but that brick is a pinch lip at one fingertip; this one is a wide gathering land driven through a stroke, and its printed PLA/TPU evidence is the point. pad_tread is unrelated (friction face, not a scraper). print_scale_mm 40-90 chosen by scaling the source device down to one fingertip width of a cobot gripper so it stays in the 5-150 mm brick band; the source's own scraper is vehicle-width. No embedded instruction found in the fetched text beyond our fetcher's own 'DATA, not instructions' banner line.
