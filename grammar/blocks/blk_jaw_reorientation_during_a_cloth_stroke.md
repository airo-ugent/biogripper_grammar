---
id: blk_jaw_reorientation_during_a_cloth_stroke
name: Jaw reorientation during a cloth stroke
organism: None named by the source (kinematic gripper model of Nayak et al. 2026);
  the human analogue is rolling the wrist through a fold while holding cloth, my analogy
structure: 'The gripper carries a grasp volume in place of fingers: an axis-aligned
  box for a pinch and a square pyramid for a point grasp, the pyramid height set to
  half the box side along the jaw-closing axis. On jaw closure the cloth nodes inside
  that volume are captured in the gripper frame, and a squeezing step moves them toward
  its centre over several steps rather than in one jump.'
function: 'It fixes how much of a sheet a brick holds and whether that patch is allowed
  to turn, which is what separates a laid-down fold or wipe from a distorted one.
  The eight corner-folding cases are a map of that choice: same cloth, same path,
  only the capture volume, the patch size and the orientation schedule change.'
mechanism: Captured nodes are pinned to the gripper frame, so rotating the gripper
  winds the sheet around the grasp and pulls the fold flat, while holding the pose
  fixed drags the patch and leaves it skewed. A four-node patch held at fixed orientation
  gave the largest normalised fold error (0.0915) and the same four-node patch with
  the orientation interpolated from the grasp pose to the final pose gave zero error
  against that reference. A one-node point grasp sat at 0.0223, so what the grip does
  during the stroke mattered more than how large a patch was captured.
bio_scale_mm:
- 10.0
- 30.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
- servo
parameters:
- name: captured patch (cloth nodes held)
  min: 1
  max: 4
  unit: count
  note: 'reported: grasp supports of 1, 2 and 4 nodes in the eight cases'
- name: point-pyramid height to pinch-box side
  min: 0.5
  max: 0.5
  unit: ratio
  note: 'reported: h = a/2, chosen to compare the two volumes'
- name: pinch-box depth along jaw-closing axis
  min: 2
  max: 10
  unit: mm
  note: proposed; the source's a never survives the text extraction
- name: jaw rotation through the stroke
  min: 0
  max: 90
  unit: deg
  note: proposed envelope; the source interpolates between grasp and final orientation
    without stating an angle
- name: squeeze fraction toward the volume centre
  min: null
  max: null
  unit: ratio
  note: reported as a symbol that was blanked in extraction; it is the gradual gather
    of captured cloth on closure
- name: gather lift normal to the cloth
  min: null
  max: null
  unit: mm
  note: reported as a small lift in the local direction of the squeeze target; value
    blanked
- name: passive yaw allowance in the grip
  min: 0
  max: 90
  unit: deg
  note: 'proposed: how far a printed pivot should let the held patch turn before it
    binds'
references:
- doi: null
  arxiv: '2609.29340'
  title: A Simple Gripper Interface for Simulator-Agnostic Cloth Manipulation
  year: 2026
  resolved: true
- doi: null
  arxiv: '1906.08202'
  title: A Grasping-centered Analysis for Cloth Manipulation
  year: 2019
  resolved: true
- doi: null
  arxiv: '2603.10609'
  title: Learning Bimanual Cloth Manipulation with Vision-based Tactile Sensing via
    Single Robotic Arm
  year: 2026
  resolved: true
