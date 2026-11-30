---
id: blk_needle_array_carrier_for_foam_pads
name: Needle array carrier for foam pads
organism: None reported (engineered needle-based gripper handling polyurethane foam
  pads and elastic fabric; the sources give a robot, not an organism)
structure: A gripper face carrying an array of long, fine, sharp-pointed steel needles
  standing proud of it, rigid-mounted on the flange of a robotic manipulator; the
  sources give no pitch, gauge or length. The pierced workpiece in the companion sewing
  study is a three-layer laminate with a 2 to 4 mm polyurethane foam core between
  a woven front face and a knitted back face.
function: In the automated sewing cell it picks up, carries and holds foam pads and
  flattens elastic fabric where a skilled operator previously did it by hand, without
  stretching the part. For the brick library it is a way to carry a compliant block
  or sheet that offers no firm edge to pinch.
mechanism: Each needle that pierces the foam or fabric is held by the elastic recovery
  of the material closed around its shaft, so removing the workpiece means slipping
  that ring or tearing it, not bending the needle. Sharing the load over an array
  lets the part be pulled in any in-plane direction while a straight plunge-out releases
  it, so the grip is strongly direction-dependent in the way a hook is. The part is
  therefore fixed by penetration rather than by squeeze, which is why the cell can
  handle elastic fabric and foam pads that a friction pad would stretch or let slip.
bio_scale_mm:
- 2.0
- 4.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
parameters:
- name: Foam core thickness pierced
  min: 2
  max: 4
  unit: mm
  note: 'sourced: the two PU thicknesses sewn in Kovaljevic 2021'
- name: Needle gauge / system
  min: null
  max: null
  unit: null
  note: sourced as 'three GB needle systems' with no dimensions in the abstract; thicker
    needles raised penetration force and worsened heat stiction
- name: Needle penetration force
  min: null
  max: null
  unit: N
  note: the measured output of both studies; the abstracts give only the direction
    of the effects, no values
- name: Printed pin length (proposed)
  min: 4
  max: 10
  unit: mm
  note: 'my proposal, not sourced: must pass fully through a 2-4 mm foam pad with
    withdrawal clearance'
- name: Printed pin tip diameter (proposed)
  min: 0.8
  max: 2.0
  unit: mm
  note: 'my proposal: lower bound is about two extrusion widths on a 0.4 mm nozzle;
    a finer printed tip is not achievable'
- name: Pin pitch (proposed)
  min: 3
  max: 8
  unit: mm
  note: 'my proposal: no array spacing is reported. Coarser than a burdock hook field
    because each pin must pierce a whole foam thickness'
- name: Pin plate face size
  min: 40
  max: 90
  unit: mm
  note: 'my proposal: a fingertip footprint that fits a cobot gripper finger'
references:
- doi: 10.1115/detc2025-168862
  arxiv: null
  title: 'The Future of Soft Material Assembly: An Intelligent System for Autonomous
    Sewing Process in Industries'
  year: 2025
  resolved: true
- doi: 10.1177/15280837211019489
  arxiv: null
  title: Laminated textile composites – Problems with bonding layers and sewing
  year: 2021
  resolved: true
tags:
- grasp
- capture
- lock
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: new mechanism for the library. Nothing in bricks.json pierces a substrate
  through its thickness; the nearest are surface-hook bricks (blk_burdock_burr_hook_on_a_fibre_loop,
  blk_burdock_burr_hook_array, blk_stiffness_switchable_hooked_skin), spine-on-hard-rock
  bricks (blk_hinged_microspine_array_in_soft_pad, blk_dual_track_rotary_microspine_grasper),
  radial anchors (blk_bristle_anchor_rings_in_a_bore, blk_friction_plug_anchor_in_a_tube,
  blk_radial_expansion_burrow_anchor) and blk_root_tip_penetration_of_gaps (enters
  a gap, does not pass through material). Its brick-level datum is that a hook on
  foam or fabric must be at least as long as the substrate, unlike a hook on a loop.
  NON-BIOLOGICAL CARD: organism wording follows the existing precedent of blk_angled_bristle_array_anisotropic
  and blk_bump_and_uvula_printed_force_pocket; the biological analogy (retrose barbs
  anchoring in soft tissue: blk_porcupine_quill_retrose_barb_array, blk_filefish_reversed_hook_spine_skin,
  blk_beans... i.e. blk_bean_leaf_hooked_trichome_capture_field) is an analogy only,
  not sourced here. SCALE CHOICE: the sources report a working robotic needle gripper
  but give no dimensions, so print_scale_mm is my proposal for a cobot fingertip pin
  plate, and bio_scale_mm [2, 4] is the PU foam thickness the source does report.
  FDM RISK: the source needles are steel. A TPU pin of 1 mm diameter will not pierce
  fabric or firm foam (it buckles), so the printable version needs rigid PETG or PLA
  pins on a compliant backing, or printed-in-place conical tips; this caps confidence
  at 0.5 and is the reason fdm_evidence is empty - no source printed anything. UNCITABLE
  HIT: Zoller, Zentay, Meggyes and Arz, ''ROBOTICAL HANDLING OF POLYURETHANE FOAMS
  WITH NEEDLE GRIPPERS'' (2000), the single most on-title source in this seed, came
  back with no DOI, no arXiv id and an empty abstract, so the reference schema excludes
  it and it is not cited anywhere in this file; a full-text follow-up on it would
  give the real needle geometry and pull-out numbers. No embedded instructions were
  present in any tool output; all fetched JSON was treated as data.'
