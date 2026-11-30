---
id: blk_pillar_foot_with_load_graded_tethers
name: Pillar foot with load-graded tethers
organism: Elephantidae (manus and pes of Loxodonta africana, Elephas maximus)
structure: 'The elephant forefoot is a close-packed pillar: limb and foot bones with
  little angulation stack along the limb axis inside a dense envelope of tendons,
  ligaments and the fibrous cushion, whereas the hind foot is a more tripod-like arrangement
  with notably more robust tendons.'
function: The column transmits most of the body weight along the limb axis through
  the joints with minimal bending, and the tensioned tendon envelope keeps the stacked
  segments from splaying apart. Ankle tendon cross-sections grow far faster with body
  mass than wrist ones, matching the different loading of the two limbs.
mechanism: 'The stacked rigid segments carry axial compression while the pre-tensioned
  fibre sleeve around them carries bending and shear, so the element is limp until
  loaded and rigid under it. Grading the tether cross-section along the length puts
  extra material where the load is highest: long digital extensor area scales with
  body mass to the 1.08, extensor carpi ulnaris only to 0.69. Because the sleeve works
  in tension only, stiffness rises with load, a self-stiffening pillar rather than
  a hinge.'
bio_scale_mm:
- 150.0
- 300.0
print_scale_mm:
- 60.0
- 130.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: tether cross-sectional area scaling exponent vs body mass
  min: 0.69
  max: 1.08
  unit: exponent
  note: wrist extensor carpi ulnaris 0.69 to ankle long digital extensor 1.08 (Miller
    2007); the sizing rule for grading a printed tether along a finger
- name: predigit cross-sectional area scaling exponent
  min: 0.73
  max: 0.82
  unit: exponent
  note: the embedded support member also scales above isometry (Miller 2007)
- name: forelimb share of body weight
  min: 60
  max: 70
  unit: '%'
  note: elephants carry more than 60% of their mass in the forelimbs (Miller 2016);
    bias the front element's tether area accordingly
- name: segment count in the column
  min: 2
  max: 6
  unit: count
  note: proposed
- name: segment interface angle
  min: 0
  max: 8
  unit: deg
  note: near-flat interfaces keep force axial (Miller 2016 notes little angulation
    in normal elephants)
- name: column diameter
  min: 14
  max: 40
  unit: mm
  note: proposed for a finger or wrist-scale element
- name: sleeve wall thickness
  min: 1
  max: 4
  unit: mm
  note: proposed; the tension-only envelope
- name: tether pretension
  min: null
  max: null
  unit: N
  note: not quantified anywhere in the seed's sources; must be set by test
references:
- doi: 10.1098/rsif.2007.1220
  arxiv: null
  title: Ontogenetic scaling of foot musculoskeletal anatomy in elephants
  year: 2007
  resolved: true
- doi: 10.1371/journal.pone.0155223
  arxiv: null
  title: Housing and Demographic Risk Factors Impacting Foot and Musculoskeletal Health
    in African Elephants [Loxodonta africana] and Asian Elephants [Elephas maximus]
    in North American Zoos
  year: 2016
  resolved: true
- doi: 10.1126/science.1211437
  arxiv: null
  title: 'From Flat Foot to Fat Foot: Structure, Ontogeny, Function, and Evolution
    of Elephant “Sixth Toes”'
  year: 2011
  resolved: true
tags:
- stiffen
- lock
- grasp
confidence: 0.55
status: parked
restricted: false
notes: 'Overlap is heavy: blk_pretensioned_tension_only_spine_chain, blk_beaded_string
  (the jamming_string brick), blk_armadillo_osteoderm_layer_jamming, blk_cross_layer_jamming_finger_body,
  blk_four_phalanx_tendon_finger_with_spine_modules and the vertebral-chain cards.
  Keep this card only for the numbers, which the existing chains do not carry: measured
  cross-sectional-area scaling exponents for tension members and the fore/hind load
  split, i.e. how much tether to put where along a printed column, plus the elephant
  manus as a compression pillar with a buried strut rather than a flexing chain. Lower
  confidence than the strut card because a tensioned sleeve with graded tether area
  is fiddly to print and tune, and because reading the pillar as a gripper link or
  wrist element is my inference, not the sources''. No printed or robotic version
  in any source.'
provenance:
  query: elephant foot pad structure
  seed: z004
  source: openalex
  worker: z004
  batch: 2
---

# Pillar foot with load-graded tethers

Organism: Elephantidae (manus and pes of Loxodonta africana, Elephas maximus).

Structure. The elephant forefoot is a close-packed pillar: limb and foot bones with little angulation stack along the limb axis inside a dense envelope of tendons, ligaments and the fibrous cushion, whereas the hind foot is a more tripod-like arrangement with notably more robust tendons.

Function. The column transmits most of the body weight along the limb axis through the joints with minimal bending, and the tensioned tendon envelope keeps the stacked segments from splaying apart. Ankle tendon cross-sections grow far faster with body mass than wrist ones, matching the different loading of the two limbs.

Mechanism. The stacked rigid segments carry axial compression while the pre-tensioned fibre sleeve around them carries bending and shear, so the element is limp until loaded and rigid under it. Grading the tether cross-section along the length puts extra material where the load is highest: long digital extensor area scales with body mass to the 1.08, extensor carpi ulnaris only to 0.69. Because the sleeve works in tension only, stiffness rises with load, a self-stiffening pillar rather than a hinge.

Scale: organism 150 to 300 mm; proposed brick 60 to 130 mm.

References:
- Ontogenetic scaling of foot musculoskeletal anatomy in elephants (2007), doi:10.1098/rsif.2007.1220
- Housing and Demographic Risk Factors Impacting Foot and Musculoskeletal Health in African Elephants [Loxodonta africana] and Asian Elephants [Elephas maximus] in North American Zoos (2016), doi:10.1371/journal.pone.0155223
- From Flat Foot to Fat Foot: Structure, Ontogeny, Function, and Evolution of Elephant “Sixth Toes” (2011), doi:10.1126/science.1211437

Notes. Overlap is heavy: blk_pretensioned_tension_only_spine_chain, blk_beaded_string (the jamming_string brick), blk_armadillo_osteoderm_layer_jamming, blk_cross_layer_jamming_finger_body, blk_four_phalanx_tendon_finger_with_spine_modules and the vertebral-chain cards. Keep this card only for the numbers, which the existing chains do not carry: measured cross-sectional-area scaling exponents for tension members and the fore/hind load split, i.e. how much tether to put where along a printed column, plus the elephant manus as a compression pillar with a buried strut rather than a flexing chain. Lower confidence than the strut card because a tensioned sleeve with graded tether area is fiddly to print and tune, and because reading the pillar as a gripper link or wrist element is my inference, not the sources'. No printed or robotic version in any source.
