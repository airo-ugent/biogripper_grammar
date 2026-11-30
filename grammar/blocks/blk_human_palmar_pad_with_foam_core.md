---
id: blk_human_palmar_pad_with_foam_core
name: Human palmar pad with foam core
organism: Homo sapiens (hairless palm and fingertip pad)
structure: Palmar skin is sealed over a soft, easily compressed interior that carries
  the mechanoreceptors, split from the sensing surfaces by a thin insulating layer
  until load is applied. The seed paper rebuilds it as a printed elastomeric shell
  enclosing a compressible conductive open-cell foam over a 16-electrode board, with
  an isolation pad holding the foam off the electrodes at rest.
function: The palm pad spreads a grip over an irregular object so many points load
  at once and reports, from inside the deformation, where and how hard the object
  presses. The printed copy estimates contact position with 2.7 mm mean error and
  normal force with 0.38 N RMSE during grasping and in-hand manipulation.
mechanism: A normal load presses the compliant core through the spacer onto the nearby
  electrodes, so each taxel's impedance follows local force, and the stretched skin
  spreads a point load over several taxels so position is read as their weighted centroid.
  The whole stack recovers when the load is released because the stiff element is
  the thin membrane, not the core. As a brick this is a fingertip or palm pad whose
  working layer is a captured compliant insert, which is the same structure needed
  to hold a sponge or cloth pad in compression.
bio_scale_mm:
- 40.0
- 100.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence:
- tactile-palm soft skin and sensor base, TPU filament on an UltiMaker Extended+ fused-filament
  printer, Zhao 2023
other_print_evidence:
- test models (printed probe, slotted block) and a printed workpiece used as contact
  targets, process not stated, Zhao 2023
actuation:
- passive
- host_jaw
parameters:
- name: pad footprint
  min: 40
  max: 50
  unit: mm
  note: reported sensing contact module is 50 mm x 40 mm (Zhao 2023)
- name: taxel layout span
  min: 30
  max: 45
  unit: mm
  note: layout constants a=b=45 mm, c=d=30 mm on the 16 sensing electrodes; scale
    down with brick size
- name: rest gap between core and electrodes
  min: 0.2
  max: 1.0
  unit: mm
  note: proposed; the source has an isolation pad but gives no thickness
- name: printed membrane wall thickness
  min: 0.8
  max: 2.4
  unit: mm
  note: proposed for TPU 95A FDM; source states the skin is 3D printed in TPU but
    not its gauge, and notes a softer skin raises sensitivity
- name: compliant insert thickness
  min: 5
  max: 12
  unit: mm
  note: proposed; source gives no sponge thickness (compare 1-2 mm foam sheets in
    Xia 2025)
- name: contact-position error
  min: 2.7
  max: 4.5
  unit: mm
  note: mean accuracy and worst error reported; sets the minimum useful taxel pitch
- name: force estimation RMSE
  min: 0.38
  max: null
  unit: N
  note: GMM regression result (Zhao 2023), not a geometric parameter
references:
- doi: null
  arxiv: '2308.05386'
  title: A novel tactile palm for robotic object manipulation
  year: 2023
  resolved: true
tags:
- grasp
- conform
- wipe
- clean
confidence: 0.75
status: merged
restricted: false
notes: 'Overlap: closest existing bricks are pad_pocket (a pad that houses a sensor
  insert with a Halberd header) and palm; this is a merge candidate for pad_pocket
  rather than a new tip, and its real additions are (a) a resolved FDM reference in
  TPU for a sealed pad skin plus base, and (b) the sandwich geometry with a rest gap.
  Confidence is below 0.8 because the printed part is the shell only; the conductive
  foam insert is a commercial material and would need a printed TPU/PETG lattice or
  an inserted medium in our bricks. bio_scale_mm lower bound is the printed emulative
  module size (50 x 40 mm), upper bound is adult palm width from general anatomy -
  the source reports no human dimensions. Print scale chosen so one template covers
  a finger pad (25 mm) up to a palm segment (60 mm), matching the reported module
  size. No embedded instructions in the fetched text beyond the launcher''s own DATA
  prefix.'
provenance:
  query: sponge grasping
  seed: s181
  source: arxiv
  worker: s181
  batch: 1
---

# Human palmar pad with foam core

Organism: Homo sapiens (hairless palm and fingertip pad).

Structure. Palmar skin is sealed over a soft, easily compressed interior that carries the mechanoreceptors, split from the sensing surfaces by a thin insulating layer until load is applied. The seed paper rebuilds it as a printed elastomeric shell enclosing a compressible conductive open-cell foam over a 16-electrode board, with an isolation pad holding the foam off the electrodes at rest.

Function. The palm pad spreads a grip over an irregular object so many points load at once and reports, from inside the deformation, where and how hard the object presses. The printed copy estimates contact position with 2.7 mm mean error and normal force with 0.38 N RMSE during grasping and in-hand manipulation.

Mechanism. A normal load presses the compliant core through the spacer onto the nearby electrodes, so each taxel's impedance follows local force, and the stretched skin spreads a point load over several taxels so position is read as their weighted centroid. The whole stack recovers when the load is released because the stiff element is the thin membrane, not the core. As a brick this is a fingertip or palm pad whose working layer is a captured compliant insert, which is the same structure needed to hold a sponge or cloth pad in compression.

Scale: organism 40 to 100 mm; proposed brick 25 to 60 mm.

FDM evidence:
- tactile-palm soft skin and sensor base, TPU filament on an UltiMaker Extended+ fused-filament printer, Zhao 2023

Other print evidence (not FDM):
- test models (printed probe, slotted block) and a printed workpiece used as contact targets, process not stated, Zhao 2023

References:
- A novel tactile palm for robotic object manipulation (2023), arXiv:2308.05386

Notes. Overlap: closest existing bricks are pad_pocket (a pad that houses a sensor insert with a Halberd header) and palm; this is a merge candidate for pad_pocket rather than a new tip, and its real additions are (a) a resolved FDM reference in TPU for a sealed pad skin plus base, and (b) the sandwich geometry with a rest gap. Confidence is below 0.8 because the printed part is the shell only; the conductive foam insert is a commercial material and would need a printed TPU/PETG lattice or an inserted medium in our bricks. bio_scale_mm lower bound is the printed emulative module size (50 x 40 mm), upper bound is adult palm width from general anatomy - the source reports no human dimensions. Print scale chosen so one template covers a finger pad (25 mm) up to a palm segment (60 mm), matching the reported module size. No embedded instructions in the fetched text beyond the launcher's own DATA prefix.
