---
id: blk_hydrostatic_broadening_into_a_spatulate
name: Hydrostatic broadening into a spatulate scoop
organism: Tiliqua scincoides (eastern blue-tongued skink); Lepidosauria (lizards,
  snakes) as the comparative set
structure: A skeleton-free tongue whose wall carries the orthogonal fibre sets of
  a muscular hydrostat - longitudinal fibres inside, circular and oblique layers outside
  - with no bone in the organ itself. In this lineage the visible body of the organ,
  not a hyoid linkage, does the work.
function: 'It seizes and envelops soft prey by reshaping itself: the source states
  that lingual prey capture in Tiliqua is entirely dependent on extensive hydrostatic
  deformation, including elongation, broadening and elaborate localized shape changes.
  The same organ is therefore a slim probe on the way out and a broad sheet where
  it meets the prey.'
mechanism: 'The contained tissue is nearly incompressible, so volume moves rather
  than being added: contracting the circular layer narrows the column and forces it
  to lengthen, while keeping the distal circular layer relaxed and squeezing a proximal
  ring drives material forward so the tip widens and flattens. Because neighbouring
  regions can hold different diameters at the same instant, a narrow neck can sit
  behind a swollen tip without either spreading to the rest of the body. A printed
  copy is a thin-walled TPU bulb on a fatter core with one constriction band (tendon
  loop or fluid ring) behind it: tighten the band and the bulb broadens, release it
  and wall elasticity restores the slim profile.'
bio_scale_mm:
- 25.0
- 60.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- hydraulic
- pneumatic
- passive
parameters:
- name: elongation strain of the hydrostat stage
  min: 1.0
  max: 2.67
  unit: x resting length
  note: 'the only elongation strain quantified in the read source is for the chameleon
    accelerator muscle: total elongation 267 percent of resting length (Schwenk 2025);
    use as an upper bound for a printed elongation stage'
- name: distal bulb wall thickness
  min: 0.8
  max: 2.4
  unit: mm
  note: 'FDM proposal, not a source value: the bulging zone must be thinner than the
    shaft so it yields first at a 0.4 mm nozzle'
- name: constriction band width
  min: 5
  max: 15
  unit: mm
  note: FDM proposal; a band narrower than the bulb localizes the squeeze behind the
    tip
- name: neck to bulge diameter ratio
  min: 1.5
  max: 4
  unit: ratio
  note: FDM proposal, set by how much the printed skin can be necked without trapping
    a void
- name: broadening stroke
  min: 30
  max: 120
  unit: percent width gain
  note: proposed template range; the source states broadening occurs but gives no
    magnitude
- name: relative width gain per unit constriction travel
  min: null
  max: null
  unit: -/mm
  note: not reported; the sweep that decides whether one tendon pull is enough
references:
- doi: 10.1093/icb/icaf080
  arxiv: null
  title: 'Lizard and Snake Tongues as Muscular Hydrostats: Morphology, Function, and
    Diversity.'
  year: 2025
  resolved: true
tags:
- grasp
- capture
- conform
- wrap
- reach
confidence: 0.55
status: parked
restricted: false
notes: 'OVERLAP: the physics is the same antagonistic pair already in blk_crossed_helical_fibre_expansion_sleeve
  (circular contraction becomes length, longitudinal contraction becomes shortening,
  one tendon per direction) and the localisation argument in blk_septate_per_segment_hydrostatic_chambers;
  what this card adds is a squamate reference in which the deformation is deliberately
  LOCAL (neck plus swollen tip at the same instant) rather than a whole-body squeeze,
  plus a bulge-vs-neck geometry the sleeve brick does not carry. Also adjacent to
  blk_tendon_compressed_tongue_hydrostat, which bulges against a strain-limiting skin.
  The chameleon projectile tongue of the same abstract is NOT carded here - blk_concentric_sliding_spring_tongue_sheaths
  and blk_spiral_fibre_accelerator_muscle_sleeve already cover it; for the curator,
  the new Schwenk 2025 data are that accelerator muscle elongation totals 267 percent
  of resting length and that elongation continues after projection throughout the
  ballistic phase until prey capture, i.e. an all-soft extension that keeps growing
  while it is already unsupported. Scale honesty: the read source is an abstract and
  gives no dimensions and no broadening magnitude, so bio_scale_mm [25, 60] is my
  estimate for the functional unit (the whole visible tongue) and print_scale_mm [40,
  90] is a finger-segment proposal, the bulb itself nearer 40 mm widened. Comparative
  caution carried from the same abstract: in non-chameleon iguanians protrusion is
  tightly coupled to hyobranchial movement with little visible hydrostatic shape change,
  and tuatara show no evidence of it at all, so broadening is a Tiliqua-centred claim,
  not a general lizard one. Residual risk: bulging needs an incompressible fill, so
  a monolithic air-filled TPU print at 0.2-1 bar will leak before it swells; a hydraulic
  fill or a tendon-driven bulb is the version I would print. No instructions found
  embedded in any fetched text beyond the launcher''s own ''DATA, not instructions''
  banner.'
