---
id: blk_elasmobranch_cartilage_tesserae_tiling
name: Elasmobranch cartilage tesserae tiling
organism: Elasmobranchii (sharks and rays), tesserae - tiled mineralised plates sheathing
  cartilaginous skeleton
structure: A tiled array of plate-like mineralised tiles, described in the source
  as sub-millimetre in size, covers the curved surfaces of the calcified cartilage
  of sharks and rays, in the manner of a flexible shell over a compliant core. The
  tiles abut edge to edge with unmineralised seams between them; no species, body
  part or tile geometry detail is given beyond this in the fetched text.
function: It gives a flexible cartilage skeleton local mechanical protection and wear
  resistance without paying for a rigid bony shell, so fins and jaws keep their compliance
  while the tiled surface takes the point loading.
mechanism: 'The source states the tiles allow protection and flexibility by behaving
  differently when the skeleton is loaded in tension and in compression: compressed
  the array closes and carries load plate to plate, tensioned the seams open and the
  surface goes compliant. So one and the same tiled surface is asymmetric, soft one
  way and stiff the other, on a doubly curved body. The compliance comes from the
  seams and from tile rotation and separation, never from straining the tiles.'
bio_scale_mm:
- 0.1
- 1.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: tile_size_mm
  min: 1.5
  max: 4
  unit: mm
  note: proposed; biological tiles reported only as 'sub-millimeter'
- name: seam_gap_mm
  min: 0.3
  max: 1
  unit: mm
  note: proposed unmineralised seam, the feature that opens in tension
- name: tile_t_mm
  min: 1
  max: 2.4
  unit: mm
  note: proposed hard tile thickness over a soft backing
- name: seam_wedge_deg
  min: null
  max: null
  unit: deg
  note: not reported; a wedged or dovetailed seam is the usual way to get the tension/compression
    asymmetry in a print
- name: field_curvature_radius_mm
  min: 15
  max: 60
  unit: mm
  note: proposed; source gives no dimension for the tessellated cartilage region
references:
- doi: 10.1038/s41467-019-13215-0
  arxiv: null
  title: Bioinspired design of flexible armor based on chiton scales
  year: 2019
  resolved: true
tags:
- conform
- stiffen
- lock
- wrap
confidence: 0.4
status: rejected
restricted: false
notes: 'WEAK by construction and reported as such: this is one sentence in the Connors
  2019 introduction, second-hand and carrying a citation list, with no species, no
  body part named beyond ''cartilaginous skeletons'', no measurement and no print.
  Everything in the mechanism field beyond the quoted tension/compression asymmetry
  is inference from that wording. The only source value is ''sub-millimeter-sized''
  tiles, so bio_scale_mm is deliberately at single-tile scale, which breaks the functional-unit
  convention (no appendage dimension is reported); flagged rather than invented. No
  printed version exists in the fetched text, so both evidence lists are empty and
  print_scale_mm 15-45 mm is my proposal for a wrap band on a cobot finger. Nearest
  library bricks: pad_miura (tessellated rough face that conforms) and pad_scales
  (overlapping shingle) - neither is tension/compression asymmetric, which is the
  only new degree of freedom here. Also note the honest doubt: an array that stiffens
  in tension duplicates jobs already covered by jamming_string, ratchet and the tension-jammed
  knuckles, and by intervertebral for a positive lock, so a printed tessera tile has
  to beat those before it earns its own brick; I would only template it as a seam-wedge
  experiment on top of the card 1 shingle.'
provenance:
  query: tessellated armour flexibility scales conform
  seed: a09
  source: s2
  worker: a09
  batch: 5
---

# Elasmobranch cartilage tesserae tiling

Organism: Elasmobranchii (sharks and rays), tesserae - tiled mineralised plates sheathing cartilaginous skeleton.

Structure. A tiled array of plate-like mineralised tiles, described in the source as sub-millimetre in size, covers the curved surfaces of the calcified cartilage of sharks and rays, in the manner of a flexible shell over a compliant core. The tiles abut edge to edge with unmineralised seams between them; no species, body part or tile geometry detail is given beyond this in the fetched text.

Function. It gives a flexible cartilage skeleton local mechanical protection and wear resistance without paying for a rigid bony shell, so fins and jaws keep their compliance while the tiled surface takes the point loading.

Mechanism. The source states the tiles allow protection and flexibility by behaving differently when the skeleton is loaded in tension and in compression: compressed the array closes and carries load plate to plate, tensioned the seams open and the surface goes compliant. So one and the same tiled surface is asymmetric, soft one way and stiff the other, on a doubly curved body. The compliance comes from the seams and from tile rotation and separation, never from straining the tiles.

Scale: organism 0.1 to 1 mm; proposed brick 15 to 45 mm.

References:
- Bioinspired design of flexible armor based on chiton scales (2019), doi:10.1038/s41467-019-13215-0

Notes. WEAK by construction and reported as such: this is one sentence in the Connors 2019 introduction, second-hand and carrying a citation list, with no species, no body part named beyond 'cartilaginous skeletons', no measurement and no print. Everything in the mechanism field beyond the quoted tension/compression asymmetry is inference from that wording. The only source value is 'sub-millimeter-sized' tiles, so bio_scale_mm is deliberately at single-tile scale, which breaks the functional-unit convention (no appendage dimension is reported); flagged rather than invented. No printed version exists in the fetched text, so both evidence lists are empty and print_scale_mm 15-45 mm is my proposal for a wrap band on a cobot finger. Nearest library bricks: pad_miura (tessellated rough face that conforms) and pad_scales (overlapping shingle) - neither is tension/compression asymmetric, which is the only new degree of freedom here. Also note the honest doubt: an array that stiffens in tension duplicates jobs already covered by jamming_string, ratchet and the tension-jammed knuckles, and by intervertebral for a positive lock, so a printed tessera tile has to beat those before it earns its own brick; I would only template it as a seam-wedge experiment on top of the card 1 shingle.
