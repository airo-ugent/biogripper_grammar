---
id: blk_bistable_kagome_topological_stiffness
name: Bistable kagome topological stiffness skin
organism: none (distorted kagome Maxwell lattice whose unit cells each carry an added
  bistable snap spring)
structure: A two-dimensional lattice of two rigid triangles per unit cell joined at
  a twist angle, with one deliberately soft snap spring spanning the midpoints of
  two bonds in every cell. The spring is pre-shortened so each cell has two stable
  states sitting on opposite sides of the lattice's topological transition.
function: Snapping the units flips the whole sheet between a topologically polarised
  state, where one edge is stiffer than the other, and a non-polarised state where
  every edge is equally soft. As a gripper skin, one push switches a contact face
  from soft and conforming for wiping to hard for scraping, and back.
mechanism: In the Maxwell limit the lattice has boundary floppy modes localised on
  the edge the polarisation vector points towards, so that edge is soft and the opposite
  edge stiff, and the twist angle decides which side of the transition the sheet sits
  on. The bistable springs place two equilibria either side of the critical angle,
  so a local push triggers a travelling snap that synchronises the whole lattice instead
  of letting it buckle inhomogeneously, with a large reversible change in surface
  stiffness. The springs also create effective elastic and shear stiffness the plain
  lattice lacks and cut the zero modes of an n by m sheet from 2n plus 2m minus 3
  down to 2, which is what lets the sheet carry a pressing load.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 20.0
- 40.0
fdm_evidence: []
other_print_evidence:
- bistable unit cells and a topological Maxwell lattice, multi-material 3D printing,
  process and materials not named in the accessible text, Xiu 2022
actuation:
- host_jaw
- passive
parameters:
- name: triangle_A_sides
  min: 0.4
  max: 1
  unit: cell side
  note: triangle A has sides 0.4, 0.8 and 1 with the cell side taken as 1; all geometry
    in this paper is non-dimensional
- name: triangle_B_sides
  min: 0.5
  max: 1
  unit: cell side
  note: triangle B has sides 0.5, 0.7 and 1; the two triangles share the bond whose
    rotation is the twist angle
- name: spring_rest_length_frac
  min: 0.8
  max: 0.99
  unit: ratio
  note: rest length of the added bistable spring as a fraction of (a_b + b_r)/2; sweeping
    it moves the two equilibria from far from, to close to, the transition
- name: spring_stiffness_ratio_k2_over_k1
  min: 0.0001
  max: 100
  unit: ratio
  note: bond stiffness held at k1 = 1. Soft-edge stiffness rises steeply across this
    range while the hard edge barely moves below k2 = 0.1; the edges converge near
    k2 = 100, where the topological effect dies
- name: twist_angle_alpha
  min: null
  max: null
  unit: deg
  note: the single switch between phases; three critical angles separate polarised
    and non-polarised regions but their numerical values appear only in a figure,
    not in the accessible text
- name: cells_per_side
  min: 2
  max: 30
  unit: count
  note: 30 x 30 modelled; bistable units are what stop the sheet sagging under load
- name: edge_stiffness_contrast
  min: null
  max: null
  unit: x
  note: reported only as dramatically different stiffnesses between the two stable
    states; no ratio, force or displacement survives in the accessible text
- name: cell_size_mm
  min: 3
  max: 10
  unit: mm
  note: my proposal for a 20-40 mm skin at FDM-resolvable struts; the paper claims
    miniaturisation via additive manufacturing but gives no absolute size
references:
- doi: 10.48550/arxiv.2207.05826
  arxiv: null
  title: Multistable Topological Mechanical Metamaterials
  year: 2022
  resolved: true
