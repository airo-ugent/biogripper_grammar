---
id: blk_tree_frog_hexagon_channel_fdm_tread
name: Tree frog hexagon-channel FDM tread
organism: Tree frogs (Hylidae/Rhacophoridae adhesive toe pad); Naat's biological comparator,
  no species named
structure: 'A tree frog pad is a hierarchical hexagonal lattice: polygonal epithelial
  cells separated by channels, each cell itself patterned with smaller hexagons and
  channels. Naat reproduced a scaled simplification of that relief as surface texture
  on edgewise-printed polycarbonate coupons (TF texture) before bonding them.'
function: In the frog the relief drains the fluid film under the pad so the cell tops
  can touch a wet leaf, giving wet adhesion without glue. Printed in polycarbonate
  the same relief spread water instantly (0-degree contact angle after plasma activation)
  and raised the shear resistance of bonded joints by 283% over polished surfaces.
mechanism: 'Two effects stack: the channels let liquid escape and the asperity field
  raises the real contact area and wettability, while the ridges themselves resist
  pull-out by mechanical interlock with whatever is pressed into them. Naat credits
  interlocking, not surface chemistry, because plasma gave no further gain on the
  textured surfaces - the texture was already the strong case, and varying the pattern
  depth made no significant difference.'
bio_scale_mm:
- 2.0
- 15.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence:
- Tree-frog hexagonal cell-and-channel surface relief, polycarbonate, Raise3D Pro2
  with 0.2 mm nozzle and 0.1 mm layer height, Naat 2025
- TF (tree frog) textured polycarbonate adherends for bonded joints, fused deposition
  modelling, Naat 2022
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: layer_height
  min: 0.1
  max: 0.1
  unit: mm
  note: Naat 2025 FDM table; also the periodicity of the as-printed stripe texture,
    so it sets the floor for relief depth
- name: nozzle_diameter
  min: 0.2
  max: 0.4
  unit: mm
  note: 0.2 mm in the source; 0.4 mm is my allowance for a robust TPU/PETG run - minimum
    printable ridge width is about one nozzle diameter
- name: hex_cell_pitch
  min: null
  max: null
  unit: mm
  note: 'Not reported: the design was scaled by an unstated factor for print resolution.
    Propose 0.6-3 mm across a fingertip face'
- name: pattern_depth
  min: null
  max: null
  unit: mm
  note: Naat 2022 found varying the texture depth had no significant impact on strength,
    so depth can be set by print convenience
- name: surface_roughness_Ra
  min: 0.26
  max: 7.39
  unit: um
  note: Polished P1000 0.26 +/- 0.04 um vs as-printed 7.39 +/- 0.34 um; polishing
    alone lost 45% of joint shear strength
- name: water_contact_angle
  min: 0
  max: 67.6
  unit: deg
  note: 0 deg (super-hydrophilic) on plasma-treated FS/TF textures; 67.6 deg untreated
    polished PC; the untreated textured surfaces read hydrophobic until plasma
- name: shear_gain_vs_polished
  min: 283
  max: 283
  unit: '%'
  note: TF texture, Naat 2022. Untreated TF joints still came within 21% of a fully
    monolithic printed specimen (Naat 2025)
- name: infill_density
  min: 100
  max: 100
  unit: '%'
  note: 'Naat 2025: solid infill, 260 degC nozzle, 110 degC bed, 60 mm/s, part cooling
    off'
references:
- doi: 10.1007/s00170-025-15969-y
  arxiv: null
  title: Combined effect of bio-inspired surface patterning and plasma treatment on
    the bonding performance of 3D-printed polycarbonate
  year: 2025
  resolved: true
- doi: 10.1177/14644207221136239
  arxiv: null
  title: Effect of bio-inspired surface texture on the resistance of 3D-printed polycarbonate
    bonded joints
  year: 2022
  resolved: true
