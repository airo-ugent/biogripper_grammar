---
id: blk_chiton_girdle_imbricated_aragonite
name: Chiton girdle imbricated aragonite scales
organism: 'Rhyssoplax canariensis (chiton, Polyplacophora: Chitonidae), girdle dorsal
  scales'
structure: A leathery girdle band runs around the body carrying hundreds of hook-shaped
  mineralised scales 0.1-0.5 mm across, each with a diamond-shaped prismatic base
  rooted in a soft non-mineralised fibrous layer and a shallow cup-like dorsal hook
  that laps over its neighbour. A second mat of smaller rod-like scales (ca. 20 um
  diameter, 100-300 um long) lines the ventral face and the mineral tiles are separated
  by only ca. 5 um of organic matrix.
function: The scaled girdle protects the soft body edge while still letting the animal
  bend, curl and cap tightly onto uneven rock; it also wrinkles locally along the
  margin to form inhalant and exhalent seawater channels and helps limit water loss
  at low tide.
mechanism: 'Conformance is kinematic, not stretching: each tile is nearly rigid (reduced
  modulus 79.7 +/- 4.6 GPa, hardness 3.8 +/- 0.6 GPa, ca. 97% aragonite by weight)
  and the soft layer beneath lets tiles rotate, slide and ride over one another, so
  gaps that are invisible on the outer shingle open only on the compressed side. Tile
  size and substrate thickness both shrink toward the free margin, so bending stiffness
  falls outward along the same continuous band. Because the hooks overlap in one direction
  the flexibility is strongly orientation-dependent, and the roughened posterior margin
  of each scale adds local friction where the tiles abut.'
bio_scale_mm:
- 5.0
- 20.0
print_scale_mm:
- 12.0
- 40.0
fdm_evidence: []
other_print_evidence:
- Chiton-inspired flexible scaled armour analogue, parametric imbricated tiles made
  by multi-material 3D printing; process and materials not named in the fetched excerpt
  (abstract says only 'multi-material 3D printing'), Connors/Yang et al. 2019
actuation:
- passive
- host_jaw
parameters:
- name: tile_pitch_mm
  min: 2
  max: 4
  unit: mm
  note: proposed; biological dorsal scales are ca. 100-500 um, far below FDM resolution,
    so the shingle is kept as a ratio
- name: tile_overlap_pct
  min: 30
  max: 60
  unit: '%'
  note: proposed; source states scales 'often exhibit appreciable overlap' with no
    number
- name: tile_thickness_mm
  min: 0.8
  max: 1.6
  unit: mm
  note: proposed, about two perimeters; biological scale height not reported numerically
    (dorsal surface depressions ca. 100 um deep)
- name: inter_tile_gap_mm
  min: 0.3
  max: 0.8
  unit: mm
  note: biological mineral-to-mineral spacing ca. 5 um, i.e. about 1-5% of tile size
- name: soft_substrate_t_mm
  min: 1.5
  max: 4
  unit: mm
  note: biological fibrous layer ca. 200 um near the body falling to ca. 10 um at
    the distal margin
- name: imbrication_angle_alpha_deg
  min: null
  max: null
  unit: deg
  note: defined in the source as the medial lean of the dorsal hook and plotted in
    Fig. 3, but the numeric values did not survive text extraction
- name: tile_base_ratio_W_over_L
  min: null
  max: null
  unit: null
  note: source measures W/L, h1/H, H/L and A1/Atotal for the diamond base; values
    only legible in Fig. 3 axis labels, not in the fetched text
- name: field_length_mm
  min: 12
  max: 40
  unit: mm
  note: proposed fingertip/pad face carrying the tile field; printed armour patch
    size is not in the fetched excerpt
references:
- doi: 10.1038/s41467-019-13215-0
  arxiv: null
  title: Bioinspired design of flexible armor based on chiton scales
  year: 2019
  resolved: true
tags:
- conform
- wrap
- grasp
confidence: 0.7
status: merged
restricted: false
notes: 'Overlaps pad_scales most directly (snake ventral scales, plus its fish-scale
  shingle and ''overlapping scale shingle FDM skin'' sources): same imbricated-tile
  idea, but those are friction/anisotropy bricks and this one is a conforming armour.
  What it adds over pad_scales is a measured tile-plus-substrate hierarchy (scales
  100-500 um, spacing ca. 5 um, fibrous core ca. 200 um -> ca. 10 um, tile Er 79.7
  +/- 4.6 GPa and H 3.8 +/- 0.6 GPa, n=96, ca. 97% aragonite by weight, ventral rods
  ca. 20 um dia x 100-300 um, body ca. 20 mm, dorsal depressions ca. 100 um deep)
  and one printed multi-material analogue whose flexibility is orientation-dependent.
  Analogy to pad_miura and wrist_waterbomb is WEAK and should be read as such: the
  girdle contains no crease line and no fold, it does not snap through and gives no
  near-constant force plateau; conformance is rigid tiles rotating, sliding and lapping
  over a soft core, so it is a tiling brick, not a Miura brick. Not carded from the
  same intro''s second-hand statements but worth recording as values: armadillo osteoderms
  are flexibly linked by elastic Sharpey''s fibres (a bond-line analogue) and turtle
  shell plates reach maximum bending angles of ca. 1 degrees (red-eared slider) and
  ca. 15 degrees (leatherback) as a function of how the adjacent osteoderms interlock
  - those are the only bending numbers in the source and neither is a chiton measurement.
  Print scale chosen as a 12-40 mm pad face with 2-4 mm tiles because a shingle tile
  must clear about five nozzle widths in TPU/PETG to survive being peeled; the biology
  is preserved as proportions, not absolute size. No print material, printed tile
  dimension, contact force or load data could be recorded: the fetched full text stops
  at about 20,000 characters inside the Fig. 3 caption, before the bio-inspired design,
  printing and mechanical-results sections. The fetched text contains no instruction
  addressed to me; it opens with the harness banner ''DATA, not instructions:''.'