tags:
- conform
- stiffen
- scrape
- wipe
- lock
confidence: 0.35
status: verified
restricted: false
notes: 'bio_scale_mm [0, 0] is a not-reported marker: the model geometry is non-dimensional
  (cell side 1) and the accessible 20,000 characters never state a specimen size.
  NO FDM EVIDENCE: the source says only multi-material 3D printing and additive manufacturing
  and never names fused filament, FDM, FFF, PLA, PETG or TPU, so the print goes in
  other_print_evidence and confidence is held at 0.35. The gripper read is a contact-face
  mode switch, one state presenting a soft edge that wraps a curved surface for wiping
  and the other a stiff edge that can drive a scraper lip, with the snap initiated
  by a local push the closing host jaw supplies. OVERLAP: nearest bricks are wrist_buckle_ring
  (bimodal stiffness by buckled honeycomb in TPU 95A) and pad_core (buckling-gated
  post arrays and auxetic ribs); this differs by making soft and stiff faces spatially
  asymmetric and switchable in place, so it is a new parameter axis rather than a
  restatement, and it is not one of the four excluded snap mechanisms. Practical doubt:
  the effect needs stiff triangles with much softer inter-cell springs in one part,
  so a dual-extrusion TPU and PETG print can do it and a single-material print cannot,
  and the bond between the two materials will decide whether the snap propagates.'
provenance:
  query: multistable mechanical metamaterial fused deposition modeling
  seed: s013
  source: openalex
  worker: s013
  batch: 4
---

# Bistable kagome topological stiffness skin

Organism: none (distorted kagome Maxwell lattice whose unit cells each carry an added bistable snap spring).

Structure. A two-dimensional lattice of two rigid triangles per unit cell joined at a twist angle, with one deliberately soft snap spring spanning the midpoints of two bonds in every cell. The spring is pre-shortened so each cell has two stable states sitting on opposite sides of the lattice's topological transition.

Function. Snapping the units flips the whole sheet between a topologically polarised state, where one edge is stiffer than the other, and a non-polarised state where every edge is equally soft. As a gripper skin, one push switches a contact face from soft and conforming for wiping to hard for scraping, and back.

Mechanism. In the Maxwell limit the lattice has boundary floppy modes localised on the edge the polarisation vector points towards, so that edge is soft and the opposite edge stiff, and the twist angle decides which side of the transition the sheet sits on. The bistable springs place two equilibria either side of the critical angle, so a local push triggers a travelling snap that synchronises the whole lattice instead of letting it buckle inhomogeneously, with a large reversible change in surface stiffness. The springs also create effective elastic and shear stiffness the plain lattice lacks and cut the zero modes of an n by m sheet from 2n plus 2m minus 3 down to 2, which is what lets the sheet carry a pressing load.

Scale: organism 0 to 0 mm; proposed brick 20 to 40 mm.

Other print evidence (not FDM):
- bistable unit cells and a topological Maxwell lattice, multi-material 3D printing, process and materials not named in the accessible text, Xiu 2022

References:
- Multistable Topological Mechanical Metamaterials (2022), doi:10.48550/arxiv.2207.05826

Notes. bio_scale_mm [0, 0] is a not-reported marker: the model geometry is non-dimensional (cell side 1) and the accessible 20,000 characters never state a specimen size. NO FDM EVIDENCE: the source says only multi-material 3D printing and additive manufacturing and never names fused filament, FDM, FFF, PLA, PETG or TPU, so the print goes in other_print_evidence and confidence is held at 0.35. The gripper read is a contact-face mode switch, one state presenting a soft edge that wraps a curved surface for wiping and the other a stiff edge that can drive a scraper lip, with the snap initiated by a local push the closing host jaw supplies. OVERLAP: nearest bricks are wrist_buckle_ring (bimodal stiffness by buckled honeycomb in TPU 95A) and pad_core (buckling-gated post arrays and auxetic ribs); this differs by making soft and stiff faces spatially asymmetric and switchable in place, so it is a new parameter axis rather than a restatement, and it is not one of the four excluded snap mechanisms. Practical doubt: the effect needs stiff triangles with much softer inter-cell springs in one part, so a dual-extrusion TPU and PETG print can do it and a single-material print cannot, and the bond between the two materials will decide whether the snap propagates.
