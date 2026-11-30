---
id: blk_fling_inertia_unfurling_pinch
name: Fling-inertia unfurling pinch
organism: Homo sapiens (two-handed bed-linen fling, formalised as the FlingBot dual-arm
  pick-stretch-fling primitive)
structure: Two opposed top-down pinch grasps, one left and one right of the sheet,
  with the cloth held taut between them. The pinch faces are the only fixation and
  must carry the sheet's mass through a fast forward swing, a backward pull and a
  release onto the surface.
function: Unfurls a severely crumpled sheet in one to three actions instead of many
  quasi-static drags, and throws corners past the arm's reach so cloth larger than
  the workspace can still be flattened.
mechanism: Stretching between the two grasps pulls the cloth flat along one axis;
  the high-velocity fling loads the sheet's own mass into motion and its inertia continues
  the unfurl in the orthogonal axis after the end effectors stop. FlingBot fixes the
  stretch, fling speed and trajectory, so the skill reduces to two grasp points plus
  a grasp width, and the real-robot version gained roughly four times the coverage
  of a quasi-static pick-and-place baseline. For a holding brick the design load is
  the inertial force of an accelerating wet pad, not its static weight, so the grip
  must be sized against slip during acceleration.
bio_scale_mm:
- 300.0
- 1500.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
parameters:
- name: grasp width (pinch-to-pinch span)
  min: null
  max: null
  unit: mm
  note: FlingBot parameterises the primitive by centre point, planar angle and grasp
    width bounded by arm reach and a minimum safe inter-arm distance; no millimetre
    values reported
- name: planar grasp-angle resolution
  min: 15
  max: 15
  unit: deg
  note: 12 rotations spanning 180 deg in the action map; a grip-face pattern could
    use this angular pitch
- name: cloth coverage reached
  min: 0.8
  max: 0.8
  unit: fraction of flat area
  note: over 80% within 3 flings on novel cloths; the target a grip must not give
    away
- name: actions to target coverage
  min: 1
  max: 3
  unit: flings
  note: a single good fling can unfold a highly crumpled cloth; grasp quality dominates
    fling parameters
- name: pinch contact patch per jaw
  min: 5
  max: 25
  unit: mm
  note: 'proposed, not in source: small enough to catch a point, large enough to hold
    against inertial slip'
references:
- doi: null
  arxiv: '2105.03655'
  title: 'FlingBot: The Unreasonable Effectiveness of Dynamic Manipulation for Cloth
    Unfolding'
  year: 2021
  resolved: true
tags:
- wipe
- clean
- capture
confidence: 0.55
status: verified
restricted: false
notes: 'Seed m026 returns robotics and machine-learning work only: no organism, no
  printed artefact, hence empty fdm_evidence and other_print_evidence. Overlaps blk_thumb_index_snap_pinch_for_limp_sheets
  and blk_substrate_anvil_wedge_grasp_of_limp (both about catching a limp sheet) but
  adds the dynamic-load case those bricks do not cover: a grip that must not slip
  while the media is accelerated. bio_scale_mm 300-1500 mm is my estimate of a human
  two-hand fling span for bed linen; the source reports a dual-arm workspace in pixel
  space, no millimetres. print_scale_mm 40-90 mm chosen as a cobot fingertip pinch
  pad because no printed version exists in the source.'
provenance:
  query: cloth unfolding
  seed: m026
  source: arxiv
  worker: m026
  batch: 3
---

# Fling-inertia unfurling pinch

Organism: Homo sapiens (two-handed bed-linen fling, formalised as the FlingBot dual-arm pick-stretch-fling primitive).

Structure. Two opposed top-down pinch grasps, one left and one right of the sheet, with the cloth held taut between them. The pinch faces are the only fixation and must carry the sheet's mass through a fast forward swing, a backward pull and a release onto the surface.

Function. Unfurls a severely crumpled sheet in one to three actions instead of many quasi-static drags, and throws corners past the arm's reach so cloth larger than the workspace can still be flattened.

Mechanism. Stretching between the two grasps pulls the cloth flat along one axis; the high-velocity fling loads the sheet's own mass into motion and its inertia continues the unfurl in the orthogonal axis after the end effectors stop. FlingBot fixes the stretch, fling speed and trajectory, so the skill reduces to two grasp points plus a grasp width, and the real-robot version gained roughly four times the coverage of a quasi-static pick-and-place baseline. For a holding brick the design load is the inertial force of an accelerating wet pad, not its static weight, so the grip must be sized against slip during acceleration.

Scale: organism 300 to 1500 mm; proposed brick 40 to 90 mm.

References:
- FlingBot: The Unreasonable Effectiveness of Dynamic Manipulation for Cloth Unfolding (2021), arXiv:2105.03655

Notes. Seed m026 returns robotics and machine-learning work only: no organism, no printed artefact, hence empty fdm_evidence and other_print_evidence. Overlaps blk_thumb_index_snap_pinch_for_limp_sheets and blk_substrate_anvil_wedge_grasp_of_limp (both about catching a limp sheet) but adds the dynamic-load case those bricks do not cover: a grip that must not slip while the media is accelerated. bio_scale_mm 300-1500 mm is my estimate of a human two-hand fling span for bed linen; the source reports a dual-arm workspace in pixel space, no millimetres. print_scale_mm 40-90 mm chosen as a cobot fingertip pinch pad because no printed version exists in the source.
