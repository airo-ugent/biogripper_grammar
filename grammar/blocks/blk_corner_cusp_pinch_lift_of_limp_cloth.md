---
id: blk_corner_cusp_pinch_lift_of_limp_cloth
name: Corner-cusp pinch lift of limp cloth
organism: None reported (robotic towel-folding grasp literature; no organism in any
  hit). The nearest library analogues are the human thumb-index pinch bricks - my
  comparison, not the papers'
structure: A fingertip pair that closes on a single high-curvature corner (vertex)
  of a limp sheet, where the outline of the cloth itself localises the contact. The
  cloth-facing face is narrow, with a thin leading lip and a high-friction pad, so
  the pinch takes one layer and the rest of the sheet hangs below it.
function: Lets a general-purpose gripper pick a randomly dropped towel off a flat
  table and repeat the grasp at each fold, with no specialised end-effector; reported
  success on 50 out of 50 single-towel trials and on a pile of five towels. Corner
  selection is done from geometry that survives any texture, so the same hold works
  on a plain or a patterned cloth.
mechanism: 'A cusp is the only place on a limp sheet where a two-point pinch cannot
  slide out: the cloth doubles back on itself, so pulling along the corner bisector
  puts the sheet in tension over the full width of the jaw rather than shearing past
  one point. The lifted corner then falls away from the table under gravity and the
  remaining cloth peels off behind it. That is my reading of why the reported corner
  grasp works - the sources give the geometry and the success rate, not a force analysis.'
bio_scale_mm:
- 12.0
- 35.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
parameters:
- name: pinch contact length on the corner
  min: 8
  max: 25
  unit: mm
  note: proposed template span; the sources detect corners but give no contact dimension
- name: leading lip thickness
  min: 0.8
  max: 2.5
  unit: mm
  note: must close on one cloth layer against a flat table; my proposal, bounded by
    FDM feature size
- name: pinch setback behind the cloth vertex
  min: 5
  max: 20
  unit: mm
  note: the detected corner is a point, the grasp lands just behind it; offset not
    given in source
- name: pad face radius of curvature
  min: 3
  max: 15
  unit: mm
  note: rounded face so the jaw rolls the cloth into the nip instead of pushing it
    away; proposed
- name: pad face width
  min: 10
  max: 30
  unit: mm
  note: proposed; wider than the corner to keep both walls of the cusp inside the
    contact
- name: jaw approach angle to corner bisector
  min: 0
  max: 30
  unit: deg
  note: load path for a corner lift; my estimate, not a measured value
references:
- doi: 10.1109/robot.2010.5509439
  arxiv: null
  title: Cloth grasp point detection based on multiple-view geometric cues with application
    to robotic towel folding
  year: 2010
  resolved: true
- doi: 10.1109/iccas.2014.6987856
  arxiv: null
  title: A study of towel folding by a robot arm - Spreading and vertex detection
    using image processing
  year: 2014
  resolved: true
- doi: 10.48550/arxiv.2205.06714
  arxiv: null
  title: Learning Keypoints from Synthetic Data for Robotic Cloth Folding
  year: 2022
  resolved: true
tags:
- grasp
- capture
- wipe
confidence: 0.62
status: verified
restricted: false
notes: 'OVERLAP: blk_thumb_index_snap_pinch_fabric_cusp_grasp, blk_soft_fingertip_pulp_thin_sheet_pinch
  and blk_substrate_anvil_wedge_grasp_of_limp already cover the human cusp/limp-sheet
  pinch. What this seed adds is robotic evidence with a number - geometry-only corner
  detection lifted a dropped towel 50/50 times with plain two-finger grippers (Maitin-Shepard
  2010), and a single-vertex lift plus shadow check is enough to spread a crumpled
  towel (Oshima 2014) - so a corner-seeking fingertip face is a validated hold, not
  just an analogy. A keypoint-fed unimanual setup got 77% grasp success against 53%
  fold success (Lips 2022), which puts the unreliable part downstream of the grasp
  and supports spending brick geometry on the grip face. bio_scale_mm is my estimate
  of the contact scale (no organism, no measured size); print_scale_mm chosen as a
  fingertip pad that fits the library 5-150 mm envelope, since no source printed one.
  No hit in this seed printed anything, so both evidence lists are empty - do not
  attach FDM proof to this card.'
provenance:
  query: towel folding robot
  seed: m030
  source: openalex
  worker: m030
  batch: 3
---

# Corner-cusp pinch lift of limp cloth

Organism: None reported (robotic towel-folding grasp literature; no organism in any hit). The nearest library analogues are the human thumb-index pinch bricks - my comparison, not the papers'.

Structure. A fingertip pair that closes on a single high-curvature corner (vertex) of a limp sheet, where the outline of the cloth itself localises the contact. The cloth-facing face is narrow, with a thin leading lip and a high-friction pad, so the pinch takes one layer and the rest of the sheet hangs below it.

Function. Lets a general-purpose gripper pick a randomly dropped towel off a flat table and repeat the grasp at each fold, with no specialised end-effector; reported success on 50 out of 50 single-towel trials and on a pile of five towels. Corner selection is done from geometry that survives any texture, so the same hold works on a plain or a patterned cloth.

Mechanism. A cusp is the only place on a limp sheet where a two-point pinch cannot slide out: the cloth doubles back on itself, so pulling along the corner bisector puts the sheet in tension over the full width of the jaw rather than shearing past one point. The lifted corner then falls away from the table under gravity and the remaining cloth peels off behind it. That is my reading of why the reported corner grasp works - the sources give the geometry and the success rate, not a force analysis.

Scale: organism 12 to 35 mm; proposed brick 25 to 60 mm.

References:
- Cloth grasp point detection based on multiple-view geometric cues with application to robotic towel folding (2010), doi:10.1109/robot.2010.5509439
- A study of towel folding by a robot arm - Spreading and vertex detection using image processing (2014), doi:10.1109/iccas.2014.6987856
- Learning Keypoints from Synthetic Data for Robotic Cloth Folding (2022), doi:10.48550/arxiv.2205.06714

Notes. OVERLAP: blk_thumb_index_snap_pinch_fabric_cusp_grasp, blk_soft_fingertip_pulp_thin_sheet_pinch and blk_substrate_anvil_wedge_grasp_of_limp already cover the human cusp/limp-sheet pinch. What this seed adds is robotic evidence with a number - geometry-only corner detection lifted a dropped towel 50/50 times with plain two-finger grippers (Maitin-Shepard 2010), and a single-vertex lift plus shadow check is enough to spread a crumpled towel (Oshima 2014) - so a corner-seeking fingertip face is a validated hold, not just an analogy. A keypoint-fed unimanual setup got 77% grasp success against 53% fold success (Lips 2022), which puts the unreliable part downstream of the grasp and supports spending brick geometry on the grip face. bio_scale_mm is my estimate of the contact scale (no organism, no measured size); print_scale_mm chosen as a fingertip pad that fits the library 5-150 mm envelope, since no source printed one. No hit in this seed printed anything, so both evidence lists are empty - do not attach FDM proof to this card.
