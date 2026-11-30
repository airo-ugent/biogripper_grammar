---
id: blk_pentagon_tile_defects_close_curved_skins
name: Pentagon tile defects close curved skins
organism: Ostracioidea (boxfishes, cowfishes, trunkfishes)
structure: The tile mix is hexagon-dominated on the flanks but always contains pentagonal,
  heptagonal, triangular, tetragonal and octagonal tiles, scattered over the shell
  rather than zoned, and the tiles sitting at the highest curvature have the fewest
  neighbours.
function: Lets a single construction rule close surfaces of very different cross-section
  - ellipsoid, triangular, rectangular, pentangular - and cover a curved, partly closed
  body with rigid tiles that still meet edge to edge.
mechanism: 'Hexagons tile a flat sheet with the best density and robustness, but a
  closed convex surface cannot be built from hexagons alone: it needs a surplus of
  sub-six-fold tiles to inject positive curvature, which is why five-sided tiles are
  the second most common type and why the most strongly curved tiles have the fewest
  neighbours. Each such defect is a topological charge that makes the sheet bend out
  of plane while every boundary stays abutting, so curvature is carried by tile count
  and not by bending or stretching an individual tile.'
bio_scale_mm:
- 20.0
- 160.0
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: hexagonal tile share
  min: 40
  max: 71
  unit: '%'
  note: flat-sheet majority type
- name: pentagonal tile share
  min: 13
  max: 22
  unit: '%'
  note: the positive-curvature defects
- name: heptagonal tile share
  min: 10
  max: 21
  unit: '%'
  note: over-six-fold tiles, associated with saddle-like regions
- name: triangular tile share
  min: 3
  max: 10
  unit: '%'
  note: reported across all 13 species
- name: tetragonal tile share
  min: 0
  max: 7
  unit: '%'
  note: rare
- name: octagonal tile share
  min: 0
  max: 5
  unit: '%'
  note: rare; a few tiles exceed eight neighbours
- name: tile neighbour count
  min: 3
  max: 8
  unit: neighbours
  note: equals polygon sides; highest-curvature tiles sit at the low end
- name: defect count per unit surface
  min: null
  max: null
  unit: per cm^2
  note: not reported; for a printed dome compute it from the integrated curvature
    instead of copying the biological fraction
references:
- doi: 10.1038/s42003-024-07119-z
  arxiv: null
  title: Comparative architecture of the tessellated boxfish (Ostracioidea) carapace
  year: 2024
  resolved: true
tags:
- conform
- wrap
- stiffen
confidence: 0.8
status: verified
restricted: false
notes: 'This is the generator rule a tiled-brick template needs: a hexagonal tile
  field cannot be laid on a convex fingertip cap without deliberate five- and seven-sided
  tiles, so the template should place defects from the target surface''s curvature
  and keep every boundary edge-to-edge. Pairs with card 1 (the same mosaic, viewed
  as stiffness) and with card 5 (the same boundaries, viewed as crack arrest); conceptually
  it is the rigid-tile sibling of the promoted log_spiral/taper idea of getting compliance
  out of a discretised body. Best used together with pad_plain or pad_pocket as the
  substrate the tiles sit on. Sources report only the observed tile-shape frequencies,
  so the defect-placement arithmetic is mine, not theirs; no printing evidence in
  any hit.'
provenance:
  query: boxfish carapace scute
  seed: s047
  source: s2
  worker: s047
  batch: 1
---

# Pentagon tile defects close curved skins

Organism: Ostracioidea (boxfishes, cowfishes, trunkfishes).

Structure. The tile mix is hexagon-dominated on the flanks but always contains pentagonal, heptagonal, triangular, tetragonal and octagonal tiles, scattered over the shell rather than zoned, and the tiles sitting at the highest curvature have the fewest neighbours.

Function. Lets a single construction rule close surfaces of very different cross-section - ellipsoid, triangular, rectangular, pentangular - and cover a curved, partly closed body with rigid tiles that still meet edge to edge.

Mechanism. Hexagons tile a flat sheet with the best density and robustness, but a closed convex surface cannot be built from hexagons alone: it needs a surplus of sub-six-fold tiles to inject positive curvature, which is why five-sided tiles are the second most common type and why the most strongly curved tiles have the fewest neighbours. Each such defect is a topological charge that makes the sheet bend out of plane while every boundary stays abutting, so curvature is carried by tile count and not by bending or stretching an individual tile.

Scale: organism 20 to 160 mm; proposed brick 20 to 50 mm.

References:
- Comparative architecture of the tessellated boxfish (Ostracioidea) carapace (2024), doi:10.1038/s42003-024-07119-z

Notes. This is the generator rule a tiled-brick template needs: a hexagonal tile field cannot be laid on a convex fingertip cap without deliberate five- and seven-sided tiles, so the template should place defects from the target surface's curvature and keep every boundary edge-to-edge. Pairs with card 1 (the same mosaic, viewed as stiffness) and with card 5 (the same boundaries, viewed as crack arrest); conceptually it is the rigid-tile sibling of the promoted log_spiral/taper idea of getting compliance out of a discretised body. Best used together with pad_plain or pad_pocket as the substrate the tiles sit on. Sources report only the observed tile-shape frequencies, so the defect-placement arithmetic is mine, not theirs; no printing evidence in any hit.
