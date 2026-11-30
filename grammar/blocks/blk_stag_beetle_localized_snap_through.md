---
id: blk_stag_beetle_localized_snap_through
name: Stag beetle localized snap-through
organism: Lucanus cervus (European stag beetle)
structure: The elytron is a shallow doubly-curved laminated shell - a hard exocuticle
  over an endocuticle of stacked chitin-fibre plies - with regional variation in thickness
  and stiffness.
function: During battles and falls a small area of the shell snaps through to a second
  curvature and stays there, taking energy out of the impact while the rest of the
  cover keeps its shape; the material is also unusually puncture- and wear-resistant.
mechanism: A locally flatter or thinner patch of the curved shell has two stable curvatures,
  and load pushes just that patch over the snap-through threshold while the stiffer
  surround stops the buckle propagating. The result is a shape-retaining dent that
  latches in the new position instead of springing straight back. The mechanism was
  validated on the beetle shell by theoretical calculation and finite-element simulation.
bio_scale_mm:
- 15.0
- 25.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: exocuticle Young's modulus
  min: 9.5
  max: 11.1
  unit: GPa
  note: 10.3 +/- 0.8 GPa measured on Lucanus cervus elytra (Kundanati 2019)
- name: exocuticle hardness
  min: 0.6
  max: 0.8
  unit: GPa
  note: 0.7 +/- 0.1 GPa (Kundanati 2019)
- name: hardness-to-modulus ratio
  min: 0.06
  max: 0.08
  unit: null
  note: About 0.068, used by the authors as a wear-resistance indicator, in the range
    of wear-resistant biological materials
- name: puncture force at failure
  min: 1.4
  max: 2.2
  unit: N
  note: 1.8 +/- 0.4 N, stated in the preprint version of the same study; compared
    there to puncture-resistant gloves
- name: snap-through load
  min: null
  max: null
  unit: N
  note: Not given in either abstract; measure it on the printed version
- name: printed shell curvature radius
  min: 8
  max: 30
  unit: mm
  note: 'Proposal: shallow doubly-curved skin so only one region crosses the snap-through
    limit'
- name: printed wall thickness
  min: 0.8
  max: 2.4
  unit: mm
  note: 'Proposal: 2-4 perimeters, varied locally to keep the snap-through localized'
- name: stiff-to-soft modulus ratio across shell
  min: 2
  max: 10
  unit: x
  note: 'Proposal: stiff surround, softer snapping patch, reachable with infill density
    or a filament switch'
references:
- doi: 10.3390/insects10120438
  arxiv: null
  title: 'Stag Beetle Elytra: Localized Shape Retention and Puncture/Wear Resistance'
  year: 2019
  resolved: true
- doi: 10.20944/preprints201902.0132.v1
  arxiv: null
  title: 'Stag Beetle Elytra: Localized Shape-Retaining, Puncture and Wear-Resistant'
  year: 2019
  resolved: true
tags:
- lock
- stiffen
- capture
confidence: 0.8
status: verified
restricted: false
notes: 'Overlap: blk_venus_flytrap / tip_bistable snaps the whole leaf; here only
  a local patch snaps while the surround stays put, which is what a position detent
  or a load-limiting clutch on a finger needs, so the card adds a localization recipe
  (stiffness gradient) rather than repeating the bistable tip. The two references
  are the preprint and journal versions of one study, both cited because I saw both
  abstracts; only the preprint gives the 1.8 +/- 0.4 N puncture figure. Neither abstract
  gives the snap-through force or elytron size - bio_scale_mm [15, 25] mm is an estimate
  for Lucanus cervus elytra. No printed version exists in these sources; nothing was
  fabricated.'
provenance:
  query: beetle elytra locking microstructure
  seed: s021
  source: openalex
  worker: s021
  batch: 1
---

# Stag beetle localized snap-through

Organism: Lucanus cervus (European stag beetle).

Structure. The elytron is a shallow doubly-curved laminated shell - a hard exocuticle over an endocuticle of stacked chitin-fibre plies - with regional variation in thickness and stiffness.

Function. During battles and falls a small area of the shell snaps through to a second curvature and stays there, taking energy out of the impact while the rest of the cover keeps its shape; the material is also unusually puncture- and wear-resistant.

Mechanism. A locally flatter or thinner patch of the curved shell has two stable curvatures, and load pushes just that patch over the snap-through threshold while the stiffer surround stops the buckle propagating. The result is a shape-retaining dent that latches in the new position instead of springing straight back. The mechanism was validated on the beetle shell by theoretical calculation and finite-element simulation.

Scale: organism 15 to 25 mm; proposed brick 30 to 70 mm.

References:
- Stag Beetle Elytra: Localized Shape Retention and Puncture/Wear Resistance (2019), doi:10.3390/insects10120438
- Stag Beetle Elytra: Localized Shape-Retaining, Puncture and Wear-Resistant (2019), doi:10.20944/preprints201902.0132.v1

Notes. Overlap: blk_venus_flytrap / tip_bistable snaps the whole leaf; here only a local patch snaps while the surround stays put, which is what a position detent or a load-limiting clutch on a finger needs, so the card adds a localization recipe (stiffness gradient) rather than repeating the bistable tip. The two references are the preprint and journal versions of one study, both cited because I saw both abstracts; only the preprint gives the 1.8 +/- 0.4 N puncture figure. Neither abstract gives the snap-through force or elytron size - bio_scale_mm [15, 25] mm is an estimate for Lucanus cervus elytra. No printed version exists in these sources; nothing was fabricated.
