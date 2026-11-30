---
id: blk_dicondylic_two_condyle_mandible_pivot
name: Dicondylic two-condyle mandible pivot
organism: Formicidae (ant workers); dicondylic mandibular articulation of chewing
  insects
structure: The mandible joins the head capsule on two separate ball-and-socket condyles,
  a dorsal and a ventral articulation, sharing one rotation axis, and both are locally
  hardened cuticle. A large adductor fills most of the head interior and a much smaller
  abductor opens the jaw.
function: It reduces the mandible to a single clean rotation (adduction and abduction
  only, no protraction) while still reacting the side loads of biting and carrying,
  which the literature this work cites links to greater stability of movement than
  the ancestral protracting condition.
mechanism: 'Two spherical bearings spaced along a common axis define the pivot line
  and take twist and out-of-plane tipping between them, so the blade cannot skew under
  an off-centre grip. Under simulated strike loads von Mises stress concentrated at
  those articulations in most of the 25 species modelled, and the bearing cuticle
  is the second hardest zone of the tool after the tooth margin, so the two requirements
  fall together: constrain with two condyles and make the condyles wear-resistant.
  For a print this is a monolithic TPU segment hinge with two condyles on one axis
  and harder bearing pads at the contacts, which keeps a wiping finger sweeping in
  one plane when the cloth snags.'
bio_scale_mm:
- 0.5
- 1.5
print_scale_mm:
- 10.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- host_jaw
- passive
parameters:
- name: bearings_per_joint
  min: 2
  max: 2
  unit: count
  note: dorsal and ventral mandibular articulations, both modelled as FEA regions
    in their own right
- name: rotational_dof
  min: 1
  max: 1
  unit: count
  note: adduction and abduction only; the ancestral insect mandible also protracted
- name: bearing_hardness_rank
  min: 2
  max: 3
  unit: rank
  note: the articulations rank below the masticatory margin and above the blade in
    hardness and Young modulus
- name: condyle_spacing
  min: 6.0
  max: 15.0
  unit: mm
  note: 'PROPOSED, not source-reported: spacing across a printed TPU segment, wide
    enough that the two bearings react twist, with at least 5 mm of wall between them'
- name: abductor_to_adductor_size
  min: null
  max: null
  unit: '-'
  note: 'source states the adductor 0md1 occupies most of the head internal volume
    while the abductor 0md3 is much smaller, with no ratio: the return stroke needs
    a smaller actuator than the closing stroke'
references:
- doi: 10.1038/s41598-023-43944-8
  arxiv: null
  title: Simulated biomechanical performance of morphologically disparate ant mandibles
    under bite loading
  year: 2023
  resolved: true
- doi: 10.1101/2023.09.20.558673
  arxiv: null
  title: 'Mechanical and elemental characterization of ant mandibles: consequences
    for bite mechanics'
  year: 2023
  resolved: true
tags:
- grasp
- wipe
- lock
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: ''Insect dicondylic two-axis hinge'' (blk_insect_dicondylic_two_axis_hinge,
  from femur-tibia and trochanter leg joints) is the same joint type at a different
  appendage, and ''Mammalian digit condylar hinge joint'' and ''Interphalangeal rolling-and-gliding
  condyle'' cover vertebrate condyles. What this card adds is the mandibular case
  with two extra facts: the bearing condyles are the second hardest material zone
  of the tool (measured, Klunk 2023 preprint) and they are where strike stress concentrates
  (Klunk 2023 Sci Rep), so a graded print should harden the hinge bearings, not only
  the tip. bio_scale_mm 0.5-1.5 mm is an ESTIMATE (no mandible or condyle dimension
  in either source). print_scale_mm 10-30 mm is the segment that a two-condyle hinge
  fits across; features stay above about 2 mm so a 0.4 mm nozzle can print them. Actuation
  from the source''s own anatomy: an internal adductor and a small external abductor
  map to tendon or host-jaw drive with a passive TPU return.'
provenance:
  query: ant mandible load carrying
  seed: m019
  source: openalex
  worker: m019
  batch: 3
---

# Dicondylic two-condyle mandible pivot

Organism: Formicidae (ant workers); dicondylic mandibular articulation of chewing insects.

Structure. The mandible joins the head capsule on two separate ball-and-socket condyles, a dorsal and a ventral articulation, sharing one rotation axis, and both are locally hardened cuticle. A large adductor fills most of the head interior and a much smaller abductor opens the jaw.

Function. It reduces the mandible to a single clean rotation (adduction and abduction only, no protraction) while still reacting the side loads of biting and carrying, which the literature this work cites links to greater stability of movement than the ancestral protracting condition.

Mechanism. Two spherical bearings spaced along a common axis define the pivot line and take twist and out-of-plane tipping between them, so the blade cannot skew under an off-centre grip. Under simulated strike loads von Mises stress concentrated at those articulations in most of the 25 species modelled, and the bearing cuticle is the second hardest zone of the tool after the tooth margin, so the two requirements fall together: constrain with two condyles and make the condyles wear-resistant. For a print this is a monolithic TPU segment hinge with two condyles on one axis and harder bearing pads at the contacts, which keeps a wiping finger sweeping in one plane when the cloth snags.

Scale: organism 0.5 to 1.5 mm; proposed brick 10 to 30 mm.

References:
- Simulated biomechanical performance of morphologically disparate ant mandibles under bite loading (2023), doi:10.1038/s41598-023-43944-8
- Mechanical and elemental characterization of ant mandibles: consequences for bite mechanics (2023), doi:10.1101/2023.09.20.558673

Notes. Overlap: 'Insect dicondylic two-axis hinge' (blk_insect_dicondylic_two_axis_hinge, from femur-tibia and trochanter leg joints) is the same joint type at a different appendage, and 'Mammalian digit condylar hinge joint' and 'Interphalangeal rolling-and-gliding condyle' cover vertebrate condyles. What this card adds is the mandibular case with two extra facts: the bearing condyles are the second hardest material zone of the tool (measured, Klunk 2023 preprint) and they are where strike stress concentrates (Klunk 2023 Sci Rep), so a graded print should harden the hinge bearings, not only the tip. bio_scale_mm 0.5-1.5 mm is an ESTIMATE (no mandible or condyle dimension in either source). print_scale_mm 10-30 mm is the segment that a two-condyle hinge fits across; features stay above about 2 mm so a 0.4 mm nozzle can print them. Actuation from the source's own anatomy: an internal adductor and a small external abductor map to tendon or host-jaw drive with a passive TPU return.
