---
id: blk_fibre_angle_selects_twist_or_coil
name: Fibre angle selects twist or coil
organism: Bauhinia variegata (orchid tree) seedpod valve; climbing-plant tendrils
  (Towel Gourd, cucumber) as the coiling comparison
structure: 'The pod valve is a thin flat bilayer: two sclerenchyma fibre layers whose
  fibres run at 45 deg to the pod axis and perpendicular to each other, embedded in
  a hygroscopic matrix. The mechanical analog is a paper ribbon with aligned fibres
  in two bonded layers at a tilt, cut at width w and thickness t.'
function: On drying the flat valve twists and coils to open and fling seeds; tendrils
  reach a 3D helix by the same route, converting one axis of differential shrinkage
  into an energy-storing spring.
mechanism: 'Differential shrinkage permitted only across the fibres creates an intrinsic
  saddle - two opposite principal curvatures - in an initially flat strip. A strip
  cannot carry that saddle without leaving its plane, and which shape it takes depends
  on the tilt between the saddle''s principal directions and the strip axis and on
  the dimensionless width w-tilde = w sqrt(kappa0)/t: at theta = 45 deg and small
  w-tilde, bending is expensive and the ribbon twists into a helicoid with a straight
  centreline; deviating from 45 deg or widening the ribbon grows a helix radius and
  shortens the pitch (w-tilde much greater than 1 gives a stretching-dominated cylindrical
  helix), until at 0 or 90 deg it rolls up into a circular coil. The Gaussian curvature
  is kept at zero except in a boundary layer of length sqrt(t/kappa0).'
bio_scale_mm:
- 1.0
- 10.0
print_scale_mm:
- 5.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- other
- passive
parameters:
- name: fibre (toolpath) angle to the strip axis
  min: 0
  max: 90
  unit: deg
  note: 45 deg gives a pure-twist helicoid with straight centreline; toward 0 or 90
    deg the strip rolls into a circular coil - the one number a template would most
    usefully sweep
- name: relative tilt of the two fibre layers
  min: 90
  max: 90
  unit: deg
  note: the two layers are orthogonal to each other in the pod and in the paper analog;
    both are tilted to the axis
- name: dimensionless width w-tilde = w sqrt(kappa0)/t
  min: 0.1
  max: 10
  unit: '-'
  note: much less than 1 bending-dominated helicoid, much greater than 1 stretching-dominated
    cylindrical helix
- name: ribbon width
  min: 1
  max: 20
  unit: mm
  note: widen past the boundary-layer scale to switch from twisting to coiling
- name: layer thickness
  min: 0.2
  max: 2
  unit: mm
  note: sets bending energy and the boundary-layer length sqrt(t/kappa0)
- name: intrinsic curvature kappa0
  min: null
  max: null
  unit: 1/mm
  note: from the differential response of the two layers (swelling, shrinkage, pre-stretch,
    heat); the review does not bound it
- name: helix radius r
  min: 1
  max: 15
  unit: mm
  note: output geometry; grows as theta departs from 45 deg
- name: helix pitch p
  min: 0
  max: 30
  unit: mm
  note: output geometry; shrinks as theta departs from 45 deg, and its sign sets the
    handedness
references:
- doi: 10.3390/s18092973
  arxiv: null
  title: Helical Structures Mimicking Chiral Seedpod Opening and Tendril Coiling
  year: 2018
  resolved: true
- doi: 10.1209/0295-5075/136/48004
  arxiv: null
  title: Effects of chirality and inhomogeneous growth on the morphology of plant
    tendril
  year: 2021
  resolved: true
