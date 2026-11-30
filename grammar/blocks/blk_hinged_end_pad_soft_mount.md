---
id: blk_hinged_end_pad_soft_mount
name: Hinged-end pad soft mount
organism: None - engineered end-constraint variant of a rubber-metal shear pad
structure: 'The same rubber-metal pad stack, but only one face is bonded solid to
  the wrist body: the far face is carried on a pin, or seated in a ball-and-socket,
  instead of being clamped flat between two rigid plates.'
function: It softens an existing pad and pushes its remote center farther out without
  changing a single pad dimension, so the same elastomer cartridge can serve several
  tasks. Joo 1996 presents it as the practical answer to needing a lower-stiffness,
  longer-projection RCC from stock pad geometry.
mechanism: Freeing the end moment turns the pad from a doubly restrained beam into
  a cantilever, so a pinned pad shears more easily and reaches a longer elastic center
  than an identically built both-ends-clamped pad. A pinned pad is also directional,
  softer about the pin axis than across it (unequal transverse deflections), while
  a ball-mounted pad gives the same transverse stiffness in every direction. The same
  load path is why a clamped-both-ends commercial RCC is stiffer than the hinged version
  built from it.
bio_scale_mm:
- 1.0
- 60.0
print_scale_mm:
- 40.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: end constraint
  min: null
  max: null
  unit: '-'
  note: 'Joo 1996 Sect. 2.3.3 compares three: both ends clamped (stiffest, shortest
    projection), one end clamped and one pinned (softer, longer projection, directional),
    one end clamped and one ball-seated (isotropic transverse stiffness)'
- name: hinge axis orientation
  min: null
  max: null
  unit: deg
  note: sets which transverse direction is soft for a pinned pad; a free knob for
    a printed wrist that should be soft mainly along the wipe direction
- name: pad tilt (focal) angle phi
  min: null
  max: null
  unit: deg
  note: projection and stiffness both vary with pad angle in Joo 1996 Fig.12(g,h)
- name: shear deflection before model breakdown
  min: 1.5
  max: 1.5
  unit: mm
  note: hinged-pad rig diverged from simulation above roughly 15 N, i.e. beyond about
    1.5 mm shear deflection
- name: elastomer layer thickness
  min: null
  max: 1.0
  unit: mm
  note: the linear-treatment limit carried over from the pad itself
references:
- doi: 10.1109/robot.1996.503792
  arxiv: null
  title: On the mechanics of elastomer shear pads for remote center compliance (RCC)
  year: 1996
  resolved: true
tags:
- conform
- grasp
confidence: 0.72
status: verified
restricted: false
notes: 'This is the interface brick for the laminate card: a printed PETG carrier
  whose two faces differ (one bolted solid, one on a printed pin or a printed spherical
  seat) changes stiffness and remote-center reach with no change to the TPU pad cartridge.
  Overlaps blk_shear_loaded_elastomer_pad_rcc_mount (parked, line 3705) as the same
  family, and is the mechanism the pinned-flexure literature already uses: related
  to blk_cross_axis_flexural_pivot_wrist_joint / wrist_cross_flexure, but here the
  pivot compliance is bulk elastomer rather than a notch flexure, so it tolerates
  far larger deflections. Only one source supports it (1996 Japanese full text, read),
  and its quantitative claims are qualitative in the readable portion - ''softer and
  longer than the clamped type'' plus the Fig.12 curves; no stiffness ratio survived
  OCR, so no ratio is quoted. Print risk: a printed pin or socket is a wear/gouge
  point under a gripper''s reaction moment; a printed spherical seat in TPU will creep.
  bio_scale_mm and print_scale_mm are device estimates (no organism), the print sized
  as wrist body plus two pad cartridges.'
provenance:
  query: remote center compliance elastomer shear pads 3D printed
  seed: t021
  source: s2
  worker: t021
  batch: 2
---

# Hinged-end pad soft mount

Organism: None - engineered end-constraint variant of a rubber-metal shear pad.

Structure. The same rubber-metal pad stack, but only one face is bonded solid to the wrist body: the far face is carried on a pin, or seated in a ball-and-socket, instead of being clamped flat between two rigid plates.

Function. It softens an existing pad and pushes its remote center farther out without changing a single pad dimension, so the same elastomer cartridge can serve several tasks. Joo 1996 presents it as the practical answer to needing a lower-stiffness, longer-projection RCC from stock pad geometry.

Mechanism. Freeing the end moment turns the pad from a doubly restrained beam into a cantilever, so a pinned pad shears more easily and reaches a longer elastic center than an identically built both-ends-clamped pad. A pinned pad is also directional, softer about the pin axis than across it (unequal transverse deflections), while a ball-mounted pad gives the same transverse stiffness in every direction. The same load path is why a clamped-both-ends commercial RCC is stiffer than the hinged version built from it.

Scale: organism 1 to 60 mm; proposed brick 40 to 100 mm.

References:
- On the mechanics of elastomer shear pads for remote center compliance (RCC) (1996), doi:10.1109/robot.1996.503792

Notes. This is the interface brick for the laminate card: a printed PETG carrier whose two faces differ (one bolted solid, one on a printed pin or a printed spherical seat) changes stiffness and remote-center reach with no change to the TPU pad cartridge. Overlaps blk_shear_loaded_elastomer_pad_rcc_mount (parked, line 3705) as the same family, and is the mechanism the pinned-flexure literature already uses: related to blk_cross_axis_flexural_pivot_wrist_joint / wrist_cross_flexure, but here the pivot compliance is bulk elastomer rather than a notch flexure, so it tolerates far larger deflections. Only one source supports it (1996 Japanese full text, read), and its quantitative claims are qualitative in the readable portion - 'softer and longer than the clamped type' plus the Fig.12 curves; no stiffness ratio survived OCR, so no ratio is quoted. Print risk: a printed pin or socket is a wear/gouge point under a gripper's reaction moment; a printed spherical seat in TPU will creep. bio_scale_mm and print_scale_mm are device estimates (no organism), the print sized as wrist body plus two pad cartridges.
