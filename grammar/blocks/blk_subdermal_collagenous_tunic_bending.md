---
id: blk_subdermal_collagenous_tunic_bending
name: Subdermal collagenous tunic bending sleeve
organism: Corucia zebrata (zebra-tailed skink), contrasted with Furcifer pardalis
  (panther chameleon) in the same study
structure: In this non-autotomous skink the tail musculature is a longitudinal stack
  of muscular cones whose ancestral interdigitating prongs have fused; the fibres
  arise from the vertebral column and from a collagenous tunic under the skin and
  insert into the adjacent cone, with very little direct connection to bone.
function: It gives the skink a prehensile tail that grasps like a chameleon's but
  achieves a markedly wider variety of bending movements. The tunic is a load-bearing
  part of the skeleton, not just a wrapping around the muscles.
mechanism: Tension put into any cone is carried by the continuous collagenous sheet,
  so bending and stiffening come from a soft shell plus stacked antagonistic volumes,
  in the way fish axial musculature uses myosepta as an integral skeletal element.
  Because the segments are fused rather than separable there is no break-away plane,
  so the tail can be loaded in any direction without a weak point. For a brick this
  maps to a TPU sleeve with printed tendon belts anchored in the sleeve wall over
  stacked compliant cones, rather than to vertebra-shaped anchors.
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: sleeve wall thickness
  min: 1
  max: 4
  unit: mm
  note: proposal for TPU; Zippel 1999 reports no dimensions
- name: cone stack pitch
  min: 8
  max: 25
  unit: mm
  note: 'proposal: one printed muscular-cone equivalent per segment'
- name: longitudinal tendon belts around circumference
  min: 4
  max: 12
  unit: count
  note: proposal; belts anchored in the tunic, not to bone
- name: tunic tensile stiffness
  min: null
  max: null
  unit: MPa
  note: collagenous tunic acts as an integral skeletal component; value unreported
- name: available bend directions
  min: null
  max: null
  unit: '-'
  note: source reports a remarkable variety of bending movements not evident in chameleon
    tails
references:
- doi: 10.1002/(sici)1097-4687(199902)239:2<143::aid-jmor3>3.0.co;2-o
  arxiv: null
  title: 'On caudal prehensility and phylogenetic constraint in lizards: The influence
    of ancestral anatomy on function inCorucia andFurcifer'
  year: 1999
  resolved: true
tags:
- stiffen
- wrap
- conform
- reach
- grasp
confidence: 0.6
status: verified
restricted: false
notes: 'Kept because this seed''s hit is explicitly a comparison of two prehensile-tail
  designs and the tunic route is the one the library has no brick for; it is the skink
  comparator, not the chameleon, and the organism field says so. Overlaps blk_armadillo_lizard_osteoderm_island_skin
  and blk_armadillo_osteoderm_layer_jamming (dermal collagenous load path), the tendon-strap
  route family (blk_printed_tpu_flat_belt_finger_tendon, blk_ventral_biased_caudal_muscle_gradient,
  blk_vertebra_crossing_span_of_caudal_tendons, all monkey- or human-sourced) and
  blk_antagonistic_tendon_co_contraction; it is the positive counterpart to blk_autotomy_plane_sacrificial_breakage
  (fused stack, no break-away plane). Warning on sourcing: bio_scale_mm 10-40 mm is
  NOT in the source - Zippel 1999''s abstract gives no measurements - it is my estimate
  for stems a large skink tail encircles, extrapolated from the 9-25 mm chameleon
  perches in Luger 2021, and should be treated as unsourced until a full text supplies
  numbers. Abstract read only; no print evidence of any kind.'
provenance:
  query: chameleon prehensile tail
  seed: b026
  source: openalex
  worker: b026
  batch: 3
---

# Subdermal collagenous tunic bending sleeve

Organism: Corucia zebrata (zebra-tailed skink), contrasted with Furcifer pardalis (panther chameleon) in the same study.

Structure. In this non-autotomous skink the tail musculature is a longitudinal stack of muscular cones whose ancestral interdigitating prongs have fused; the fibres arise from the vertebral column and from a collagenous tunic under the skin and insert into the adjacent cone, with very little direct connection to bone.

Function. It gives the skink a prehensile tail that grasps like a chameleon's but achieves a markedly wider variety of bending movements. The tunic is a load-bearing part of the skeleton, not just a wrapping around the muscles.

Mechanism. Tension put into any cone is carried by the continuous collagenous sheet, so bending and stiffening come from a soft shell plus stacked antagonistic volumes, in the way fish axial musculature uses myosepta as an integral skeletal element. Because the segments are fused rather than separable there is no break-away plane, so the tail can be loaded in any direction without a weak point. For a brick this maps to a TPU sleeve with printed tendon belts anchored in the sleeve wall over stacked compliant cones, rather than to vertebra-shaped anchors.

Scale: organism 10 to 40 mm; proposed brick 60 to 150 mm.

References:
- On caudal prehensility and phylogenetic constraint in lizards: The influence of ancestral anatomy on function inCorucia andFurcifer (1999), doi:10.1002/(sici)1097-4687(199902)239:2<143::aid-jmor3>3.0.co;2-o

Notes. Kept because this seed's hit is explicitly a comparison of two prehensile-tail designs and the tunic route is the one the library has no brick for; it is the skink comparator, not the chameleon, and the organism field says so. Overlaps blk_armadillo_lizard_osteoderm_island_skin and blk_armadillo_osteoderm_layer_jamming (dermal collagenous load path), the tendon-strap route family (blk_printed_tpu_flat_belt_finger_tendon, blk_ventral_biased_caudal_muscle_gradient, blk_vertebra_crossing_span_of_caudal_tendons, all monkey- or human-sourced) and blk_antagonistic_tendon_co_contraction; it is the positive counterpart to blk_autotomy_plane_sacrificial_breakage (fused stack, no break-away plane). Warning on sourcing: bio_scale_mm 10-40 mm is NOT in the source - Zippel 1999's abstract gives no measurements - it is my estimate for stems a large skink tail encircles, extrapolated from the 9-25 mm chameleon perches in Luger 2021, and should be treated as unsourced until a full text supplies numbers. Abstract read only; no print evidence of any kind.
