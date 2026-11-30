---
id: blk_fascia_bounded_plantar_fat_compartment
name: Fascia-bounded plantar fat compartment
organism: Homo sapiens (plantar fat pad over the plantar fascia)
structure: 'The plantar fat pad is a discrete compartment bounded below by the plantar
  fascia: surgery on plantar melanoma plans its depth as two named planes, intra-adiposal
  (part of the pad left in place) and suprafascial (the whole pad lifted off the fascia).
  The fascia itself is a separate measurable band with its own thickness and shear
  stiffness.'
function: The pad compresses against an unyielding fascial floor, and taking the whole
  pad off that floor tended to leave the foot functioning worse than leaving part
  of it (Foot Function Index, 13 patients per group at a median 43-month follow-up,
  not statistically significant) while margins were clear either way.
mechanism: 'Because the compartment is confined at depth, the soft contents cannot
  flow freely away from the loaded zone: they press sideways into the septal walls
  and the fascial floor, the walls pick up tension, and the pad stiffens progressively
  with strain instead of creeping out from under the contact patch. For a printed
  pad the same effect comes from a dense or PETG base and rim behind a compliant compartment
  core, which moves the core from free compression to confined compression and caps
  how far the contact patch spreads. That last step is my own mechanical argument,
  not a measurement in these sources.'
bio_scale_mm:
- 15.0
- 22.0
print_scale_mm:
- 12.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: compartment depth
  min: 14.8
  max: 21.6
  unit: mm
  note: heel fat pad thickness between plantar skin and fascia, from the ultrasound
    means 17.9 +/- 3.1 and 18.3 +/- 3.3 mm (Bicen 2022)
- name: preserved compartment fraction
  min: 0.4
  max: 1.0
  unit: fraction
  note: printed proposal mapped from the two surgical depths of Lee 2025 (intra-adiposal
    preservation vs full suprafascial removal); the paper gives no mm
- name: stiff base shell thickness
  min: 1.0
  max: 3.0
  unit: mm
  note: 'printed proposal, fascia analogue: dense TPU or a PETG plate bonded or printed
    under the core'
- name: rim constraint width
  min: 1.5
  max: 4.0
  unit: mm
  note: 'printed proposal: perimeter walls that stop the core bulging free at the
    edge of the contact patch'
- name: core infill fraction behind the shell
  min: 10
  max: 50
  unit: '%'
  note: printed proposal for the adipose analogue; sparse so the shell and rim carry
    the tension
- name: fascia band thickness as fraction of pad
  min: 0.05
  max: 0.2
  unit: ratio
  note: printed proposal; Taş 2017 measures plantar fascia thickness as its own variable
    but the abstract reports correlations and P values, not mm
references:
- doi: 10.1002/jso.70108
  arxiv: null
  title: 'Excision Depth and Prognosis in T1-T3 Plantar Melanoma: Is Complete Excision
    of Plantar Fat Pad Necessary?'
  year: 2025
  resolved: true
- doi: 10.1177/1938640017735891
  arxiv: null
  title: Effect of Gender on Mechanical Properties of the Plantar Fascia and Heel
    Fat Pad
  year: 2017
  resolved: true
- doi: 10.17343/sdutfd.1121418
  arxiv: null
  title: Evaluation of the elasticity and thickness of the heel fat pad with ultrasound
    in plantar fasciitis
  year: 2022
  resolved: true
tags:
- conform
- stiffen
- wipe
- grasp
confidence: 0.55
status: merged
restricted: false
notes: 'Overlap: this is the envelope/floor half of blk_heel_pad_closed_cell_septal_mesh
  (whose cattle case is already a collagen-fibre envelope around soft fat) and the
  deep boundary of blk_fingertip_pulp_septal_compartment_pad and blk_shearing_skin_of_the_finger_pad
  (which take the superficial boundary). Best handled as a pad_plain variant with
  a stiff backer rather than a new brick. Doubt: the melanoma paper is surgical oncology;
  it evidences that a discrete excisable pad exists on a named fascial plane and that
  keeping it is functionally preferable, not how septa work - so the mechanism paragraph
  is confined-compression reasoning I added, which the promotion criteria allow as
  an argument but not as a citation. The functional difference was not statistically
  significant in 26 patients, so do not oversell it. Absolute mm for the anatomy come
  from Bicen 2022, not from the surgical paper. No print evidence in this seed; a
  shell-plus-core pad prints either as one part with dense bottom layers or as two
  parts bonded, both plausible at 0.8 mm min wall.'
provenance:
  query: plantar fat pad compartment septa mechanical
  seed: z002
  source: crossref
  worker: z002
  batch: 2
---

# Fascia-bounded plantar fat compartment

Organism: Homo sapiens (plantar fat pad over the plantar fascia).

Structure. The plantar fat pad is a discrete compartment bounded below by the plantar fascia: surgery on plantar melanoma plans its depth as two named planes, intra-adiposal (part of the pad left in place) and suprafascial (the whole pad lifted off the fascia). The fascia itself is a separate measurable band with its own thickness and shear stiffness.

Function. The pad compresses against an unyielding fascial floor, and taking the whole pad off that floor tended to leave the foot functioning worse than leaving part of it (Foot Function Index, 13 patients per group at a median 43-month follow-up, not statistically significant) while margins were clear either way.

Mechanism. Because the compartment is confined at depth, the soft contents cannot flow freely away from the loaded zone: they press sideways into the septal walls and the fascial floor, the walls pick up tension, and the pad stiffens progressively with strain instead of creeping out from under the contact patch. For a printed pad the same effect comes from a dense or PETG base and rim behind a compliant compartment core, which moves the core from free compression to confined compression and caps how far the contact patch spreads. That last step is my own mechanical argument, not a measurement in these sources.

Scale: organism 15 to 22 mm; proposed brick 12 to 30 mm.

References:
- Excision Depth and Prognosis in T1-T3 Plantar Melanoma: Is Complete Excision of Plantar Fat Pad Necessary? (2025), doi:10.1002/jso.70108
- Effect of Gender on Mechanical Properties of the Plantar Fascia and Heel Fat Pad (2017), doi:10.1177/1938640017735891
- Evaluation of the elasticity and thickness of the heel fat pad with ultrasound in plantar fasciitis (2022), doi:10.17343/sdutfd.1121418

Notes. Overlap: this is the envelope/floor half of blk_heel_pad_closed_cell_septal_mesh (whose cattle case is already a collagen-fibre envelope around soft fat) and the deep boundary of blk_fingertip_pulp_septal_compartment_pad and blk_shearing_skin_of_the_finger_pad (which take the superficial boundary). Best handled as a pad_plain variant with a stiff backer rather than a new brick. Doubt: the melanoma paper is surgical oncology; it evidences that a discrete excisable pad exists on a named fascial plane and that keeping it is functionally preferable, not how septa work - so the mechanism paragraph is confined-compression reasoning I added, which the promotion criteria allow as an argument but not as a citation. The functional difference was not statistically significant in 26 patients, so do not oversell it. Absolute mm for the anatomy come from Bicen 2022, not from the surgical paper. No print evidence in this seed; a shell-plus-core pad prints either as one part with dense bottom layers or as two parts bonded, both plausible at 0.8 mm min wall.