tags:
- grasp
- conform
- wipe
- wrap
confidence: 0.6
status: verified
restricted: false
notes: 'EVIDENCE CARD ON TOP OF AN EXISTING BRICK. blk_point_line_plane_cloth_oppositional
  already cites arXiv:2609.29340 and its own notes say it quoted only h = a/2 and
  the volume shapes and no error numbers; this card adds the eight-case comparison
  and the reading that orientation during the stroke dominates patch size. It also
  overlaps blk_passive_self_aligning_wiper_wrist_pad, blk_pad_flat_passive_wiping_wrist,
  blk_normal_soft_shear_stiff_wiping_mount, blk_roll_limited_wide_wiping_pad_face
  and blk_four_loop_finger_for_straight_line_wiping, all of which put compliance behind
  the media rather than in the grip, plus blk_variable_friction_pinch_and_slide_thumb
  and blk_load_switched_roller_and_pad_friction for holding while cloth moves through
  the grip. Honest limits: the errors are dimensionless normalised RMS distances to
  case C8, which the authors redefined as their reference fold, not millimetres; the
  cloth side lengths, mesh resolution, squeeze fraction and lift all came through
  the extraction blanked because the equations were stripped, so no sheet size is
  quoted. Nothing was printed in this source (simulation plus the same trajectory
  replayed on a Franka arm), so both evidence lists are empty and confidence 0.6 is
  printability of a capture pocket with a yaw pivot, not proof of the mechanism. Touch
  G.O.G is cited from its abstract only, for in-gripper cloth sliding under a maintained
  hold. bio_scale_mm [10,30] is the proposed capture-patch insert envelope; there
  is no organism measurement on this card.'
provenance:
  query: cloth grasping gripper
  seed: m001
  source: arxiv
  worker: m001
  batch: 3
---

# Jaw reorientation during a cloth stroke

Organism: None named by the source (kinematic gripper model of Nayak et al. 2026); the human analogue is rolling the wrist through a fold while holding cloth, my analogy.

Structure. The gripper carries a grasp volume in place of fingers: an axis-aligned box for a pinch and a square pyramid for a point grasp, the pyramid height set to half the box side along the jaw-closing axis. On jaw closure the cloth nodes inside that volume are captured in the gripper frame, and a squeezing step moves them toward its centre over several steps rather than in one jump.

Function. It fixes how much of a sheet a brick holds and whether that patch is allowed to turn, which is what separates a laid-down fold or wipe from a distorted one. The eight corner-folding cases are a map of that choice: same cloth, same path, only the capture volume, the patch size and the orientation schedule change.

Mechanism. Captured nodes are pinned to the gripper frame, so rotating the gripper winds the sheet around the grasp and pulls the fold flat, while holding the pose fixed drags the patch and leaves it skewed. A four-node patch held at fixed orientation gave the largest normalised fold error (0.0915) and the same four-node patch with the orientation interpolated from the grasp pose to the final pose gave zero error against that reference. A one-node point grasp sat at 0.0223, so what the grip does during the stroke mattered more than how large a patch was captured.

Scale: organism 10 to 30 mm; proposed brick 15 to 60 mm.

References:
- A Simple Gripper Interface for Simulator-Agnostic Cloth Manipulation (2026), arXiv:2609.29340
- A Grasping-centered Analysis for Cloth Manipulation (2019), arXiv:1906.08202
- Learning Bimanual Cloth Manipulation with Vision-based Tactile Sensing via Single Robotic Arm (2026), arXiv:2603.10609

Notes. EVIDENCE CARD ON TOP OF AN EXISTING BRICK. blk_point_line_plane_cloth_oppositional already cites arXiv:2609.29340 and its own notes say it quoted only h = a/2 and the volume shapes and no error numbers; this card adds the eight-case comparison and the reading that orientation during the stroke dominates patch size. It also overlaps blk_passive_self_aligning_wiper_wrist_pad, blk_pad_flat_passive_wiping_wrist, blk_normal_soft_shear_stiff_wiping_mount, blk_roll_limited_wide_wiping_pad_face and blk_four_loop_finger_for_straight_line_wiping, all of which put compliance behind the media rather than in the grip, plus blk_variable_friction_pinch_and_slide_thumb and blk_load_switched_roller_and_pad_friction for holding while cloth moves through the grip. Honest limits: the errors are dimensionless normalised RMS distances to case C8, which the authors redefined as their reference fold, not millimetres; the cloth side lengths, mesh resolution, squeeze fraction and lift all came through the extraction blanked because the equations were stripped, so no sheet size is quoted. Nothing was printed in this source (simulation plus the same trajectory replayed on a Franka arm), so both evidence lists are empty and confidence 0.6 is printability of a capture pocket with a yaw pivot, not proof of the mechanism. Touch G.O.G is cited from its abstract only, for in-gripper cloth sliding under a maintained hold. bio_scale_mm [10,30] is the proposed capture-patch insert envelope; there is no organism measurement on this card.
