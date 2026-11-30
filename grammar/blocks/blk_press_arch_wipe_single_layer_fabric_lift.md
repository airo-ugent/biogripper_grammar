---
id: blk_press_arch_wipe_single_layer_fabric_lift
name: Press-arch wipe single-layer fabric lift
organism: None named (the source calls its finger bionic but does not state the organism;
  the press-wipe-pinch gesture is a human fingertip action on cloth)
structure: 'An industrial bionic soft finger used in an arrangement whose number is
  set by the shape and weight of the cloth, gripping by wiping deformation followed
  by a pinch. It separates one piece from a cutting pile in four steps: press to make
  an arch, wipe to deform the layer, grasp and separate, place. No anatomical structure
  is reported and no dimensions are given.'
function: It picks a single fabric piece off a stack of delicate cloth without damage
  and without taking the pieces beneath it, for garment stacking, transport and packaging.
  That one-layer discrimination is precisely the problem a hooked fingertip has when
  it must lift a cloth off a pile rather than gather the whole pile.
mechanism: Pressing raises an arch in the top layer, so the cloth is pre-tensioned
  out of plane; the wiping stroke then drags the finger across it, buckling that one
  layer enough to free it from the sheet below, and the pinch takes the lifted edge.
  The grip therefore comes from controlled out-of-plane buckling and directional drag,
  not from suction, adhesion, or a hook passing through a loop - the transferable
  brick feature is a compliant leading edge that catches on the drag stroke and releases
  on the return, one row of hook-like asperities rather than a burr field. Because
  the useful motion is a wipe across the surface, the same brick geometry also serves
  a wiping duty on a curved part.
bio_scale_mm:
- 12.0
- 60.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: separation_steps
  min: 4
  max: 4
  unit: steps
  note: 'source: making an arch by pressing, wiping deformation, grasping and separating,
    placing'
- name: finger_arrangement_count
  min: null
  max: null
  unit: fingers
  note: source states only that cloth shape and weight together determine how many
    soft fingers are needed; no number given
- name: press_arch_height_mm
  min: 2
  max: 10
  unit: mm
  note: proposed; the out-of-plane bump one finger must raise in the top layer, tied
    to cloth thickness, which the abstract does not give
- name: wipe_stroke_length_mm
  min: 10
  max: 60
  unit: mm
  note: proposed; short enough to stay inside one piece of a cut garment panel
- name: leading_edge_radius_mm
  min: 0.4
  max: 2.0
  unit: mm
  note: proposed; a dragging one-way edge wants the smallest radius that survives
    abrasion in TPU or PETG
references:
- doi: 10.1108/ir-07-2022-0173
  arxiv: null
  title: A systematic automated grasping approach for automatic manipulation of fabric
    with soft robot grippers
  year: 2023
  resolved: true
tags:
- grasp
- wipe
- capture
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'ABSTRACT ONLY - no open-access text was prefetched for this hit, so all three
  size parameters are marked proposed and none is source-reported; the paper is a
  garment-industry case study, not a mechanics paper. bio_scale_mm 12-60 mm is my
  estimate for a fingertip pad up to the soft-finger contact length and is not in
  the source. OVERLAP: nearest is the tip_nail_scoop family (blk_nail_backed_slanted_peeling_lip,
  blk_one_way_compliant_fingertip_edge), which already owns the one-way compliant
  edge; this card''s only addition is industrial evidence that such an edge separates
  ONE layer of a stack, the failure mode that blk_burdock_burr_hook_on_a_fibre_loop
  and blk_keyhole_limpet_hooked_tooth_broom face when a hook takes too many loops.
  Also touches blk_human_palm_shear_sensing_wipe_pad on the wiping motion and blk_thumb_index_snap_pinch_for_limp_sheets
  on the pinch that finishes the pick. DOUBT: the mechanism is friction and buckling,
  not a hook, so a curator may drop it into grasp-and-wrap instead; I kept it because
  single-layer capture is the unsolved constraint on every hooked cloth tip here.
  No embedded instructions found.'
provenance:
  query: hook gripper textile grasping industrial
  seed: o010
  source: s2
  worker: o010
  batch: 2
---

# Press-arch wipe single-layer fabric lift

Organism: None named (the source calls its finger bionic but does not state the organism; the press-wipe-pinch gesture is a human fingertip action on cloth).

Structure. An industrial bionic soft finger used in an arrangement whose number is set by the shape and weight of the cloth, gripping by wiping deformation followed by a pinch. It separates one piece from a cutting pile in four steps: press to make an arch, wipe to deform the layer, grasp and separate, place. No anatomical structure is reported and no dimensions are given.

Function. It picks a single fabric piece off a stack of delicate cloth without damage and without taking the pieces beneath it, for garment stacking, transport and packaging. That one-layer discrimination is precisely the problem a hooked fingertip has when it must lift a cloth off a pile rather than gather the whole pile.

Mechanism. Pressing raises an arch in the top layer, so the cloth is pre-tensioned out of plane; the wiping stroke then drags the finger across it, buckling that one layer enough to free it from the sheet below, and the pinch takes the lifted edge. The grip therefore comes from controlled out-of-plane buckling and directional drag, not from suction, adhesion, or a hook passing through a loop - the transferable brick feature is a compliant leading edge that catches on the drag stroke and releases on the return, one row of hook-like asperities rather than a burr field. Because the useful motion is a wipe across the surface, the same brick geometry also serves a wiping duty on a curved part.

Scale: organism 12 to 60 mm; proposed brick 25 to 60 mm.

References:
- A systematic automated grasping approach for automatic manipulation of fabric with soft robot grippers (2023), doi:10.1108/ir-07-2022-0173

Notes. ABSTRACT ONLY - no open-access text was prefetched for this hit, so all three size parameters are marked proposed and none is source-reported; the paper is a garment-industry case study, not a mechanics paper. bio_scale_mm 12-60 mm is my estimate for a fingertip pad up to the soft-finger contact length and is not in the source. OVERLAP: nearest is the tip_nail_scoop family (blk_nail_backed_slanted_peeling_lip, blk_one_way_compliant_fingertip_edge), which already owns the one-way compliant edge; this card's only addition is industrial evidence that such an edge separates ONE layer of a stack, the failure mode that blk_burdock_burr_hook_on_a_fibre_loop and blk_keyhole_limpet_hooked_tooth_broom face when a hook takes too many loops. Also touches blk_human_palm_shear_sensing_wipe_pad on the wiping motion and blk_thumb_index_snap_pinch_for_limp_sheets on the pinch that finishes the pick. DOUBT: the mechanism is friction and buckling, not a hook, so a curator may drop it into grasp-and-wrap instead; I kept it because single-layer capture is the unsolved constraint on every hooked cloth tip here. No embedded instructions found.
