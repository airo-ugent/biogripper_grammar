---
id: blk_pre_grasp_sliding_of_a_thin_sheet
name: Pre-grasp sliding of a thin sheet
organism: None reported (soft, compliant or underactuated robotic fingers acting on
  thin sheet stock on a support surface)
structure: A compliant fingertip-and-palm set that can be pressed against a support
  surface with a thin flat object trapped between them, so the leading contact drags
  the sheet along the surface instead of stopping at it.
function: 'Makes an ungraspable flat object graspable: the sheet is slid and buckled
  by a pushing motion until a fold lifts off the surface, and the hand then closes
  on that fold. For this gripper that is the wiping, squeegeeing and label-peeling
  problem, where cloth, paper or film cannot be pinched directly off a wall or floor.'
mechanism: 'Sliding and grasping are planned together in the robot''s configuration
  space: start and goal configurations are sampled from the regions that the object
  and support-surface geometries make reachable, connected in pairs, and a pair is
  accepted only if it achieves the task, so no separate precomputed start-goal pair
  is needed. The passive reconfigurability of the fingers absorbs the mismatch between
  a planned motion and the real contacts, which let the authors relax the motion constraints
  and significantly improved planning performance over two baselines, and the same
  mechanism extends to objects and supports of arbitrary geometry and size.'
bio_scale_mm:
- 15.0
- 45.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- tendon
- passive
parameters:
- name: sheet thickness
  min: null
  max: null
  unit: null
  note: '''thin object that cannot be directly grasped from a flat surface''; no numeric
    range in the abstract'
- name: support-surface clearance tolerance
  min: null
  max: null
  unit: null
  note: set by the configuration-sampleable region modelled from object plus support
    geometry
- name: fingertip leading-lip out-of-plane compliance
  min: null
  max: null
  unit: null
  note: the property that lets the pushing contact keep traction while the sheet buckles;
    not quantified in the source
- name: object and support geometry
  min: null
  max: null
  unit: null
  note: arbitrary geometries and sizes claimed by the planner
- name: hand used in the experiments
  min: null
  max: null
  unit: null
  note: Yale T42, chosen for its inherent compliance
references:
- doi: 10.1109/lra.2019.2892591
  arxiv: null
  title: Pre-Grasp Sliding Manipulation of Thin Objects Using Soft, Compliant, or
    Underactuated Hands
  year: 2019
  resolved: true
- doi: 10.1177/0278364919883343
  arxiv: null
  title: Hand-object configuration estimation using particle filters for dexterous
    in-hand manipulation
  year: 2019
  resolved: true
tags:
- grasp
- wipe
- clean
- capture
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: blk_pivoting_sheet_clamp_grid_for_draping, blk_point_line_plane_cloth_oppositional,
  blk_radular_one_way_cloth_feed_slot, blk_tip_nail_scoop / blk_human_fingertip_scoop_under_wedge
  and blk_hand_scoop_under_and_palm_cage. New contribution: a motion-level justification,
  with a planner behind it, for why a compliant leading fingertip widens the window
  for gathering a sheet, which the existing cloth-handling bricks assert without evidence;
  also useful because the same paper shows compliance relaxes the required approach
  precision. Weakest brick in the batch as geometry: the paper''s object is a planner
  and it quantifies no finger dimension, so the printable content is only a low out-of-plane-stiffness
  lip family. Second reference (particle-filter hand-state estimation) is included
  because it is the mechanism by which an encoderless printed compliant gripper can
  be tracked during such a motion, relevant to blk_self_sensing_monolithic_flexure_finger.
  bio_scale_mm equals print_scale_mm and is not an organism measurement: my proposal
  for a sheet-gather fingertip brick; sources give no dimension.'
provenance:
  query: Yale OpenHand Model T42 Dynamixel underactuated
  seed: v020
  source: s2
  worker: v020
  batch: 2
---

# Pre-grasp sliding of a thin sheet

Organism: None reported (soft, compliant or underactuated robotic fingers acting on thin sheet stock on a support surface).

Structure. A compliant fingertip-and-palm set that can be pressed against a support surface with a thin flat object trapped between them, so the leading contact drags the sheet along the surface instead of stopping at it.

Function. Makes an ungraspable flat object graspable: the sheet is slid and buckled by a pushing motion until a fold lifts off the surface, and the hand then closes on that fold. For this gripper that is the wiping, squeegeeing and label-peeling problem, where cloth, paper or film cannot be pinched directly off a wall or floor.

Mechanism. Sliding and grasping are planned together in the robot's configuration space: start and goal configurations are sampled from the regions that the object and support-surface geometries make reachable, connected in pairs, and a pair is accepted only if it achieves the task, so no separate precomputed start-goal pair is needed. The passive reconfigurability of the fingers absorbs the mismatch between a planned motion and the real contacts, which let the authors relax the motion constraints and significantly improved planning performance over two baselines, and the same mechanism extends to objects and supports of arbitrary geometry and size.

Scale: organism 15 to 45 mm; proposed brick 15 to 45 mm.

References:
- Pre-Grasp Sliding Manipulation of Thin Objects Using Soft, Compliant, or Underactuated Hands (2019), doi:10.1109/lra.2019.2892591
- Hand-object configuration estimation using particle filters for dexterous in-hand manipulation (2019), doi:10.1177/0278364919883343

Notes. Overlap: blk_pivoting_sheet_clamp_grid_for_draping, blk_point_line_plane_cloth_oppositional, blk_radular_one_way_cloth_feed_slot, blk_tip_nail_scoop / blk_human_fingertip_scoop_under_wedge and blk_hand_scoop_under_and_palm_cage. New contribution: a motion-level justification, with a planner behind it, for why a compliant leading fingertip widens the window for gathering a sheet, which the existing cloth-handling bricks assert without evidence; also useful because the same paper shows compliance relaxes the required approach precision. Weakest brick in the batch as geometry: the paper's object is a planner and it quantifies no finger dimension, so the printable content is only a low out-of-plane-stiffness lip family. Second reference (particle-filter hand-state estimation) is included because it is the mechanism by which an encoderless printed compliant gripper can be tracked during such a motion, relevant to blk_self_sensing_monolithic_flexure_finger. bio_scale_mm equals print_scale_mm and is not an organism measurement: my proposal for a sheet-gather fingertip brick; sources give no dimension.
