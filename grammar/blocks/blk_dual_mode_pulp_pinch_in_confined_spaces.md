---
id: blk_dual_mode_pulp_pinch_in_confined_spaces
name: Dual-mode pulp pinch in confined spaces
organism: Homo sapiens (thumb-index precision pinch; the stated inspiration of both
  sources)
structure: 'The thumb and index pulps oppose over a small contact patch, each a soft
  deformable layer bonded to a stiff backing. The two sources build the same division:
  a short compliant tip whose stiffness varies through its volume (graded soft and
  hard material), closing against either a fixed thumb or a second compliant tip.'
function: 'A person catches a cloth, card or one fabric ply between the pulps and
  drags it, and can do it by closing the fingers or by swinging a finger sideways
  toward the thumb when there is no room to close. The robot versions target that
  same job: pick and hold small, thin, dense objects inside a narrow space without
  crushing them.'
mechanism: Load is carried by a thick high-conformity contact layer while a stiffer
  interior path transmits force, so the tip flattens the fabric instead of piercing
  or sliding off it. Pinch can be produced in two deformation modes, adduction (sideways)
  and abduction/closing, which doubles the ways a limp single layer can be trapped
  in a gap. Density grading trades deformation against gripping force so the whole
  patch loads at once; the same tip printed as a row clamps a sheet at many points
  in a single stroke, and it mounts on a hyper-redundant arm that reaches into the
  gap first.
bio_scale_mm:
- 12.0
- 45.0
print_scale_mm:
- 25.0
- 70.0
fdm_evidence: []
other_print_evidence:
- Graded multimaterial pinch gripper printed with a customised voxel 3-D printing
  strategy that sets the local mixing ratio of soft and hard inks (inks, so not stated
  as filament extrusion), Chen 2025
actuation:
- tendon
- servo
- host_jaw
- passive
parameters:
- name: soft contact layer thickness
  min: 2
  max: 8
  unit: mm
  note: 'proposed: enough to wrap one fabric ply, thin enough to keep pinch travel
    small'
- name: tip contact width
  min: 10
  max: 25
  unit: mm
  note: proposed; neither abstract reports a contact dimension
- name: graded zone volume fraction
  min: 0.2
  max: 0.8
  unit: fraction
  note: Chen 2025 controls the local soft:hard mixing ratio along the body; endpoints
    proposed, not reported
- name: pinch deformation modes
  min: 2
  max: 2
  unit: count
  note: abduction and adduction, Chen 2025
- name: maximum pinch force
  min: 11.7
  max: 11.7
  unit: N
  note: measured maximum of the single-actuator linkage gripper with fixed thumb,
    Unde 2023
- name: adaptable cylindrical grasp diameter
  min: 30
  max: 145
  unit: mm
  note: reported range, Unde 2023
- name: tips per clamp row
  min: 3
  max: 12
  unit: count
  note: Chen 2025 shows an array working collectively in one process; row size for
    one brick is proposed
- name: revolute joints in the driven finger
  min: 2
  max: 4
  unit: count
  note: Unde 2023 uses an anthropomorphic linkage finger plus one added revolute joint
    from the same actuator
references:
- doi: 10.1109/tmech.2024.3422485
  arxiv: null
  title: Multimaterial Soft Gripper Design With Dual-Mode Pinches for Grasping in
    Confined Spaces
  year: 2025
  resolved: true
- doi: 10.1109/ro-man57019.2023.10309512
  arxiv: null
  title: Single Actuator Tendon Driven Two Finger Linkage Gripper with Strong Pinch
    and Adaptable Cylindrical Grasp
  year: 2023
  resolved: true
tags:
- grasp
- conform
- capture
- wipe
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: probably the same paper behind the existing library card ''Dual-mode
  graded-stiffness pinch tip'', and adjacent to ''Thumb-index snap pinch for limp
  sheets'', ''Soft fingertip pulp thin-sheet pinch'', ''Human fingertip pulp pad for
  pinch'' and ''Pinned-point flattening of limp fabric''. What this card adds is (i)
  the two pinch modes as a design axis for a printed fingertip brick and (ii) measured
  pinch numbers from a second source (11.7 N, 30-145 mm, one actuator, Unde 2023)
  that a template can be scored against. bio_scale_mm is NOT anatomical: no source
  measures a hand; 12 mm is the pulp contact patch and 45 mm the thumb-index pinch
  span, my estimate. Unde 2023 does not state its prototype was printed, so it contributes
  no print evidence at all.'
provenance:
  query: gripper design textile single layer pinch
  seed: m007
  source: s2
  worker: m007
  batch: 3
---

# Dual-mode pulp pinch in confined spaces

Organism: Homo sapiens (thumb-index precision pinch; the stated inspiration of both sources).

Structure. The thumb and index pulps oppose over a small contact patch, each a soft deformable layer bonded to a stiff backing. The two sources build the same division: a short compliant tip whose stiffness varies through its volume (graded soft and hard material), closing against either a fixed thumb or a second compliant tip.

Function. A person catches a cloth, card or one fabric ply between the pulps and drags it, and can do it by closing the fingers or by swinging a finger sideways toward the thumb when there is no room to close. The robot versions target that same job: pick and hold small, thin, dense objects inside a narrow space without crushing them.

Mechanism. Load is carried by a thick high-conformity contact layer while a stiffer interior path transmits force, so the tip flattens the fabric instead of piercing or sliding off it. Pinch can be produced in two deformation modes, adduction (sideways) and abduction/closing, which doubles the ways a limp single layer can be trapped in a gap. Density grading trades deformation against gripping force so the whole patch loads at once; the same tip printed as a row clamps a sheet at many points in a single stroke, and it mounts on a hyper-redundant arm that reaches into the gap first.

Scale: organism 12 to 45 mm; proposed brick 25 to 70 mm.

Other print evidence (not FDM):
- Graded multimaterial pinch gripper printed with a customised voxel 3-D printing strategy that sets the local mixing ratio of soft and hard inks (inks, so not stated as filament extrusion), Chen 2025

References:
- Multimaterial Soft Gripper Design With Dual-Mode Pinches for Grasping in Confined Spaces (2025), doi:10.1109/tmech.2024.3422485
- Single Actuator Tendon Driven Two Finger Linkage Gripper with Strong Pinch and Adaptable Cylindrical Grasp (2023), doi:10.1109/ro-man57019.2023.10309512

Notes. Overlap: probably the same paper behind the existing library card 'Dual-mode graded-stiffness pinch tip', and adjacent to 'Thumb-index snap pinch for limp sheets', 'Soft fingertip pulp thin-sheet pinch', 'Human fingertip pulp pad for pinch' and 'Pinned-point flattening of limp fabric'. What this card adds is (i) the two pinch modes as a design axis for a printed fingertip brick and (ii) measured pinch numbers from a second source (11.7 N, 30-145 mm, one actuator, Unde 2023) that a template can be scored against. bio_scale_mm is NOT anatomical: no source measures a hand; 12 mm is the pulp contact patch and 45 mm the thumb-index pinch span, my estimate. Unde 2023 does not state its prototype was printed, so it contributes no print evidence at all.
