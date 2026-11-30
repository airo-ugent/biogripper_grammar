---
id: blk_pillar_suspended_hierarchical_wedge_skin
name: Pillar-suspended hierarchical wedge skin
organism: Gekkonidae (gecko), toe lamellae branching into setae (two-level stiff-to-soft
  hierarchy)
structure: 'Two stacked elastomer layers cast as one patch: an upper skin of fine
  angled wedges over a suspension of spaced pillars whose feet key into the skin.
  The layers use different hardnesses to copy the gecko gradient where each upper
  fibril splits into hundreds of much softer branches.'
function: Lets a fine, relatively stiff textured skin reach intimate contact on curved
  and rough objects, so the same skin holds strongly where a single-layer pad of the
  same material touches only at high points.
mechanism: Under preload and shear the pillars buckle and lean first, dropping the
  wedge skin onto the surface and growing true contact area, while the harder skin
  preserves wedge geometry and the softer pillar array supplies compliance. Measured
  against a non-hierarchical pad, the two-layer patch gave about 1.5x normal adhesion
  and about 2x contact area. A hardness difference between layers beat any single
  hardness tested.
bio_scale_mm:
- 10.0
- 30.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence:
- 'hierarchical patch: pillar array and microwedge layer cast in PDMS (Mold Star 30A
  and 16A) and Sorta Clear 40 silicone from a laser-machined pillar mould, Pang 2022'
- test indenter shapes (cross, circle, hexagon, rectangle) 3D-printed, material and
  process unstated, Pang 2022
actuation:
- passive
- host_jaw
- servo
parameters:
- name: pillar_diameter
  min: 0.3
  max: 0.3
  unit: mm
  note: mould hole given as '300', unit dropped by extraction
- name: pillar_pitch
  min: 0.6
  max: 0.6
  unit: mm
  note: '''600'' centre-to-centre, unit dropped; 2:1 pitch to diameter'
- name: pillar_height
  min: 2
  max: 2
  unit: unverified (source value 2, unit dropped)
  note: check against the PDF before using in a template
- name: skin_wedge_height
  min: 0.1
  max: 0.1
  unit: mm
  note: '''100'' with 25.5 deg tip, patch size given as 3 x 3'
- name: layer_hardness_range
  min: 16
  max: 40
  unit: Shore A
  note: 30A wedge layer, 40A chosen pillar layer
- name: normal_adhesion_gain
  min: 1.5
  max: 1.5
  unit: ratio vs single layer
  note: Pang 2022
- name: contact_area_gain
  min: 2.0
  max: 2.0
  unit: ratio vs single layer
  note: FTIR measurement under 3 N loading
- name: printable_pillar_pitch
  min: 0.8
  max: 3.0
  unit: mm
  note: my proposal for a coarse TPU analogue
references:
- doi: null
  arxiv: '2204.10082'
  title: 'Viko 2.0: A Hierarchical Gecko-inspired Adhesive Gripper with Visuotactile
    Sensor'
  year: 2022
  resolved: true
- doi: null
  arxiv: '2105.00680'
  title: 'Viko: An Adaptive Gecko Gripper with Vision-based Tactile Sensor'
  year: 2021
  resolved: true
tags:
- adhere
- conform
- grasp
confidence: 0.45
status: verified
restricted: false
notes: 'The transferable finding is a geometry rule, not a material: a stiff fine
  face carried on a coarser buckling pillar layer doubled measured contact area and
  raised normal adhesion 1.5x, so a template should scan skin hardness against pillar
  pitch rather than pillar density alone. print_scale_mm [20,45] keeps Pang 2021''s
  fingertip footprint; bio_scale_mm is my toe-pad estimate, not source-reported. FDM
  evidence empty - the hierarchy is silicone-cast, no filament process stated. Overlap:
  pad_core holds blk_buckling_gated_printed_tpu_post_array and the spring-array pads,
  the same buckling-post suspension, but none of those sources measured an adhesion
  gain, which is the new parameter evidence here; facing overlaps pad_tread, pad body
  overlaps pad_plain. Confidence capped at 0.45 because a print reproduces the conforming
  advantage but not the adhesion advantage.'
provenance:
  query: gecko adhesive gripper
  seed: g001
  source: arxiv
  worker: g001
  batch: 4
---

# Pillar-suspended hierarchical wedge skin

Organism: Gekkonidae (gecko), toe lamellae branching into setae (two-level stiff-to-soft hierarchy).

Structure. Two stacked elastomer layers cast as one patch: an upper skin of fine angled wedges over a suspension of spaced pillars whose feet key into the skin. The layers use different hardnesses to copy the gecko gradient where each upper fibril splits into hundreds of much softer branches.

Function. Lets a fine, relatively stiff textured skin reach intimate contact on curved and rough objects, so the same skin holds strongly where a single-layer pad of the same material touches only at high points.

Mechanism. Under preload and shear the pillars buckle and lean first, dropping the wedge skin onto the surface and growing true contact area, while the harder skin preserves wedge geometry and the softer pillar array supplies compliance. Measured against a non-hierarchical pad, the two-layer patch gave about 1.5x normal adhesion and about 2x contact area. A hardness difference between layers beat any single hardness tested.

Scale: organism 10 to 30 mm; proposed brick 20 to 45 mm.

Other print evidence (not FDM):
- hierarchical patch: pillar array and microwedge layer cast in PDMS (Mold Star 30A and 16A) and Sorta Clear 40 silicone from a laser-machined pillar mould, Pang 2022
- test indenter shapes (cross, circle, hexagon, rectangle) 3D-printed, material and process unstated, Pang 2022

References:
- Viko 2.0: A Hierarchical Gecko-inspired Adhesive Gripper with Visuotactile Sensor (2022), arXiv:2204.10082
- Viko: An Adaptive Gecko Gripper with Vision-based Tactile Sensor (2021), arXiv:2105.00680

Notes. The transferable finding is a geometry rule, not a material: a stiff fine face carried on a coarser buckling pillar layer doubled measured contact area and raised normal adhesion 1.5x, so a template should scan skin hardness against pillar pitch rather than pillar density alone. print_scale_mm [20,45] keeps Pang 2021's fingertip footprint; bio_scale_mm is my toe-pad estimate, not source-reported. FDM evidence empty - the hierarchy is silicone-cast, no filament process stated. Overlap: pad_core holds blk_buckling_gated_printed_tpu_post_array and the spring-array pads, the same buckling-post suspension, but none of those sources measured an adhesion gain, which is the new parameter evidence here; facing overlaps pad_tread, pad body overlaps pad_plain. Confidence capped at 0.45 because a print reproduces the conforming advantage but not the adhesion advantage.
