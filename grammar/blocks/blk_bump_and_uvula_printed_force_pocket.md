---
id: blk_bump_and_uvula_printed_force_pocket
name: Bump-and-uvula printed force pocket
organism: Not biological - engineered compliant casing; 'uvula' in the source is a
  shape name, not an anatomical homolog
structure: A small monolithic printed shell, 12 x 12 x 4 mm overall, whose top face
  carries a raised bump over a thin 1 mm hinge layer, and below that a hanging tongue
  (the 'uvula') with only a 1 mm drop into an internal 8 x 8 x 2 mm chamber. A fibre
  runs through the shell suspended under a 1.5 mm wide, 0.5 mm deep slot that is aligned
  with the tongue, so the fibre is untouched except where the tongue pushes on it.
function: 'Reports the normal contact force at one fingertip contact point, and only
  that: bending of the finger, vibration and temperature drift are routed away from
  the sensing fibre. Lets a soft gripper detect incipient slip and close the loop
  on grip force without over-squeezing the object.'
mechanism: A load on the bump is focused through the thin hinge layer and presses
  the tongue down into the chamber, straining the suspended fibre beneath the slot;
  a second, strain-free fibre outside the chamber reads temperature alone and is subtracted.
  The hinge behaves as a doubly-fixed beam loaded at centre, so force-to-strain is
  nonlinear (second-order polynomial, R2 0.99) rather than linear. The slot gives
  clearance along the two parasitic axes, which is what decouples grip force from
  finger bending.
bio_scale_mm:
- 12.0
- 12.0
print_scale_mm:
- 12.0
- 12.0
fdm_evidence:
- 'Force-sensor casing with bump, uvula, chamber and slot, TPU (NinjaFlex Water Semi-Transparent),
  FDM on Original Prusa XL, Lai 2025 (arXiv 2502.03914): nozzle 0.4 mm at 235 C, bed
  60 C, layer height 0.2 mm, print width 0.6 mm'
- Protective fibre tube Hytrel, 0.4 mm ID / 0.9 mm OD (extruded, not printed), Lai
  2025 (arXiv 2502.03914)
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: casing footprint and height
  min: 4
  max: 12
  unit: mm
  note: 'Source: 12 x 12 x 4 mm. Small enough to sit on a fingertip; the 4 mm height
    is the bump-to-slot build direction.'
- name: internal chamber
  min: 2
  max: 8
  unit: mm
  note: 'Source: 8 x 8 x 2 mm cavity giving the tongue its travel.'
- name: tongue-to-floor gap
  min: 1
  max: 1
  unit: mm
  note: 'Source: 1 mm. Sets total travel before the tongue bottoms out, hence the
    force ceiling.'
- name: hinge layer thickness
  min: 0.6
  max: 1.0
  unit: mm
  note: 'Source: 1 mm slender layer between bump and uvula; the stiffness-tuning knob
    - thin it for sensitivity, thicken it for range.'
- name: slot width
  min: 0.5
  max: 1.5
  unit: mm
  note: 'Source: 1.5 mm wide, 0.5 mm deep. Constrains fibre motion in the sensing
    axis while leaving clearance in the two parasitic axes.'
- name: force range
  min: 0
  max: 4.69
  unit: N
  note: 'Source: calibrated 0-4.69 N, 1169.04 pm/N, RMSE 0.12 N, force resolution
    about 0.86 mN.'
- name: hysteresis at mid-scale
  min: 0
  max: 4.83
  unit: '%'
  note: 'Source: max 4.83 % at 2.68 N, attributed by the authors to the inelastic
    3D-printed TPU plus epoxy. Design budget for any printed compliant sensor.'
- name: layer height / print width
  min: 0.2
  max: 0.6
  unit: mm
  note: 'Source FDM settings: 0.2 mm layer, 0.6 mm width, 0.4 mm nozzle. A 1 mm hinge
    is only 5 layers, so anisotropy between raster and build direction is measurable
    here.'
references:
- doi: null
  arxiv: '2502.03914'
  title: A Flexible FBG-Based Contact Force Sensor for Robotic Gripping Systems
  year: 2025
  resolved: true
