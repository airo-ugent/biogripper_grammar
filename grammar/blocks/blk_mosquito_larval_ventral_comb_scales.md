---
id: blk_mosquito_larval_ventral_comb_scales
name: Mosquito larval ventral comb scales
organism: Culicidae (mosquito) 4th-instar larva, abdominal segment VIII
structure: A ventral comb of 22 large pointed scales set in two irregular rows on
  abdominal segment VIII; each scale carries a fine fringe at its base (Miyagi 2022,
  fig. 3G).
function: A gripping comb that braces the posterior venter against the substrate while
  the larva pulls itself along. The source records count, shape and row arrangement
  only, so the anchoring role is the standard interpretation, not a measurement.
mechanism: 'Free-standing pointed scales cantilevered from a double row: loaded from
  the front the tips dig in and the bed resists, loaded from behind they flatten and
  slide, which gives anisotropic friction from a purely passive bristle array. Irregular
  double-row placement keeps some scales loaded even on an uneven surface.'
bio_scale_mm:
- 0.3
- 1.2
print_scale_mm:
- 12.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: comb scale count
  min: 22
  max: 22
  unit: scales
  note: Miyagi 2022, 4th instar holotype
- name: comb rows
  min: 2
  max: 2
  unit: rows
  note: irregular double rows, so about 11 scales per row
- name: scale shape
  min: null
  max: null
  unit: null
  note: pointed, free-standing, with fine fringe at base; source gives no linear dimensions
    for a single scale
- name: comb width on segment
  min: null
  max: null
  unit: mm
  note: not reported; bio_scale_mm is inferred from the 1.25 mm head width scaling
    down to segment VIII
- name: printed tooth height
  min: 1.5
  max: 4.0
  unit: mm
  note: proposed; tall enough for a 0.4 mm nozzle to print a free cantilever
- name: printed tooth spacing
  min: 2.0
  max: 4.0
  unit: mm
  note: proposed
- name: printed tooth rake angle
  min: 20
  max: 70
  unit: degrees
  note: proposed sweep from forward-leaning to near-normal; source gives no angle
- name: printed backing thickness
  min: 2.0
  max: 4.0
  unit: mm
  note: proposed, to keep the comb a tip pad rather than a finger
references:
- doi: 10.7601/mez.73.7
  arxiv: null
  title: 'Description of a new mosquito species, Topomyia (Suaymyia) puehensis, (Diptera:
    Culicidae) from Sarawak, Malaysia'
  year: 2022
  resolved: true
tags:
- brush
- grasp
- scrape
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: geometrically the closest of these four cards to tip brick pad_bristle
  (insect grooming setae and combs); functionally it duplicates the anisotropic-friction
  idea already carried by pad_scales (snake ventral scales), so its value is a second,
  independent directional-comb instance with counted teeth (22 in 2 rows) rather than
  a new principle. Doubts: single species, single specimen, no printed FDM analogue;
  bio_scale_mm is inferred (flagged in parameters) because the source measures head
  and siphon but not the comb. Function is interpretation, as stated. print_scale_mm
  chosen as a comb insert that fills roughly a fingertip footprint, the 12 mm end
  being the smallest patch that still holds 2 rows of print-spaced teeth.'
provenance:
  query: mosquito antenna cleaning comb
  seed: s092
  source: openalex
  worker: s092
  batch: 1
---

# Mosquito larval ventral comb scales

Organism: Culicidae (mosquito) 4th-instar larva, abdominal segment VIII.

Structure. A ventral comb of 22 large pointed scales set in two irregular rows on abdominal segment VIII; each scale carries a fine fringe at its base (Miyagi 2022, fig. 3G).

Function. A gripping comb that braces the posterior venter against the substrate while the larva pulls itself along. The source records count, shape and row arrangement only, so the anchoring role is the standard interpretation, not a measurement.

Mechanism. Free-standing pointed scales cantilevered from a double row: loaded from the front the tips dig in and the bed resists, loaded from behind they flatten and slide, which gives anisotropic friction from a purely passive bristle array. Irregular double-row placement keeps some scales loaded even on an uneven surface.

Scale: organism 0.3 to 1.2 mm; proposed brick 12 to 30 mm.

References:
- Description of a new mosquito species, Topomyia (Suaymyia) puehensis, (Diptera: Culicidae) from Sarawak, Malaysia (2022), doi:10.7601/mez.73.7

Notes. Overlap: geometrically the closest of these four cards to tip brick pad_bristle (insect grooming setae and combs); functionally it duplicates the anisotropic-friction idea already carried by pad_scales (snake ventral scales), so its value is a second, independent directional-comb instance with counted teeth (22 in 2 rows) rather than a new principle. Doubts: single species, single specimen, no printed FDM analogue; bio_scale_mm is inferred (flagged in parameters) because the source measures head and siphon but not the comb. Function is interpretation, as stated. print_scale_mm chosen as a comb insert that fills roughly a fingertip footprint, the 12 mm end being the smallest patch that still holds 2 rows of print-spaced teeth.
