---
id: blk_ball_and_socket_variable_stiffness
name: Ball-and-socket variable-stiffness tarsal chain
organism: Mecynorhina torquata (flower beetle), five-tarsomere foreleg tarsus
structure: A chain of five hollow-cylinder tarsomeres, each joined to the next in
  a ball-and-socket configuration, with an elastic membrane spanning the ventral side
  of the joints and one flexor tendon running the whole length of the chain; the claws
  hang off the last segment.
function: Lets the foot close like a hand around deep depressions and mesh apertures
  while relaxed, then hold a rigid bent posture under load, so the beetle grips firmly
  yet still draws its claws out of a net. Two mm heat-shrink tubing over the tarsus,
  which fixes the stiffness high, made the animal struggle to withdraw its claws.
mechanism: 'Tendon pull curls the chain and pre-loads it: balls seat in their sockets
  in compression and the ventral membrane goes taut, so the same structure is compliant
  in swing and stiff in stance from a single actuator. Cutting the membrane of the
  third tarsomere left the claws unable to attach securely, i.e. compliance without
  the joint''s elastic element is useless. A printed multi-bending-part version reaches
  0.07-0.495 N/mm by trajectory planning of the claw ends alone, one actuation switching
  between the two states.'
bio_scale_mm:
- 2.5
- 5.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Artificial tarsus of five segments with ball-and-socket articulations bent downwards,
  ABS printed on an ANYCUBIC Photon Mono (resin MSLA), string tendon plus steel compression
  springs, Tran-Ngoc 2022
- Mesh-crawling robot tarsus with multiple bending parts, stiffness 0.07-0.495 N/mm,
  fabrication process not stated in the abstract, Chen 2024
actuation:
- tendon
- passive
parameters:
- name: tarsomere_count
  min: 3
  max: 6
  unit: count
  note: 5 tarsomeres in M. torquata; the artificial tarsus is tracked at its fifth
    segment T5 (Tran-Ngoc 2022)
- name: chain_bending_stiffness_N_per_mm
  min: 0.07
  max: 0.495
  unit: N/mm
  note: stiffness window of the variable-stiffness tarsus, switched by claw-end trajectory
    planning alone (Chen 2024)
- name: segment_pitch_mm
  min: 3
  max: 8
  unit: mm
  note: 20 mm printed tarsus over 5 segments implies ~4 mm; range is the brick proposal
- name: ball_joint_dia_mm
  min: 2
  max: 5
  unit: mm
  note: proposed for a 20-60 mm brick; the source reports the joint shape, not its
    diameter
- name: ventral_membrane_wall_mm
  min: 0.8
  max: 2.0
  unit: mm
  note: proposed TPU stand-in for the membrane whose excision destroyed secure attachment
- name: tendon_return_spring_rate_N_per_mm
  min: 0.54
  max: 0.54
  unit: N/mm
  note: steel compression spring between segments, 4.5 mm outer diameter (Tran-Ngoc
    2022)
- name: payload_g
  min: 10
  max: 40
  unit: g
  note: load swept on the mesh crawler; average crawling speed did not drop significantly
    across this 4x range once the tarsus was stiff (Chen 2024)
references:
- doi: 10.1088/1748-3190/ac78b5
  arxiv: null
  title: A robotic leg inspired from an insect leg
  year: 2022
  resolved: true
- doi: 10.1109/robio64047.2024.10907559
  arxiv: null
  title: Design of a Mesh Crawling Robot with Beetle-Inspired Variable Stiffness Tarsus
  year: 2024
  resolved: true
- doi: 10.1109/icra46639.2022.9812229
  arxiv: null
  title: A beetle-claw inspired miniature mesh climbing robot
  year: 2022
  resolved: true
- doi: 10.1109/tmrb.2023.3336966
  arxiv: null
  title: Toward the Smooth Mesh Climbing of a Miniature Robot Using Bioinspired Soft
    and Expandable Claws
  year: 2023
  resolved: true
