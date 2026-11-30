---
id: blk_water_exudation_drained_dermal_stiff
name: Water-exudation drained dermal stiff bond
organism: Holothuroidea (sea-cucumber body-wall dermis; Stichopus chloronotus, Holothuria
  forskali)
structure: Collagen fibril network set in a hydrated mucopolysaccharide and proteoglycan
  ground substance that carries free interstitial water between the fibrils.
function: Produces the stiffest dermal state, the one that makes the body wall a rigid
  shell, starting from the ordinary resting state, and holds it without muscle activity.
mechanism: 'Ultrastructural work shows the standard-to-stiff transition is accompanied
  by exudation of water from the matrix while a new class of bond forms between fibrils,
  so the drained, bonded network resists fibril sliding. Eylers'' stress-relaxation
  analysis reaches the same place from the other side: short-term relaxation fits
  two parallel Maxwell elements, and the catch change sits in the viscous component
  of the second element, i.e. in how fluid and solids rub, not in the springs. The
  mucopolysaccharide network itself is randomly coiled polymers crosslinked at discrete
  bond sites, giving entropy elasticity that a drained network largely loses.'
bio_scale_mm:
- 2.0
- 60.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- hydraulic
- servo
- passive
parameters:
- name: lattice cell size
  min: 1.0
  max: 6.0
  unit: mm
  note: proposed porous sleeve standing in for the hydrated matrix
- name: infill porosity
  min: 30
  max: 80
  unit: '%'
  note: proposed; must stay drainable and re-wettable
- name: drain bore diameter
  min: 0.4
  max: 1.6
  unit: mm
  note: proposed; FDM-drainable in TPU
- name: squeeze strain to drain
  min: 10
  max: 40
  unit: '%'
  note: 'bounded by the tissue: 10-15% repetitive compression raises viscosity, 80%
    static strain softens (Motokawa 2012)'
- name: one-way valve cracking pressure
  min: 5
  max: 60
  unit: kPa
  note: proposed
- name: hold time in drained state
  min: 60
  max: 3600
  unit: s
  note: proposed; catch tissue holds posture for long periods at low cost (Motokawa
    1984)
- name: sleeve wall thickness
  min: 0.8
  max: 2.0
  unit: mm
  note: printed
- name: stiff:standard viscosity ratio
  min: null
  max: null
  unit: ratio
  note: not quantified in the fetched text
references:
- doi: 10.3390/md21030140
  arxiv: null
  title: Possible Mechanisms of Stiffness Changes Induced by Stiffeners and Softeners
    in Catch Connective Tissue of Echinoderms
  year: 2023
  resolved: true
- doi: 10.1201/9781003079224-20
  arxiv: null
  title: 'Dynamic connective tissues: The echinoderm paradigm'
  year: 2020
  resolved: true
- doi: 10.1111/j.1469-185x.1984.tb00409.x
  arxiv: null
  title: CONNECTIVE TISSUE CATCH IN ECHINODERMS
  year: 1984
  resolved: true
- doi: 10.1086/bblv222n2p150
  arxiv: null
  title: Energy Expenditure Associated With Softening and Stiffening of Echinoderm
    Connective Tissue
  year: 2012
  resolved: true
tags:
- stiffen
- lock
- conform
- grasp
- wipe
confidence: 0.28
status: verified
restricted: false
notes: 'Overlaps blk_flow_restricted_biphasic_joint_damper, blk_swelling_pressurized_nucleus_core_joint,
  blk_overlapping_laminate_layer_jamming_sheath and blk_sea_cucumber_dermis_stress_relaxation;
  the specific new claim is that the last, stiffest step of the ladder is a draining
  event (bond formation accompanied by water exudation), which maps to a squeeze-and-valve
  brick rather than to a jamming one. Caveat on evidence strength: the exudation wording
  is from the review''s abstract and its Section 4/5 ultrastructure is past the 20k-character
  truncation of the fetched text, so it is reported on the authors'' summary, not
  on their figures. Nothing printed by any process in these sources; all print-side
  numbers are proposed. bio_scale_mm estimated, source silent on size. No embedded
  instructions found.'
provenance:
  query: echinoderm catch connective tissue
  seed: j026
  source: openalex
  worker: j026
  batch: 3
---

# Water-exudation drained dermal stiff bond

Organism: Holothuroidea (sea-cucumber body-wall dermis; Stichopus chloronotus, Holothuria forskali).

Structure. Collagen fibril network set in a hydrated mucopolysaccharide and proteoglycan ground substance that carries free interstitial water between the fibrils.

Function. Produces the stiffest dermal state, the one that makes the body wall a rigid shell, starting from the ordinary resting state, and holds it without muscle activity.

Mechanism. Ultrastructural work shows the standard-to-stiff transition is accompanied by exudation of water from the matrix while a new class of bond forms between fibrils, so the drained, bonded network resists fibril sliding. Eylers' stress-relaxation analysis reaches the same place from the other side: short-term relaxation fits two parallel Maxwell elements, and the catch change sits in the viscous component of the second element, i.e. in how fluid and solids rub, not in the springs. The mucopolysaccharide network itself is randomly coiled polymers crosslinked at discrete bond sites, giving entropy elasticity that a drained network largely loses.

Scale: organism 2 to 60 mm; proposed brick 40 to 120 mm.

References:
- Possible Mechanisms of Stiffness Changes Induced by Stiffeners and Softeners in Catch Connective Tissue of Echinoderms (2023), doi:10.3390/md21030140
- Dynamic connective tissues: The echinoderm paradigm (2020), doi:10.1201/9781003079224-20
- CONNECTIVE TISSUE CATCH IN ECHINODERMS (1984), doi:10.1111/j.1469-185x.1984.tb00409.x
- Energy Expenditure Associated With Softening and Stiffening of Echinoderm Connective Tissue (2012), doi:10.1086/bblv222n2p150

Notes. Overlaps blk_flow_restricted_biphasic_joint_damper, blk_swelling_pressurized_nucleus_core_joint, blk_overlapping_laminate_layer_jamming_sheath and blk_sea_cucumber_dermis_stress_relaxation; the specific new claim is that the last, stiffest step of the ladder is a draining event (bond formation accompanied by water exudation), which maps to a squeeze-and-valve brick rather than to a jamming one. Caveat on evidence strength: the exudation wording is from the review's abstract and its Section 4/5 ultrastructure is past the 20k-character truncation of the fetched text, so it is reported on the authors' summary, not on their figures. Nothing printed by any process in these sources; all print-side numbers are proposed. bio_scale_mm estimated, source silent on size. No embedded instructions found.