tags:
- wrap
- conform
- stiffen
- reach
confidence: 0.7
status: verified
restricted: false
notes: 'Overlaps blk_pre_stretched_bilayer_self_coiling (isotropic uniaxial pre-stretch
  bilayer) and blk_water_swollen_angled_fibre_helical_coil (hygroscopic angled-fibre
  bilayer). What this card adds is the mode-selection law: for a flat printed ribbon,
  toolpath angle and width/thickness decide whether it twists or coils, which is exactly
  what a fused-filament printer can program layer by layer, and the 45 deg / orthogonal-layer
  pairing that neither existing card names. The EPL paper is the supporting model:
  a double-layered composite beam with chiral microstructure under inhomogeneous growth,
  whose macro chiral phase depends on the sign of that microstructure - i.e. handedness
  is a template input. No FDM evidence: the exemplars in the fetched excerpt are hydrogel,
  liquid-crystal-elastomer and shape-memory-polymer actuators (5-25 mm thermal, 8-40
  mm UV, 20-70 mm pH, ~45 mm hydrogel, from which print_scale_mm 5-40 mm is taken),
  and the 20k-character excerpt states no printing process for them, so I am not populating
  either evidence list. The proposed route - two toolpath passes at +/- theta in one
  TPU or PETG print with a printed-in differential strain - is mine, not the source''s.'
provenance:
  query: plant tendril coiling mechanics
  seed: b014
  source: openalex
  worker: b014
  batch: 3
---

# Fibre angle selects twist or coil

Organism: Bauhinia variegata (orchid tree) seedpod valve; climbing-plant tendrils (Towel Gourd, cucumber) as the coiling comparison.

Structure. The pod valve is a thin flat bilayer: two sclerenchyma fibre layers whose fibres run at 45 deg to the pod axis and perpendicular to each other, embedded in a hygroscopic matrix. The mechanical analog is a paper ribbon with aligned fibres in two bonded layers at a tilt, cut at width w and thickness t.

Function. On drying the flat valve twists and coils to open and fling seeds; tendrils reach a 3D helix by the same route, converting one axis of differential shrinkage into an energy-storing spring.

Mechanism. Differential shrinkage permitted only across the fibres creates an intrinsic saddle - two opposite principal curvatures - in an initially flat strip. A strip cannot carry that saddle without leaving its plane, and which shape it takes depends on the tilt between the saddle's principal directions and the strip axis and on the dimensionless width w-tilde = w sqrt(kappa0)/t: at theta = 45 deg and small w-tilde, bending is expensive and the ribbon twists into a helicoid with a straight centreline; deviating from 45 deg or widening the ribbon grows a helix radius and shortens the pitch (w-tilde much greater than 1 gives a stretching-dominated cylindrical helix), until at 0 or 90 deg it rolls up into a circular coil. The Gaussian curvature is kept at zero except in a boundary layer of length sqrt(t/kappa0).

Scale: organism 1 to 10 mm; proposed brick 5 to 40 mm.

References:
- Helical Structures Mimicking Chiral Seedpod Opening and Tendril Coiling (2018), doi:10.3390/s18092973
- Effects of chirality and inhomogeneous growth on the morphology of plant tendril (2021), doi:10.1209/0295-5075/136/48004

Notes. Overlaps blk_pre_stretched_bilayer_self_coiling (isotropic uniaxial pre-stretch bilayer) and blk_water_swollen_angled_fibre_helical_coil (hygroscopic angled-fibre bilayer). What this card adds is the mode-selection law: for a flat printed ribbon, toolpath angle and width/thickness decide whether it twists or coils, which is exactly what a fused-filament printer can program layer by layer, and the 45 deg / orthogonal-layer pairing that neither existing card names. The EPL paper is the supporting model: a double-layered composite beam with chiral microstructure under inhomogeneous growth, whose macro chiral phase depends on the sign of that microstructure - i.e. handedness is a template input. No FDM evidence: the exemplars in the fetched excerpt are hydrogel, liquid-crystal-elastomer and shape-memory-polymer actuators (5-25 mm thermal, 8-40 mm UV, 20-70 mm pH, ~45 mm hydrogel, from which print_scale_mm 5-40 mm is taken), and the 20k-character excerpt states no printing process for them, so I am not populating either evidence list. The proposed route - two toolpath passes at +/- theta in one TPU or PETG print with a printed-in differential strain - is mine, not the source's.
