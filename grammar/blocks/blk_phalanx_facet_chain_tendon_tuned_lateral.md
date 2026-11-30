---
id: blk_phalanx_facet_chain_tendon_tuned_lateral
name: Phalanx facet chain tendon-tuned lateral stiffness
organism: Homo sapiens (finger phalanx, whose head and base the source simplifies
  into semi-cylindrical bulge and socket)
structure: Two rigid chains run along the flanks of a soft bending chamber. Each chain
  is a row of bone-like segments with semi-cylindrical bulge-and-concavity mating
  faces, perforated along the cylinder tangent and strung on fishing line that loops
  through two pulleys to a pre-tension slider riding in a rear plate.
function: The phalangeal heads stop the finger splaying sideways under pinch load
  while still letting it curl. In the actuator the same facets raise lateral stiffness
  up to 4.2 times over the identical actuator without them, while disturbing the bent
  shape by less than 1.5 mm of distal displacement.
mechanism: Pulling the rope presses adjacent semi-cylindrical faces together, and
  their adduction limit turns the whole chain into one curved cantilever beam whose
  stiffness follows the aspect ratio of the contact cross-section and rises with bending
  angle once that ratio exceeds 1. Slackening the rope returns every interface to
  a free revolute joint, so lateral stiffness is tuned independently of shape. Bending
  stiffness is tuned separately by the antagonistic air-and-tendon pair, 0.23 to 0.70
  N/mm.
bio_scale_mm:
- 20.0
- 70.0
print_scale_mm:
- 35.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Bone-like chains with PLA slider and PLA rear plate and chute, nylon pre-tension
  mechanism and nylon pulleys, strung on fishing line, fitted into a chamber cast
  from Dragon Skin 20/30 silicone (Smooth-On) around a sacrificial wax core with embedded
  nylon mesh and cast-on cover layers; the process for the PLA and nylon parts is
  not stated, Lin/Xiao/Guo 2022-2023
actuation:
- tendon
- pneumatic
- passive
parameters:
- name: facet cross-section aspect ratio
  min: 0.25
  max: 2.0
  unit: ratio
  note: modelled range; stiffness grows with bend angle above 1, the design picks
    1
- name: rope pre-tension
  min: 0
  max: 20
  unit: N
  note: applied as hanging masses of 0 to 2 kg over pulleys (about 10 N in the gripper
    demo)
- name: facet radius
  min: 3
  max: 10
  unit: mm
  note: not reported by the source; my scale for a finger-flank rail, set by the chamber
    it sits against
- name: segments per chain
  min: 3
  max: 8
  unit: count
  note: not stated; enough segments for the chain to follow the bent chamber
- name: bending stiffness window
  min: 0.23
  max: 0.7
  unit: N/mm
  note: 1.9 to 3.0 times by air-tendon antagonism
- name: lateral stiffness gain
  min: 1.2
  max: 4.2
  unit: x
  note: 1.2-2.1 times by rope tension alone at fixed pressure, up to 4.2 times versus
    no facet chain
- name: working pressure
  min: 55
  max: 85
  unit: kPa
  note: test range up to the maximum allowable pressure
- name: allowed distal error from the chain
  min: 0
  max: 1.5
  unit: mm
  note: measured influence of the tightened chain on the bent shape
references:
- doi: 10.1109/iros55552.2023.10341730
  arxiv: '2205.07219'
  title: Design and Stiffness Analysis of a Bio-Inspired Soft Actuator with Bi-Direction
    Tunable Stiffness Property
  year: 2023
  resolved: true
tags:
- stiffen
- lock
- grasp
- wrap
confidence: 0.7
status: verified
restricted: false
notes: 'The hit list dates this work 2022 (arXiv v1); I use 2023 because the full
  text is arXiv:2205.07219v3 dated 02 Aug 2023 and the DOI is the IROS 2023 record,
  and the same paper also appears in the hits as an unabstracted arXiv entry (''A
  Soft-rigid Hybrid Actuator with Multi-direction Tunable Stiffness Property''), which
  I did not card separately. Overlap: blk_revolute_zygapophyseal_shear_interlock,
  blk_osteoderm_suture_interlocking_hinge and blk_concave_vertebral_centrum_socket_joint
  all card bulge-and-socket vertebral facets; blk_balanced_two_tendon_stiffness_control
  and blk_antagonistic_co_contraction_finger card antagonistic stiffening. The new
  content is the decoupling itself with numbers (lateral 1.2-4.2x, bending 1.9-3.0x,
  shape error <1.5 mm) and the aspect-ratio design rule for the facet cross-section.
  FDM evidence is absent on purpose: the chamber is silicone-cast and the PLA slider/plate
  and nylon pulleys are described without any printing process, so they go in other_print_evidence
  only. The source reports no anatomical or segment dimensions, so bio_scale_mm and
  the facet radius and segment count are my proposed scale, not measurements; print_scale_mm
  is inferred from what the four-finger gripper handled (47 g egg, 261 g tomato, 2221
  g watermelon, 200 mm pipe, 2358 g horizontal lift). For a printed brick the semi-cylindrical
  facets print directly in PETG or PLA and the rope can be a monofilament tendon,
  so the silicone chamber is droppable - the card is the flank rail, not the actuator
  body.'