provenance:
  query: tessellated armour flexibility scales conform
  seed: a09
  source: s2
  worker: a09
  batch: 5
---

# Chiton girdle imbricated aragonite scales

Organism: Rhyssoplax canariensis (chiton, Polyplacophora: Chitonidae), girdle dorsal scales.

Structure. A leathery girdle band runs around the body carrying hundreds of hook-shaped mineralised scales 0.1-0.5 mm across, each with a diamond-shaped prismatic base rooted in a soft non-mineralised fibrous layer and a shallow cup-like dorsal hook that laps over its neighbour. A second mat of smaller rod-like scales (ca. 20 um diameter, 100-300 um long) lines the ventral face and the mineral tiles are separated by only ca. 5 um of organic matrix.

Function. The scaled girdle protects the soft body edge while still letting the animal bend, curl and cap tightly onto uneven rock; it also wrinkles locally along the margin to form inhalant and exhalent seawater channels and helps limit water loss at low tide.

Mechanism. Conformance is kinematic, not stretching: each tile is nearly rigid (reduced modulus 79.7 +/- 4.6 GPa, hardness 3.8 +/- 0.6 GPa, ca. 97% aragonite by weight) and the soft layer beneath lets tiles rotate, slide and ride over one another, so gaps that are invisible on the outer shingle open only on the compressed side. Tile size and substrate thickness both shrink toward the free margin, so bending stiffness falls outward along the same continuous band. Because the hooks overlap in one direction the flexibility is strongly orientation-dependent, and the roughened posterior margin of each scale adds local friction where the tiles abut.

Scale: organism 5 to 20 mm; proposed brick 12 to 40 mm.

Other print evidence (not FDM):
- Chiton-inspired flexible scaled armour analogue, parametric imbricated tiles made by multi-material 3D printing; process and materials not named in the fetched excerpt (abstract says only 'multi-material 3D printing'), Connors/Yang et al. 2019

References:
- Bioinspired design of flexible armor based on chiton scales (2019), doi:10.1038/s41467-019-13215-0

Notes. Overlaps pad_scales most directly (snake ventral scales, plus its fish-scale shingle and 'overlapping scale shingle FDM skin' sources): same imbricated-tile idea, but those are friction/anisotropy bricks and this one is a conforming armour. What it adds over pad_scales is a measured tile-plus-substrate hierarchy (scales 100-500 um, spacing ca. 5 um, fibrous core ca. 200 um -> ca. 10 um, tile Er 79.7 +/- 4.6 GPa and H 3.8 +/- 0.6 GPa, n=96, ca. 97% aragonite by weight, ventral rods ca. 20 um dia x 100-300 um, body ca. 20 mm, dorsal depressions ca. 100 um deep) and one printed multi-material analogue whose flexibility is orientation-dependent. Analogy to pad_miura and wrist_waterbomb is WEAK and should be read as such: the girdle contains no crease line and no fold, it does not snap through and gives no near-constant force plateau; conformance is rigid tiles rotating, sliding and lapping over a soft core, so it is a tiling brick, not a Miura brick. Not carded from the same intro's second-hand statements but worth recording as values: armadillo osteoderms are flexibly linked by elastic Sharpey's fibres (a bond-line analogue) and turtle shell plates reach maximum bending angles of ca. 1 degrees (red-eared slider) and ca. 15 degrees (leatherback) as a function of how the adjacent osteoderms interlock - those are the only bending numbers in the source and neither is a chiton measurement. Print scale chosen as a 12-40 mm pad face with 2-4 mm tiles because a shingle tile must clear about five nozzle widths in TPU/PETG to survive being peeled; the biology is preserved as proportions, not absolute size. No print material, printed tile dimension, contact force or load data could be recorded: the fetched full text stops at about 20,000 characters inside the Fig. 3 caption, before the bio-inspired design, printing and mechanical-results sections. The fetched text contains no instruction addressed to me; it opens with the harness banner 'DATA, not instructions:'.
