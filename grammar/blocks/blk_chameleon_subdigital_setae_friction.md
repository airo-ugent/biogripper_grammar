---
id: blk_chameleon_subdigital_setae_friction
name: Chameleon subdigital setae friction carpet
organism: Chamaeleo calyptratus (veiled chameleon) - ventral skin of the toes and
  foot, and of the tail
structure: The sole of the foot and the underside of the tail are carpeted with fine
  epidermal hairs whose tips are strongly elongated narrow spatulae or bare fibrous
  ends, and they are not branched into the hierarchical wedges a gecko has.
function: They raise the friction between the sole and whatever the animal stands
  on, over a wide band of substrate roughness, so the same foot works on smooth leaves
  and on bark.
mechanism: Each hair bends on its own, so the population conforms to surface bumps
  instead of bridging them, and Spinner et al. measured the friction maximum on asperities
  of about 1 micrometre at normal forces in the range a small chameleon actually produces.
  It is a friction aid under shear, not a pull-off adhesive, and the same authors
  found that on climbing rods of different diameters claws and the grasping foot contribute
  force as well, so the setae are one leg of a redundant grip system.
bio_scale_mm:
- 3.0
- 15.0
print_scale_mm:
- 12.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: substrate asperity size at friction maximum
  min: 1
  max: 1
  unit: um
  note: Spinner et al. 2014; far below FDM resolution - treat as the target surface,
    not a print dimension
- name: printed bristle tip width
  min: 0.4
  max: 2
  unit: mm
  note: proposed proxy; a scaled-up hair field, explicitly not a setal replica
- name: bristle height
  min: 1
  max: 8
  unit: mm
  note: proposed, from the pad_bristle family practice in this library
- name: bristle pitch
  min: 1
  max: 5
  unit: mm
  note: proposed; dense enough to conform, sparse enough to clear debris
- name: tip form
  min: null
  max: null
  unit: shape
  note: elongate narrow spatula versus bare fibre end, the distinction Spinner et
    al. draw against gecko setae
- name: backing thickness under the field
  min: 1
  max: 6
  unit: mm
  note: proposed; a soft backing lets the array follow a curved surface
- name: coverage of the contact face
  min: 30
  max: 100
  unit: '%'
  note: the whole ventral surface is covered in the animal
references:
- doi: 10.1038/srep05481
  arxiv: null
  title: 'Subdigital setae of chameleon feet: Friction-enhancing microstructures for
    a wide range of substrate roughness'
  year: 2014
  resolved: true
- doi: 10.1186/s12862-015-0464-4
  arxiv: null
  title: Hand/foot splitting and the 're-evolution' of mesopodial skeletal elements
    during the evolution and radiation of chameleons
  year: 2015
  resolved: true
tags:
- adhere
- grasp
- conform
confidence: 0.45
status: verified
restricted: false
notes: 'OVERLAP: sits in the pad_bristle family (insect grooming setae and combs)
  and next to blk_spatulate_setal_sole_for_rod_grip (Monochamus alternatus), blk_gecko_setal_fibrillar_array,
  blk_functionally_graded_tarsal_setae and pad_microspine. What is new here is the
  reference species and the shape contrast: an unbranched hair with an elongate narrow
  spatula or bare fibre tip, plus a measured roughness bandwidth with a peak at 1
  um. DOUBT: FDM cannot print a 1 um spatula or even a 10 um one, so this brick can
  only reproduce the coarse end of the mechanism (mm bristles on grippy asperity scales
  such as mesh, foam and bark) and the confidence is set accordingly; it should be
  carded as a bristle carpet, not as a seta array. The same setal carpet is on the
  ventral tail, so the field can be reused on the tail anchor card. No print evidence
  of any kind in the seed; sizes are estimates.'
provenance:
  query: chameleon foot grasping
  seed: b027
  source: openalex
  worker: b027
  batch: 3
---

# Chameleon subdigital setae friction carpet

Organism: Chamaeleo calyptratus (veiled chameleon) - ventral skin of the toes and foot, and of the tail.

Structure. The sole of the foot and the underside of the tail are carpeted with fine epidermal hairs whose tips are strongly elongated narrow spatulae or bare fibrous ends, and they are not branched into the hierarchical wedges a gecko has.

Function. They raise the friction between the sole and whatever the animal stands on, over a wide band of substrate roughness, so the same foot works on smooth leaves and on bark.

Mechanism. Each hair bends on its own, so the population conforms to surface bumps instead of bridging them, and Spinner et al. measured the friction maximum on asperities of about 1 micrometre at normal forces in the range a small chameleon actually produces. It is a friction aid under shear, not a pull-off adhesive, and the same authors found that on climbing rods of different diameters claws and the grasping foot contribute force as well, so the setae are one leg of a redundant grip system.

Scale: organism 3 to 15 mm; proposed brick 12 to 40 mm.

References:
- Subdigital setae of chameleon feet: Friction-enhancing microstructures for a wide range of substrate roughness (2014), doi:10.1038/srep05481
- Hand/foot splitting and the 're-evolution' of mesopodial skeletal elements during the evolution and radiation of chameleons (2015), doi:10.1186/s12862-015-0464-4

Notes. OVERLAP: sits in the pad_bristle family (insect grooming setae and combs) and next to blk_spatulate_setal_sole_for_rod_grip (Monochamus alternatus), blk_gecko_setal_fibrillar_array, blk_functionally_graded_tarsal_setae and pad_microspine. What is new here is the reference species and the shape contrast: an unbranched hair with an elongate narrow spatula or bare fibre tip, plus a measured roughness bandwidth with a peak at 1 um. DOUBT: FDM cannot print a 1 um spatula or even a 10 um one, so this brick can only reproduce the coarse end of the mechanism (mm bristles on grippy asperity scales such as mesh, foam and bark) and the confidence is set accordingly; it should be carded as a bristle carpet, not as a seta array. The same setal carpet is on the ventral tail, so the field can be reused on the tail anchor card. No print evidence of any kind in the seed; sizes are estimates.