tags:
- grasp
- conform
confidence: 0.9
status: verified
restricted: false
notes: 'NOT A BIOLOGICAL MECHANISM - included deliberately as printed-evidence and
  parameter enrichment for the existing pad_pocket brick (Hall taxel pocket); the
  ranker should drop or merge this card if cards are required to be strictly biological.
  bio_scale_mm [12,12] is not an organism size: there is no organism, and I put the
  biological unit equal to the printed one, since the source''s 12 x 12 x 4 mm casing
  is already at brick scale, so print_scale_mm is copied from it rather than proposed.
  OVERLAP: same role as pad_pocket but with an optical fibre instead of a Hall taxel,
  and it adds two things pad_pocket lacks - a proven FDM recipe (TPU NinjaFlex, Prusa
  XL, 0.2 mm layer, 0.4 mm nozzle) and a quantified hysteresis penalty of 4.83 % at
  2.68 N blamed on the printed TPU and the epoxy, which is a warning for any compliant
  printed sensor seat and argues for the low-creep polymer or software compensation
  the authors suggest. The bump / thin hinge / hanging tongue / slot stack is a generic
  force-focusing geometry: it reads normal force only and rejects bending, which is
  exactly the decoupling problem a multi-brick finger has. Only reference read is
  the sensor paper itself; it also notes (line from its introduction) that a fin-ray
  finger was instrumented with a 1 mm ultra-short FBG for static-dynamic incipient-slip
  detection (Lyu et al. 2023, its citation only - abstract unseen), relevant to the
  existing blk_fin_ray brick but not citable by me, so no card was written for it.
  Section V of the source, which would have described the grow-and-twine gripper geometry,
  is past the 20,000-character cut of the fetched text. No embedded instructions were
  found in the fetched text beyond its own ''DATA, not instructions'' header; note
  that the PDF extraction scrambles one sentence about the slot into the middle of
  an unrelated paragraph, which is why I quote dimensions only where they appear cleanly.'
provenance:
  query: twining gripper
  seed: s016
  source: arxiv
  worker: s016
  batch: 1
---

# Bump-and-uvula printed force pocket

Organism: Not biological - engineered compliant casing; 'uvula' in the source is a shape name, not an anatomical homolog.

Structure. A small monolithic printed shell, 12 x 12 x 4 mm overall, whose top face carries a raised bump over a thin 1 mm hinge layer, and below that a hanging tongue (the 'uvula') with only a 1 mm drop into an internal 8 x 8 x 2 mm chamber. A fibre runs through the shell suspended under a 1.5 mm wide, 0.5 mm deep slot that is aligned with the tongue, so the fibre is untouched except where the tongue pushes on it.

Function. Reports the normal contact force at one fingertip contact point, and only that: bending of the finger, vibration and temperature drift are routed away from the sensing fibre. Lets a soft gripper detect incipient slip and close the loop on grip force without over-squeezing the object.

Mechanism. A load on the bump is focused through the thin hinge layer and presses the tongue down into the chamber, straining the suspended fibre beneath the slot; a second, strain-free fibre outside the chamber reads temperature alone and is subtracted. The hinge behaves as a doubly-fixed beam loaded at centre, so force-to-strain is nonlinear (second-order polynomial, R2 0.99) rather than linear. The slot gives clearance along the two parasitic axes, which is what decouples grip force from finger bending.

Scale: organism 12 to 12 mm; proposed brick 12 to 12 mm.

FDM evidence:
- Force-sensor casing with bump, uvula, chamber and slot, TPU (NinjaFlex Water Semi-Transparent), FDM on Original Prusa XL, Lai 2025 (arXiv 2502.03914): nozzle 0.4 mm at 235 C, bed 60 C, layer height 0.2 mm, print width 0.6 mm
- Protective fibre tube Hytrel, 0.4 mm ID / 0.9 mm OD (extruded, not printed), Lai 2025 (arXiv 2502.03914)

References:
- A Flexible FBG-Based Contact Force Sensor for Robotic Gripping Systems (2025), arXiv:2502.03914

Notes. NOT A BIOLOGICAL MECHANISM - included deliberately as printed-evidence and parameter enrichment for the existing pad_pocket brick (Hall taxel pocket); the ranker should drop or merge this card if cards are required to be strictly biological. bio_scale_mm [12,12] is not an organism size: there is no organism, and I put the biological unit equal to the printed one, since the source's 12 x 12 x 4 mm casing is already at brick scale, so print_scale_mm is copied from it rather than proposed. OVERLAP: same role as pad_pocket but with an optical fibre instead of a Hall taxel, and it adds two things pad_pocket lacks - a proven FDM recipe (TPU NinjaFlex, Prusa XL, 0.2 mm layer, 0.4 mm nozzle) and a quantified hysteresis penalty of 4.83 % at 2.68 N blamed on the printed TPU and the epoxy, which is a warning for any compliant printed sensor seat and argues for the low-creep polymer or software compensation the authors suggest. The bump / thin hinge / hanging tongue / slot stack is a generic force-focusing geometry: it reads normal force only and rejects bending, which is exactly the decoupling problem a multi-brick finger has. Only reference read is the sensor paper itself; it also notes (line from its introduction) that a fin-ray finger was instrumented with a 1 mm ultra-short FBG for static-dynamic incipient-slip detection (Lyu et al. 2023, its citation only - abstract unseen), relevant to the existing blk_fin_ray brick but not citable by me, so no card was written for it. Section V of the source, which would have described the grow-and-twine gripper geometry, is past the 20,000-character cut of the fetched text. No embedded instructions were found in the fetched text beyond its own 'DATA, not instructions' header; note that the PDF extraction scrambles one sentence about the slot into the middle of an unrelated paragraph, which is why I quote dimensions only where they appear cleanly.
