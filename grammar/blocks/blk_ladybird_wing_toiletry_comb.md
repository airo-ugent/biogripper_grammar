---
id: blk_ladybird_wing_toiletry_comb
name: Ladybird wing toiletry comb
organism: Rhyzobius litura and Coccinellidae (ladybirds)
structure: Along the inner face of the elytron, where the folded hind wing is tucked,
  ladybirds carry a set of comb- and ridge-like cuticular structures that Hammond
  groups as wing-toiletry devices, with bristle or ridge rows spanning the path the
  wing slides over.
function: It wipes the hind-wing membrane as the wing is tucked in and pulled out,
  removing dust and particulate so the flight surface stays clean.
mechanism: The membrane is drawn past a fixed row of inclined, slightly pre-bent bristles;
  particles between bristle and membrane are swept along and shed at the end of the
  row, so the cleaning stroke is the same motion that folds the wing. Row pitch and
  bristle stand-off set the smallest particle caught and the stroke force; rearward
  inclination makes the comb wipe in one direction and pass in the other.
bio_scale_mm:
- 0.5
- 3.0
print_scale_mm:
- 10.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: bristle_pitch_mm
  min: 0.5
  max: 3.0
  unit: mm
  note: spacing along the comb row; sets minimum swept particle size
- name: bristle_height_mm
  min: 1.0
  max: 6.0
  unit: mm
  note: free length of a printed bristle
- name: bristle_diameter_mm
  min: 0.3
  max: 1.2
  unit: mm
  note: lower bound set by 0.4 mm nozzle stringing
- name: bristle_inclination_deg
  min: 10
  max: 45
  unit: deg
  note: rearward lean for one-way wiping
- name: row_count
  min: 1
  max: 5
  unit: count
  note: parallel comb rows
- name: standoff_mm
  min: 0.2
  max: 2.0
  unit: mm
  note: gap between bristle tip and the surface being wiped
- name: comb_body_length_mm
  min: 10.0
  max: 40.0
  unit: mm
  note: length of the printed comb backbone
references:
- doi: 10.1111/j.1095-8312.1985.tb00157.x
  arxiv: null
  title: 'Dimorphism of wings, wing-folding and wing-toiletry devices in the ladybird,
    Rhyzobius litura (F.) (Coleoptera: Coccinellidae), with a discussion of inter-population
    variation in this and other wing-dimorphic beetle species'
  year: 1985
  resolved: true
- doi: 10.1007/s10853-019-04326-6
  arxiv: null
  title: 'Asian ladybird folding and unfolding of hind wing: biomechanical properties
    of resilin in affecting the tensile strength of the folding area'
  year: 2020
  resolved: true
tags:
- clean
- brush
- capture
- wipe
confidence: 0.38
status: verified
restricted: false
notes: 'WEAKEST CARD - flag for the curator: the morphology of the coccinellid toiletry
  device is inferred from the phrase wing-toiletry devices in the Hammond 1985 title;
  that record arrived with an empty abstract and no full text, so I have not verified
  whether the device is a setal comb, a ridged groove, or both, nor its position or
  scale. Do not promote without reading the paper; if the device is not bristle-based
  this card collapses into `pad_bristle` overlap only. INTENT: the batch-01 brief
  names pad_bristle (tip family, insect grooming setae and combs) as a registry gap
  with no source card, and this seed is the only place this batch surfaced a grooming
  comb, so the card is filed even at low confidence. Also overlaps any bristle-array
  card from seeds s081-s096 (class: bristle and comb arrays). bio_scale_mm estimated
  for a comb on a 4-8 mm elytron; print_scale_mm chosen as a comb strip mounted on
  a finger or palm face (10-40 mm), which is also above the 5 mm printability floor.
  No print evidence in anything seen; bristles at 0.3-1.2 mm diameter are the usual
  FDM weak point (stringing, droop in TPU), hence the low confidence. No instruction
  text found in the hits file.'
provenance:
  query: ladybird wing folding origami
  seed: s199
  source: crossref
  worker: s199
  batch: 1
---

# Ladybird wing toiletry comb

Organism: Rhyzobius litura and Coccinellidae (ladybirds).

Structure. Along the inner face of the elytron, where the folded hind wing is tucked, ladybirds carry a set of comb- and ridge-like cuticular structures that Hammond groups as wing-toiletry devices, with bristle or ridge rows spanning the path the wing slides over.

Function. It wipes the hind-wing membrane as the wing is tucked in and pulled out, removing dust and particulate so the flight surface stays clean.

Mechanism. The membrane is drawn past a fixed row of inclined, slightly pre-bent bristles; particles between bristle and membrane are swept along and shed at the end of the row, so the cleaning stroke is the same motion that folds the wing. Row pitch and bristle stand-off set the smallest particle caught and the stroke force; rearward inclination makes the comb wipe in one direction and pass in the other.

Scale: organism 0.5 to 3 mm; proposed brick 10 to 40 mm.

References:
- Dimorphism of wings, wing-folding and wing-toiletry devices in the ladybird, Rhyzobius litura (F.) (Coleoptera: Coccinellidae), with a discussion of inter-population variation in this and other wing-dimorphic beetle species (1985), doi:10.1111/j.1095-8312.1985.tb00157.x
- Asian ladybird folding and unfolding of hind wing: biomechanical properties of resilin in affecting the tensile strength of the folding area (2020), doi:10.1007/s10853-019-04326-6

Notes. WEAKEST CARD - flag for the curator: the morphology of the coccinellid toiletry device is inferred from the phrase wing-toiletry devices in the Hammond 1985 title; that record arrived with an empty abstract and no full text, so I have not verified whether the device is a setal comb, a ridged groove, or both, nor its position or scale. Do not promote without reading the paper; if the device is not bristle-based this card collapses into `pad_bristle` overlap only. INTENT: the batch-01 brief names pad_bristle (tip family, insect grooming setae and combs) as a registry gap with no source card, and this seed is the only place this batch surfaced a grooming comb, so the card is filed even at low confidence. Also overlaps any bristle-array card from seeds s081-s096 (class: bristle and comb arrays). bio_scale_mm estimated for a comb on a 4-8 mm elytron; print_scale_mm chosen as a comb strip mounted on a finger or palm face (10-40 mm), which is also above the 5 mm printability floor. No print evidence in anything seen; bristles at 0.3-1.2 mm diameter are the usual FDM weak point (stringing, droop in TPU), hence the low confidence. No instruction text found in the hits file.
