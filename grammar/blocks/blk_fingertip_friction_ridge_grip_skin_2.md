---
id: blk_fingertip_friction_ridge_grip_skin_2
name: Fingertip friction-ridge grip skin
organism: Primates and Felis catus (fingertip and paw-pad skin)
structure: Glabrous skin on fingertips and paw pads is a soft cushion whose surface
  is covered with parallel ridges and finer micro-wrinkles; the review describes the
  cat pad as soft tissue cushioning reinforced by harder horn ridges. Yao et al. add
  bioinspired wrinkled structures made of silicone rubber to the fingers of a multi-finger
  soft gripper.
function: Ridges let soft skin grip prey and smooth or wet objects at low force while
  spreading load and keeping contact silent. On the printed fingers the wrinkled skin
  was reported to improve grasping performance and help maintain grasp stability during
  coordinated deformation.
mechanism: The soft bulk flattens under load so real contact area grows, the ridges
  stand proud and engage surface asperities, and the valleys between them give water
  and fine debris somewhere to go instead of holding the object on a lubricating film.
  Texturing of soft elastomers is described in the review as the way to modulate wet
  sliding behaviour, constructively or destructively.
bio_scale_mm:
- 5.0
- 25.0
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence:
- 4D-printed soft gripper finger of thermally responsive liquid crystal elastomer
  with an embedded flexible micro-crack sensor (process family not stated beyond 4D
  printing), Yao 2025
- Bioinspired wrinkled silicone rubber structures formed on gripper fingers, Yao 2025
actuation:
- passive
- host_jaw
- other
parameters:
- name: ridge pitch
  min: null
  max: null
  unit: mm
  note: not reported; propose 1.0-2.0 mm, printable as a top-surface infill pattern
    on a TPU pad
- name: ridge height
  min: null
  max: null
  unit: mm
  note: not reported; propose 0.3-0.8 mm, i.e. a few print layers
- name: pad cushion thickness
  min: null
  max: null
  unit: mm
  note: not reported; 3-8 mm soft layer over a stiffer backing mirrors the pad-over-dermis
    stack and the loop gripper's 10 mm foam
- name: wet interface friction coefficient
  min: 0.01
  max: null
  unit: ratio
  note: review's layered hydrogel coating reaches about 0.01 under a 5 N load, the
    low-friction extreme that texturing trades against
- name: wrinkle amplitude
  min: null
  max: null
  unit: mm
  note: not reported; the printed version is moulded silicone, so FDM would need a
    two-part print or a print-and-peel skin
- name: ridge orientation
  min: null
  max: null
  unit: deg
  note: parallel non-directional ridges give grip in both wipe directions, unlike
    pad_scales
references:
- doi: 10.1109/tase.2025.3630220
  arxiv: null
  title: Adaptive Consensus Control for Multi-Finger Gestures of a Novel 4D-Printed
    Soft Gripper
  year: 2025
  resolved: true
- doi: 10.24874/ti.2109.01.26.03
  arxiv: null
  title: 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional
    Surface Design
  year: 2026
  resolved: true
tags:
- conform
- grasp
- wipe
- capture
confidence: 0.7
status: verified
restricted: false
notes: 'Gives pad_plain (currently biology ''none'') its biology, and differs from
  pad_scales in that ridges are symmetric, so they add grip without a directional
  bias. Weakness to flag: the gripper paper''s own contribution is control (adaptive
  consensus across fingers) and the wrinkled skin is an add-on with no quantified
  friction gain, while the cat-pad ridge description in the review is one sentence
  with no measurements. The ridge geometry itself is straightforwardly printable in
  TPU as a top-surface pattern; casting wrinkles in silicone is the alternative. bio_scale_mm
  [5,25] is our estimate of fingertip/pad size; neither source states it.'
provenance:
  query: printed soft skin anisotropic friction gripper
  seed: s064
  source: s2
  worker: s064
  batch: 1
---

# Fingertip friction-ridge grip skin

Organism: Primates and Felis catus (fingertip and paw-pad skin).

Structure. Glabrous skin on fingertips and paw pads is a soft cushion whose surface is covered with parallel ridges and finer micro-wrinkles; the review describes the cat pad as soft tissue cushioning reinforced by harder horn ridges. Yao et al. add bioinspired wrinkled structures made of silicone rubber to the fingers of a multi-finger soft gripper.

Function. Ridges let soft skin grip prey and smooth or wet objects at low force while spreading load and keeping contact silent. On the printed fingers the wrinkled skin was reported to improve grasping performance and help maintain grasp stability during coordinated deformation.

Mechanism. The soft bulk flattens under load so real contact area grows, the ridges stand proud and engage surface asperities, and the valleys between them give water and fine debris somewhere to go instead of holding the object on a lubricating film. Texturing of soft elastomers is described in the review as the way to modulate wet sliding behaviour, constructively or destructively.

Scale: organism 5 to 25 mm; proposed brick 20 to 50 mm.

Other print evidence (not FDM):
- 4D-printed soft gripper finger of thermally responsive liquid crystal elastomer with an embedded flexible micro-crack sensor (process family not stated beyond 4D printing), Yao 2025
- Bioinspired wrinkled silicone rubber structures formed on gripper fingers, Yao 2025

References:
- Adaptive Consensus Control for Multi-Finger Gestures of a Novel 4D-Printed Soft Gripper (2025), doi:10.1109/tase.2025.3630220
- 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional Surface Design (2026), doi:10.24874/ti.2109.01.26.03

Notes. Gives pad_plain (currently biology 'none') its biology, and differs from pad_scales in that ridges are symmetric, so they add grip without a directional bias. Weakness to flag: the gripper paper's own contribution is control (adaptive consensus across fingers) and the wrinkled skin is an add-on with no quantified friction gain, while the cat-pad ridge description in the review is one sentence with no measurements. The ridge geometry itself is straightforwardly printable in TPU as a top-surface pattern; casting wrinkles in silicone is the alternative. bio_scale_mm [5,25] is our estimate of fingertip/pad size; neither source states it.
