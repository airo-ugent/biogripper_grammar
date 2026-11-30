---
id: blk_beetle_claw_spiny_interlocking_grip
name: Beetle claw spiny interlocking grip
organism: Coleoptera (beetles)
structure: Paired curved pretarsal claws at the tip of a segmented beetle tarsus,
  their inner faces carrying small spines. The bioinspired version is a gripper of
  four spine-covered branches that splay onto the surface instead of a flat pad.
function: Lets the insect hold rough rock or bark with no suction, glue or active
  control, and release by moving the foot forward. In the robot it gives repeatable
  attachment and detachment on irregular rough surfaces such as basalt, used as a
  climbing foot.
mechanism: 'Each spine is a one-way hook: load normal to the surface drives the tips
  into pores and undercuts, so pull-out is resisted by mechanical interlocking rather
  than friction alone, and drag along the surface shears the tips out. Serial compliance
  in the branches lets them settle into surface relief so the hooks that find purchase
  share the load. The reported signature is tangential hold (47.5 N) above normal
  pull-out (39.7 N) for a 0.352 kg gripper, i.e. direction-dependent adhesion from
  geometry, with grasp wrench space and grasp sequence analysed rather than controlled.'
bio_scale_mm:
- 2.0
- 20.0
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: branch_count
  min: 3
  max: 6
  unit: count
  note: source builds four bioinspired branches
- name: branch_length_mm
  min: 15
  max: 45
  unit: mm
  note: design proposal, not source-reported
- name: spine_height_mm
  min: 0.4
  max: 2.0
  unit: mm
  note: matched to mm-scale asperities of concrete/stone; lower bound is one 0.4 mm
    nozzle pass
- name: spine_pitch_mm
  min: 0.8
  max: 4.0
  unit: mm
  note: design proposal; sparse enough to let debris clear
- name: claw_tip_curvature_radius_mm
  min: 2
  max: 12
  unit: mm
  note: curvature sets engagement depth; design proposal
- name: tip_radius_mm
  min: 0.3
  max: 1.0
  unit: mm
  note: blunting needed so TPU 95A hooks survive repeated engagement
- name: engagement_angle_deg
  min: 20
  max: 70
  unit: deg
  note: angle of hook axis to surface; bracketed by the perching-angle discussion
    in Chen 2011 (no number given)
references:
- doi: 10.2139/ssrn.4133210
  arxiv: null
  title: A Mechanical Adhesive Gripper Inspired by Beetle Claw for a Rock Climbing
    Robot
  year: 2022
  resolved: true
tags:
- adhere
- lock
- grasp
- capture
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: blk_snake_scale / brick pad_scales is direction-dependent friction
  from a continuous sawtooth skin; this card is discrete hooks on a splayed 3D branch
  array, so it is a `merge` candidate at most, not a duplicate — the interlocking
  (not friction) component and the branch geometry are new. Evidence lists are empty
  because the only version of this work I have an abstract for names no fabrication
  process; I did not infer one. Mechanical argument for criterion 1: 0.4-2 mm hooks
  printed as one part in TPU 95A with a 0.4 mm nozzle engage mm-scale asperities on
  tile, grout and stone; a coupon pulled normal vs tangential on a rough plate would
  give the anisotropy number. bio_scale_mm [2,20] is my own estimate for a beetle
  tarsus plus claw (the abstract reports no biological dimension); only the gripper
  mass 0.352 kg, normal adhesion 39.7 N and tangential adhesion 47.5 N are source
  numbers, and those are loads, not geometry, so every parameter except branch_count
  and the engagement-angle bracket is a design proposal flagged as such. print_scale_mm
  [20,50] chosen as a fingertip cap that mounts on the existing tip family (pad_plain
  envelope) rather than the insect size. Journal version of the same work is doi 10.1016/j.mechmachtheory.2022.105168
  (Mechanism and Machine Theory, 2023, ''A mechanical adhesive gripper inspired by
  beetle claw for a rock climbing robot''); it appeared in the hit list with an empty
  abstract, so it is deliberately NOT listed as a reference - flagging it here so
  the verifier does not read the SSRN record as a weak source. Seed had no pre-fetched
  full text (no hits/s124/ directory), so this is abstract-only; no embedded instructions
  encountered.'
provenance:
  query: squirrel claw climbing
  seed: s124
  source: crossref
  worker: s124
  batch: 1
---

# Beetle claw spiny interlocking grip

Organism: Coleoptera (beetles).

Structure. Paired curved pretarsal claws at the tip of a segmented beetle tarsus, their inner faces carrying small spines. The bioinspired version is a gripper of four spine-covered branches that splay onto the surface instead of a flat pad.

Function. Lets the insect hold rough rock or bark with no suction, glue or active control, and release by moving the foot forward. In the robot it gives repeatable attachment and detachment on irregular rough surfaces such as basalt, used as a climbing foot.

Mechanism. Each spine is a one-way hook: load normal to the surface drives the tips into pores and undercuts, so pull-out is resisted by mechanical interlocking rather than friction alone, and drag along the surface shears the tips out. Serial compliance in the branches lets them settle into surface relief so the hooks that find purchase share the load. The reported signature is tangential hold (47.5 N) above normal pull-out (39.7 N) for a 0.352 kg gripper, i.e. direction-dependent adhesion from geometry, with grasp wrench space and grasp sequence analysed rather than controlled.

Scale: organism 2 to 20 mm; proposed brick 20 to 50 mm.

References:
- A Mechanical Adhesive Gripper Inspired by Beetle Claw for a Rock Climbing Robot (2022), doi:10.2139/ssrn.4133210

Notes. Overlap: blk_snake_scale / brick pad_scales is direction-dependent friction from a continuous sawtooth skin; this card is discrete hooks on a splayed 3D branch array, so it is a `merge` candidate at most, not a duplicate — the interlocking (not friction) component and the branch geometry are new. Evidence lists are empty because the only version of this work I have an abstract for names no fabrication process; I did not infer one. Mechanical argument for criterion 1: 0.4-2 mm hooks printed as one part in TPU 95A with a 0.4 mm nozzle engage mm-scale asperities on tile, grout and stone; a coupon pulled normal vs tangential on a rough plate would give the anisotropy number. bio_scale_mm [2,20] is my own estimate for a beetle tarsus plus claw (the abstract reports no biological dimension); only the gripper mass 0.352 kg, normal adhesion 39.7 N and tangential adhesion 47.5 N are source numbers, and those are loads, not geometry, so every parameter except branch_count and the engagement-angle bracket is a design proposal flagged as such. print_scale_mm [20,50] chosen as a fingertip cap that mounts on the existing tip family (pad_plain envelope) rather than the insect size. Journal version of the same work is doi 10.1016/j.mechmachtheory.2022.105168 (Mechanism and Machine Theory, 2023, 'A mechanical adhesive gripper inspired by beetle claw for a rock climbing robot'); it appeared in the hit list with an empty abstract, so it is deliberately NOT listed as a reference - flagging it here so the verifier does not read the SSRN record as a weak source. Seed had no pre-fetched full text (no hits/s124/ directory), so this is abstract-only; no embedded instructions encountered.
