---
id: blk_self_shedding_fibril_pad
name: Self-shedding fibril pad
organism: Gekko gecko (tokay gecko), setal mat plus toe hyperextension
structure: A mat of slender fibrils made from stiff, low-surface-energy, non-tacky
  material, ending in very small flat tips, and rolled off the surface by toe hyperextension
  each step.
function: Restores grip after walking through dust, so the pad stays effective over
  many cycles; for our gripper this is the difference between a wiping pad that keeps
  working on a dirty surface and one that loads up and glazes over.
mechanism: Contaminant particles bond more strongly to the substrate than to the tiny
  spatular tips, so repeated contact and separation strips them out of the mat. On
  sudden release the fibrils generate enough inertia to knock particles out from between
  them. Xu 2022 names three self-cleaning modes (wet, contact-separation, and dynamic
  via toe hyperextension) and reports that high-modulus, low-surface-energy fibril
  material improves the shedding.
bio_scale_mm:
- 10.0
- 20.0
print_scale_mm:
- 20.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: fibril_rake
  min: 20
  max: 50
  unit: deg
  note: proposed, following the oblique setal skew reported for gecko fibrils in Xu
    2022
- name: fibril_pitch
  min: 1.5
  max: 4.0
  unit: mm
  note: proposed; the debris-clearance gap must stay open to a wipe, so no finer
- name: tip_land_diameter
  min: 0.4
  max: 1.2
  unit: mm
  note: proposed; keeping tips small is the point - particle adhesion to the tip must
    stay below particle adhesion to the wall
- name: fibril_height
  min: 2
  max: 6
  unit: mm
  note: proposed; the tip must reach past asperities without the backing touching
    down
- name: shedding_stroke
  min: 5
  max: 30
  unit: mm
  note: proposed travel per peel stroke; the sources report no stroke length
references:
- doi: 10.1007/s11465-022-0699-x
  arxiv: null
  title: 'Learning from biological attachment devices: applications of bioinspired
    reversible adhesive methods in robotics'
  year: 2022
  resolved: true
- doi: 10.3390/ma18071620
  arxiv: null
  title: 'Controlled Dry Adhesion of Bio-Inspired Fibrillar Polymers: Mechanics, Strategies,
    and Recent Advances'
  year: 2025
  resolved: true
tags:
- clean
- adhere
- wipe
- conform
confidence: 0.25
status: verified
restricted: false
notes: 'No measured values exist for self-cleaning in either source - no particle
  size, no recovery or removal fraction, no cycle count - which is the whole reason
  confidence is low; this card is a durability principle rather than a measurable
  geometry. Xu 2022 also warns that most artificial fibrils which stick well on smooth
  surfaces perform poorly on rough ones and cannot match biological pads there, and
  that self-cleaning is used on climbing robots and grippers but is not quantified
  in the reports it cites. The one quantitative handle worth keeping for template
  design is the materials rule: higher-modulus, lower-surface-energy fibrils shed
  better, which argues for a PETG or PLA raked blade row over TPU even though the
  stiff version adheres less. OVERLAP: cleaning function sits with pad_bristle, specifically
  blk_softer_bristles_clean_better_while, whose materials conclusion is the opposite
  of this claim and should be tested against it; geometry overlaps pad_bristle and
  pad_microspine. No source printed or cast a self-cleaning pad, so both evidence
  lists are empty.'
provenance:
  query: anisotropic microwedge low-cost fabrication
  seed: g012
  source: openalex
  worker: g012
  batch: 4
---

# Self-shedding fibril pad

Organism: Gekko gecko (tokay gecko), setal mat plus toe hyperextension.

Structure. A mat of slender fibrils made from stiff, low-surface-energy, non-tacky material, ending in very small flat tips, and rolled off the surface by toe hyperextension each step.

Function. Restores grip after walking through dust, so the pad stays effective over many cycles; for our gripper this is the difference between a wiping pad that keeps working on a dirty surface and one that loads up and glazes over.

Mechanism. Contaminant particles bond more strongly to the substrate than to the tiny spatular tips, so repeated contact and separation strips them out of the mat. On sudden release the fibrils generate enough inertia to knock particles out from between them. Xu 2022 names three self-cleaning modes (wet, contact-separation, and dynamic via toe hyperextension) and reports that high-modulus, low-surface-energy fibril material improves the shedding.

Scale: organism 10 to 20 mm; proposed brick 20 to 40 mm.

References:
- Learning from biological attachment devices: applications of bioinspired reversible adhesive methods in robotics (2022), doi:10.1007/s11465-022-0699-x
- Controlled Dry Adhesion of Bio-Inspired Fibrillar Polymers: Mechanics, Strategies, and Recent Advances (2025), doi:10.3390/ma18071620

Notes. No measured values exist for self-cleaning in either source - no particle size, no recovery or removal fraction, no cycle count - which is the whole reason confidence is low; this card is a durability principle rather than a measurable geometry. Xu 2022 also warns that most artificial fibrils which stick well on smooth surfaces perform poorly on rough ones and cannot match biological pads there, and that self-cleaning is used on climbing robots and grippers but is not quantified in the reports it cites. The one quantitative handle worth keeping for template design is the materials rule: higher-modulus, lower-surface-energy fibrils shed better, which argues for a PETG or PLA raked blade row over TPU even though the stiff version adheres less. OVERLAP: cleaning function sits with pad_bristle, specifically blk_softer_bristles_clean_better_while, whose materials conclusion is the opposite of this claim and should be tested against it; geometry overlaps pad_bristle and pad_microspine. No source printed or cast a self-cleaning pad, so both evidence lists are empty.
