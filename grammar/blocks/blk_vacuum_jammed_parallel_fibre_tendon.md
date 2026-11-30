---
id: blk_vacuum_jammed_parallel_fibre_tendon
name: Vacuum-jammed parallel-fibre tendon
organism: None reported as an organism (engineered fibre bundle); the sources' biological
  framing is the vertebrate muscle-tendon unit and the human preflex
structure: A hexagonally packed bundle of 18 straight cylindrical fibres, 1.5-3.0
  mm in diameter and 80 mm long, potted at both ends into rigid end plates (fixed-bundle
  type), one plate bored for a vacuum line, with an airtight pleated sleeve stretched
  over the bundle. Total unit length 120 mm including the caps.
function: A modular compliant tendon whose stiffness and damping are set by pressure
  rather than by its geometry, used in series with a joint drive so the joint keeps
  its full range of motion. The authors present it as a generic part that can be moved
  between joints (knee, ankle), i.e. one brick that stiffens whatever joint it is
  fitted to.
mechanism: At atmospheric pressure the fibres slide over each other inside the sleeve,
  so the bundle takes extension at low force. Under vacuum (50 kPa below atmosphere
  in the reported tests) the sleeve contracts radially and clamps the bundle, so inter-fibre
  friction must be broken before any fibre slips; mean peak tensile force rose from
  23.3 N to 50.2 N over that pressure range in the 2021 unit, and 16-43 % across the
  fibre diameters and layer counts tested in the 2023 paper. Hysteresis grows with
  the clamp pressure, so the same element is a tunable Coulomb-friction damper as
  well as a tunable spring.
bio_scale_mm:
- 80.0
- 120.0
print_scale_mm:
- 50.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Fibres and rigid end plates printed as one multi-material part, PolyJet (Stratasys
  Connex3 Objet500; Vero Shore D caps, Agilus30 and Vero/Agilus30 blend fibres, SUP706
  soluble support between fibres), Liow 2023 and Brett 2021
- Concertina membrane cast in silicone rubber Ecoflex 00-30 and stretched over the
  printed bundle (not a print), Liow 2023
actuation:
- tendon
- vacuum
- passive
parameters:
- name: fibre_diameter
  min: 1.5
  max: 3.0
  unit: mm
  note: tested at 1.5 / 2.0 / 2.5 / 3.0 mm; larger diameter and more layers both raise
    force
- name: fibre_layers_hexagonal
  min: 3
  max: 5
  unit: count
  note: concentric hexagonal layers; 1.5 mm fibres at 3 layers gave 13.1 N unjammed,
    5 layers gave 48.0 N
- name: fibre_length
  min: 80
  max: 80
  unit: mm
  note: 2023 unit; 18 fibres in the 2021 unit
- name: unit_length_over_caps
  min: 120
  max: 120
  unit: mm
  note: includes both rigid end plates
- name: vacuum_gauge
  min: 0
  max: 50
  unit: kPa
  note: relative to atmosphere; stiffness rises roughly linearly above the first small
    step
- name: tensile_extension
  min: 0
  max: 20
  unit: mm
  note: characterised at 5 mm/s over 5 cycles
- name: peak_tensile_force
  min: 13.1
  max: 106.7
  unit: N
  note: lowest unjammed small bundle to largest jammed bundle at 20 mm
- name: packing_arrangement
  min: null
  max: null
  unit: null
  note: hexagonal chosen over round or square packing for higher fibre-to-fibre contact
    area and therefore higher jamming force
references:
- doi: null
  arxiv: '2308.01758'
  title: A Compliant Robotic Leg Based on Fibre Jamming
  year: 2023
  resolved: true
- doi: null
  arxiv: '2109.04681'
  title: 'Jammkle: Fibre jamming 3D printed multi-material tendons and their application
    in a robotic ankle'
  year: 2021
  resolved: true
tags:
- stiffen
- lock
- conform
- grasp
confidence: 0.62
status: verified
restricted: false
notes: 'Fibre jamming itself is a new mechanism family for this library: the existing
  jamming cards are granular/bead (jamming_string / blk_beaded_string, blk_compliant_bead_jamming_hinge,
  blk_granular_jamming_growing_spine), layer/laminate (blk_layer_jammed_printed_lamina_finger,
  blk_overlapping_laminate_layer_jamming, blk_cross_layer_jamming_finger_body, blk_rotational_layer_jamming_printed_finger,
  blk_armadillo_osteoderm_layer_jamming) and fabric/particle (blk_particle_fibre_jamming_self_lock,
  blk_vacuum_jammed_interlocked_printed_fabric_palm, blk_tendon_driven_finger_with_jamming_sheath).
  Closest relative is blk_particle_fibre_jamming_self_lock, which mixes particles
  with fibres; this card is a pure parallel-fibre bundle with measured force data,
  which the library does not carry. NO FDM EVIDENCE: both papers print on a PolyJet
  multi-material machine, so the TPU/PETG/PLA route is my proposal, not their result
  - the plausible FDM build is bridged or vertical TPU rods (as in the existing printed-bristle
  work) snap-potted in PETG or PLA caps, with a printed TPU sleeve; the commercial
  monofilament alternative would leave little of the brick printed. bio_scale_mm holds
  no organism measurement because the source reports none - those are its own 80 mm
  fibre / 120 mm unit lengths, which is the size of the biological tendon the authors
  abstract. print_scale_mm keeps 120 mm for a wrist-level series element and 50 mm
  as my fingertip/knuckle downscale at unchanged fibre diameter, since 1.5-3.0 mm
  TPU rods print directly. Class caveat: this seed''s class is stiffness switching
  by tendon or servo, but the switch here is vacuum; a tendon-pulled sleeve that squeezes
  the bundle instead of pressure would fit the class better and is NOT evidenced by
  either paper. Confidence 0.62 reflects an easy geometry print and an unproven airtightness
  requirement.'
