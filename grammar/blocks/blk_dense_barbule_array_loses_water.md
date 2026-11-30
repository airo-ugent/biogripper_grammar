---
id: blk_dense_barbule_array_loses_water
name: Dense barbule array loses water repellency
organism: Passeriformes (New World sparrows, four species along a water-exposure gradient);
  model built from a seaside sparrow contour feather
structure: The vane is an open lattice of barbs and barbules whose spacing differs
  between species; the researchers reconstructed that lattice in computer-aided 3D
  from micro-computed tomography scans and then varied barbule density alone while
  holding the rest of the geometry fixed.
function: Density decides whether a wetted feather sheds water or wets through, and
  higher barbule density was found to reduce water repellency. The same knob on a
  printed cleaning pad decides whether it throws the rinse off or holds liquid cleaning
  media against the surface being wiped.
mechanism: 'A droplet landing on a sparse filament lattice stays suspended above the
  substrate and keeps a high apparent contact angle; pack the filaments closer and
  the liquid reaches down into the structure, spreads, and the surface wets in. The
  simulations tracked spreading radius and final contact angle against density, and
  the trend was checked against static contact angles measured on real feathers from
  four species. For a brick, array openness becomes a second, independent variable
  under the hook field: hold the teeth and change only their spacing to trade repellency
  for liquid retention.'
bio_scale_mm:
- 5.0
- 60.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: filament (barbule) spacing
  min: 0.6
  max: 4
  unit: mm
  note: design proposal; the source varies density systematically but reports no absolute
    spacing in the abstract
- name: array solid fraction
  min: 5
  max: 40
  unit: '%'
  note: design proposal; the printable form of 'barbule density'
- name: filament height
  min: 2
  max: 8
  unit: mm
  note: design proposal; sets how far the droplet must penetrate to reach the substrate
- name: filament tip diameter
  min: 0.4
  max: 1.5
  unit: mm
  note: design proposal at a 0.4 mm nozzle in TPU
- name: droplet radius
  min: 0.5
  max: 4
  unit: mm
  note: the impact scale used in the fluid simulations; no value in the abstract
- name: apparent contact angle
  min: 60
  max: 160
  unit: deg
  note: the outcome the template targets; the abstract reports that spreading radius
    and final contact angle were measured but gives no numbers
- name: spreading radius on impact
  min: null
  max: null
  unit: mm
  note: quantified in the simulations; values not in the abstract
- name: hooked versus plain element tip
  min: null
  max: null
  unit: null
  note: 'the coupling knob to the hooklet cards: the same array can also carry hooklets,
    so wetting and fabric hold are tuned together'
references:
- doi: 10.1242/jeb.252368
  arxiv: null
  title: 'Exploring the role of barbule density in feather water repellency: insights
    from 3D modeling and a comparative analysis'
  year: 2026
  resolved: true
tags:
- clean
- wipe
- conform
- capture
confidence: 0.8
status: verified
restricted: false
notes: 'Class note: this is the seed''s own structure (barbules) but the mechanism
  is wetting, not hooking, so it sits with the batch''s ''bristle and comb arrays''
  and ''TPU and PETG compliant elements'' classes rather than ''hooks on fabric and
  foam'' - keep or drop at the curator''s choice. Overlap: repeats the density-as-function
  idea of blk_hairy_comb_viscous_entrainment_density, blk_density_graded_rabbit_filiform_bristle
  and blk_dense_bristle_field_transmitting. What it adds for a cleaning gripper is
  an explicit, tested claim that ARRAY DENSITY sets repellency and that the relationship
  runs the way designers usually get wrong (denser is wetter, not more water-repellent),
  which is a constraint on any hooked pad that must also shed rinse water: hook-field
  density and liquid retention are the same parameter and cannot be optimised separately.
  The 3D feather models are COMPUTATIONAL reconstructions from micro-CT, not physical
  prints, so neither evidence list may be populated; nothing here is print evidence.
  Abstract read in full - it is the second of the ten o013 hits to carry one; species
  binomials, density values and contact angles are absent from it. bio_scale_mm [5,
  60] is my estimate of the contour feather whose lattice was modelled; print_scale_mm
  [15, 45] is a fingertip pad, chosen from existing pad_* brick scale since no printed
  or robotic version is reported.'
provenance:
  query: feather barbule hooklets interlocking
  seed: o013
  source: crossref
  worker: o013
  batch: 2
---

# Dense barbule array loses water repellency

Organism: Passeriformes (New World sparrows, four species along a water-exposure gradient); model built from a seaside sparrow contour feather.

Structure. The vane is an open lattice of barbs and barbules whose spacing differs between species; the researchers reconstructed that lattice in computer-aided 3D from micro-computed tomography scans and then varied barbule density alone while holding the rest of the geometry fixed.

Function. Density decides whether a wetted feather sheds water or wets through, and higher barbule density was found to reduce water repellency. The same knob on a printed cleaning pad decides whether it throws the rinse off or holds liquid cleaning media against the surface being wiped.

Mechanism. A droplet landing on a sparse filament lattice stays suspended above the substrate and keeps a high apparent contact angle; pack the filaments closer and the liquid reaches down into the structure, spreads, and the surface wets in. The simulations tracked spreading radius and final contact angle against density, and the trend was checked against static contact angles measured on real feathers from four species. For a brick, array openness becomes a second, independent variable under the hook field: hold the teeth and change only their spacing to trade repellency for liquid retention.

Scale: organism 5 to 60 mm; proposed brick 15 to 45 mm.

References:
- Exploring the role of barbule density in feather water repellency: insights from 3D modeling and a comparative analysis (2026), doi:10.1242/jeb.252368

Notes. Class note: this is the seed's own structure (barbules) but the mechanism is wetting, not hooking, so it sits with the batch's 'bristle and comb arrays' and 'TPU and PETG compliant elements' classes rather than 'hooks on fabric and foam' - keep or drop at the curator's choice. Overlap: repeats the density-as-function idea of blk_hairy_comb_viscous_entrainment_density, blk_density_graded_rabbit_filiform_bristle and blk_dense_bristle_field_transmitting. What it adds for a cleaning gripper is an explicit, tested claim that ARRAY DENSITY sets repellency and that the relationship runs the way designers usually get wrong (denser is wetter, not more water-repellent), which is a constraint on any hooked pad that must also shed rinse water: hook-field density and liquid retention are the same parameter and cannot be optimised separately. The 3D feather models are COMPUTATIONAL reconstructions from micro-CT, not physical prints, so neither evidence list may be populated; nothing here is print evidence. Abstract read in full - it is the second of the ten o013 hits to carry one; species binomials, density values and contact angles are absent from it. bio_scale_mm [5, 60] is my estimate of the contour feather whose lattice was modelled; print_scale_mm [15, 45] is a fingertip pad, chosen from existing pad_* brick scale since no printed or robotic version is reported.