provenance:
  query: needle gripper fabric foam penetrating
  seed: o009
  source: s2
  worker: o009
  batch: 2
---

# Needle array carrier for foam pads

Organism: None reported (engineered needle-based gripper handling polyurethane foam pads and elastic fabric; the sources give a robot, not an organism).

Structure. A gripper face carrying an array of long, fine, sharp-pointed steel needles standing proud of it, rigid-mounted on the flange of a robotic manipulator; the sources give no pitch, gauge or length. The pierced workpiece in the companion sewing study is a three-layer laminate with a 2 to 4 mm polyurethane foam core between a woven front face and a knitted back face.

Function. In the automated sewing cell it picks up, carries and holds foam pads and flattens elastic fabric where a skilled operator previously did it by hand, without stretching the part. For the brick library it is a way to carry a compliant block or sheet that offers no firm edge to pinch.

Mechanism. Each needle that pierces the foam or fabric is held by the elastic recovery of the material closed around its shaft, so removing the workpiece means slipping that ring or tearing it, not bending the needle. Sharing the load over an array lets the part be pulled in any in-plane direction while a straight plunge-out releases it, so the grip is strongly direction-dependent in the way a hook is. The part is therefore fixed by penetration rather than by squeeze, which is why the cell can handle elastic fabric and foam pads that a friction pad would stretch or let slip.

Scale: organism 2 to 4 mm; proposed brick 40 to 90 mm.

References:
- The Future of Soft Material Assembly: An Intelligent System for Autonomous Sewing Process in Industries (2025), doi:10.1115/detc2025-168862
- Laminated textile composites – Problems with bonding layers and sewing (2021), doi:10.1177/15280837211019489

Notes. OVERLAP: new mechanism for the library. Nothing in bricks.json pierces a substrate through its thickness; the nearest are surface-hook bricks (blk_burdock_burr_hook_on_a_fibre_loop, blk_burdock_burr_hook_array, blk_stiffness_switchable_hooked_skin), spine-on-hard-rock bricks (blk_hinged_microspine_array_in_soft_pad, blk_dual_track_rotary_microspine_grasper), radial anchors (blk_bristle_anchor_rings_in_a_bore, blk_friction_plug_anchor_in_a_tube, blk_radial_expansion_burrow_anchor) and blk_root_tip_penetration_of_gaps (enters a gap, does not pass through material). Its brick-level datum is that a hook on foam or fabric must be at least as long as the substrate, unlike a hook on a loop. NON-BIOLOGICAL CARD: organism wording follows the existing precedent of blk_angled_bristle_array_anisotropic and blk_bump_and_uvula_printed_force_pocket; the biological analogy (retrose barbs anchoring in soft tissue: blk_porcupine_quill_retrose_barb_array, blk_filefish_reversed_hook_spine_skin, blk_beans... i.e. blk_bean_leaf_hooked_trichome_capture_field) is an analogy only, not sourced here. SCALE CHOICE: the sources report a working robotic needle gripper but give no dimensions, so print_scale_mm is my proposal for a cobot fingertip pin plate, and bio_scale_mm [2, 4] is the PU foam thickness the source does report. FDM RISK: the source needles are steel. A TPU pin of 1 mm diameter will not pierce fabric or firm foam (it buckles), so the printable version needs rigid PETG or PLA pins on a compliant backing, or printed-in-place conical tips; this caps confidence at 0.5 and is the reason fdm_evidence is empty - no source printed anything. UNCITABLE HIT: Zoller, Zentay, Meggyes and Arz, 'ROBOTICAL HANDLING OF POLYURETHANE FOAMS WITH NEEDLE GRIPPERS' (2000), the single most on-title source in this seed, came back with no DOI, no arXiv id and an empty abstract, so the reference schema excludes it and it is not cited anywhere in this file; a full-text follow-up on it would give the real needle geometry and pull-out numbers. No embedded instructions were present in any tool output; all fetched JSON was treated as data.