tags:
- adhere
- conform
- wipe
- clean
confidence: 0.6
status: merged
restricted: false
notes: 'OVERLAP: blk_tree_frog_hexagonal_toe_pad_cells, blk_tree_frog_hexagonal_drainage_pad,
  blk_torrent_frog_toe_pad_drainage_channels and blk_dense_nanopillar_carpet_on_frog_pad
  all exist but are elastomer/SEM/cast evidence; this card''s value is the FDM-printed
  version in a rigid filament plus the print-resolution floor, wetting and roughness
  numbers (neither Naat nor Sikdar appears anywhere in the current library). KEY DOUBT:
  Naat measures the shear strength of an epoxy-bonded joint, i.e. interlock with a
  cured adhesive, not dry grip of a pad on a wall or cloth; transferring it to a fingertip
  tread is my extrapolation and needs a pull-off and sliding-friction test on a TPU/PETG
  print. The plasma step is irrelevant to a gripper (it only helps wet adhesive bonding)
  - the texture alone carried the load. print_scale_mm 20-60 mm is my choice for a
  cobot fingertip pad face; no printed robotic pad exists in the seed, and the 0.6-3
  mm cell pitch then needs only 0.2 mm features, i.e. it is at the FDM floor but printable.
  bio_scale_mm 2-15 mm is my inference for a tree frog toe-pad disc - neither source
  reports the biological size, only the pattern description. Sub-100 um epithelial
  details are unprintable and were dropped.'
provenance:
  query: 3D printed gecko-inspired wedge adhesive fused deposition
  seed: g008
  source: s2
  worker: g008
  batch: 3
---

# Tree frog hexagon-channel FDM tread

Organism: Tree frogs (Hylidae/Rhacophoridae adhesive toe pad); Naat's biological comparator, no species named.

Structure. A tree frog pad is a hierarchical hexagonal lattice: polygonal epithelial cells separated by channels, each cell itself patterned with smaller hexagons and channels. Naat reproduced a scaled simplification of that relief as surface texture on edgewise-printed polycarbonate coupons (TF texture) before bonding them.

Function. In the frog the relief drains the fluid film under the pad so the cell tops can touch a wet leaf, giving wet adhesion without glue. Printed in polycarbonate the same relief spread water instantly (0-degree contact angle after plasma activation) and raised the shear resistance of bonded joints by 283% over polished surfaces.

Mechanism. Two effects stack: the channels let liquid escape and the asperity field raises the real contact area and wettability, while the ridges themselves resist pull-out by mechanical interlock with whatever is pressed into them. Naat credits interlocking, not surface chemistry, because plasma gave no further gain on the textured surfaces - the texture was already the strong case, and varying the pattern depth made no significant difference.

Scale: organism 2 to 15 mm; proposed brick 20 to 60 mm.

FDM evidence:
- Tree-frog hexagonal cell-and-channel surface relief, polycarbonate, Raise3D Pro2 with 0.2 mm nozzle and 0.1 mm layer height, Naat 2025
- TF (tree frog) textured polycarbonate adherends for bonded joints, fused deposition modelling, Naat 2022

References:
- Combined effect of bio-inspired surface patterning and plasma treatment on the bonding performance of 3D-printed polycarbonate (2025), doi:10.1007/s00170-025-15969-y
- Effect of bio-inspired surface texture on the resistance of 3D-printed polycarbonate bonded joints (2022), doi:10.1177/14644207221136239

Notes. OVERLAP: blk_tree_frog_hexagonal_toe_pad_cells, blk_tree_frog_hexagonal_drainage_pad, blk_torrent_frog_toe_pad_drainage_channels and blk_dense_nanopillar_carpet_on_frog_pad all exist but are elastomer/SEM/cast evidence; this card's value is the FDM-printed version in a rigid filament plus the print-resolution floor, wetting and roughness numbers (neither Naat nor Sikdar appears anywhere in the current library). KEY DOUBT: Naat measures the shear strength of an epoxy-bonded joint, i.e. interlock with a cured adhesive, not dry grip of a pad on a wall or cloth; transferring it to a fingertip tread is my extrapolation and needs a pull-off and sliding-friction test on a TPU/PETG print. The plasma step is irrelevant to a gripper (it only helps wet adhesive bonding) - the texture alone carried the load. print_scale_mm 20-60 mm is my choice for a cobot fingertip pad face; no printed robotic pad exists in the seed, and the 0.6-3 mm cell pitch then needs only 0.2 mm features, i.e. it is at the FDM floor but printable. bio_scale_mm 2-15 mm is my inference for a tree frog toe-pad disc - neither source reports the biological size, only the pattern description. Sub-100 um epithelial details are unprintable and were dropped.
