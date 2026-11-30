---
id: blk_soft_in_compression_stiff_in_shear
name: Soft-in-compression stiff-in-shear backing
organism: Gekko spp. (gecko), setal array acting as a compliant backing layer
structure: 'The biological functional unit is the setal array itself: long slender
  beta-keratin shafts that compress by bending, so the array behaves as a very soft
  layer under a stiff skin. The printed analogue is a fingertip pad whose internal
  voids, graded infill or lamellae are laid out with their easy bend axis normal to
  the face and their stiff axis along the wiping direction.'
function: It forms intimate contact at small preload on rough, curved, concave and
  even soft substrates, then preserves that contact while a shear or scraping load
  is applied, which is exactly what a wiping or brushing stroke asks of a pad.
mechanism: Compliance in the normal direction maximises real contact area at small
  preload, while stiffness along the shear direction stops that contact from peeling
  or sliding away, so friction rises without any change in material. The softer the
  counter-surface, the more that anisotropy matters, because a compliant substrate
  lets an isotropic contact roll aside. It is the printed geometry, not the durometer,
  that sets both numbers.
bio_scale_mm:
- 1.0
- 20.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: array_effective_modulus_kPa
  min: 1000
  max: 10000
  unit: kPa
  note: measured effective elastic modulus of a gecko setal array, against 1300000-2500000
    kPa for the beta-keratin it is made from (Zhou 2013)
- name: void_diameter_mm
  min: 1
  max: 6
  unit: mm
  note: proposed cylindrical or hexagonal void size; same span as the pad_core cell
    parameter
- name: wall_mm
  min: 0.8
  max: 1.6
  unit: mm
  note: printed TPU 95A web between voids, taken from pad_core convention
- name: skin_mm
  min: 0.8
  max: 2
  unit: mm
  note: solid friction face over the voided body, so the skin does not bulge into
    the voids under preload
- name: pad_thickness_mm
  min: 2
  max: 8
  unit: mm
  note: governs how far the easy-bend axis can deflect; the printed stand-in for seta
    length
- name: void_axis_orientation_deg
  min: 0
  max: 90
  unit: deg
  note: tilt of the internal channels relative to the wipe direction; this is the
    knob that trades normal compliance for shear stiffness
- name: preload_N
  min: 1
  max: 5
  unit: N
  note: the contact-area tests in this seed ran at 3 N, which is the cobot-jaw load
    the geometry should be tuned at
references:
- doi: 10.1007/s40544-013-0011-5
  arxiv: null
  title: Recent advances in gecko adhesion and friction mechanisms and development
    of gecko-inspired dry adhesive surfaces
  year: 2013
  resolved: true
- doi: 10.1109/lra.2022.3183249
  arxiv: null
  title: 'Viko 2.0: A Hierarchical Gecko-Inspired Adhesive Gripper With Visuotactile
    Sensor'
  year: 2022
  resolved: true
- doi: 10.3390/robotics11060143
  arxiv: null
  title: Gecko-Inspired Adhesive Mechanisms and Adhesives for Robots-A Review
  year: 2022
  resolved: true
tags:
- conform
- adhere
- stiffen
- wipe
- grasp
confidence: 0.6
status: verified
restricted: false
notes: 'Measured values. Zhou 2013 (full text read): setal-array effective elastic
  modulus 1000-10000 kPa against bulk beta-keratin 1.3-2.5 GPa (1.4-1.6 GPa measured
  by resonance, complex modulus 1-4 GPa depending on relative humidity); setal array
  0.37 N friction over about 1.0 mm2 apparent contact; single toe 4.3 N over about
  200 mm2; that low effective modulus is what gives adaptability on rough surfaces
  while the high bulk modulus prevents self-matting and gives self-cleaning; adhesion
  of gecko, fly and bee setae first falls then rises with increasing roughness, minimum
  at about 200 nm roughness. Pang 2022 (full text read): the same principle applied
  deliberately by putting a Shore 40A pillar layer under a Shore 30A wedge layer,
  the two-material stack giving about 2x contact area and about 1.5x normal adhesion
  over a single-hardness structure, measured by FTIR at 3 N preload; Mold Star 16
  and Sorta Clear 40 beat Mold Star 30 on contact area. Uncitable context, disclosed
  because it shapes the card: the hits file contains a TU Delft study, ''3D printed
  bio-inspired adhesives, friction force generation by modulating stiffness'' (Haring
  2020), whose abstract reports 3D printing a series of adhesives with internal cylindrical
  porous structures of various geometry and measuring friction on glass, soft elastomeric
  substrates and cloth; on glass the highest friction came from the lowest normal
  stiffness, unaffected by shear stiffness, on soft substrates the best combination
  was low normal stiffness with high shear stiffness, and on cloth friction generation
  remained challenging. That record has doi=null and arxiv=null in the hits file,
  so it cannot satisfy the reference schema and is not cited, and the print process
  is unstated in the abstract. The cloth result is the one to watch for this gripper,
  since its job is wiping with textile. No print of a mechanism by any process is
  attributed to the cited sources, so both evidence lists are empty; the seed''s only
  FDM statement is review-level and sits on card 1. print_scale_mm 20-60 mm is a fingertip
  pad sized so 3-6 void columns fit across the face. Overlap: the same cavity idea
  as pad_core (spring-array, spring-lamella, buckling-post and auxetic-rib TPU pads)
  and pad_plain (infill-graded TPU friction face, solid skin over sparse-infill grip
  face); what it adds is a design rule with numbers, soft normal and stiff shear set
  by void axis orientation, plus the warning that textiles defeat the mechanism.'
