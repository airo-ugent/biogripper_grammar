---
id: blk_hierarchical_gecko_setae_and_spatulae
name: Hierarchical gecko setae and spatulae
organism: Gekko gecko (tokay gecko)
structure: The adhesive toe pad carries rows of lamellae brushed with about 14,000
  setae per square millimetre; each seta is 400 to 600 um long and 5 to 10 um wide,
  branching into tips 30 to 130 um long that end in 100 to 1000 spatulae roughly 100
  to 200 nm wide and 2 to 5 um long, about 10 nm thick. The setae are beta-keratin
  at about 1.6 GPa, yet the layered stack behaves like an 80 to 90 kPa solid.
function: 'Adhesion the animal switches in milliseconds with negligible effort: uncurling
  the toe loads the setae and they stick, hyperextending the toe peels them off. One
  toe pad of about 227 mm2 holds roughly 20 N, a single seta about 194 uN, a single
  spatula about 10 nN.'
mechanism: 'The soft hierarchical stack lets a tilted fibril brush find intimate molecular
  contact over real, rough substrates, so the summed van der Waals attraction over
  the spatular tips becomes load-bearing and depends more on spatula geometry than
  on chemistry or wetting. Direction comes from the bent, inclined setae: detachment
  force peaks at a 30 deg shaft-to-surface angle and tangential adhesion falls steadily
  as peel angle rises from 0 to 25 deg. Normal adhesion is linearly coupled to tangential
  friction, so preload and sliding distance regulate stickiness - no suction, no fluid.'
bio_scale_mm:
- 14.7
- 15.4
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: seta length
  min: 0.4
  max: 0.6
  unit: mm
  note: Wang 2021 Table 1 (Tokay gecko)
- name: seta diameter
  min: 0.005
  max: 0.01
  unit: mm
  note: Wang 2021
- name: branch length
  min: 0.03
  max: 0.13
  unit: mm
  note: Wang 2021
- name: setal areal density
  min: 14000
  max: 14000
  unit: setae/mm2
  note: Wang 2021; implies about 0.09 mm pitch, two to three orders below FDM capability
- name: spatula diameter
  min: 0.0001
  max: 0.0002
  unit: mm
  note: Wang 2021; spatula length 0.002-0.005 mm, tip thickness about 0.00001 mm,
    100-1000 spatulae per seta
- name: equivalent stack modulus
  min: 80
  max: 90
  unit: kPa
  note: Wang 2021 - what makes the pad conform; a solid TPU tread is three orders
    stiffer, hence the need for a patterned or porous backing
- name: setal material modulus
  min: 1600
  max: 1600
  unit: MPa
  note: beta-keratin, Wang 2021
- name: critical detachment angle
  min: 30
  max: 30
  unit: deg
  note: Wang 2021; tangential adhesion decreases monotonically over 0-25 deg peel
    angle
references:
- doi: 10.1007/s42235-021-00088-7
  arxiv: null
  title: 'Gecko-Like Dry Adhesive Surfaces and Their Applications: A Review'
  year: 2021
  resolved: true
- doi: 10.3390/mi8040125
  arxiv: null
  title: 'A Review of the State of Dry Adhesives: Biomimetic Structures and the Alternative
    Designs They Inspire'
  year: 2017
  resolved: true
