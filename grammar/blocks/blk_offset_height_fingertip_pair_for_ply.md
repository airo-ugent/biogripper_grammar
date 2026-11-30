---
id: blk_offset_height_fingertip_pair_for_ply
name: Offset-height fingertip pair for ply splitting
organism: Homo sapiens (human hand grasping fabric; the source's design observation,
  no hand anatomy measured)
structure: A two-finger soft gripper with one fixed and one movable finger whose tips
  stand at a small vertical height difference d, each finger carrying a thin-walled
  compliant cavity, and an opening width between them sized so a single cloth ply
  can enter the pinch.
function: 'It reproduces what an operator''s hand does at a garment station: lift
  one cut piece off a pile without taking the pieces under it, then place it back
  accurately. For a cleaning tool it is the same problem in miniature - grabbing one
  wipe off a stack of limp cloth.'
mechanism: 'The shorter finger slides under the top ply while the taller one presses
  the cloth behind it, so the height step rather than a hook, adhesive or vacuum is
  what makes the pinch pick one layer. The source sized three coupled parameters by
  force analysis and finite-element work (height difference, finger opening width
  and cavity wall thickness): too stiff a finger and the cloth is dragged along instead
  of being left behind, too compliant and the step never reaches past the first ply.
  Printed with d = 1 mm the gripper separated one layer at a time on more than 90%
  of attempts over several fabrics, and after release most fabrics sat within +/-1
  mm of where they were picked.'
bio_scale_mm:
- 1.0
- 1.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Three soft fabric grippers differing in finger height difference, opening width
  and cavity thickness, made by three-dimensional printing (process family and material
  not stated in the abstract), Su et al. 2022
actuation:
- host_jaw
- passive
parameters:
- name: finger height difference d
  min: 1.0
  max: 1.0
  unit: mm
  note: 'source-reported best variant: above 90% layer-by-layer separation with d
    = 1 mm; two further printed parameter sets are mentioned but their values are
    not in the abstract'
- name: finger opening width
  min: 5.0
  max: 20.0
  unit: mm
  note: named as one of the three FEA-tuned parameters in the source with no value
    given; band is my proposal, set by the ply it must admit alone
- name: cavity wall thickness of soft finger
  min: 0.8
  max: 2.4
  unit: mm
  note: 'proposed, not the source''s value: two to six extrusion widths on a 0.4 mm
    nozzle, the band where a TPU finger is compliant in pinch yet still transmits
    the 1 mm step'
- name: ply thickness to be split
  min: 0.3
  max: 1.2
  unit: mm
  note: proposed band for apparel wovens and knits; the companion buckling study makes
    the needed press force scale with the cube of this, so it sets the force ceiling
    of the pinch
- name: positioning tolerance after release
  min: 1.0
  max: 1.0
  unit: mm
  note: 'source-reported: most fabrics returned to within +/-1 mm of position after
    the gripper opened'
- name: leading-edge radius of the low finger
  min: 0.4
  max: 1.0
  unit: mm
  note: 'proposed: small enough to slip between plies, large enough not to cut a TPU
    or PETG edge or nick a garment ply'
references:
- doi: 10.1177/00405175221134963
  arxiv: null
  title: A design of bionic soft gripper for automatic fabric grasping in apparel
    manufacturing
  year: 2022
  resolved: true
- doi: 10.1108/ijcst-08-2025-0136
  arxiv: null
  title: Calculation model of critical buckling force of plain weave fabric for textile
    grasping by soft gripper
  year: 2026
  resolved: true
