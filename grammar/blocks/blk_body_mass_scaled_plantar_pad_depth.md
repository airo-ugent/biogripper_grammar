---
id: blk_body_mass_scaled_plantar_pad_depth
name: Body-mass-scaled plantar pad depth
organism: Homo sapiens (human heel fat pad and plantar fascia)
structure: Both members of the plantar cushion, the chambered heel fat pad and the
  plantar fascia under it, are thicker in adult males than in females (P = 0.001 and
  P = 0.037), while the shear wave velocity of the fascia and of each of the pad's
  two chamber layers is statistically the same in the two groups (P = 0.673, 0.240,
  0.636).
function: 'Extra depth is built where more load is carried: pad thickness correlates
  strongly with body mass (r = 0.68) and moderately with height (r = 0.42), and fascia
  thickness likewise with body mass (r = 0.64). Thickness fell with symptoms only
  in normal-BMI patients, not above BMI 25, so depth is a load-matched quantity rather
  than a fixed spec.'
mechanism: The compartment adapts to a changed load by changing its depth and cell
  volume, not its tissue stiffness - the measured shear-wave velocity does not track
  the group that differs in thickness. Compliance of a soft layer scales with its
  depth at fixed material, so a template should hit a target normal force by walking
  pad depth and cell size and keep one filament. That scaling step is my own mechanical
  argument; the sources report the correlation structure, not a stiffness law.
bio_scale_mm:
- 14.8
- 21.6
print_scale_mm:
- 12.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: pad thickness to span for load
  min: 4.0
  max: 14.0
  unit: mm
  note: 'printed proposal: keep one material and walk depth to set compliance; the
    biological reference range is 14.8-21.6 mm at a body-scale heel'
- name: reference biological pad thickness
  min: 14.8
  max: 21.6
  unit: mm
  note: means 17.9 +/- 3.1 and 18.3 +/- 3.3 mm (Bicen 2022), +/- 1 SD
- name: pad footprint length
  min: 12.0
  max: 30.0
  unit: mm
  note: inside pad_plain's 8-30 mm range with the 0.8 mm min wall
- name: through-thickness cell tiers
  min: 1
  max: 2
  unit: count
  note: fine superficial and coarser deep chamber layers (Taş 2017), printed as one
    or two cell-size tiers over the depth knob
- name: correlation of pad thickness with body mass
  min: 0.68
  max: 0.68
  unit: r
  note: Taş 2017; the load-scaling evidence itself, not a geometry knob (fascia r
    = 0.64, pad vs height r = 0.42)
- name: BMI boundary for using depth as a marker
  min: 25.0
  max: 25.0
  unit: kg/m^2
  note: 'Bicen 2022 found the thickness difference only at normal BMI; for a brick,
    read it as: pad depth is only a usable proxy for load above a given contact area'
references:
- doi: 10.1177/1938640017735891
  arxiv: null
  title: Effect of Gender on Mechanical Properties of the Plantar Fascia and Heel
    Fat Pad
  year: 2017
  resolved: true
- doi: 10.17343/sdutfd.1121418
  arxiv: null
  title: Evaluation of the elasticity and thickness of the heel fat pad with ultrasound
    in plantar fasciitis
  year: 2022
  resolved: true
tags:
- conform
- wipe
- grasp
confidence: 0.5
status: merged
restricted: false
notes: 'This is a scaling rule for the same pad rather than a new geometry, so I expect
  the curator to fold it into pad_plain''s parameter sweep (depth and cell size at
  fixed material) instead of promoting a brick; it is included because the load-matched-depth
  finding is the one design rule this seed adds that the two lattice cards do not
  state. Caveats: both sources are correlation studies, so direction of causation
  is open - the authors themselves attribute the male thickness to body mass and height.
  Bicen''s thickness difference was not significant (p = 0.448) and its stiffness
  difference was not significant (p = 0.347), so the only firm load signal here is
  Taş''s correlation set. Reported shear-wave values (means 23.9 and 24.7 m/s) look
  implausibly high for fat in the printed unit, so I did not turn them into a modulus
  target. No print evidence in this seed and no organism outside Homo sapiens.'
provenance:
  query: plantar fat pad compartment septa mechanical
  seed: z002
  source: crossref
  worker: z002
  batch: 2
---

# Body-mass-scaled plantar pad depth

Organism: Homo sapiens (human heel fat pad and plantar fascia).

Structure. Both members of the plantar cushion, the chambered heel fat pad and the plantar fascia under it, are thicker in adult males than in females (P = 0.001 and P = 0.037), while the shear wave velocity of the fascia and of each of the pad's two chamber layers is statistically the same in the two groups (P = 0.673, 0.240, 0.636).

Function. Extra depth is built where more load is carried: pad thickness correlates strongly with body mass (r = 0.68) and moderately with height (r = 0.42), and fascia thickness likewise with body mass (r = 0.64). Thickness fell with symptoms only in normal-BMI patients, not above BMI 25, so depth is a load-matched quantity rather than a fixed spec.

Mechanism. The compartment adapts to a changed load by changing its depth and cell volume, not its tissue stiffness - the measured shear-wave velocity does not track the group that differs in thickness. Compliance of a soft layer scales with its depth at fixed material, so a template should hit a target normal force by walking pad depth and cell size and keep one filament. That scaling step is my own mechanical argument; the sources report the correlation structure, not a stiffness law.

Scale: organism 14.8 to 21.6 mm; proposed brick 12 to 30 mm.

References:
- Effect of Gender on Mechanical Properties of the Plantar Fascia and Heel Fat Pad (2017), doi:10.1177/1938640017735891
- Evaluation of the elasticity and thickness of the heel fat pad with ultrasound in plantar fasciitis (2022), doi:10.17343/sdutfd.1121418

Notes. This is a scaling rule for the same pad rather than a new geometry, so I expect the curator to fold it into pad_plain's parameter sweep (depth and cell size at fixed material) instead of promoting a brick; it is included because the load-matched-depth finding is the one design rule this seed adds that the two lattice cards do not state. Caveats: both sources are correlation studies, so direction of causation is open - the authors themselves attribute the male thickness to body mass and height. Bicen's thickness difference was not significant (p = 0.448) and its stiffness difference was not significant (p = 0.347), so the only firm load signal here is Taş's correlation set. Reported shear-wave values (means 23.9 and 24.7 m/s) look implausibly high for fat in the printed unit, so I did not turn them into a modulus target. No print evidence in this seed and no organism outside Homo sapiens.
