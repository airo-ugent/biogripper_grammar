---
id: blk_weaver_starter_knot_hitch_ring
name: Weaver starter-knot hitch ring
organism: Ploceus spp. (weaverbirds, Ploceidae)
structure: 'A weaver nest begins as a flat ring of palm or grass strips knotted one
  at a time onto a slender branch: the bird lays the blade over the perch, draws its
  tip back through a bight and pulls it tight, leaving a row of hitches bound to the
  rod. This knotted ring is the only part of a hanging nest that touches the support.'
function: It fixes the nest to a smooth, slender, whippery support and gives the builder
  a tensioned framework from which the helmet and egg chamber are woven. Weavers re-use
  the anchor line, rebuilding new nests from remnant stalks left on palm-frond tips.
mechanism: 'Each hitch is a self-tightening noose: pulling the free tail shortens
  the eye and the clamp force on the rod rises with the load hung on it, so the knot
  holds under pull and only slides or opens when the tail is pushed back through.
  The loops act in friction series, and wrap count is the tunable holding parameter
  - masked-weaver males used more loops per attachment with longer blades and as they
  built more nests. Directionality is geometric, not active: load along the strip
  tightens, reverse load releases.'
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 20.0
- 55.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: hitch loops per attachment
  min: 1
  max: 5
  unit: count
  note: wrap count sets holding force; males increase it with longer strips and with
    experience (Muth 2013 thesis record, hdl.handle.net/10023/3820, no DOI so not
    citable)
- name: strip width
  min: 3
  max: 10
  unit: mm
  note: palm and sugarcane leaf fibres named by Pandian 2023; no width reported, estimate
- name: strip thickness
  min: 0.3
  max: 1.5
  unit: mm
  note: estimate; must bend into the bight without creasing
- name: rod diameter / loop span
  min: 0.2
  max: 0.8
  unit: ratio
  note: loop must close on the support; holding rises with wrap angle
- name: tail length beyond the throat
  min: 10
  max: 40
  unit: mm
  note: the free end the bird pulls to cinch the knot; doubles as the tendon tail
    in a print
- name: tail-tip taper
  min: 0.3
  max: 1.0
  unit: ratio to strip width
  note: tapered tip passes the bight; strip length and rigidity are the two properties
    weavers demonstrably select for
- name: hitches around the ring
  min: 6
  max: 24
  unit: count
  note: strips bound into the starter ring; sets the ring's pull-off load sharing
- name: loop wall hardness
  min: 70
  max: 95
  unit: Shore A
  note: TPU 95A gives the throat friction the knot depends on; stiffer PETG would
    need more wraps
references:
- doi: 10.3819/ccbr.2016.110005
  arxiv: null
  title: What Can Nest-Building Birds Teach Us?
  year: 2016
  resolved: true
- doi: 10.2307/4082640
  arxiv: null
  title: An Experimental Study of the Mechanisms of Nest Building in a Weaverbird
  year: 1962
  resolved: true
- doi: 10.11609/jott.8149.15.9.23843-23856
  arxiv: null
  title: 'Nest construction and repairing habits of Baya Weaver Ploceus philippinus
    (Aves: Passeriformes: Ploceidae) in the agricultural landscape of Villupuram District,
    Tamil Nadu, India'
  year: 2023
  resolved: true
tags:
- lock
- grasp
- wrap
confidence: 0.6
status: verified
restricted: false
notes: 'No library brick covers a cinchable loop: ratchet (avian tendon lock) and
  jamming_string (beaded-string jamming) both hold without power but neither grips
  a rod from the inside, so this is a new lock/media-handling brick - a fingertip
  noose that snags a rail or edge, or clamps a cloth strip and tensions it as the
  jaw closes. Overlaps the lock family if the curator prefers a merge. No source printed
  it, in FDM or any process, so both evidence lists are empty; the move is trivially
  printable as a loop-with-throat in TPU, which is the plain mechanical argument the
  promotion criteria allow. bio_scale_mm is an estimate (bill-scaled) - no seed source
  reports mm for a knot. print_scale_mm 20-55 mm chosen so one brick clamps the 5-20
  mm rails and edges a gripper can snag and still leaves a tail to tension. Main doubt:
  the pull-out force of a printed loop depends on layer direction along the strip,
  so a coupon test along and across the print direction is the verification step;
  and the loop-count evidence traces to a DOI-less thesis, so verify against Collias
  and Collias 1962/1964 plates before promotion.'
provenance:
  query: weaver bird knot nest building
  seed: s190
  source: openalex
  worker: s190
  batch: 1
---

# Weaver starter-knot hitch ring

Organism: Ploceus spp. (weaverbirds, Ploceidae).

Structure. A weaver nest begins as a flat ring of palm or grass strips knotted one at a time onto a slender branch: the bird lays the blade over the perch, draws its tip back through a bight and pulls it tight, leaving a row of hitches bound to the rod. This knotted ring is the only part of a hanging nest that touches the support.

Function. It fixes the nest to a smooth, slender, whippery support and gives the builder a tensioned framework from which the helmet and egg chamber are woven. Weavers re-use the anchor line, rebuilding new nests from remnant stalks left on palm-frond tips.

Mechanism. Each hitch is a self-tightening noose: pulling the free tail shortens the eye and the clamp force on the rod rises with the load hung on it, so the knot holds under pull and only slides or opens when the tail is pushed back through. The loops act in friction series, and wrap count is the tunable holding parameter - masked-weaver males used more loops per attachment with longer blades and as they built more nests. Directionality is geometric, not active: load along the strip tightens, reverse load releases.

Scale: organism 10 to 40 mm; proposed brick 20 to 55 mm.

References:
- What Can Nest-Building Birds Teach Us? (2016), doi:10.3819/ccbr.2016.110005
- An Experimental Study of the Mechanisms of Nest Building in a Weaverbird (1962), doi:10.2307/4082640
- Nest construction and repairing habits of Baya Weaver Ploceus philippinus (Aves: Passeriformes: Ploceidae) in the agricultural landscape of Villupuram District, Tamil Nadu, India (2023), doi:10.11609/jott.8149.15.9.23843-23856

Notes. No library brick covers a cinchable loop: ratchet (avian tendon lock) and jamming_string (beaded-string jamming) both hold without power but neither grips a rod from the inside, so this is a new lock/media-handling brick - a fingertip noose that snags a rail or edge, or clamps a cloth strip and tensions it as the jaw closes. Overlaps the lock family if the curator prefers a merge. No source printed it, in FDM or any process, so both evidence lists are empty; the move is trivially printable as a loop-with-throat in TPU, which is the plain mechanical argument the promotion criteria allow. bio_scale_mm is an estimate (bill-scaled) - no seed source reports mm for a knot. print_scale_mm 20-55 mm chosen so one brick clamps the 5-20 mm rails and edges a gripper can snag and still leaves a tail to tension. Main doubt: the pull-out force of a printed loop depends on layer direction along the strip, so a coupon test along and across the print direction is the verification step; and the loop-count evidence traces to a DOI-less thesis, so verify against Collias and Collias 1962/1964 plates before promotion.
