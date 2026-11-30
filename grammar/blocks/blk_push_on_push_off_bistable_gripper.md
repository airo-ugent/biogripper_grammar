---
id: blk_push_on_push_off_bistable_gripper
name: Push-on push-off bistable gripper
organism: None in source (compliant engineered bistable linkage gripper; no biological
  model claimed in the abstract)
structure: 'A compliant end effector built as a bistable mechanism with printed flexure
  springs and rotating linkages: two stable states, open and enclosed, joined by a
  snap-through path. Springs are printed parts whose stiffness is tuned in software
  before fabrication.'
function: Turns one crude manipulator action - press forward - into a grasp, and a
  second one - push the fingertips against a surface - into a release, with no sensing
  or onboard actuation.
mechanism: 'Pressing the open mechanism into an object loads the springs until they
  snap through, at which point the linkage jumps around the object and encloses it,
  then rests in the second stable state. Release reverses the sign of the input: the
  tips are pushed against the ground, the linkages rotate, and the same mechanism
  snaps through in the other direction. Both transitions are threshold events, so
  the robot only has to reach a place and exceed a force, not regulate either.'
bio_scale_mm:
- 50.0
- 120.0
print_scale_mm:
- 50.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Compliant bistable gripper with 3D-printed springs, stiffness-tuned and snap-through
  verified in MTS compression tests, McWilliams 2021 (printer process and material
  not stated in the abstract)
actuation:
- passive
- host_jaw
- other
parameters:
- name: number of stable states
  min: 2
  max: 2
  unit: count
  note: bistable open/enclosed pair
- name: snap-through force (grasp direction)
  min: null
  max: null
  unit: N
  note: exists in the paper (MTS compression tests) but no value in the abstract -
    the key number to recover from full text
- name: printed spring stiffness tuning range
  min: null
  max: null
  unit: N/mm
  note: source describes a 'stiffness tuning strategy for the 3D printed springs';
    the tuning variables are printed geometry, not material
- name: linkage rotation for reverse snap-through
  min: null
  max: null
  unit: deg
  note: release path is rotational; not quantified in the abstract
- name: fingertip push-off travel
  min: null
  max: null
  unit: mm
  note: not reported here
references:
- doi: 10.1109/robosoft51838.2021.9479209
  arxiv: null
  title: 'Push-On Push-Off: A Compliant Bistable Gripper with Mechanical Sensing and
    Actuation'
  year: 2021
  resolved: true
- doi: 10.1109/icra57385.2026.11695839
  arxiv: null
  title: 'SPARO: Snap-On/Rotate-Off Passive Gripper for Aerial Perching'
  year: 2026
  resolved: true
tags:
- grasp
- lock
- capture
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: same family as blk_impact_latched_bistable_arch_gripper and the engineered
  latch of blk_bistable_snap_through_wrist_orientation. Its distinct contribution
  is the *symmetric two-input cycle*: grasp on forward press, release by pushing the
  tips against any ground surface, which is exactly the single-servo / one-DOF-host
  case for a cleaning gripper that must let go without a second actuator. Also the
  only hit here that states a printed-spring stiffness *tuning strategy*, i.e. a parameter
  sweep a brick template could inherit. The second reference (SPARO) is listed only
  as the cross-check that a printed bistable gripper can be closed by impact alone
  and opened by a coupled host rotation. PRINT EVIDENCE: deliberately placed in other_print_evidence,
  not fdm_evidence - ''3D printed'' is stated but neither FFF/filament nor a material
  (TPU/PETG/PLA) appears in the abstract, and the rule forbids inferring the process.
  bio_scale_mm [50,120] is not source-reported; no dimension appears in the abstract,
  so it is my hand-held end-effector estimate and print_scale_mm repeats it. Doubt:
  an open-access URL exists in the hits (repository.upenn.edu) but no text_file was
  staged for this seed, so the dynamics model and the actual snap-through force are
  unread.'
provenance:
  query: bistable PETG strip snap-through gripper printed
  seed: t018
  source: s2
  worker: t018
  batch: 2
---

# Push-on push-off bistable gripper

Organism: None in source (compliant engineered bistable linkage gripper; no biological model claimed in the abstract).

Structure. A compliant end effector built as a bistable mechanism with printed flexure springs and rotating linkages: two stable states, open and enclosed, joined by a snap-through path. Springs are printed parts whose stiffness is tuned in software before fabrication.

Function. Turns one crude manipulator action - press forward - into a grasp, and a second one - push the fingertips against a surface - into a release, with no sensing or onboard actuation.

Mechanism. Pressing the open mechanism into an object loads the springs until they snap through, at which point the linkage jumps around the object and encloses it, then rests in the second stable state. Release reverses the sign of the input: the tips are pushed against the ground, the linkages rotate, and the same mechanism snaps through in the other direction. Both transitions are threshold events, so the robot only has to reach a place and exceed a force, not regulate either.

Scale: organism 50 to 120 mm; proposed brick 50 to 120 mm.

Other print evidence (not FDM):
- Compliant bistable gripper with 3D-printed springs, stiffness-tuned and snap-through verified in MTS compression tests, McWilliams 2021 (printer process and material not stated in the abstract)

References:
- Push-On Push-Off: A Compliant Bistable Gripper with Mechanical Sensing and Actuation (2021), doi:10.1109/robosoft51838.2021.9479209
- SPARO: Snap-On/Rotate-Off Passive Gripper for Aerial Perching (2026), doi:10.1109/icra57385.2026.11695839

Notes. OVERLAP: same family as blk_impact_latched_bistable_arch_gripper and the engineered latch of blk_bistable_snap_through_wrist_orientation. Its distinct contribution is the *symmetric two-input cycle*: grasp on forward press, release by pushing the tips against any ground surface, which is exactly the single-servo / one-DOF-host case for a cleaning gripper that must let go without a second actuator. Also the only hit here that states a printed-spring stiffness *tuning strategy*, i.e. a parameter sweep a brick template could inherit. The second reference (SPARO) is listed only as the cross-check that a printed bistable gripper can be closed by impact alone and opened by a coupled host rotation. PRINT EVIDENCE: deliberately placed in other_print_evidence, not fdm_evidence - '3D printed' is stated but neither FFF/filament nor a material (TPU/PETG/PLA) appears in the abstract, and the rule forbids inferring the process. bio_scale_mm [50,120] is not source-reported; no dimension appears in the abstract, so it is my hand-held end-effector estimate and print_scale_mm repeats it. Doubt: an open-access URL exists in the hits (repository.upenn.edu) but no text_file was staged for this seed, so the dynamics model and the actual snap-through force are unread.
