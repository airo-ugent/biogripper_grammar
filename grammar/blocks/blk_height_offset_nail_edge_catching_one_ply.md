---
id: blk_height_offset_nail_edge_catching_one_ply
name: Height-offset nail edge catching one ply
organism: Homo sapiens (nail-backed index edge against a pulp pad on a stacked fabric;
  the source's own model is the human hand, no other animal named)
structure: 'Two opposed soft fingers set at a deliberate height difference: the leading
  tip is a thin wedge that can run ahead of the top ply, the trailing one a thicker
  pad that presses just behind it. The step between them is of the order of one millimetre,
  so roughly one ply fits in the gap.'
function: It takes one layer out of a stack of cut garment pieces without lifting
  its neighbours, so the gripper carries a single piece. Layer-by-layer pick-up is
  what makes a cutting pile usable by a robot.
mechanism: 'Pressure from the trailing pad pins the plies below, while the thin leading
  edge propagates a wedge between the top two plies; the height step limits how much
  cloth the opposing face can catch, and the source''s best variant, d = 1 mm, separated
  one layer rather than several. The edge is one-way: advancing over the pile is easy,
  withdrawing drags the caught ply with it. The source reports better than 90% layer-by-layer
  separation accuracy with that variant across the tested fabrics.'
bio_scale_mm:
- 12.0
- 22.0
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence:
- three soft-gripper variants differing in tip height difference, opening width and
  cavity thickness, made by three-dimensional printing (process and filament not stated)
  and tested on fabrics, Su et al. 2022
actuation:
- host_jaw
- passive
- servo
parameters:
- name: tip height difference d
  min: 1
  max: 1
  unit: mm
  note: the best of three printed variants in Su et al. 2022; the other two values
    are not given in the abstract
- name: finger opening width
  min: null
  max: null
  unit: mm
  note: tuned by force and FE analysis in Su et al. 2022; value not stated
- name: soft-finger cavity thickness
  min: null
  max: null
  unit: mm
  note: third tuned parameter; value not stated
- name: layer-by-layer separation accuracy
  min: 90
  max: 100
  unit: '%'
  note: above 90% at d = 1 mm, Su et al. 2022
- name: positioning tolerance after release
  min: 1
  max: 1
  unit: mm
  note: plus/minus 1 mm for most fabrics, Su et al. 2022
- name: leading-edge thickness
  min: null
  max: null
  unit: mm
  note: must stay thinner than one ply so the wedge enters between layers; no value
    in the sources read
references:
- doi: 10.1177/00405175221134963
  arxiv: null
  title: A design of bionic soft gripper for automatic fabric grasping in apparel
    manufacturing
  year: 2022
  resolved: true
- doi: 10.1108/ijcst-05-2023-0068
  arxiv: null
  title: Research progress of automatic grasping methods for garment fabrics
  year: 2023
  resolved: true
tags:
- grasp
- capture
- conform
confidence: 0.65
status: verified
restricted: false
notes: Overlaps the tip_nail_scoop family (blk_nail_backed_slanted_peeling_lip, blk_one_way_compliant_fingertip_edge,
  blk_replaceable_nail_lip_for_thin_card_scoop, blk_primate_fingernail_leading_edge,
  blk_tilted_finger_asymmetric_scoop) and blk_fabric_ply_buckling_limited_layer_catch.
  Its contribution is the only hard offset in this seed, d = 1 mm, with the accuracy
  figures, which lets a template sweep the step rather than guess it. Kept separate
  from the wipe-drag card because the geometry is a stepped opposed pair rather than
  a friction stroke. bio_scale_mm is my estimate of the thumb-index pinch unit; no
  source dimension exists. Process unstated in the abstract, so the printing sits
  in other_print_evidence and not in fdm_evidence.
provenance:
  query: garment grasping gripper
  seed: m014
  source: openalex
  worker: m014
  batch: 3
---

# Height-offset nail edge catching one ply

Organism: Homo sapiens (nail-backed index edge against a pulp pad on a stacked fabric; the source's own model is the human hand, no other animal named).

Structure. Two opposed soft fingers set at a deliberate height difference: the leading tip is a thin wedge that can run ahead of the top ply, the trailing one a thicker pad that presses just behind it. The step between them is of the order of one millimetre, so roughly one ply fits in the gap.

Function. It takes one layer out of a stack of cut garment pieces without lifting its neighbours, so the gripper carries a single piece. Layer-by-layer pick-up is what makes a cutting pile usable by a robot.

Mechanism. Pressure from the trailing pad pins the plies below, while the thin leading edge propagates a wedge between the top two plies; the height step limits how much cloth the opposing face can catch, and the source's best variant, d = 1 mm, separated one layer rather than several. The edge is one-way: advancing over the pile is easy, withdrawing drags the caught ply with it. The source reports better than 90% layer-by-layer separation accuracy with that variant across the tested fabrics.

Scale: organism 12 to 22 mm; proposed brick 20 to 50 mm.

Other print evidence (not FDM):
- three soft-gripper variants differing in tip height difference, opening width and cavity thickness, made by three-dimensional printing (process and filament not stated) and tested on fabrics, Su et al. 2022

References:
- A design of bionic soft gripper for automatic fabric grasping in apparel manufacturing (2022), doi:10.1177/00405175221134963
- Research progress of automatic grasping methods for garment fabrics (2023), doi:10.1108/ijcst-05-2023-0068

Notes. Overlaps the tip_nail_scoop family (blk_nail_backed_slanted_peeling_lip, blk_one_way_compliant_fingertip_edge, blk_replaceable_nail_lip_for_thin_card_scoop, blk_primate_fingernail_leading_edge, blk_tilted_finger_asymmetric_scoop) and blk_fabric_ply_buckling_limited_layer_catch. Its contribution is the only hard offset in this seed, d = 1 mm, with the accuracy figures, which lets a template sweep the step rather than guess it. Kept separate from the wipe-drag card because the geometry is a stepped opposed pair rather than a friction stroke. bio_scale_mm is my estimate of the thumb-index pinch unit; no source dimension exists. Process unstated in the abstract, so the printing sits in other_print_evidence and not in fdm_evidence.