tags:
- adhere
- conform
- grasp
- wipe
confidence: 0.12
status: verified
restricted: false
notes: 'OVERLAP: this repeats blk_gecko_setal_fibrillar_array, blk_gecko_setal_dry_adhesion_cast_skin
  and the biology behind blk_gecko_toe_pad_self_peeling_release, blk_two_scale_hardness_graded_gecko_adhesion
  and blk_branched_setae_double_peel_release. Its only claim to exist is that it contributes
  numbers the index does not carry: the full size ladder from pad to spatula, the
  14,000/mm2 density, the 1.6 GPA versus 80-90 kPa stiffness pair, and the 30 deg
  / 0-25 deg angular data, all from Wang 2021 Table 1 and section 2.3, plus Eisenhaure
  and Kim''s statement that a wet adhesive bond of comparable size carries loads above
  about 1 kN/cm2 while dry adhesion sits orders of magnitude below. Confidence 0.12
  on purpose: a 5-150 mm FDM print cannot reproduce sub-micron spatulae, so this card
  is grounding for the millified tread in the micro-wedge card, not a buildable brick.
  FDM evidence still absent - no filament printing reported by either source (Wang
  2021 covers gecko adhesion theory, measurement and characteristics; the fabrication
  part of it was beyond the 20,000-character text supplied, and neither fetched text
  mentions printing at all, which I checked by search). bio_scale_mm 14.7-15.4 mm
  is my derivation from the reported pad area of 227.1 +/- 10.81 mm2 as an equivalent
  square side; the source reports area, not a linear size.'
provenance:
  query: microwedge dry adhesive manufacturing
  seed: g022
  source: openalex
  worker: g022
  batch: 3
---

# Hierarchical gecko setae and spatulae

Organism: Gekko gecko (tokay gecko).

Structure. The adhesive toe pad carries rows of lamellae brushed with about 14,000 setae per square millimetre; each seta is 400 to 600 um long and 5 to 10 um wide, branching into tips 30 to 130 um long that end in 100 to 1000 spatulae roughly 100 to 200 nm wide and 2 to 5 um long, about 10 nm thick. The setae are beta-keratin at about 1.6 GPa, yet the layered stack behaves like an 80 to 90 kPa solid.

Function. Adhesion the animal switches in milliseconds with negligible effort: uncurling the toe loads the setae and they stick, hyperextending the toe peels them off. One toe pad of about 227 mm2 holds roughly 20 N, a single seta about 194 uN, a single spatula about 10 nN.

Mechanism. The soft hierarchical stack lets a tilted fibril brush find intimate molecular contact over real, rough substrates, so the summed van der Waals attraction over the spatular tips becomes load-bearing and depends more on spatula geometry than on chemistry or wetting. Direction comes from the bent, inclined setae: detachment force peaks at a 30 deg shaft-to-surface angle and tangential adhesion falls steadily as peel angle rises from 0 to 25 deg. Normal adhesion is linearly coupled to tangential friction, so preload and sliding distance regulate stickiness - no suction, no fluid.

Scale: organism 14.7 to 15.4 mm; proposed brick 15 to 40 mm.

References:
- Gecko-Like Dry Adhesive Surfaces and Their Applications: A Review (2021), doi:10.1007/s42235-021-00088-7
- A Review of the State of Dry Adhesives: Biomimetic Structures and the Alternative Designs They Inspire (2017), doi:10.3390/mi8040125

Notes. OVERLAP: this repeats blk_gecko_setal_fibrillar_array, blk_gecko_setal_dry_adhesion_cast_skin and the biology behind blk_gecko_toe_pad_self_peeling_release, blk_two_scale_hardness_graded_gecko_adhesion and blk_branched_setae_double_peel_release. Its only claim to exist is that it contributes numbers the index does not carry: the full size ladder from pad to spatula, the 14,000/mm2 density, the 1.6 GPA versus 80-90 kPa stiffness pair, and the 30 deg / 0-25 deg angular data, all from Wang 2021 Table 1 and section 2.3, plus Eisenhaure and Kim's statement that a wet adhesive bond of comparable size carries loads above about 1 kN/cm2 while dry adhesion sits orders of magnitude below. Confidence 0.12 on purpose: a 5-150 mm FDM print cannot reproduce sub-micron spatulae, so this card is grounding for the millified tread in the micro-wedge card, not a buildable brick. FDM evidence still absent - no filament printing reported by either source (Wang 2021 covers gecko adhesion theory, measurement and characteristics; the fabrication part of it was beyond the 20,000-character text supplied, and neither fetched text mentions printing at all, which I checked by search). bio_scale_mm 14.7-15.4 mm is my derivation from the reported pad area of 227.1 +/- 10.81 mm2 as an equivalent square side; the source reports area, not a linear size.
