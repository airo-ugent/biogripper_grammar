---
id: blk_pad_flat_passive_wiping_wrist
name: Pad-flat passive wiping wrist
organism: none (coverage-path planning on a redundant manipulator and a learned wiping
  policy on curved surfaces; no organism in the sources)
structure: A wrist or mount between the arm and a wide wiping face, arranged so the
  face can take up orientation about two axes while the pressing load passes through
  a soft shear element, and stiff enough in compression to carry the wiping force.
function: It lets one planned coverage path keep the entire face in contact across
  a surface whose curvature changes, instead of loading only the leading edge and
  leaving the rest of the stroke unwiped.
mechanism: Coverage planners for sanding, polishing, wiping and scanning exploit the
  manipulator's redundancy and the task's orientation tolerance to pick a pose per
  guide path, and a learned wiping policy achieves the same by commanding six-dimensional
  pose on surfaces of differing curvature and friction so that orientation indirectly
  sets the contact force. The orientation freedom is thus load-bearing for coverage
  quality, not cosmetic. A passive two-axis printed tilt gives that same orientation
  authority locally and continuously, which is what a wide pad loses on a concave
  target when the mount is rigid.
bio_scale_mm:
- 31.0
- 51.5
print_scale_mm:
- 40.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
parameters:
- name: wiping normal set point
  min: 60
  max: 60
  unit: N
  note: arXiv 2502.12599 two-waypoint navigation task
- name: pose command dimensionality
  min: 6
  max: 6
  unit: DoF
  note: six-dimensional pose control, through which the contact force is adjusted
    indirectly
- name: tilt axes to absorb
  min: 2
  max: 2
  unit: axes
  note: 'derived: roll and pitch of the wiping face; no source sizes a wrist'
- name: navigation success
  min: 98
  max: 98
  unit: '%'
  note: after 800k training steps with the bounded reward and VLM curriculum, +69
    percent over the baseline formulation
- name: surface curvature variation
  min: null
  max: null
  unit: null
  note: swept in simulation but not quantified; validated physically by wiping the
    curved back of a torso model with a deformable cloth, arXiv 2603.03137
references:
- doi: null
  arxiv: '2502.19591'
  title: Hierarchically Accelerated Coverage Path Planning for Redundant Manipulators
  year: 2025
  resolved: true
- doi: null
  arxiv: '2502.12599'
  title: Learning a High-quality Robotic Wiping Policy Using Systematic Reward Analysis
    and Visual-Language Model Based Curriculum
  year: 2025
  resolved: true
- doi: null
  arxiv: '2603.03137'
  title: RL-Based Coverage Path Planning for Deformable Objects on 3D Surfaces
  year: 2026
  resolved: true
tags:
- wipe
- conform
- reach
- clean
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: sits on blk_shear_loaded_elastomer_pad_rcc_mount, which the t021-t023
  seeds are meant to prove in TPU, and competes with the wrist_cross_flexure and wrist_waterbomb
  templates; the cloth-over-curved-surface case also echoes blk_origami_endoskeleton_backed_conforming.
  VALUE ADDED over those bricks: three planning and policy papers that treat orientation
  tolerance as necessary for coverage quality, plus the 60 N and 6-DoF numbers, which
  is an argument for a passive tilt instead of active wrist joints, not a printed
  build. DOUBTS: none of the three sources built or printed a wrist, so confidence
  is a mechanical-argument confidence and the two tilt axes are derived, so both evidence
  lists are empty. arXiv 2502.12599''s 0.8 cosine gate concerns stroke direction toward
  the next checkpoint, not contact quality, so it is left out of the parameters. EMBEDDED
  INSTRUCTIONS: none; the three fetched texts contained only arXiv page boilerplate.'
provenance:
  query: surface wiping
  seed: c007
  source: arxiv
  worker: c007
  batch: 2
---

# Pad-flat passive wiping wrist

Organism: none (coverage-path planning on a redundant manipulator and a learned wiping policy on curved surfaces; no organism in the sources).

Structure. A wrist or mount between the arm and a wide wiping face, arranged so the face can take up orientation about two axes while the pressing load passes through a soft shear element, and stiff enough in compression to carry the wiping force.

Function. It lets one planned coverage path keep the entire face in contact across a surface whose curvature changes, instead of loading only the leading edge and leaving the rest of the stroke unwiped.

Mechanism. Coverage planners for sanding, polishing, wiping and scanning exploit the manipulator's redundancy and the task's orientation tolerance to pick a pose per guide path, and a learned wiping policy achieves the same by commanding six-dimensional pose on surfaces of differing curvature and friction so that orientation indirectly sets the contact force. The orientation freedom is thus load-bearing for coverage quality, not cosmetic. A passive two-axis printed tilt gives that same orientation authority locally and continuously, which is what a wide pad loses on a concave target when the mount is rigid.

Scale: organism 31 to 51.5 mm; proposed brick 40 to 70 mm.

References:
- Hierarchically Accelerated Coverage Path Planning for Redundant Manipulators (2025), arXiv:2502.19591
- Learning a High-quality Robotic Wiping Policy Using Systematic Reward Analysis and Visual-Language Model Based Curriculum (2025), arXiv:2502.12599
- RL-Based Coverage Path Planning for Deformable Objects on 3D Surfaces (2026), arXiv:2603.03137

Notes. OVERLAP: sits on blk_shear_loaded_elastomer_pad_rcc_mount, which the t021-t023 seeds are meant to prove in TPU, and competes with the wrist_cross_flexure and wrist_waterbomb templates; the cloth-over-curved-surface case also echoes blk_origami_endoskeleton_backed_conforming. VALUE ADDED over those bricks: three planning and policy papers that treat orientation tolerance as necessary for coverage quality, plus the 60 N and 6-DoF numbers, which is an argument for a passive tilt instead of active wrist joints, not a printed build. DOUBTS: none of the three sources built or printed a wrist, so confidence is a mechanical-argument confidence and the two tilt axes are derived, so both evidence lists are empty. arXiv 2502.12599's 0.8 cosine gate concerns stroke direction toward the next checkpoint, not contact quality, so it is left out of the parameters. EMBEDDED INSTRUCTIONS: none; the three fetched texts contained only arXiv page boilerplate.