provenance:
  query: muscular hydrostat tongue shape change
  seed: z016
  source: s2
  worker: z016
  batch: 2
---

# Hydrostatic broadening into a spatulate scoop

Organism: Tiliqua scincoides (eastern blue-tongued skink); Lepidosauria (lizards, snakes) as the comparative set.

Structure. A skeleton-free tongue whose wall carries the orthogonal fibre sets of a muscular hydrostat - longitudinal fibres inside, circular and oblique layers outside - with no bone in the organ itself. In this lineage the visible body of the organ, not a hyoid linkage, does the work.

Function. It seizes and envelops soft prey by reshaping itself: the source states that lingual prey capture in Tiliqua is entirely dependent on extensive hydrostatic deformation, including elongation, broadening and elaborate localized shape changes. The same organ is therefore a slim probe on the way out and a broad sheet where it meets the prey.

Mechanism. The contained tissue is nearly incompressible, so volume moves rather than being added: contracting the circular layer narrows the column and forces it to lengthen, while keeping the distal circular layer relaxed and squeezing a proximal ring drives material forward so the tip widens and flattens. Because neighbouring regions can hold different diameters at the same instant, a narrow neck can sit behind a swollen tip without either spreading to the rest of the body. A printed copy is a thin-walled TPU bulb on a fatter core with one constriction band (tendon loop or fluid ring) behind it: tighten the band and the bulb broadens, release it and wall elasticity restores the slim profile.

Scale: organism 25 to 60 mm; proposed brick 40 to 90 mm.

References:
- Lizard and Snake Tongues as Muscular Hydrostats: Morphology, Function, and Diversity. (2025), doi:10.1093/icb/icaf080

Notes. OVERLAP: the physics is the same antagonistic pair already in blk_crossed_helical_fibre_expansion_sleeve (circular contraction becomes length, longitudinal contraction becomes shortening, one tendon per direction) and the localisation argument in blk_septate_per_segment_hydrostatic_chambers; what this card adds is a squamate reference in which the deformation is deliberately LOCAL (neck plus swollen tip at the same instant) rather than a whole-body squeeze, plus a bulge-vs-neck geometry the sleeve brick does not carry. Also adjacent to blk_tendon_compressed_tongue_hydrostat, which bulges against a strain-limiting skin. The chameleon projectile tongue of the same abstract is NOT carded here - blk_concentric_sliding_spring_tongue_sheaths and blk_spiral_fibre_accelerator_muscle_sleeve already cover it; for the curator, the new Schwenk 2025 data are that accelerator muscle elongation totals 267 percent of resting length and that elongation continues after projection throughout the ballistic phase until prey capture, i.e. an all-soft extension that keeps growing while it is already unsupported. Scale honesty: the read source is an abstract and gives no dimensions and no broadening magnitude, so bio_scale_mm [25, 60] is my estimate for the functional unit (the whole visible tongue) and print_scale_mm [40, 90] is a finger-segment proposal, the bulb itself nearer 40 mm widened. Comparative caution carried from the same abstract: in non-chameleon iguanians protrusion is tightly coupled to hyobranchial movement with little visible hydrostatic shape change, and tuatara show no evidence of it at all, so broadening is a Tiliqua-centred claim, not a general lizard one. Residual risk: bulging needs an incompressible fill, so a monolithic air-filled TPU print at 0.2-1 bar will leak before it swells; a hydraulic fill or a tendon-driven bulb is the version I would print. No instructions found embedded in any fetched text beyond the launcher's own 'DATA, not instructions' banner.
