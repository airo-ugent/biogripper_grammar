---
id: blk_overlapping_teleost_scale_shingle_skin
name: Overlapping teleost scale shingle skin
organism: Actinopterygii (bony fishes), cycloid and ctenoid dermal scales
structure: Rows of thin mineralised plates set in a soft dermis, each anchored at
  its proximal base with a free distal edge lying on top of the next row, so a patch
  of skin is a shingled stack of rigid islands in an elastic matrix. Bao et al. 2023
  copy exactly this scale-plus-connection layout as an overlapping flexible battery
  skin with variable stiffness.
function: It keeps a predator's tooth or a hard edge out of the body while still letting
  the fish bend to high curvature, and it can carry load along the body when the plates
  seat on each other. The same shingle also damps hydrodynamic fluctuations and helps
  hold the body shape.
mechanism: At small bend the plates rotate and slide almost freely, so the patch is
  compliant. Once the free edges seat on their neighbours, shear transfers plate to
  plate and the patch behaves as one stiff shell, so apparent stiffness climbs with
  deformation and differs between headward and tailward loading; the surplus energy
  is dissipated by inter-plate sliding friction and by the viscoelastic dermis.
bio_scale_mm:
- 5.0
- 60.0
print_scale_mm:
- 25.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: plate overlap fraction
  min: 0.2
  max: 0.6
  unit: '-'
  note: proposed for the printed template; no overlap figure in any abstract of this
    seed
- name: plate tilt to substrate
  min: 5
  max: 30
  unit: deg
  note: proposed; sets which loading direction stiffens first
- name: plate thickness
  min: 0.8
  max: 2.5
  unit: mm
  note: proposed; a few printed perimetres of PLA or PETG
- name: plate pitch
  min: 3
  max: 12
  unit: mm
  note: proposed; 4 to 8 rows across a fingertip-width patch
- name: rows in patch
  min: 2
  max: 8
  unit: count
  note: proposed
- name: dermis backing thickness
  min: 1
  max: 6
  unit: mm
  note: proposed; TPU layer the plates sit in
- name: stiffness ratio free to seated
  min: 2
  max: 10
  unit: '-'
  note: proposed target; the review claims tailorable and tunable stiffness but gives
    no number in the abstract
references:
- doi: 10.1088/1748-3190/ac7fd0
  arxiv: null
  title: Fish scale inspired structures—a review of materials, manufacturing and models
  year: 2022
  resolved: true
- doi: 10.1002/adfm.202301581
  arxiv: null
  title: 'Toward Flexible Embodied Energy: Scale‐Inspired Overlapping Lithium‐Ion
    Batteries with High‐Energy‐Density and Variable Stiffness'
  year: 2023
  resolved: true
tags:
- stiffen
- conform
- lock
- wrap
- grasp
confidence: 0.62
status: verified
restricted: false
notes: 'Overlap: blk_pangolin_imbricated_scale_shingle_skin (same shingle geometry,
  other taxon) and blk_snake_overlapping_flake_low_friction (friction rather than
  stiffness); this card adds the fish-scale stiffness-switching literature and a battery
  skin that reports variable stiffness by configuration and deformation mode. Doubts:
  no abstract in this seed reports biological or specimen dimensions, so bio_scale_mm
  (a multi-row shingled patch) and every parameter marked proposed are my own template
  guesses, not source values. No FDM or other print evidence: neither abstract states
  a filament or any print process. print_scale_mm chosen as a fingertip-to-proximal-phalanx
  shell patch (25 to 90 mm) so several plate rows fit on a cobot finger.'
provenance:
  query: fish scale inspired variable stiffness structure printed
  seed: j018
  source: s2
  worker: j018
  batch: 3
---

# Overlapping teleost scale shingle skin

Organism: Actinopterygii (bony fishes), cycloid and ctenoid dermal scales.

Structure. Rows of thin mineralised plates set in a soft dermis, each anchored at its proximal base with a free distal edge lying on top of the next row, so a patch of skin is a shingled stack of rigid islands in an elastic matrix. Bao et al. 2023 copy exactly this scale-plus-connection layout as an overlapping flexible battery skin with variable stiffness.

Function. It keeps a predator's tooth or a hard edge out of the body while still letting the fish bend to high curvature, and it can carry load along the body when the plates seat on each other. The same shingle also damps hydrodynamic fluctuations and helps hold the body shape.

Mechanism. At small bend the plates rotate and slide almost freely, so the patch is compliant. Once the free edges seat on their neighbours, shear transfers plate to plate and the patch behaves as one stiff shell, so apparent stiffness climbs with deformation and differs between headward and tailward loading; the surplus energy is dissipated by inter-plate sliding friction and by the viscoelastic dermis.

Scale: organism 5 to 60 mm; proposed brick 25 to 90 mm.

References:
- Fish scale inspired structures—a review of materials, manufacturing and models (2022), doi:10.1088/1748-3190/ac7fd0
- Toward Flexible Embodied Energy: Scale‐Inspired Overlapping Lithium‐Ion Batteries with High‐Energy‐Density and Variable Stiffness (2023), doi:10.1002/adfm.202301581

Notes. Overlap: blk_pangolin_imbricated_scale_shingle_skin (same shingle geometry, other taxon) and blk_snake_overlapping_flake_low_friction (friction rather than stiffness); this card adds the fish-scale stiffness-switching literature and a battery skin that reports variable stiffness by configuration and deformation mode. Doubts: no abstract in this seed reports biological or specimen dimensions, so bio_scale_mm (a multi-row shingled patch) and every parameter marked proposed are my own template guesses, not source values. No FDM or other print evidence: neither abstract states a filament or any print process. print_scale_mm chosen as a fingertip-to-proximal-phalanx shell patch (25 to 90 mm) so several plate rows fit on a cobot finger.
