---
id: blk_elytral_seam_clasp_and_suture
name: Elytral seam clasp and suture
organism: Coleoptera (beetles; epipleural flanges, mesoscutellar shield, fused sutures
  in Carabus, Zopherinae, Tenebrionidae, Geotrupidae, Cetoniinae)
structure: The inner edges of the hardened forewing covers are folded inward as overlapping
  epipleural flanges that ride past each other; a sclerotized mesoscutellar shield
  drops into the midline as a peg, some lineages add internal ridge protrusions (schiza),
  and in flightless or burrowing beetles the flanges fuse into a strongly interlocking
  suture instead of a sliding seam.
function: It keeps the two covers firmly joined over the tucked-away hindwing and
  body, so the beetle can be squeezed, attacked or desiccation-stressed without the
  case coming open, yet lift both halves together in one motion to fly.
mechanism: 'Three superimposed locks act on one seam: overlapping flanges block out-of-plane
  separation while allowing in-plane slide (a form-closed clasp); the midline peg
  stops the seam peeling open from the front; and an interdigitating suture forces
  any crack to follow a tortuous toothed path, the design credited with letting ironclad
  beetles withstand extreme load before fracturing. Because the parts only lock in
  one translation, opening is a single slide-and-lift, and the recessed epipleural
  variant lets an appendage extend while the covers stay shut.'
bio_scale_mm:
- 5.0
- 30.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: flange overlap width
  min: null
  max: null
  unit: mm
  note: Inward-folded epipleura ride past each other (Goczał & Beutel 2023) with no
    dimension given; propose 1.5-3 mm printed overlap
- name: midline peg engagement
  min: null
  max: null
  unit: mm
  note: Mesoscutellar shield as locking device, no size in the review; propose 0.8-2
    mm printed detent
- name: suture tooth wavelength
  min: null
  max: null
  unit: mm
  note: Interlocking sutures of Zopherinae, no dimension reported; propose 2-6 mm
    printed teeth along the seam
- name: fusion state
  min: 0
  max: 1
  unit: binary
  note: 0 = sliding seam that still opens (most beetles), 1 = fused covers (flightless/burrowing
    lineages) - one template family, two end states
- name: pass-through recess
  min: null
  max: null
  unit: mm
  note: 'Cetoniinae: a recess of the epipleural region allows hindwing extension with
    the elytra closed; printed as a slot that lets an instrument shaft slide while
    the cowl stays clamped'
- name: internal ridge (schiza) height
  min: null
  max: null
  unit: mm
  note: Protrusions on the internal elytral surface, an additional locking device
    in extinct lineages; no size given
- name: cover wall thickness
  min: 0.2
  max: 0.3
  unit: mm
  note: Bio elytral panel ~250 um (Guo 2012); printed equivalent 1.5-3 mm skins
references:
- doi: 10.1098/rsbl.2022.0559
  arxiv: null
  title: 'Beetle elytra: evolution, modifications and biological functions'
  year: 2023
  resolved: true
tags:
- lock
- conform
- capture
confidence: 0.75
status: verified
restricted: false
notes: 'Overlap: blk_brittle_star_lock / intervertebral is a point boss-and-recess
  between segments; this is a long seam clasp between two mating shells, plus the
  peel-resistant suture and the pass-through recess (holds a carried instrument while
  staying shut), which the brittle-star card does not cover. Everything here comes
  from the review text I read (Goczał & Beutel 2023), which cites the ironclad-beetle
  and Nosoderma toughening work as its own refs [51,52] - I did not read those primary
  papers, so I do not cite them. The review gives no dimensions and no organism size:
  bio_scale_mm [5, 30] mm spans small beetles to large carabids as an estimate. print_scale_mm
  = a two-shell finger cover or wrist cowl.'
provenance:
  query: beetle elytra locking microstructure
  seed: s021
  source: openalex
  worker: s021
  batch: 1
---

# Elytral seam clasp and suture

Organism: Coleoptera (beetles; epipleural flanges, mesoscutellar shield, fused sutures in Carabus, Zopherinae, Tenebrionidae, Geotrupidae, Cetoniinae).

Structure. The inner edges of the hardened forewing covers are folded inward as overlapping epipleural flanges that ride past each other; a sclerotized mesoscutellar shield drops into the midline as a peg, some lineages add internal ridge protrusions (schiza), and in flightless or burrowing beetles the flanges fuse into a strongly interlocking suture instead of a sliding seam.

Function. It keeps the two covers firmly joined over the tucked-away hindwing and body, so the beetle can be squeezed, attacked or desiccation-stressed without the case coming open, yet lift both halves together in one motion to fly.

Mechanism. Three superimposed locks act on one seam: overlapping flanges block out-of-plane separation while allowing in-plane slide (a form-closed clasp); the midline peg stops the seam peeling open from the front; and an interdigitating suture forces any crack to follow a tortuous toothed path, the design credited with letting ironclad beetles withstand extreme load before fracturing. Because the parts only lock in one translation, opening is a single slide-and-lift, and the recessed epipleural variant lets an appendage extend while the covers stay shut.

Scale: organism 5 to 30 mm; proposed brick 40 to 90 mm.

References:
- Beetle elytra: evolution, modifications and biological functions (2023), doi:10.1098/rsbl.2022.0559

Notes. Overlap: blk_brittle_star_lock / intervertebral is a point boss-and-recess between segments; this is a long seam clasp between two mating shells, plus the peel-resistant suture and the pass-through recess (holds a carried instrument while staying shut), which the brittle-star card does not cover. Everything here comes from the review text I read (Goczał & Beutel 2023), which cites the ironclad-beetle and Nosoderma toughening work as its own refs [51,52] - I did not read those primary papers, so I do not cite them. The review gives no dimensions and no organism size: bio_scale_mm [5, 30] mm spans small beetles to large carabids as an estimate. print_scale_mm = a two-shell finger cover or wrist cowl.
