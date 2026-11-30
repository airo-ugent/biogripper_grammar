---
id: blk_decoupled_grasp_and_shear_stem
name: Decoupled grasp-and-shear stem detachment
organism: Capsicum annuum (bell pepper) fruit peduncle as the cut subject; no animal
  mechanism named in source
structure: 'Two separate printed instruments on two arms: a soft wrapping gripper
  that stabilises the object, and a single-motor shear positioned to close across
  the taut stalk between them. Nothing combines holding and cutting in one tool.'
function: It detaches an object held on a flexible mount without dragging the plant
  or the mounting structure, because the holding arm removes motion from the cut line
  before the blade closes.
mechanism: Stabilising the body first puts the stalk in tension along the grasp-to-cut
  line, so a modest single-motor shear completes the cut and the reported outcome
  is over 60 percent success at under 100 seconds per item. The paper argues single-arm
  shear grippers fail because they couple the two operations, cannot optimise each
  separately and do not localise the stalk. Related systems reached higher success
  with an oscillating blade behind a suction cup joined by a magnetic decoupling,
  i.e. an intentional overload slip element between actuator and blade.
bio_scale_mm:
- 5.0
- 30.0
print_scale_mm:
- 40.0
- 100.0
fdm_evidence: []
other_print_evidence:
- Single-motor peduncle cutter composed of 3D-printed parts, process and material
  unstated, Bhat et al. 2026 (arXiv 2603.13987)
actuation:
- servo
- other
parameters:
- name: actuator count in cutter
  min: 1
  max: 1
  unit: '-'
  note: single-motor shear; all other geometry is fixed by the printed linkage
- name: targeted stalk diameter
  min: 5
  max: 15
  unit: mm
  note: bell-pepper peduncle scale implied by the crop, not stated numerically; proposal
- name: cut stroke direction
  min: null
  max: null
  unit: null
  note: shear (blades pass each other) as opposed to a compressive crush; no blade
    geometry, angle or clearance reported
- name: grasp-to-cut standoff
  min: null
  max: null
  unit: mm
  note: not reported; the two arms set it, and a printed version needs it as the one
    tunable dimension
- name: magnetic decoupling slip threshold
  min: null
  max: null
  unit: null
  note: mentioned for a prior system without values; flagged as an overload-fuse variant
    for a scraped or jammed instrument
references:
- doi: null
  arxiv: '2603.13987'
  title: Vision-guided Autonomous Dual-arm Extraction Robot for Bell Pepper Harvesting
  year: 2026
  resolved: true
tags:
- capture
- grasp
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'Kept because the brief needs bricks for carrying instruments, and this is
  the one printed instrument in the seed: a single-motor shear that a servo-integrated
  fingertip can hold, plus the transferable rule that stabilise-then-shear beats combined
  shear-grasp. Overlaps existing tip_nail_scoop (a peeling lip) only in that both
  sever by relative motion at a held edge; no library brick covers a decoupling overload
  clutch or a shear instrument, and the harvest literature''s magnetic decoupling
  is worth a later dedicated seed. Weakest card of the batch: the cutter is described
  in one sentence per section and the extraction I read stops before the hardware
  detail, so no blade geometry is available. organism follows the precedent of blk_auxetic_lattice_orientation_tuned_caging,
  which names the handled plant rather than an animal mechanism.'
provenance:
  query: GELLO teleoperation
  seed: v007
  source: arxiv
  worker: v007
  batch: 2
---

# Decoupled grasp-and-shear stem detachment

Organism: Capsicum annuum (bell pepper) fruit peduncle as the cut subject; no animal mechanism named in source.

Structure. Two separate printed instruments on two arms: a soft wrapping gripper that stabilises the object, and a single-motor shear positioned to close across the taut stalk between them. Nothing combines holding and cutting in one tool.

Function. It detaches an object held on a flexible mount without dragging the plant or the mounting structure, because the holding arm removes motion from the cut line before the blade closes.

Mechanism. Stabilising the body first puts the stalk in tension along the grasp-to-cut line, so a modest single-motor shear completes the cut and the reported outcome is over 60 percent success at under 100 seconds per item. The paper argues single-arm shear grippers fail because they couple the two operations, cannot optimise each separately and do not localise the stalk. Related systems reached higher success with an oscillating blade behind a suction cup joined by a magnetic decoupling, i.e. an intentional overload slip element between actuator and blade.

Scale: organism 5 to 30 mm; proposed brick 40 to 100 mm.

Other print evidence (not FDM):
- Single-motor peduncle cutter composed of 3D-printed parts, process and material unstated, Bhat et al. 2026 (arXiv 2603.13987)

References:
- Vision-guided Autonomous Dual-arm Extraction Robot for Bell Pepper Harvesting (2026), arXiv:2603.13987

Notes. Kept because the brief needs bricks for carrying instruments, and this is the one printed instrument in the seed: a single-motor shear that a servo-integrated fingertip can hold, plus the transferable rule that stabilise-then-shear beats combined shear-grasp. Overlaps existing tip_nail_scoop (a peeling lip) only in that both sever by relative motion at a held edge; no library brick covers a decoupling overload clutch or a shear instrument, and the harvest literature's magnetic decoupling is worth a later dedicated seed. Weakest card of the batch: the cutter is described in one sentence per section and the extraction I read stops before the hardware detail, so no blade geometry is available. organism follows the precedent of blk_auxetic_lattice_orientation_tuned_caging, which names the handled plant rather than an animal mechanism.