provenance:
  query: 3D printed gecko-inspired adhesive
  seed: g006
  source: openalex
  worker: g006
  batch: 4
---

# Soft-in-compression stiff-in-shear backing

Organism: Gekko spp. (gecko), setal array acting as a compliant backing layer.

Structure. The biological functional unit is the setal array itself: long slender beta-keratin shafts that compress by bending, so the array behaves as a very soft layer under a stiff skin. The printed analogue is a fingertip pad whose internal voids, graded infill or lamellae are laid out with their easy bend axis normal to the face and their stiff axis along the wiping direction.

Function. It forms intimate contact at small preload on rough, curved, concave and even soft substrates, then preserves that contact while a shear or scraping load is applied, which is exactly what a wiping or brushing stroke asks of a pad.

Mechanism. Compliance in the normal direction maximises real contact area at small preload, while stiffness along the shear direction stops that contact from peeling or sliding away, so friction rises without any change in material. The softer the counter-surface, the more that anisotropy matters, because a compliant substrate lets an isotropic contact roll aside. It is the printed geometry, not the durometer, that sets both numbers.

Scale: organism 1 to 20 mm; proposed brick 20 to 60 mm.

References:
- Recent advances in gecko adhesion and friction mechanisms and development of gecko-inspired dry adhesive surfaces (2013), doi:10.1007/s40544-013-0011-5
- Viko 2.0: A Hierarchical Gecko-Inspired Adhesive Gripper With Visuotactile Sensor (2022), doi:10.1109/lra.2022.3183249
- Gecko-Inspired Adhesive Mechanisms and Adhesives for Robots-A Review (2022), doi:10.3390/robotics11060143

Notes. Measured values. Zhou 2013 (full text read): setal-array effective elastic modulus 1000-10000 kPa against bulk beta-keratin 1.3-2.5 GPa (1.4-1.6 GPa measured by resonance, complex modulus 1-4 GPa depending on relative humidity); setal array 0.37 N friction over about 1.0 mm2 apparent contact; single toe 4.3 N over about 200 mm2; that low effective modulus is what gives adaptability on rough surfaces while the high bulk modulus prevents self-matting and gives self-cleaning; adhesion of gecko, fly and bee setae first falls then rises with increasing roughness, minimum at about 200 nm roughness. Pang 2022 (full text read): the same principle applied deliberately by putting a Shore 40A pillar layer under a Shore 30A wedge layer, the two-material stack giving about 2x contact area and about 1.5x normal adhesion over a single-hardness structure, measured by FTIR at 3 N preload; Mold Star 16 and Sorta Clear 40 beat Mold Star 30 on contact area. Uncitable context, disclosed because it shapes the card: the hits file contains a TU Delft study, '3D printed bio-inspired adhesives, friction force generation by modulating stiffness' (Haring 2020), whose abstract reports 3D printing a series of adhesives with internal cylindrical porous structures of various geometry and measuring friction on glass, soft elastomeric substrates and cloth; on glass the highest friction came from the lowest normal stiffness, unaffected by shear stiffness, on soft substrates the best combination was low normal stiffness with high shear stiffness, and on cloth friction generation remained challenging. That record has doi=null and arxiv=null in the hits file, so it cannot satisfy the reference schema and is not cited, and the print process is unstated in the abstract. The cloth result is the one to watch for this gripper, since its job is wiping with textile. No print of a mechanism by any process is attributed to the cited sources, so both evidence lists are empty; the seed's only FDM statement is review-level and sits on card 1. print_scale_mm 20-60 mm is a fingertip pad sized so 3-6 void columns fit across the face. Overlap: the same cavity idea as pad_core (spring-array, spring-lamella, buckling-post and auxetic-rib TPU pads) and pad_plain (infill-graded TPU friction face, solid skin over sparse-infill grip face); what it adds is a design rule with numbers, soft normal and stiff shear set by void axis orientation, plus the warning that textiles defeat the mechanism.