provenance:
  query: topologically interlocked structure tunable stiffness tendon
  seed: j020
  source: s2
  worker: j020
  batch: 3
---

# Phalanx facet chain tendon-tuned lateral stiffness

Organism: Homo sapiens (finger phalanx, whose head and base the source simplifies into semi-cylindrical bulge and socket).

Structure. Two rigid chains run along the flanks of a soft bending chamber. Each chain is a row of bone-like segments with semi-cylindrical bulge-and-concavity mating faces, perforated along the cylinder tangent and strung on fishing line that loops through two pulleys to a pre-tension slider riding in a rear plate.

Function. The phalangeal heads stop the finger splaying sideways under pinch load while still letting it curl. In the actuator the same facets raise lateral stiffness up to 4.2 times over the identical actuator without them, while disturbing the bent shape by less than 1.5 mm of distal displacement.

Mechanism. Pulling the rope presses adjacent semi-cylindrical faces together, and their adduction limit turns the whole chain into one curved cantilever beam whose stiffness follows the aspect ratio of the contact cross-section and rises with bending angle once that ratio exceeds 1. Slackening the rope returns every interface to a free revolute joint, so lateral stiffness is tuned independently of shape. Bending stiffness is tuned separately by the antagonistic air-and-tendon pair, 0.23 to 0.70 N/mm.

Scale: organism 20 to 70 mm; proposed brick 35 to 80 mm.

Other print evidence (not FDM):
- Bone-like chains with PLA slider and PLA rear plate and chute, nylon pre-tension mechanism and nylon pulleys, strung on fishing line, fitted into a chamber cast from Dragon Skin 20/30 silicone (Smooth-On) around a sacrificial wax core with embedded nylon mesh and cast-on cover layers; the process for the PLA and nylon parts is not stated, Lin/Xiao/Guo 2022-2023

References:
- Design and Stiffness Analysis of a Bio-Inspired Soft Actuator with Bi-Direction Tunable Stiffness Property (2023), doi:10.1109/iros55552.2023.10341730

Notes. The hit list dates this work 2022 (arXiv v1); I use 2023 because the full text is arXiv:2205.07219v3 dated 02 Aug 2023 and the DOI is the IROS 2023 record, and the same paper also appears in the hits as an unabstracted arXiv entry ('A Soft-rigid Hybrid Actuator with Multi-direction Tunable Stiffness Property'), which I did not card separately. Overlap: blk_revolute_zygapophyseal_shear_interlock, blk_osteoderm_suture_interlocking_hinge and blk_concave_vertebral_centrum_socket_joint all card bulge-and-socket vertebral facets; blk_balanced_two_tendon_stiffness_control and blk_antagonistic_co_contraction_finger card antagonistic stiffening. The new content is the decoupling itself with numbers (lateral 1.2-4.2x, bending 1.9-3.0x, shape error <1.5 mm) and the aspect-ratio design rule for the facet cross-section. FDM evidence is absent on purpose: the chamber is silicone-cast and the PLA slider/plate and nylon pulleys are described without any printing process, so they go in other_print_evidence only. The source reports no anatomical or segment dimensions, so bio_scale_mm and the facet radius and segment count are my proposed scale, not measurements; print_scale_mm is inferred from what the four-finger gripper handled (47 g egg, 261 g tomato, 2221 g watermelon, 200 mm pipe, 2358 g horizontal lift). For a printed brick the semi-cylindrical facets print directly in PETG or PLA and the rope can be a monofilament tendon, so the silicone chamber is droppable - the card is the flank rail, not the actuator body.
