---
id: blk_opening_rim_scute_collar
name: Opening-rim scute collar
organism: Ostracioidea (boxfishes, cowfishes, trunkfishes)
structure: 'Tiles that ring a carapace opening form a distinct type: smallest in every
  measured dimension of the flat-region clusters, highest thickness-to-width ratio,
  fewest neighbours of all five clusters, because at least one of their margins borders
  free space instead of another tile.'
function: Hands a rigid box over to soft or moving parts - eye, fin base, mouth, gill
  - without letting the junction become the place the armor tears, and keeps the shell
  closed everywhere else.
mechanism: A small tile footprint combined with a high thickness-to-width ratio means
  each rim tile is stiff on its own but short, so a ring of them can rotate slightly
  and open or close a gap without any large plate having to bend. Because the seams
  terminate at the rim, the ring is a closed line of structural edges exactly where
  local compliance is wanted, and its free outer margin is unloaded by shell tension.
bio_scale_mm:
- 8.0
- 25.0
print_scale_mm:
- 10.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: rim tile across-width
  min: 1.5
  max: 6
  unit: mm
  note: 'derived: smallest of the five clusters, scaled from the area division used
    in card 1'
- name: rim tile aspect ratio
  min: 0.3
  max: 0.4
  unit: '-'
  note: largest of the flat-region clusters; the source quantifies aspect ratio only
    as about 0.2-0.3 flats vs 0.3-0.4 edges, so read this as 0.3 or more
- name: rim tile neighbour count
  min: 3
  max: 6
  unit: neighbours
  note: fewest of all clusters
- name: free margins per rim tile
  min: 1
  max: 2
  unit: edges
  note: at least one edge without a neighbour, by the paper's own segmentation rule
    for opening scutes
- name: cutout diameter
  min: 6
  max: 20
  unit: mm
  note: my proposal for a tendon exit, sensor pocket or instrument port; not from
    the source
- name: collar tile count per cutout
  min: 6
  max: 14
  unit: tiles
  note: my proposal, not in source
- name: collar radial width
  min: 2
  max: 6
  unit: mm
  note: 'my proposal: one to two tile rows around the opening'
- name: surrounding tile size step
  min: 0.4
  max: 1.0
  unit: ratio
  note: rim tiles should be smaller than the field tiles they meet, mirroring the
    reported size contrast; ratio is my own
references:
- doi: 10.1038/s42003-024-07119-z
  arxiv: null
  title: Comparative architecture of the tessellated boxfish (Ostracioidea) carapace
  year: 2024
  resolved: true
tags:
- stiffen
- conform
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'Proposed brick: a tiled finger-segment shell whose tendon exits, sensor windows
  and cable pass-throughs are each ringed by a collar of small thick tiles, giving
  a local soft ring inside an otherwise stiff skin - useful because this library''s
  fingers must route tendons (brick route, spool) through their own structure. Lowest
  confidence of the seed: the source establishes only the statistical cluster (small,
  thick, few neighbours at openings), never tests the flexibility of a rim, and the
  ring geometry is my reconstruction, so treat the mechanism sentence as a hypothesis
  to test with a printed pair (rimmed vs unrimmed cutout) in one bending sweep. Overlaps
  brick flexure (both give a controlled soft line) and the promoted tip_bistable in
  intent. No print evidence in any hit.'
provenance:
  query: boxfish carapace scute
  seed: s047
  source: s2
  worker: s047
  batch: 1
---

# Opening-rim scute collar

Organism: Ostracioidea (boxfishes, cowfishes, trunkfishes).

Structure. Tiles that ring a carapace opening form a distinct type: smallest in every measured dimension of the flat-region clusters, highest thickness-to-width ratio, fewest neighbours of all five clusters, because at least one of their margins borders free space instead of another tile.

Function. Hands a rigid box over to soft or moving parts - eye, fin base, mouth, gill - without letting the junction become the place the armor tears, and keeps the shell closed everywhere else.

Mechanism. A small tile footprint combined with a high thickness-to-width ratio means each rim tile is stiff on its own but short, so a ring of them can rotate slightly and open or close a gap without any large plate having to bend. Because the seams terminate at the rim, the ring is a closed line of structural edges exactly where local compliance is wanted, and its free outer margin is unloaded by shell tension.

Scale: organism 8 to 25 mm; proposed brick 10 to 30 mm.

References:
- Comparative architecture of the tessellated boxfish (Ostracioidea) carapace (2024), doi:10.1038/s42003-024-07119-z

Notes. Proposed brick: a tiled finger-segment shell whose tendon exits, sensor windows and cable pass-throughs are each ringed by a collar of small thick tiles, giving a local soft ring inside an otherwise stiff skin - useful because this library's fingers must route tendons (brick route, spool) through their own structure. Lowest confidence of the seed: the source establishes only the statistical cluster (small, thick, few neighbours at openings), never tests the flexibility of a rim, and the ring geometry is my reconstruction, so treat the mechanism sentence as a hypothesis to test with a printed pair (rimmed vs unrimmed cutout) in one bending sweep. Overlaps brick flexure (both give a controlled soft line) and the promoted tip_bistable in intent. No print evidence in any hit.
