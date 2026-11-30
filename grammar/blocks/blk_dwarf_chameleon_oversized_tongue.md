---
id: blk_dwarf_chameleon_oversized_tongue
name: Dwarf chameleon oversized tongue apparatus
organism: 20 chameleon species in 9 genera (Rhampholeon, Brookesia, Rieppeleon, Bradypodion,
  Trioceros, Furcifer, Calumma)
structure: 'In small species the whole feeding apparatus is proportionately bigger:
  jaws are relatively longer, and the tongue apparatus and tongue muscle cross-sectional
  area are relatively larger than in large species, at a constant body-to-apparatus
  shape.'
function: 'It buys reach: a 47 mm snout-vent-length Rhampholeon spinosus projects
  2.5 body lengths at 2,590 m s-2 and 14,040 W kg-1, while a 198 mm Furcifer oustaleti
  manages about 1.0 body lengths and 286 m s-2.'
mechanism: Peak velocity stays nearly size-independent (2.91-5.41 m/s over a five-fold
  body-size range), so a shorter accelerative stroke in the animal of the same shape
  forces higher acceleration and higher mass-specific power. Projection distance and
  duration scale with negative allometry against body length, while velocity, acceleration
  and power scale with isometry (Anderson 2016). Elastic recoil makes this work at
  either size, and because recoil is far less temperature-sensitive than muscle shortening
  (only 10-19% loss per 10 degC versus >42% for the muscle-powered retraction), the
  same printed projector would keep its stroke cold.
bio_scale_mm:
- 10.3
- 49.3
print_scale_mm:
- 40.0
- 140.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- hydraulic
- passive
parameters:
- name: body_length_range
  min: 40
  max: 198
  unit: mm SVL
  note: five-fold size range sampled; the printed analogue is the module housing length
- name: jaw_length
  min: 10.3
  max: 49.3
  unit: mm
  note: 'scaled with negative allometry: proportionately longer in small animals'
- name: projection_distance
  min: 37.0
  max: 267.6
  unit: mm
  note: maximal tongue reach per species, smallest to largest
- name: reach_ratio
  min: 1.5
  max: 2.5
  unit: x body length
  note: average 1.5x, up to 2.5x in the smallest species sampled
- name: peak_velocity
  min: 2.91
  max: 5.41
  unit: m/s
  note: near size-independent across the family - the key transferable number
- name: peak_acceleration
  min: 286
  max: 2590
  unit: m/s2
  note: 29-264 g, rising as size falls
- name: peak_mass_specific_power
  min: 1410
  max: 14040
  unit: W/kg
  note: rising as size falls
- name: thermal_dependence_of_recoil
  min: 10
  max: 19
  unit: '% loss per 10 degC'
  note: elastic projection vs >42% for muscle-powered retraction (Anderson & Deban
    2010)
references:
- doi: 10.1038/srep18625
  arxiv: null
  title: 'Off like a shot: scaling of ballistic tongue projection reveals extremely
    high performance in small chameleons'
  year: 2016
  resolved: true
- doi: 10.1073/pnas.0910778107
  arxiv: null
  title: Ballistic tongue projection in chameleons maintains high performance at low
    temperature
  year: 2010
  resolved: true
tags:
- reach
- capture
confidence: 0.6
status: verified
restricted: false
notes: 'This is a scaling rule rather than a single anatomical structure, and I have
  flagged that for the curator: it is arguably a note on the sliding-spring card,
  but I kept it separate because the library wants a brick TEMPLATE spanning a size
  range, and this is the one source in the seed that gives a full size-vs-performance
  table for one geometry. Print scale 40-140 mm = the same projector printed at four
  sizes, one per finger-segment slot; the transferable claim is constant absolute
  velocity (~3-5 m/s) with proportional reach rising as size falls, so the miniature
  variants are the ones worth building for narrow gaps. No overlap with any promoted
  card (no reach brick exists yet); it informs ''taper'' and ''spool'' rather than
  duplicating them. Caveat: no FDM print of any elastic-recoil projector appears in
  this hit set, so all print evidence is empty and confidence reflects reproducing
  the geometry and stroke ratio, not the 264 g accelerations.'
provenance:
  query: chameleon tongue projection
  seed: s139
  source: openalex
  worker: s139
  batch: 1
---

# Dwarf chameleon oversized tongue apparatus

Organism: 20 chameleon species in 9 genera (Rhampholeon, Brookesia, Rieppeleon, Bradypodion, Trioceros, Furcifer, Calumma).

Structure. In small species the whole feeding apparatus is proportionately bigger: jaws are relatively longer, and the tongue apparatus and tongue muscle cross-sectional area are relatively larger than in large species, at a constant body-to-apparatus shape.

Function. It buys reach: a 47 mm snout-vent-length Rhampholeon spinosus projects 2.5 body lengths at 2,590 m s-2 and 14,040 W kg-1, while a 198 mm Furcifer oustaleti manages about 1.0 body lengths and 286 m s-2.

Mechanism. Peak velocity stays nearly size-independent (2.91-5.41 m/s over a five-fold body-size range), so a shorter accelerative stroke in the animal of the same shape forces higher acceleration and higher mass-specific power. Projection distance and duration scale with negative allometry against body length, while velocity, acceleration and power scale with isometry (Anderson 2016). Elastic recoil makes this work at either size, and because recoil is far less temperature-sensitive than muscle shortening (only 10-19% loss per 10 degC versus >42% for the muscle-powered retraction), the same printed projector would keep its stroke cold.

Scale: organism 10.3 to 49.3 mm; proposed brick 40 to 140 mm.

References:
- Off like a shot: scaling of ballistic tongue projection reveals extremely high performance in small chameleons (2016), doi:10.1038/srep18625
- Ballistic tongue projection in chameleons maintains high performance at low temperature (2010), doi:10.1073/pnas.0910778107

Notes. This is a scaling rule rather than a single anatomical structure, and I have flagged that for the curator: it is arguably a note on the sliding-spring card, but I kept it separate because the library wants a brick TEMPLATE spanning a size range, and this is the one source in the seed that gives a full size-vs-performance table for one geometry. Print scale 40-140 mm = the same projector printed at four sizes, one per finger-segment slot; the transferable claim is constant absolute velocity (~3-5 m/s) with proportional reach rising as size falls, so the miniature variants are the ones worth building for narrow gaps. No overlap with any promoted card (no reach brick exists yet); it informs 'taper' and 'spool' rather than duplicating them. Caveat: no FDM print of any elastic-recoil projector appears in this hit set, so all print evidence is empty and confidence reflects reproducing the geometry and stroke ratio, not the 264 g accelerations.
