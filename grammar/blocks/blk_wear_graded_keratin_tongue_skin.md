---
id: blk_wear_graded_keratin_tongue_skin
name: Wear-graded keratin tongue skin
organism: Capra hircus (goat) and Ovis aries (sheep)
structure: 'A keratinised skin over living epithelium whose thickness is not uniform:
  the tongue root, torus linguae and dorsal apex carry the thickest keratin, and the
  apex is pointed with a deep median groove in sheep but spatula-shaped with an indistinct
  groove in goats.'
function: 'It is the wear-facing layer of the prehensile organ: thick where the tongue
  is pressed and dragged across woody browse, thin where the organ must bend and sense.
  Thickness grows with age at the loaded sites, so the coat tracks the mechanical
  duty the animal accumulates.'
mechanism: The surface layer is a stiff, thickened facing bonded to a soft bulk, so
  contact load is taken by the facing while bending compliance still comes from the
  layer beneath. Grading the facing regionally lets one organ be both abrasion-resistant
  and conformable, with the stiffest skin placed on the contact zone that actually
  rubs. Because thickening is a response to wear, the map of keratin thickness across
  the tongue is a read-made template for where a printed skin should be thick.
bio_scale_mm:
- 60.0
- 140.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: facing thickness over the wear zone
  min: 1.5
  max: 3.5
  unit: mm
  note: printed analogue of the thickest keratin (root, torus, dorsal apex); value
    proposed
- name: facing thickness over the flex zone
  min: 0.4
  max: 1.2
  unit: mm
  note: proposed, keeps the thin end conformable
- name: wear-zone centre along pad length
  min: 0.3
  max: 0.7
  unit: fraction
  note: source reports maxima at apex and torus, i.e. mid and rear of the dorsum;
    mapping proposed
- name: pad footprint
  min: 15
  max: 45
  unit: mm
  note: proposed fingertip skin
- name: median groove depth on the dorsum
  min: 0.5
  max: 3.0
  unit: mm
  note: analogue of the sheep median longitudinal groove, kept deep, goats near-flat;
    proposed
references:
- doi: 10.18805/ijar.b-5840
  arxiv: null
  title: An Age Related Comparative Micrometrical Study of the Tongue of Crossbred
    Sheep and Non-descript Goats of Jammu Region
  year: 2026
  resolved: true
tags:
- conform
- scrape
- wipe
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'Overlaps pad_plain and the conforming-pads family; it adds a regional rule
  (thicken the skin only where the contact zone wears, keep the rest thin) and a comparative/browser-vs-grazer
  trend, which pad_plain does not carry. Weakness to record: this seed gives ORDINAL
  data only. Keratin and epithelium thicknesses are reported in micrometres in Tables
  1-3 of Sethi et al. 2026, but the tables did not survive text extraction, so no
  absolute thickness is citable and every mm value above is my proposal for a printed
  facing, not a source measurement. bio_scale_mm [60,140] is my estimate of the papillated
  dorsum region. print_scale_mm [15,45] chosen as a variable-wall TPU skin over a
  fingertip pad, achievable with one toolpath change in a slicer. No print evidence.'
provenance:
  query: giraffe tongue prehensile
  seed: s073
  source: s2
  worker: s073
  batch: 1
---

# Wear-graded keratin tongue skin

Organism: Capra hircus (goat) and Ovis aries (sheep).

Structure. A keratinised skin over living epithelium whose thickness is not uniform: the tongue root, torus linguae and dorsal apex carry the thickest keratin, and the apex is pointed with a deep median groove in sheep but spatula-shaped with an indistinct groove in goats.

Function. It is the wear-facing layer of the prehensile organ: thick where the tongue is pressed and dragged across woody browse, thin where the organ must bend and sense. Thickness grows with age at the loaded sites, so the coat tracks the mechanical duty the animal accumulates.

Mechanism. The surface layer is a stiff, thickened facing bonded to a soft bulk, so contact load is taken by the facing while bending compliance still comes from the layer beneath. Grading the facing regionally lets one organ be both abrasion-resistant and conformable, with the stiffest skin placed on the contact zone that actually rubs. Because thickening is a response to wear, the map of keratin thickness across the tongue is a read-made template for where a printed skin should be thick.

Scale: organism 60 to 140 mm; proposed brick 15 to 45 mm.

References:
- An Age Related Comparative Micrometrical Study of the Tongue of Crossbred Sheep and Non-descript Goats of Jammu Region (2026), doi:10.18805/ijar.b-5840

Notes. Overlaps pad_plain and the conforming-pads family; it adds a regional rule (thicken the skin only where the contact zone wears, keep the rest thin) and a comparative/browser-vs-grazer trend, which pad_plain does not carry. Weakness to record: this seed gives ORDINAL data only. Keratin and epithelium thicknesses are reported in micrometres in Tables 1-3 of Sethi et al. 2026, but the tables did not survive text extraction, so no absolute thickness is citable and every mm value above is my proposal for a printed facing, not a source measurement. bio_scale_mm [60,140] is my estimate of the papillated dorsum region. print_scale_mm [15,45] chosen as a variable-wall TPU skin over a fingertip pad, achievable with one toolpath change in a slicer. No print evidence.
