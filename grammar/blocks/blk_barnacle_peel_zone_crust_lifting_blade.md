---
id: blk_barnacle_peel_zone_crust_lifting_blade
name: Barnacle peel-zone crust lifting blade
organism: Semibalanus balanoides (acorn barnacle), calcareous shell mound and its
  basal cement layer
structure: The animal sits on a trapezoidal calcareous mound whose top diameter is
  7/12 of its base diameter, bonded to rough steel by a thin viscoelastic cement layer
  1/24 of the base diameter thick; base diameters run 8 to 43 mm, so the shell is
  3.3 to 17.9 mm tall over a 0.33 to 1.79 mm cement film.
function: Anchors a sessile animal against wave loading on a hard, rough substrate,
  and resists point loading because its bond spreads over a wide footprint rather
  than a deep notch - which is why a hull or pile cleaner has to break the bond instead
  of pushing the shell aside.
mechanism: 'Removal happens in two stages: a blade of rake angle gamma cuts into the
  cement by right-angle cutting until its rake face engages the shell and opens a
  peel angle theta, then a Peel Zone front propagates along the cement while the shell
  carries the normal and tangential loads of the rake face and lifts. The normal force
  is the peeling force, the remaining bonded length shrinks as the front travels,
  and the resultant of adhesion and friction falls off until the shell releases. The
  required horizontal cutting force decreases as rake angle increases (60 deg recommended)
  and increases with substrate roughness.'
bio_scale_mm:
- 8.0
- 43.0
print_scale_mm:
- 12.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
- hydraulic
parameters:
- name: blade_rake_angle_deg
  min: 60
  max: 60
  unit: deg
  note: recommended; horizontal cutting force falls as rake angle rises
- name: peel_angle_deg
  min: 0
  max: 90
  unit: deg
  note: range of the peel angle in the model, 0 to 90 deg
- name: bonded_diameter_mm
  min: 8
  max: 43
  unit: mm
  note: barnacle base diameter d1, i.e. the size of one crust unit to be lifted
- name: cement_layer_thickness_mm
  min: 0.33
  max: 1.79
  unit: mm
  note: h2 = d1/24, the compliant interlayer the blade must get under
- name: shell_height_mm
  min: 3.33
  max: 17.9
  unit: mm
  note: h1 = 5d1/12 for a one-year-old barnacle
- name: adhesion_strength_MPa
  min: 0.9252
  max: 0.9252
  unit: MPa
  note: p = 9.252e5 N/m^2 for adult barnacles; adhesion rises monotonously with bonded
    area and attachment time
- name: model_error_pct
  min: null
  max: 15
  unit: '%'
  note: relative average error of the horizontal cutting-force model against FEM
- name: substrate_roughness
  min: null
  max: null
  unit: um
  note: rougher substrate raises the horizontal cutting force; no roughness value
    in the excerpt
references:
- doi: 10.3390/jmse8080569
  arxiv: null
  title: Analysis of Removing Barnacles Attached on Rough Substrate with Cleaning
    Robot
  year: 2020
  resolved: true
tags:
- scrape
- clean
- conform
confidence: 0.65
status: verified
restricted: false
notes: 'The only card in this seed with a real organism, and the mechanism is the
  crust''s attachment read in reverse as the lifting strategy a tip must exploit:
  get under the compliant interlayer, then propagate a peel front instead of shearing
  the whole bond at once. Full text read (the PDF extraction is heavily duplicated
  but legible); the numeric cutting-force results in newtons fall past the 20000-character
  cut, so no scrape force could be transcribed and the load is reconstructed from
  adhesion strength times bonded area. Other values as reported: the robot cleans
  a 1 m diameter steel pile, rotation speed 10 to 20 deg/min, vertical travel 1 m
  per 20 min to 1 m per 30 min, operating range +/-15 m about sea level, four blade
  sets driven by hydraulic cylinder 4, scraping tool of alloy tool steel ISO 210Cr12,
  aluminium-alloy frame. No print of any kind, hence empty fdm_evidence and other_print_evidence.
  Overlaps tip_nail_scoop (nail-backed wedge tip) and the batch class ''printed scrapers,
  squeegees and inside-corner wedge tips'': it adds a measured adhesion strength,
  the 60 deg rake recommendation and the two-stage cut-in-then-peel sequence that
  a hard PETG or PLA lip over a compliant TPU backing could exploit, none of which
  the existing nail-lip sources quantify. Tangentially relevant to pad_microspine
  (spines) only in that both need a hard leading edge to engage an adhered layer.
  print_scale_mm 12-45 mm is my proposal: a fingertip wedge tip spanning barnacle-sized
  crusts on a rough surface, with the 60 deg rake as the main template parameter and
  the 0.33-1.79 mm cement gap as the stand-off to design for. No snap mechanism here,
  so the four already-carded snap bricks are untouched. No embedded instructions found.'
