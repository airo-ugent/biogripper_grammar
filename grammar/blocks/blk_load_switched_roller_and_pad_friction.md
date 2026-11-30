---
id: blk_load_switched_roller_and_pad_friction
name: Load-switched roller-and-pad friction fingertip
organism: none claimed by the source (robotic fingertip of Lee et al. 2024; no biological
  model named)
structure: A fingertip module carrying a low-friction roller sprung outward by a rubber
  band, a high-friction silicone pad just behind it, and a thin low-friction TPU skid
  that can be slipped under a laid-flat layer.
function: The same jaw drags over cloth with almost no grip while the arm moves and
  bites firmly the moment torque rises, so flattening and firm folding or hanging
  share one tool.
mechanism: At low jaw torque the spring holds the roller out and contact is rolling,
  hence low friction; as motor torque rises it overcomes the spring and presses the
  elastomer pad onto the fabric, so friction jumps and the layer is held. The mode
  switch is passive and force-dependent, needing no separate actuator for friction.
  The skid's leading edge is thin and slippery enough to run beneath the top layer
  of a multilayer garment, which is what stops a top-down pinch from taking two layers.
bio_scale_mm:
- 15.0
- 30.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence:
- Finger and carriage parts of the tendon-driven width gripper, stated only as 3D-printed
  with process and material unspecified; fingertip sliding skid stated as TPU with
  process unspecified, Lee et al. 2024
actuation:
- tendon
- passive
- servo
parameters:
- name: roller protrusion past the pad
  min: 0.5
  max: 3
  unit: mm
  note: sets the low-friction ride height; proposed, not reported
- name: pad squeeze travel
  min: 1
  max: 4
  unit: mm
  note: travel from roller contact to pad contact; proposed from the rubber-band description
- name: skid leading-edge thickness
  min: 0.3
  max: 1.5
  unit: mm
  note: proposed; must slide under a single fabric layer without lifting it
- name: skid bearing length
  min: 10
  max: 25
  unit: mm
  note: proposed; length of the wedge that runs under the cloth
- name: high-friction pad contact patch
  min: 8
  max: 20
  unit: mm
  note: proposed; silicone contact area once grip mode engages
- name: finger span adjustment
  min: 0
  max: 500
  unit: mm
  note: 'reported: each finger travels 300 mm and the two tip grippers extend to about
    500 mm apart'
references:
- doi: null
  arxiv: '2401.10702'
  title: 'G.O.G: A Versatile Gripper-On-Gripper Design for Bimanual Cloth Manipulation
    with a Single Robotic Arm'
  year: 2024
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
- doi: null
  arxiv: '2409.15159'
  title: 'DRAPER: Towards a Robust Robot Deployment and Reliable Evaluation for Quasi-Static
    Pick-and-Place Cloth-Shaping Neural Controllers'
  year: 2024
  resolved: true
tags:
- grasp
- wipe
- lock
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'Flagged as non-biological: kept anyway because grip-without-drag versus slide-without-grip
  is the crux of carrying a cleaning cloth, and the printed geometry is trivial. The
  Borras review documents the same idea in earlier hardware (a ball-bearing fingertip
  to ease sliding, rolling fingertips, a very thin finger to slide under flat cloth
  plus a side linear brush), which is why it is referenced. Overlaps pad_scales (snake
  ventral scales) in purpose but not in physics: scales give directional anisotropy,
  this switches isotropic friction with load; also overlaps pad_plain. bio_scale_mm
  [15,30] has no organism meaning here, it is the proposed roller-plus-pad module
  envelope, since the source reports no fingertip dimensions (only the 300 mm and
  500 mm span figures). Touch G.O.G and DRAPER are cited from abstracts only, for
  lineage and for the same multilayer-misgrasp problem seen from the control side.
  No source in this seed states FDM or filament.'
provenance:
  query: cloth grasping gripper
  seed: s177
  source: arxiv
  worker: s177
  batch: 1
---

# Load-switched roller-and-pad friction fingertip

Organism: none claimed by the source (robotic fingertip of Lee et al. 2024; no biological model named).

Structure. A fingertip module carrying a low-friction roller sprung outward by a rubber band, a high-friction silicone pad just behind it, and a thin low-friction TPU skid that can be slipped under a laid-flat layer.

Function. The same jaw drags over cloth with almost no grip while the arm moves and bites firmly the moment torque rises, so flattening and firm folding or hanging share one tool.

Mechanism. At low jaw torque the spring holds the roller out and contact is rolling, hence low friction; as motor torque rises it overcomes the spring and presses the elastomer pad onto the fabric, so friction jumps and the layer is held. The mode switch is passive and force-dependent, needing no separate actuator for friction. The skid's leading edge is thin and slippery enough to run beneath the top layer of a multilayer garment, which is what stops a top-down pinch from taking two layers.

Scale: organism 15 to 30 mm; proposed brick 15 to 40 mm.

Other print evidence (not FDM):
- Finger and carriage parts of the tendon-driven width gripper, stated only as 3D-printed with process and material unspecified; fingertip sliding skid stated as TPU with process unspecified, Lee et al. 2024

References:
- G.O.G: A Versatile Gripper-On-Gripper Design for Bimanual Cloth Manipulation with a Single Robotic Arm (2024), arXiv:2401.10702
- A Grasping-centered Analysis for Cloth Manipulation (2019), arXiv:1906.08202
- Learning Bimanual Cloth Manipulation with Vision-based Tactile Sensing via Single Robotic Arm (2026), arXiv:2603.10609
- DRAPER: Towards a Robust Robot Deployment and Reliable Evaluation for Quasi-Static Pick-and-Place Cloth-Shaping Neural Controllers (2024), arXiv:2409.15159

Notes. Flagged as non-biological: kept anyway because grip-without-drag versus slide-without-grip is the crux of carrying a cleaning cloth, and the printed geometry is trivial. The Borras review documents the same idea in earlier hardware (a ball-bearing fingertip to ease sliding, rolling fingertips, a very thin finger to slide under flat cloth plus a side linear brush), which is why it is referenced. Overlaps pad_scales (snake ventral scales) in purpose but not in physics: scales give directional anisotropy, this switches isotropic friction with load; also overlaps pad_plain. bio_scale_mm [15,30] has no organism meaning here, it is the proposed roller-plus-pad module envelope, since the source reports no fingertip dimensions (only the 300 mm and 500 mm span figures). Touch G.O.G and DRAPER are cited from abstracts only, for lineage and for the same multilayer-misgrasp problem seen from the control side. No source in this seed states FDM or filament.
