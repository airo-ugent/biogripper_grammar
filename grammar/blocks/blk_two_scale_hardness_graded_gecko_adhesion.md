---
id: blk_two_scale_hardness_graded_gecko_adhesion
name: Two-scale hardness-graded gecko adhesion pad
organism: Gekkonidae (geckos), lamella-seta-spatula hierarchy of the toe pad
structure: 'Gecko toe lamellae split into hundreds of microscopic setae that branch
  again into finer, more compliant tips, so one pad carries several nested length
  scales of contact features. The gripper version is a two-layer patch: an upper layer
  of angled micro-wedges bonded into a lower suspension layer of taller, widely spaced
  pillars.'
function: Keeps intimate contact on rough, curved or misaligned surfaces by spreading
  the load over millions of separate small contacts, so one asperity cannot lift the
  whole pad. For a gripper it gives strong normal adhesion from only a small shear
  preload.
mechanism: 'Under shear preload the suspension pillars buckle first and then bend
  in the shear direction, laying the wedge layer flush and raising the real contact
  area. The hardness jump between the two layers is the active ingredient: a two-layer
  stack with different top and bottom hardness beat the same top layer on a single-hardness
  backing by roughly 1.5x normal adhesion and about double the contact area. Load-drag-pull
  tests selected a Shore 40A pillar layer under a Shore 30A micro-wedge skin.'
bio_scale_mm:
- 0.1
- 30.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence:
- SLA opaque-white-resin sensor mainframe and 3D-printed fingertip frames carrying
  the cast gecko-adhesive patch, Pang 2021 and Pang 2022 (arXiv 2105.00680, arXiv
  2204.10082)
actuation:
- passive
- servo
- host_jaw
parameters:
- name: micro-wedge height
  min: 100
  max: 100
  unit: µm
  note: same value in both Viko papers; units are dropped in the arXiv HTML dump and
    restored from context
- name: micro-wedge tip angle
  min: 25.5
  max: 25.5
  unit: deg
  note: sharp trailing edge that makes attachment directional
- name: suspension pillar diameter
  min: 300
  max: 300
  unit: µm
  note: hole diameter of the laser-machined pillar mould
- name: pillar pitch
  min: 600
  max: 600
  unit: µm
  note: centre-to-centre distance in the mould
- name: pillar layer thickness
  min: 2
  max: 2
  unit: mm
  note: mould hole depth; unit dropped in the dump, read as mm from the aspect with
    the 300 µm hole
- name: top (wedge) layer hardness
  min: 30
  max: 30
  unit: Shore A
  note: Mold Star 30 for the contacting layer
- name: suspension layer hardness
  min: 16
  max: 40
  unit: Shore A
  note: tested Mold Star 16 / Mold Star 30 / Sorta Clear 40; 40A won on normal adhesion
- name: adhesive pad side
  min: 30
  max: 30
  unit: mm
  note: per fingertip in Viko; a 60 mm patch is my upper proposal for a wipe-scale
    brick
references:
- doi: null
  arxiv: '2204.10082'
  title: 'Viko 2.0: A Hierarchical Gecko-inspired Adhesive Gripper with Visuotactile
    Sensor'
  year: 2022
  resolved: true
- doi: null
  arxiv: '2105.00680'
  title: 'Viko: An Adaptive Gecko Gripper with Vision-based Tactile Sensor'
  year: 2021
  resolved: true
tags:
- adhere
- conform
- grasp
- capture
confidence: 0.4
status: verified
restricted: false
notes: 'OVERLAP: repeats the mechanism of blk_gecko_setal_fibrillar_array, blk_gecko_setal_dry_adhesion_cast_skin
  and blk_gecko_directional_micro_wedge_traction; its new content is the measured
  hardness-grading result (1.5x normal adhesion, 2x contact area versus a single-hardness
  stack) and the two-layer pillar-plus-wedge geometry as parameters. SCALE CAVEAT:
  bio_scale_mm is not an organism measurement - neither paper reports gecko pad dimensions,
  so I give the reported synthetic span (100 µm wedge height to 30 mm pad); print_scale_mm
  is my proposal, anchored on the 30 mm pad actually used on the Franka fingertips
  and scaled to 60 mm for a wipe surface. FDM CAVEAT: no source here printed the adhesive
  by filament; the skin is cast PDMS/Sylgard in a laser-machined mould, and 100 µm
  wedges are below a practical FDM floor, so the printable brick is either the mould
  (PLA negative + cast skin) or a coarse one-third-scale hierarchy that will trade
  adhesion for conformity - hence the low confidence. Units are largely missing from
  the arXiv HTML text dump and were restored from context; treat them as inferred.'
provenance:
  query: gecko adhesive gripper
  seed: r121
  source: arxiv
  worker: r121
  batch: 2
---

# Two-scale hardness-graded gecko adhesion pad

Organism: Gekkonidae (geckos), lamella-seta-spatula hierarchy of the toe pad.

Structure. Gecko toe lamellae split into hundreds of microscopic setae that branch again into finer, more compliant tips, so one pad carries several nested length scales of contact features. The gripper version is a two-layer patch: an upper layer of angled micro-wedges bonded into a lower suspension layer of taller, widely spaced pillars.

Function. Keeps intimate contact on rough, curved or misaligned surfaces by spreading the load over millions of separate small contacts, so one asperity cannot lift the whole pad. For a gripper it gives strong normal adhesion from only a small shear preload.

Mechanism. Under shear preload the suspension pillars buckle first and then bend in the shear direction, laying the wedge layer flush and raising the real contact area. The hardness jump between the two layers is the active ingredient: a two-layer stack with different top and bottom hardness beat the same top layer on a single-hardness backing by roughly 1.5x normal adhesion and about double the contact area. Load-drag-pull tests selected a Shore 40A pillar layer under a Shore 30A micro-wedge skin.

Scale: organism 0.1 to 30 mm; proposed brick 30 to 60 mm.

Other print evidence (not FDM):
- SLA opaque-white-resin sensor mainframe and 3D-printed fingertip frames carrying the cast gecko-adhesive patch, Pang 2021 and Pang 2022 (arXiv 2105.00680, arXiv 2204.10082)

References:
- Viko 2.0: A Hierarchical Gecko-inspired Adhesive Gripper with Visuotactile Sensor (2022), arXiv:2204.10082
- Viko: An Adaptive Gecko Gripper with Vision-based Tactile Sensor (2021), arXiv:2105.00680

Notes. OVERLAP: repeats the mechanism of blk_gecko_setal_fibrillar_array, blk_gecko_setal_dry_adhesion_cast_skin and blk_gecko_directional_micro_wedge_traction; its new content is the measured hardness-grading result (1.5x normal adhesion, 2x contact area versus a single-hardness stack) and the two-layer pillar-plus-wedge geometry as parameters. SCALE CAVEAT: bio_scale_mm is not an organism measurement - neither paper reports gecko pad dimensions, so I give the reported synthetic span (100 µm wedge height to 30 mm pad); print_scale_mm is my proposal, anchored on the 30 mm pad actually used on the Franka fingertips and scaled to 60 mm for a wipe surface. FDM CAVEAT: no source here printed the adhesive by filament; the skin is cast PDMS/Sylgard in a laser-machined mould, and 100 µm wedges are below a practical FDM floor, so the printable brick is either the mould (PLA negative + cast skin) or a coarse one-third-scale hierarchy that will trade adhesion for conformity - hence the low confidence. Units are largely missing from the arXiv HTML text dump and were restored from context; treat them as inferred.
