---
id: blk_dorsal_extensor_hood_reticular_web
name: Dorsal extensor hood reticular web
organism: Homo sapiens (human finger, digits 2-5)
structure: A flat web of the long extensor tendon over the metacarpophalangeal joint
  and proximal phalanx that splits into a central slip onto the middle phalanx and
  two lateral bands wrapping the PIP, rejoining as the terminal tendon on the distal
  phalanx. Fibers of the interossei and lumbrical insert into the sides of this web.
function: It extends both interphalangeal joints from one proximal pull while the
  intrinsic muscles abduct, adduct and flex the MCP through the same web. During grasping
  it spreads load so fingertip force is available in many directions and contact pressure
  is distributed over a larger area.
mechanism: 'The load path is a net of crossing slips with finite stiffness rather
  than a single line, so tension settles where the network geometry puts it; forces
  and deformations throughout the web can be recovered from measured posture by minimising
  total potential energy. In finite-element grasping, deleting the hood costs 15.94%
  of grasp quality and deleting a lateral band 8.54%, and a finger modelled with a
  reticular instead of a linear extensor gains 30.9% (theoretical) to 146.4% (experimentally
  measured) more feasible fingertip force in 3-D. Compliant printed material is adequate:
  halving tendon modulus loses 7.5% of grasp quality while stiffening beyond +50%
  adds nothing, and the web slides dorsally at a friction coefficient near 0.4.'
bio_scale_mm:
- 40.0
- 75.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- servo
parameters:
- name: web span along finger
  min: 40
  max: 75
  unit: mm
  note: MCP to DIP insertion of one slip; printed sleeve 30-70 mm
- name: slips crossing the joint
  min: 3
  max: 9
  unit: count
  note: central slip, two lateral bands, plus oblique web fibers
- name: band width
  min: 2
  max: 5
  unit: mm
  note: lateral band / terminal slip scale; FDM minimum is nozzle-limited
- name: sleeve wall thickness
  min: 0.8
  max: 3
  unit: mm
  note: design value for a printed dorsal web
- name: grasp quality lost if omitted
  min: 8.54
  max: 15.94
  unit: '%'
  note: lateral band vs hood removal, Wei 2022 finite-element grasping
- name: tendon modulus change vs baseline
  min: -50
  max: 50
  unit: '%'
  note: quality loss 7.5% at -50%; effect plateaus above +50%, so soft filament is
    fine
- name: dorsal sliding friction coefficient
  min: 0.3
  max: 0.5
  unit: '-'
  note: soft tissue on bone, 0.4 used in the FE model
- name: fingertip feasible force gain vs single tendon
  min: 30.9
  max: 146.4
  unit: '%'
  note: model vs measured, Zhu 2022 reticular vs linear extensor
references:
- doi: 10.1109/tnsre.2022.3146906
  arxiv: null
  title: Biomechanical Analysis of the Effect of the Finger Extensor Mechanism on
    Hand Grasping Performance
  year: 2022
  resolved: true
- doi: 10.1109/tro.2022.3200006
  arxiv: null
  title: 'An Anthropomorphic Robotic Finger With Innate Human-Finger-Like Biomechanical
    Advantages Part I: Design, Ligamentous Joint, and Extensor Mechanism'
  year: 2022
  resolved: true
- doi: 10.1371/journal.pone.0094533
  arxiv: null
  title: Biomechanical Analysis of the Human Finger Extensor Mechanism during Isometric
    Pressing
  year: 2014
  resolved: true
- doi: 10.1155/2014/743460
  arxiv: null
  title: Biomechanical Analysis of Force Distribution in Human Finger Extensor Mechanisms
  year: 2014
  resolved: true
tags:
- grasp
- conform
- wrap
confidence: 0.7
status: verified
restricted: false
notes: 'Overlaps return_strip (whose listed biology is already ''extensor ligaments'')
  and route: this is the multi-slip web version of dorsal routing, not a single antagonist
  strip, and it adds the quantified grasp-quality and stiffness-threshold evidence.
  Could also be promoted as the biology line for dxl_joint, since the sleeve caps
  a Dynamixel hinge. No source here printed or fabricated this by any process, so
  both evidence lists are empty. bio_scale_mm is an adult index-finger estimate (MCP
  crease to DIP is about 70 mm); none of these papers report absolute anatomy sizes,
  so treat the range as approximate. print_scale chosen as a dorsal sleeve spanning
  one knuckle plus the adjacent faces of a roughly 120 mm printed finger, 5-150 mm
  FDM envelope.'
provenance:
  query: human finger extensor mechanism tendon
  seed: s173
  source: openalex
  worker: s173
  batch: 1
---

# Dorsal extensor hood reticular web

Organism: Homo sapiens (human finger, digits 2-5).

Structure. A flat web of the long extensor tendon over the metacarpophalangeal joint and proximal phalanx that splits into a central slip onto the middle phalanx and two lateral bands wrapping the PIP, rejoining as the terminal tendon on the distal phalanx. Fibers of the interossei and lumbrical insert into the sides of this web.

Function. It extends both interphalangeal joints from one proximal pull while the intrinsic muscles abduct, adduct and flex the MCP through the same web. During grasping it spreads load so fingertip force is available in many directions and contact pressure is distributed over a larger area.

Mechanism. The load path is a net of crossing slips with finite stiffness rather than a single line, so tension settles where the network geometry puts it; forces and deformations throughout the web can be recovered from measured posture by minimising total potential energy. In finite-element grasping, deleting the hood costs 15.94% of grasp quality and deleting a lateral band 8.54%, and a finger modelled with a reticular instead of a linear extensor gains 30.9% (theoretical) to 146.4% (experimentally measured) more feasible fingertip force in 3-D. Compliant printed material is adequate: halving tendon modulus loses 7.5% of grasp quality while stiffening beyond +50% adds nothing, and the web slides dorsally at a friction coefficient near 0.4.

Scale: organism 40 to 75 mm; proposed brick 30 to 70 mm.

References:
- Biomechanical Analysis of the Effect of the Finger Extensor Mechanism on Hand Grasping Performance (2022), doi:10.1109/tnsre.2022.3146906
- An Anthropomorphic Robotic Finger With Innate Human-Finger-Like Biomechanical Advantages Part I: Design, Ligamentous Joint, and Extensor Mechanism (2022), doi:10.1109/tro.2022.3200006
- Biomechanical Analysis of the Human Finger Extensor Mechanism during Isometric Pressing (2014), doi:10.1371/journal.pone.0094533
- Biomechanical Analysis of Force Distribution in Human Finger Extensor Mechanisms (2014), doi:10.1155/2014/743460

Notes. Overlaps return_strip (whose listed biology is already 'extensor ligaments') and route: this is the multi-slip web version of dorsal routing, not a single antagonist strip, and it adds the quantified grasp-quality and stiffness-threshold evidence. Could also be promoted as the biology line for dxl_joint, since the sleeve caps a Dynamixel hinge. No source here printed or fabricated this by any process, so both evidence lists are empty. bio_scale_mm is an adult index-finger estimate (MCP crease to DIP is about 70 mm); none of these papers report absolute anatomy sizes, so treat the range as approximate. print_scale chosen as a dorsal sleeve spanning one knuckle plus the adjacent faces of a roughly 120 mm printed finger, 5-150 mm FDM envelope.
