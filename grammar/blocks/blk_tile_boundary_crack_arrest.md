---
id: blk_tile_boundary_crack_arrest
name: Tile-boundary crack arrest
organism: Ostracioidea (boxfishes, cowfishes, trunkfishes)
structure: A mosaic of abutting, non-overlapping calcified tiles whose suture lines
  run continuously across the shell, changing tile size, orientation and thickness
  from one side of each boundary to the next and zig-zagging because tile sides vary
  from three to eight.
function: 'Keeps a local injury local: the tessellated pattern stops a crack from
  running through the carapace, so the shield survives puncture and repeated loading
  instead of splitting into two halves.'
mechanism: A crack tip inside one tile has to be re-established in the next tile across
  a boundary whose thickness, orientation and in-plane stiffness are different, so
  the driving stress is blurred at the seam instead of concentrating straight ahead.
  With boundaries every few millimetres and their direction rotating at every multi-sided
  tile, the only available path is tortuous and alternately opening, sliding and tearing,
  which costs more energy than stopping. Edge tiles are the thickest, so the highest-stress
  region is also the region with the shortest crack segments between arrest lines.
bio_scale_mm:
- 7.0
- 60.0
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: tile sides
  min: 3
  max: 8
  unit: sides
  note: the reported range; mixed side counts rotate the boundary direction a crack
    must follow
- name: hexagonal tile share
  min: 40
  max: 71
  unit: '%'
  note: majority type, sets the baseline boundary density
- name: seam width
  min: 0.4
  max: 1.2
  unit: mm
  note: FDM proposal, one to two extrusion widths; not from the source
- name: seam depth
  min: 70
  max: 100
  unit: '% of local thickness'
  note: 'biology: boundaries go through the plate; my print proposal leaves a thin
    back web so the skin stays one piece'
- name: tile size on a flexed pad
  min: 3
  max: 10
  unit: mm
  note: 'my proposal: smaller tiles mean more arrest lines per crack path but fewer
    perimeters to print'
- name: edge-tile aspect ratio
  min: 0.3
  max: 0.4
  unit: '-'
  note: thickness/width at the highest-stress ridges
- name: tile corner fillet radius
  min: null
  max: null
  unit: mm
  note: not reported; sharp polygon corners are the stress risers in a print, so fillet
    them - propose 0.5-1.5 mm
references:
- doi: 10.1038/s42003-024-07119-z
  arxiv: null
  title: Comparative architecture of the tessellated boxfish (Ostracioidea) carapace
  year: 2024
  resolved: true
tags:
- lock
- conform
- clean
confidence: 0.65
status: verified
restricted: false
notes: 'Aimed at brick durability rather than a new function: a TPU/PETG wiping or
  scraping pad that flexes millions of times fails by a nick growing across the contact
  face, and a printed seam mosaic gives it arrest lines. The source states the crack-arrest
  function but attributes the mechanics to a separate study (the s047.json hit ''Role
  of Architecture in Controlling Crack Propagation Direction Bio-Inspired From Boxfish
  Scute'', Hosseini, Garner, Naleway, McKittrick, 2018) which arrived with an empty
  abstract and no DOI or arXiv id, so it cannot be cited here and probably holds printed-specimen
  evidence worth fetching in a later batch - that is why this card carries one reference
  and a middling confidence. The fracture-mechanics sentences are my standard interpretation
  of a stiffness-contrasted boundary, not a measurement from the source. Overlaps
  blk_snake_scale and brick pad_scales only in that both are scaled skins; friction
  is irrelevant here, and unlike blk_brittle_star_lock and ratchet the boundaries
  do not transmit load, they interrupt cracks. No printing evidence in any hit; print_scale_mm
  is my assumption for a full fingertip contact face.'
provenance:
  query: boxfish carapace scute
  seed: s047
  source: s2
  worker: s047
  batch: 1
---

# Tile-boundary crack arrest

Organism: Ostracioidea (boxfishes, cowfishes, trunkfishes).

Structure. A mosaic of abutting, non-overlapping calcified tiles whose suture lines run continuously across the shell, changing tile size, orientation and thickness from one side of each boundary to the next and zig-zagging because tile sides vary from three to eight.

Function. Keeps a local injury local: the tessellated pattern stops a crack from running through the carapace, so the shield survives puncture and repeated loading instead of splitting into two halves.

Mechanism. A crack tip inside one tile has to be re-established in the next tile across a boundary whose thickness, orientation and in-plane stiffness are different, so the driving stress is blurred at the seam instead of concentrating straight ahead. With boundaries every few millimetres and their direction rotating at every multi-sided tile, the only available path is tortuous and alternately opening, sliding and tearing, which costs more energy than stopping. Edge tiles are the thickest, so the highest-stress region is also the region with the shortest crack segments between arrest lines.

Scale: organism 7 to 60 mm; proposed brick 20 to 50 mm.

References:
- Comparative architecture of the tessellated boxfish (Ostracioidea) carapace (2024), doi:10.1038/s42003-024-07119-z

Notes. Aimed at brick durability rather than a new function: a TPU/PETG wiping or scraping pad that flexes millions of times fails by a nick growing across the contact face, and a printed seam mosaic gives it arrest lines. The source states the crack-arrest function but attributes the mechanics to a separate study (the s047.json hit 'Role of Architecture in Controlling Crack Propagation Direction Bio-Inspired From Boxfish Scute', Hosseini, Garner, Naleway, McKittrick, 2018) which arrived with an empty abstract and no DOI or arXiv id, so it cannot be cited here and probably holds printed-specimen evidence worth fetching in a later batch - that is why this card carries one reference and a middling confidence. The fracture-mechanics sentences are my standard interpretation of a stiffness-contrasted boundary, not a measurement from the source. Overlaps blk_snake_scale and brick pad_scales only in that both are scaled skins; friction is irrelevant here, and unlike blk_brittle_star_lock and ratchet the boundaries do not transmit load, they interrupt cracks. No printing evidence in any hit; print_scale_mm is my assumption for a full fingertip contact face.
