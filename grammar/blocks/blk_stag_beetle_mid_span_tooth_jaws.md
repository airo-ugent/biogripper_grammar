---
id: blk_stag_beetle_mid_span_tooth_jaws
name: Stag beetle mid-span tooth jaws
organism: Cyclommatus metallifer (metallic stag beetle, Lucanidae), male mandibles
structure: Two very large, slender, horizontally curved jaws projecting forward from
  the head, with inner-edge teeth concentrated proximal to mid-span rather than at
  the tip, and a hollow, ribbed cuticular cross-section taken from micro-CT geometry.
function: Males wrestle rivals, clamping and lifting with the jaws. The mid-span teeth
  take most of the contact, and the beetle deliberately under-drives the adductors
  when gripping with the tips to keep the slender weapon from breaking.
mechanism: 'The jaw is a curved cantilever: contact near the tip gives the longest
  moment arm, so the same muscle force raises material stress, and measured tip biting
  comes with 18% lower muscle force than biting at the halfway teeth. FE models show
  the cross-section is stiffened against biting reaction forces yet cannot stop biting
  itself from producing relatively high stresses, and an opponent''s bite from the
  opposite bending sense is resisted about equally. The modulation implies mechanosensors
  in the jaw cuticle, so the design is geometry plus a force limit.'
bio_scale_mm:
- 15.0
- 40.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- servo
parameters:
- name: tooth_contact_position_ratio
  min: 0.3
  max: 0.6
  unit: fraction of jaw length from base
  note: source data point is the halfway teeth (0.5); tip contact is the overloaded
    case
- name: tip_force_limit_pct
  min: 70
  max: 100
  unit: percent of mid-span drive force
  note: measured 18% muscle-force reduction at tip contact
- name: jaw_length_mm
  min: 40
  max: 90
  unit: mm
  note: printed finger span; no mandible length reported
- name: section_wall_mm
  min: 0.8
  max: 3.0
  unit: mm
  note: hollow load-bearing wall, 2-4 perimeters PETG or PLA
- name: tooth_count
  min: 2
  max: 6
  unit: teeth
  note: inner-edge teeth set proximal to mid-span
- name: tooth_rake_deg
  min: 20
  max: 60
  unit: deg
  note: not in source; geometry choice so stock cannot walk forward
- name: jaw_cuticle_modulus_GPa
  min: 5.1
  max: 5.1
  unit: GPa
  note: double indentation; PETG/PLA sit just under it, so match stiffness with section
    depth
- name: bidirectional_bend_robustness
  min: 0.8
  max: 1.2
  unit: stress ratio own bite vs opponent bite
  note: near-symmetric closed section copies this
references:
- doi: 10.1098/rsif.2014.0908
  arxiv: null
  title: Finite-element modelling reveals force modulation of jaw adductors in stag
    beetles
  year: 2014
  resolved: true
- doi: 10.1088/1748-3190/10/4/046006
  arxiv: null
  title: 'Built to fight: variable loading conditions and stress distribution in stag
    beetle jaws'
  year: 2015
  resolved: true
- doi: 10.3390/mi14091772
  arxiv: null
  title: Bioinspiration and Biomimetic Art in Robotic Grippers
  year: 2023
  resolved: true
tags:
- grasp
- reach
- lock
confidence: 0.65
status: verified
restricted: false
notes: 'Measured values used: 18% muscle-force reduction for tip biting versus bites
  with teeth halfway along the mandibles; cuticle Young''s modulus 5.1 GPa (double
  indentation); 1020 FE models, 510 loading directions, sensor density tracking maximal
  material stress; model validated by digital image correlation on living beetles.
  bio_scale_mm [15,40] is an INFERENCE - neither stag-beetle source gives a mandible
  length, so I anchored it on the Lucanus cervus elytron length 24.8 mm (10.3390/insects10120438,
  same family). print_scale_mm 40-90 mm is the longest slender rigid finger that still
  fits a two-jaw cobot head without buckling at the wall thickness above; no robotic
  version was built. The brick is the jaw as a load-carrying lever: contact at mid-span
  teeth plus a symmetric closed section and a force limit near the tip. Overlap: complements
  tip_nail_scoop (rigid leading edge) but no library brick is a toothed position-dependent
  lever jaw. The 2023 survey is cited as negative evidence - grepping its fetched
  text for beetle or mandible terms returns nothing, so no beetle-mandible gripper
  is published; no FDM evidence in any of these three sources.'
provenance:
  query: beetle mandible inspired gripper
  seed: c024
  source: openalex
  worker: c024
  batch: 4
---

# Stag beetle mid-span tooth jaws

Organism: Cyclommatus metallifer (metallic stag beetle, Lucanidae), male mandibles.

Structure. Two very large, slender, horizontally curved jaws projecting forward from the head, with inner-edge teeth concentrated proximal to mid-span rather than at the tip, and a hollow, ribbed cuticular cross-section taken from micro-CT geometry.

Function. Males wrestle rivals, clamping and lifting with the jaws. The mid-span teeth take most of the contact, and the beetle deliberately under-drives the adductors when gripping with the tips to keep the slender weapon from breaking.

Mechanism. The jaw is a curved cantilever: contact near the tip gives the longest moment arm, so the same muscle force raises material stress, and measured tip biting comes with 18% lower muscle force than biting at the halfway teeth. FE models show the cross-section is stiffened against biting reaction forces yet cannot stop biting itself from producing relatively high stresses, and an opponent's bite from the opposite bending sense is resisted about equally. The modulation implies mechanosensors in the jaw cuticle, so the design is geometry plus a force limit.

Scale: organism 15 to 40 mm; proposed brick 40 to 90 mm.

References:
- Finite-element modelling reveals force modulation of jaw adductors in stag beetles (2014), doi:10.1098/rsif.2014.0908
- Built to fight: variable loading conditions and stress distribution in stag beetle jaws (2015), doi:10.1088/1748-3190/10/4/046006
- Bioinspiration and Biomimetic Art in Robotic Grippers (2023), doi:10.3390/mi14091772

Notes. Measured values used: 18% muscle-force reduction for tip biting versus bites with teeth halfway along the mandibles; cuticle Young's modulus 5.1 GPa (double indentation); 1020 FE models, 510 loading directions, sensor density tracking maximal material stress; model validated by digital image correlation on living beetles. bio_scale_mm [15,40] is an INFERENCE - neither stag-beetle source gives a mandible length, so I anchored it on the Lucanus cervus elytron length 24.8 mm (10.3390/insects10120438, same family). print_scale_mm 40-90 mm is the longest slender rigid finger that still fits a two-jaw cobot head without buckling at the wall thickness above; no robotic version was built. The brick is the jaw as a load-carrying lever: contact at mid-span teeth plus a symmetric closed section and a force limit near the tip. Overlap: complements tip_nail_scoop (rigid leading edge) but no library brick is a toothed position-dependent lever jaw. The 2023 survey is cited as negative evidence - grepping its fetched text for beetle or mandible terms returns nothing, so no beetle-mandible gripper is published; no FDM evidence in any of these three sources.
