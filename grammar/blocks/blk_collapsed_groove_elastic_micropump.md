---
id: blk_collapsed_groove_elastic_micropump
name: Collapsed groove elastic micropump
organism: Trochilidae (hummingbirds), filmed in 18 species from seven of the nine
  main clades
structure: A forked tongue whose two grooves are thin-walled elastic channels that
  can be crushed flat dorsoventrally and held shut on the way out of the bill.
function: Loads nectar into the grooves within a single brief contact with the fluid
  surface, fast enough to keep up with the bird's high licking rate, and does it without
  forming the menisci that capillary filling requires.
mechanism: Extrusion through the closing bill tips compresses the tongue, and it stays
  flattened until it touches the liquid. On contact the walls re-expand, and the reopening
  of that collapsed section drives fluid into the grooves an order of magnitude faster
  than capillarity could fill them. The pumping force is stored elastic energy in
  the groove walls, released by wetting rather than by muscle.
bio_scale_mm:
- 6.0
- 10.0
print_scale_mm:
- 40.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
parameters:
- name: collapse gap the probe is squeezed through
  min: 0.5
  max: 2
  unit: mm
  note: the bird's bill opens only enough for the furled tongue to squeeze past (PNAS
    2011); printed as a collar bore
- name: groove width d
  min: 1
  max: 2.5
  unit: mm
  note: bio about 0.15 mm; 0.7 mm in the silicone analogue (Siefert 2025)
- name: groove wall thickness
  min: 0.2
  max: 0.5
  unit: mm
  note: bio about 0.025 mm; 0.135 mm sheet in the silicone analogue
- name: groove wall height h
  min: 2
  max: 5
  unit: mm
  note: bio about 0.15 mm; 0.8 mm in the silicone analogue
- name: collapse depth as fraction of open height
  min: 0.15
  max: 0.7
  unit: fraction
  note: design proposal; sources report the tongue stays flattened until contact but
    give no ratio
- name: contact-to-refill time
  min: 0.02
  max: 0.2
  unit: s
  note: a full tongue transformation cycle takes as little as 1/20 s (PNAS 2011)
- name: refill speed versus capillary filling
  min: 10
  max: 10
  unit: x
  note: RSPB 2015 claims loading an order of magnitude faster than capillarity
references:
- doi: 10.1098/rspb.2015.1014
  arxiv: null
  title: Hummingbird tongues are elastic micropumps
  year: 2015
  resolved: true
- doi: 10.1073/pnas.1016944108
  arxiv: null
  title: The hummingbird tongue is a fluid trap, not a capillary tube
  year: 2011
  resolved: true
- doi: 10.1038/s41467-025-60203-8
  arxiv: null
  title: Elastocapillary sequential fluid capture in hummingbird-inspired grooved
    sheets
  year: 2025
  resolved: true
tags:
- capture
- reach
- conform
confidence: 0.55
status: verified
restricted: false
notes: 'Same animal as card 1 but a different mechanism: card 1 traps on the way out,
  this one pumps on the way in, so they are separate bricks (trap = a geometry that
  seals, pump = stored elastic energy released by wetting). Overlaps: ''Pumping lateral
  grooved bat tongue'' is the closest existing card (groove pumping in a nectar bat,
  without the collapse and recover step), then ''Bee galeal capillary channel''; the
  jump from collapsed to open also rhymes with the tip_bistable family and ''Venus
  flytrap bistable snapping lobe''. A pre-buckled crushed TPU channel that springs
  open on contact is easily printed; the honest uncertainty is whether re-expansion
  moves a useful volume of viscous cleaning fluid in the milliseconds available. Flag:
  the literature disputes itself, since RSPB 2015 falsifies capillarity for groove
  filling while Kim 2012 (card 3) concludes capillary suction matters in many natural
  settings, so neither should be presented as settled. print_scale_mm is my proposal
  (a 40 to 70 mm grooved probe segment spanning several grooves). No printed version
  in these sources. No embedded instructions in the fetched material.'
provenance:
  query: hummingbird tongue fluid trapping
  seed: r142
  source: openalex
  worker: r142
  batch: 2
---

# Collapsed groove elastic micropump

Organism: Trochilidae (hummingbirds), filmed in 18 species from seven of the nine main clades.

Structure. A forked tongue whose two grooves are thin-walled elastic channels that can be crushed flat dorsoventrally and held shut on the way out of the bill.

Function. Loads nectar into the grooves within a single brief contact with the fluid surface, fast enough to keep up with the bird's high licking rate, and does it without forming the menisci that capillary filling requires.

Mechanism. Extrusion through the closing bill tips compresses the tongue, and it stays flattened until it touches the liquid. On contact the walls re-expand, and the reopening of that collapsed section drives fluid into the grooves an order of magnitude faster than capillarity could fill them. The pumping force is stored elastic energy in the groove walls, released by wetting rather than by muscle.

Scale: organism 6 to 10 mm; proposed brick 40 to 70 mm.

References:
- Hummingbird tongues are elastic micropumps (2015), doi:10.1098/rspb.2015.1014
- The hummingbird tongue is a fluid trap, not a capillary tube (2011), doi:10.1073/pnas.1016944108
- Elastocapillary sequential fluid capture in hummingbird-inspired grooved sheets (2025), doi:10.1038/s41467-025-60203-8

Notes. Same animal as card 1 but a different mechanism: card 1 traps on the way out, this one pumps on the way in, so they are separate bricks (trap = a geometry that seals, pump = stored elastic energy released by wetting). Overlaps: 'Pumping lateral grooved bat tongue' is the closest existing card (groove pumping in a nectar bat, without the collapse and recover step), then 'Bee galeal capillary channel'; the jump from collapsed to open also rhymes with the tip_bistable family and 'Venus flytrap bistable snapping lobe'. A pre-buckled crushed TPU channel that springs open on contact is easily printed; the honest uncertainty is whether re-expansion moves a useful volume of viscous cleaning fluid in the milliseconds available. Flag: the literature disputes itself, since RSPB 2015 falsifies capillarity for groove filling while Kim 2012 (card 3) concludes capillary suction matters in many natural settings, so neither should be presented as settled. print_scale_mm is my proposal (a 40 to 70 mm grooved probe segment spanning several grooves). No printed version in these sources. No embedded instructions in the fetched material.