tags:
- conform
- stiffen
- wrap
- lock
- grasp
confidence: 0.8
status: verified
restricted: false
notes: 'Measured values: stiffness 0.07-0.495 N/mm (Chen 2024); payload 10 g to 40
  g with no significant speed loss; beetle tarsus bending 55.7 +/- 4.4 deg (mesh)
  vs 27.7 +/- 5.4 deg (solid); spring 0.54 N/mm at 4.5 mm OD; mesh 2 mm hexagonal
  polyester under the animal, 25 mm nylon square under the printed tarsus. The ICRA
  2022 abstract independently credits ''stiffness-variable tarsi and expandable hooks''
  for slip-free, snag-free mesh walking, and climbing at 26.18 mm/s (0.3 body lengths/s)
  on 30 deg mesh, 37.5 mm/s on a 55 deg rough slope. Overlaps: this is the insect
  version of jamming_string (tension-jammed compliant chain, blk_tendon_jammed_compliant_bead_hinge)
  - the difference is that the beetle switch is geometric ball-into-socket seating
  plus a ventral membrane, not granular jamming, so it needs no vacuum and no beads;
  also overlaps flexure (blk_insect_tarsus_pad_finger_chain, blk_print_in_place_notched_tarsal_chain)
  and vertebra chains, and shares the stiffness-set-by-actuation idea with wrist_buckle_ring''s
  buckling bimodal stiffness. New parameters it adds: the measured 0.07-0.495 N/mm
  stiffness span and the 4x payload invariance, which no existing brick carries. NO
  FDM EVIDENCE for either tarsus build (resin ABS named in Tran-Ngoc 2022; process
  unstated in Chen 2024). Print scale 20-60 mm = a finger or two-segment finger brick
  at the size the sources actually built.'
provenance:
  query: beetle claw inspired robot
  seed: c030
  source: openalex
  worker: c030
  batch: 4
---

# Ball-and-socket variable-stiffness tarsal chain

Organism: Mecynorhina torquata (flower beetle), five-tarsomere foreleg tarsus.

Structure. A chain of five hollow-cylinder tarsomeres, each joined to the next in a ball-and-socket configuration, with an elastic membrane spanning the ventral side of the joints and one flexor tendon running the whole length of the chain; the claws hang off the last segment.

Function. Lets the foot close like a hand around deep depressions and mesh apertures while relaxed, then hold a rigid bent posture under load, so the beetle grips firmly yet still draws its claws out of a net. Two mm heat-shrink tubing over the tarsus, which fixes the stiffness high, made the animal struggle to withdraw its claws.

Mechanism. Tendon pull curls the chain and pre-loads it: balls seat in their sockets in compression and the ventral membrane goes taut, so the same structure is compliant in swing and stiff in stance from a single actuator. Cutting the membrane of the third tarsomere left the claws unable to attach securely, i.e. compliance without the joint's elastic element is useless. A printed multi-bending-part version reaches 0.07-0.495 N/mm by trajectory planning of the claw ends alone, one actuation switching between the two states.

Scale: organism 2.5 to 5 mm; proposed brick 20 to 60 mm.

Other print evidence (not FDM):
- Artificial tarsus of five segments with ball-and-socket articulations bent downwards, ABS printed on an ANYCUBIC Photon Mono (resin MSLA), string tendon plus steel compression springs, Tran-Ngoc 2022
- Mesh-crawling robot tarsus with multiple bending parts, stiffness 0.07-0.495 N/mm, fabrication process not stated in the abstract, Chen 2024

References:
- A robotic leg inspired from an insect leg (2022), doi:10.1088/1748-3190/ac78b5
- Design of a Mesh Crawling Robot with Beetle-Inspired Variable Stiffness Tarsus (2024), doi:10.1109/robio64047.2024.10907559
- A beetle-claw inspired miniature mesh climbing robot (2022), doi:10.1109/icra46639.2022.9812229
- Toward the Smooth Mesh Climbing of a Miniature Robot Using Bioinspired Soft and Expandable Claws (2023), doi:10.1109/tmrb.2023.3336966

Notes. Measured values: stiffness 0.07-0.495 N/mm (Chen 2024); payload 10 g to 40 g with no significant speed loss; beetle tarsus bending 55.7 +/- 4.4 deg (mesh) vs 27.7 +/- 5.4 deg (solid); spring 0.54 N/mm at 4.5 mm OD; mesh 2 mm hexagonal polyester under the animal, 25 mm nylon square under the printed tarsus. The ICRA 2022 abstract independently credits 'stiffness-variable tarsi and expandable hooks' for slip-free, snag-free mesh walking, and climbing at 26.18 mm/s (0.3 body lengths/s) on 30 deg mesh, 37.5 mm/s on a 55 deg rough slope. Overlaps: this is the insect version of jamming_string (tension-jammed compliant chain, blk_tendon_jammed_compliant_bead_hinge) - the difference is that the beetle switch is geometric ball-into-socket seating plus a ventral membrane, not granular jamming, so it needs no vacuum and no beads; also overlaps flexure (blk_insect_tarsus_pad_finger_chain, blk_print_in_place_notched_tarsal_chain) and vertebra chains, and shares the stiffness-set-by-actuation idea with wrist_buckle_ring's buckling bimodal stiffness. New parameters it adds: the measured 0.07-0.495 N/mm stiffness span and the 4x payload invariance, which no existing brick carries. NO FDM EVIDENCE for either tarsus build (resin ABS named in Tran-Ngoc 2022; process unstated in Chen 2024). Print scale 20-60 mm = a finger or two-segment finger brick at the size the sources actually built.