provenance:
  query: fibre jamming
  seed: j008
  source: arxiv
  worker: j008
  batch: 3
---

# Vacuum-jammed parallel-fibre tendon

Organism: None reported as an organism (engineered fibre bundle); the sources' biological framing is the vertebrate muscle-tendon unit and the human preflex.

Structure. A hexagonally packed bundle of 18 straight cylindrical fibres, 1.5-3.0 mm in diameter and 80 mm long, potted at both ends into rigid end plates (fixed-bundle type), one plate bored for a vacuum line, with an airtight pleated sleeve stretched over the bundle. Total unit length 120 mm including the caps.

Function. A modular compliant tendon whose stiffness and damping are set by pressure rather than by its geometry, used in series with a joint drive so the joint keeps its full range of motion. The authors present it as a generic part that can be moved between joints (knee, ankle), i.e. one brick that stiffens whatever joint it is fitted to.

Mechanism. At atmospheric pressure the fibres slide over each other inside the sleeve, so the bundle takes extension at low force. Under vacuum (50 kPa below atmosphere in the reported tests) the sleeve contracts radially and clamps the bundle, so inter-fibre friction must be broken before any fibre slips; mean peak tensile force rose from 23.3 N to 50.2 N over that pressure range in the 2021 unit, and 16-43 % across the fibre diameters and layer counts tested in the 2023 paper. Hysteresis grows with the clamp pressure, so the same element is a tunable Coulomb-friction damper as well as a tunable spring.

Scale: organism 80 to 120 mm; proposed brick 50 to 120 mm.

Other print evidence (not FDM):
- Fibres and rigid end plates printed as one multi-material part, PolyJet (Stratasys Connex3 Objet500; Vero Shore D caps, Agilus30 and Vero/Agilus30 blend fibres, SUP706 soluble support between fibres), Liow 2023 and Brett 2021
- Concertina membrane cast in silicone rubber Ecoflex 00-30 and stretched over the printed bundle (not a print), Liow 2023

References:
- A Compliant Robotic Leg Based on Fibre Jamming (2023), arXiv:2308.01758
- Jammkle: Fibre jamming 3D printed multi-material tendons and their application in a robotic ankle (2021), arXiv:2109.04681

Notes. Fibre jamming itself is a new mechanism family for this library: the existing jamming cards are granular/bead (jamming_string / blk_beaded_string, blk_compliant_bead_jamming_hinge, blk_granular_jamming_growing_spine), layer/laminate (blk_layer_jammed_printed_lamina_finger, blk_overlapping_laminate_layer_jamming, blk_cross_layer_jamming_finger_body, blk_rotational_layer_jamming_printed_finger, blk_armadillo_osteoderm_layer_jamming) and fabric/particle (blk_particle_fibre_jamming_self_lock, blk_vacuum_jammed_interlocked_printed_fabric_palm, blk_tendon_driven_finger_with_jamming_sheath). Closest relative is blk_particle_fibre_jamming_self_lock, which mixes particles with fibres; this card is a pure parallel-fibre bundle with measured force data, which the library does not carry. NO FDM EVIDENCE: both papers print on a PolyJet multi-material machine, so the TPU/PETG/PLA route is my proposal, not their result - the plausible FDM build is bridged or vertical TPU rods (as in the existing printed-bristle work) snap-potted in PETG or PLA caps, with a printed TPU sleeve; the commercial monofilament alternative would leave little of the brick printed. bio_scale_mm holds no organism measurement because the source reports none - those are its own 80 mm fibre / 120 mm unit lengths, which is the size of the biological tendon the authors abstract. print_scale_mm keeps 120 mm for a wrist-level series element and 50 mm as my fingertip/knuckle downscale at unchanged fibre diameter, since 1.5-3.0 mm TPU rods print directly. Class caveat: this seed's class is stiffness switching by tendon or servo, but the switch here is vacuum; a tendon-pulled sleeve that squeezes the bundle instead of pressure would fit the class better and is NOT evidenced by either paper. Confidence 0.62 reflects an easy geometry print and an unproven airtightness requirement.