provenance:
  query: cylindrical brush cleaning robot contact force
  seed: w011
  source: openalex
  worker: w011
  batch: 4
---

# Barnacle peel-zone crust lifting blade

Organism: Semibalanus balanoides (acorn barnacle), calcareous shell mound and its basal cement layer.

Structure. The animal sits on a trapezoidal calcareous mound whose top diameter is 7/12 of its base diameter, bonded to rough steel by a thin viscoelastic cement layer 1/24 of the base diameter thick; base diameters run 8 to 43 mm, so the shell is 3.3 to 17.9 mm tall over a 0.33 to 1.79 mm cement film.

Function. Anchors a sessile animal against wave loading on a hard, rough substrate, and resists point loading because its bond spreads over a wide footprint rather than a deep notch - which is why a hull or pile cleaner has to break the bond instead of pushing the shell aside.

Mechanism. Removal happens in two stages: a blade of rake angle gamma cuts into the cement by right-angle cutting until its rake face engages the shell and opens a peel angle theta, then a Peel Zone front propagates along the cement while the shell carries the normal and tangential loads of the rake face and lifts. The normal force is the peeling force, the remaining bonded length shrinks as the front travels, and the resultant of adhesion and friction falls off until the shell releases. The required horizontal cutting force decreases as rake angle increases (60 deg recommended) and increases with substrate roughness.

Scale: organism 8 to 43 mm; proposed brick 12 to 45 mm.

References:
- Analysis of Removing Barnacles Attached on Rough Substrate with Cleaning Robot (2020), doi:10.3390/jmse8080569

Notes. The only card in this seed with a real organism, and the mechanism is the crust's attachment read in reverse as the lifting strategy a tip must exploit: get under the compliant interlayer, then propagate a peel front instead of shearing the whole bond at once. Full text read (the PDF extraction is heavily duplicated but legible); the numeric cutting-force results in newtons fall past the 20000-character cut, so no scrape force could be transcribed and the load is reconstructed from adhesion strength times bonded area. Other values as reported: the robot cleans a 1 m diameter steel pile, rotation speed 10 to 20 deg/min, vertical travel 1 m per 20 min to 1 m per 30 min, operating range +/-15 m about sea level, four blade sets driven by hydraulic cylinder 4, scraping tool of alloy tool steel ISO 210Cr12, aluminium-alloy frame. No print of any kind, hence empty fdm_evidence and other_print_evidence. Overlaps tip_nail_scoop (nail-backed wedge tip) and the batch class 'printed scrapers, squeegees and inside-corner wedge tips': it adds a measured adhesion strength, the 60 deg rake recommendation and the two-stage cut-in-then-peel sequence that a hard PETG or PLA lip over a compliant TPU backing could exploit, none of which the existing nail-lip sources quantify. Tangentially relevant to pad_microspine (spines) only in that both need a hard leading edge to engage an adhered layer. print_scale_mm 12-45 mm is my proposal: a fingertip wedge tip spanning barnacle-sized crusts on a rough surface, with the 60 deg rake as the main template parameter and the 0.33-1.79 mm cement gap as the stand-off to design for. No snap mechanism here, so the four already-carded snap bricks are untouched. No embedded instructions found.