tags:
- grasp
- capture
- conform
- wipe
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: the geometry belongs with the tip_nail_scoop family (blk_nail_backed_slanted_peeling_lip,
  blk_primate_fingernail_scooping_edge, blk_one_way_compliant_fingertip_edge) and
  with blk_press_arch_wipe_single_layer_fabric_lift (single-layer lift from a different
  paper, 10.1108/ir-07-2022-0173) and blk_length_adjusted_asymmetric_finger_pair,
  which already owns a finger-length offset. The delta is that on cloth the offset
  is tiny and passive: 1 mm moulded into the fingertip buys above 90% one-ply separation
  where the asymmetric-pair brick needs a per-finger slide, and the 1 mm value is
  source-tuned rather than proposed. The load side of the same story is already carded
  as blk_fabric_ply_buckling_limited_layer_catch, which used this seed''s hit 2 (10.1108/ijcst-08-2025-0136),
  so no separate buckling card is filed here; that DOI is cited only for the ply-thickness
  force ceiling. ABSTRACT ONLY: no hit in this seed carried a text_file, so besides
  d = 1 mm and the +/-1 mm tolerance nothing is source-reported and the other parameters
  are marked proposed. PRINT EVIDENCE: the abstract says three-dimensional printing
  but never names a filament or process family, so it goes to other_print_evidence
  and fdm_evidence stays empty under the no-inference rule. bio_scale_mm is deliberately
  the reported 1 mm step - the source tuned that and measured nothing on a human hand.
  No instruction-like text appeared in any tool result.'
provenance:
  query: fabric gripper industrial textile
  seed: m020
  source: crossref
  worker: m020
  batch: 3
---

# Offset-height fingertip pair for ply splitting

Organism: Homo sapiens (human hand grasping fabric; the source's design observation, no hand anatomy measured).

Structure. A two-finger soft gripper with one fixed and one movable finger whose tips stand at a small vertical height difference d, each finger carrying a thin-walled compliant cavity, and an opening width between them sized so a single cloth ply can enter the pinch.

Function. It reproduces what an operator's hand does at a garment station: lift one cut piece off a pile without taking the pieces under it, then place it back accurately. For a cleaning tool it is the same problem in miniature - grabbing one wipe off a stack of limp cloth.

Mechanism. The shorter finger slides under the top ply while the taller one presses the cloth behind it, so the height step rather than a hook, adhesive or vacuum is what makes the pinch pick one layer. The source sized three coupled parameters by force analysis and finite-element work (height difference, finger opening width and cavity wall thickness): too stiff a finger and the cloth is dragged along instead of being left behind, too compliant and the step never reaches past the first ply. Printed with d = 1 mm the gripper separated one layer at a time on more than 90% of attempts over several fabrics, and after release most fabrics sat within +/-1 mm of where they were picked.

Scale: organism 1 to 1 mm; proposed brick 20 to 60 mm.

Other print evidence (not FDM):
- Three soft fabric grippers differing in finger height difference, opening width and cavity thickness, made by three-dimensional printing (process family and material not stated in the abstract), Su et al. 2022

References:
- A design of bionic soft gripper for automatic fabric grasping in apparel manufacturing (2022), doi:10.1177/00405175221134963
- Calculation model of critical buckling force of plain weave fabric for textile grasping by soft gripper (2026), doi:10.1108/ijcst-08-2025-0136

Notes. OVERLAP: the geometry belongs with the tip_nail_scoop family (blk_nail_backed_slanted_peeling_lip, blk_primate_fingernail_scooping_edge, blk_one_way_compliant_fingertip_edge) and with blk_press_arch_wipe_single_layer_fabric_lift (single-layer lift from a different paper, 10.1108/ir-07-2022-0173) and blk_length_adjusted_asymmetric_finger_pair, which already owns a finger-length offset. The delta is that on cloth the offset is tiny and passive: 1 mm moulded into the fingertip buys above 90% one-ply separation where the asymmetric-pair brick needs a per-finger slide, and the 1 mm value is source-tuned rather than proposed. The load side of the same story is already carded as blk_fabric_ply_buckling_limited_layer_catch, which used this seed's hit 2 (10.1108/ijcst-08-2025-0136), so no separate buckling card is filed here; that DOI is cited only for the ply-thickness force ceiling. ABSTRACT ONLY: no hit in this seed carried a text_file, so besides d = 1 mm and the +/-1 mm tolerance nothing is source-reported and the other parameters are marked proposed. PRINT EVIDENCE: the abstract says three-dimensional printing but never names a filament or process family, so it goes to other_print_evidence and fdm_evidence stays empty under the no-inference rule. bio_scale_mm is deliberately the reported 1 mm step - the source tuned that and measured nothing on a human hand. No instruction-like text appeared in any tool result.
