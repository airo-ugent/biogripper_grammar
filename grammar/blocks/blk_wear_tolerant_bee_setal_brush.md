---
id: blk_wear_tolerant_bee_setal_brush
name: Wear-tolerant bee setal brush
organism: Apis mellifera (western honey bee)
structure: 'The same setal brush on the glossa, treated as a consumable array: individual
  hairs are exposed to repeated wetting, dragging and contact with viscous fluid and
  are progressively worn down in length over the forager''s working life.'
function: The bee keeps a near-constant nectar and energy intake despite progressive
  loss of setal length, which matters because the oldest workers are the ones that
  forage and therefore wear their mouthparts most. Wear degrades the brush gradually
  rather than failing it suddenly.
mechanism: Shorter hairs trap a smaller bolus per stroke, so the animal raises stroke
  frequency and recovers the same flux through the array. The array keeps working
  at a range of lengths because function depends on the density and spacing of the
  field, not on any single hair's geometry, so a printed brush should be graded or
  nested so that worn bristles do not take the whole pad out of service.
bio_scale_mm:
- 1.0
- 2.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: setal length loss over service life
  min: null
  max: null
  unit: mm
  note: sources show average setal length decreases with age, fastest on high-viscosity
    sucrose, but give no magnitude
- name: bristle length tiers in one pad
  min: 2.0
  max: 4.0
  unit: count
  note: proposed nested/graded array so shorter bristles still stand after the tallest
    wear down
- name: bristle length
  min: 2.0
  max: 12.0
  unit: mm
  note: proposed print span for the graded set
- name: bristle diameter
  min: 0.4
  max: 1.6
  unit: mm
  note: proposed; thicker bristles trade capillary bridging for wear life
- name: stroke frequency compensation
  min: null
  max: null
  unit: Hz
  note: no value in the abstracts; direction of change only (higher when setae are
    shorter)
- name: sucrose concentration of fed solution
  min: 35.0
  max: 45.0
  unit: '% w/w'
  note: from sources; the higher-viscosity solution accelerated setal wear
- name: intake rate retained across setal lengths
  min: 0.36
  max: 0.51
  unit: ug/s
  note: 'from sources: reported intake rates for the two tested concentrations'
references:
- doi: 10.1242/jeb.212191
  arxiv: null
  title: 'A quick tongue: older honey bees dip nectar faster to compensate for mouthpart
    structure degradation'
  year: 2019
  resolved: true
tags:
- brush
- clean
- capture
confidence: 0.6
status: verified
restricted: false
notes: 'Second card from the same structure on purpose: the biology lesson is graceful
  degradation of a bristle array under contact wear, which is a durability requirement
  for a cleaning gripper pad rather than a geometry, and pad_bristle should carry
  it as a design rule for its template (graded heights, replaceable tile) instead
  of as a new shape. Same evidence caveats as the glossa card: abstract only, no full
  text for this seed, bio_scale_mm is my estimate and not reported. Chen et al. 2020,
  ''Functional Compensation in a Honey bee''s Damaged Tongue while Dipping Nectar''
  (doi 10.1007/s10905-020-09747-9), is the obvious confirming reference but returned
  with an empty abstract, so it is not cited; fetch it before promotion. Overlaps
  the previous card and the same sibling seeds s096/s084.'
provenance:
  query: honey possum tongue brush nectar
  seed: s087
  source: crossref
  worker: s087
  batch: 1
---

# Wear-tolerant bee setal brush

Organism: Apis mellifera (western honey bee).

Structure. The same setal brush on the glossa, treated as a consumable array: individual hairs are exposed to repeated wetting, dragging and contact with viscous fluid and are progressively worn down in length over the forager's working life.

Function. The bee keeps a near-constant nectar and energy intake despite progressive loss of setal length, which matters because the oldest workers are the ones that forage and therefore wear their mouthparts most. Wear degrades the brush gradually rather than failing it suddenly.

Mechanism. Shorter hairs trap a smaller bolus per stroke, so the animal raises stroke frequency and recovers the same flux through the array. The array keeps working at a range of lengths because function depends on the density and spacing of the field, not on any single hair's geometry, so a printed brush should be graded or nested so that worn bristles do not take the whole pad out of service.

Scale: organism 1 to 2 mm; proposed brick 20 to 45 mm.

References:
- A quick tongue: older honey bees dip nectar faster to compensate for mouthpart structure degradation (2019), doi:10.1242/jeb.212191

Notes. Second card from the same structure on purpose: the biology lesson is graceful degradation of a bristle array under contact wear, which is a durability requirement for a cleaning gripper pad rather than a geometry, and pad_bristle should carry it as a design rule for its template (graded heights, replaceable tile) instead of as a new shape. Same evidence caveats as the glossa card: abstract only, no full text for this seed, bio_scale_mm is my estimate and not reported. Chen et al. 2020, 'Functional Compensation in a Honey bee's Damaged Tongue while Dipping Nectar' (doi 10.1007/s10905-020-09747-9), is the obvious confirming reference but returned with an empty abstract, so it is not cited; fetch it before promotion. Overlaps the previous card and the same sibling seeds s096/s084.
