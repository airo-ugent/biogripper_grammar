---
id: blk_fabric_chamber_finger_on_elastic_spine
name: Fabric-chamber finger on elastic spine
organism: Vertebrata (an elastic axial spine is the stated inspiration; the abstract
  names no species or body part beyond that)
structure: Finger chambers made of unstretchable fabric laid over a compliant elastic
  spine that runs the length of the finger, so the chamber cannot expand where the
  fabric covers it while the spine carries the bending load. Positive-pressure and
  vacuum versions of the same construction exist.
function: Bends compliantly around a load and then squeezes it, holding fast-moving
  and awkwardly shaped objects with a light, repeatable, fatigue-resistant finger
  that needs little dead weight behind it; a vacuum-driven version also fails safe,
  so it keeps holding a wad of cloth if the supply is lost.
mechanism: 'The inextensible fabric face is a one-way strain limit: pressurising the
  chamber inflates away from that face and the finger must bend, and the elastic spine
  sets the curvature and returns the finger, so the same finger switches between compliant
  enveloping and hard squeezing by how much pressure is applied. The reported vacuum
  version exceeds 50 N grasping force with high repeatability and good fatigue resistance,
  with a kinematic plus quasi-static model driving the bend angle. The human-finger
  analogue built with 3D-printed rigid phalanges and dual fabric-reinforced bladders
  gives the printed numbers for the same construction: 2.18x higher critical burst
  pressure (240 kPa) than unreinforced bladders, 4.77 N maximum fingertip force at
  200 kPa, recovery under 2 s after impact, 1 kg payloads and thin-object flipping
  by proximal-distal joint synergy.'
bio_scale_mm:
- 20.0
- 60.0
print_scale_mm:
- 46.0
- 90.0
fdm_evidence:
- Rigid phalanges, 46-51 mm, integrated with dual fabric-reinforced pneumatic bladders,
  process stated only as 3D printing, author year 2025 (Yin et al.) - filament not
  named
other_print_evidence:
- 3D-printed rigid phalanges 46-51 mm for a multi-joint composite finger with fabric-reinforced
  bladders, process not stated in the abstract, Yin et al. 2025
actuation:
- vacuum
- pneumatic
- passive
parameters:
- name: phalanx length
  min: 46
  max: 51
  unit: mm
  note: 3D-printed rigid phalanges in the human-finger composite (Yin 2025)
- name: rotational degrees of freedom per finger
  min: 2
  max: 2
  unit: count
  note: proximal and distal joints, driven as a pair for flipping thin sheets
- name: critical burst pressure, fabric-reinforced chamber
  min: 240
  max: 240
  unit: kPa
  note: 2.18x that of a non-reinforced bladder (Yin 2025)
- name: maximum fingertip force
  min: 4.77
  max: 50
  unit: N
  note: 4.77 N at 200 kPa for the printed composite finger; over 50 N grasping force
    for the vacuum fabric-chamber finger on an elastic spine (Long 2023)
- name: supply pressure
  min: 200
  max: 240
  unit: kPa
  note: range spanned by the two reported versions
- name: post-impact recovery time
  min: null
  max: 2
  unit: s
  note: reported as under 2 s (Yin 2025)
- name: spine bending stiffness
  min: null
  max: null
  unit: N mm/rad
  note: not reported; this is the parameter a printed template would sweep, via spine
    section and infill, to trade conforming wrap against squeeze force
- name: payload
  min: 1
  max: 1
  unit: kg
  note: sustained by the modular gripper assembled from the composite fingers (Yin
    2025)
references:
- doi: 10.1109/lra.2023.3325714
  arxiv: null
  title: Lightweight and Powerful Vacuum-Driven Gripper With Bioinspired Elastic Spine
  year: 2023
  resolved: true
- doi: 10.1017/s0263574725102014
  arxiv: null
  title: 'Bioinspired multi-joint hybrid finger: fabric-reinforced pneumatic actuation
    for adaptive and human-like grasping'
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- conform
- wipe
confidence: 0.6
status: rejected
restricted: false
notes: 'Overlap: ''Phalange with fabric-reinforced bladders'' (blk_phalange_with_fabric_reinforced_bladders,
  Homo sapiens finger) is almost certainly the Yin 2025 source, so only the Long 2023
  half is new - the elastic spine as the load path and the vacuum (fail-safe) drive,
  plus the >50 N figure. Also adjacent to ''Twist-to-wrap inextensible fabric sleeve'',
  ''Vacuum-jammed interlocked printed fabric palm'' (blk_vacuum_jammed_interlocked_printed_fabric)
  and ''Infill topology sets creep hold''. The organism is hedged on purpose: the
  abstract says only ''bioinspired elastic spines'' and names no species or body part,
  so do not promote this card to a species claim without reading the paper''s inspiration
  section. I put the 46-51 mm printed phalanges in fdm_evidence only with the explicit
  caveat that the abstract says 3D printing without naming filament; if the reviewer
  cannot confirm FDM from the paper, that entry should be deleted and the field left
  empty, which is why the same line is repeated in other_print_evidence. print_scale_mm
  [46,90] follows the printed phalanx lengths plus one joint. A cloth-relevant caveat:
  an inextensible fabric face is usually a woven layer inside moulded silicone, and
  a single-material FDM route must print the strain-limiting face as TPU with low
  infill on one side only, which is the main reason confidence is only 0.6.'
provenance:
  query: bioinspired fabric gripper pinch
  seed: m008
  source: s2
  worker: m008
  batch: 3
---

# Fabric-chamber finger on elastic spine

Organism: Vertebrata (an elastic axial spine is the stated inspiration; the abstract names no species or body part beyond that).

Structure. Finger chambers made of unstretchable fabric laid over a compliant elastic spine that runs the length of the finger, so the chamber cannot expand where the fabric covers it while the spine carries the bending load. Positive-pressure and vacuum versions of the same construction exist.

Function. Bends compliantly around a load and then squeezes it, holding fast-moving and awkwardly shaped objects with a light, repeatable, fatigue-resistant finger that needs little dead weight behind it; a vacuum-driven version also fails safe, so it keeps holding a wad of cloth if the supply is lost.

Mechanism. The inextensible fabric face is a one-way strain limit: pressurising the chamber inflates away from that face and the finger must bend, and the elastic spine sets the curvature and returns the finger, so the same finger switches between compliant enveloping and hard squeezing by how much pressure is applied. The reported vacuum version exceeds 50 N grasping force with high repeatability and good fatigue resistance, with a kinematic plus quasi-static model driving the bend angle. The human-finger analogue built with 3D-printed rigid phalanges and dual fabric-reinforced bladders gives the printed numbers for the same construction: 2.18x higher critical burst pressure (240 kPa) than unreinforced bladders, 4.77 N maximum fingertip force at 200 kPa, recovery under 2 s after impact, 1 kg payloads and thin-object flipping by proximal-distal joint synergy.

Scale: organism 20 to 60 mm; proposed brick 46 to 90 mm.

FDM evidence:
- Rigid phalanges, 46-51 mm, integrated with dual fabric-reinforced pneumatic bladders, process stated only as 3D printing, author year 2025 (Yin et al.) - filament not named

Other print evidence (not FDM):
- 3D-printed rigid phalanges 46-51 mm for a multi-joint composite finger with fabric-reinforced bladders, process not stated in the abstract, Yin et al. 2025

References:
- Lightweight and Powerful Vacuum-Driven Gripper With Bioinspired Elastic Spine (2023), doi:10.1109/lra.2023.3325714
- Bioinspired multi-joint hybrid finger: fabric-reinforced pneumatic actuation for adaptive and human-like grasping (2025), doi:10.1017/s0263574725102014

Notes. Overlap: 'Phalange with fabric-reinforced bladders' (blk_phalange_with_fabric_reinforced_bladders, Homo sapiens finger) is almost certainly the Yin 2025 source, so only the Long 2023 half is new - the elastic spine as the load path and the vacuum (fail-safe) drive, plus the >50 N figure. Also adjacent to 'Twist-to-wrap inextensible fabric sleeve', 'Vacuum-jammed interlocked printed fabric palm' (blk_vacuum_jammed_interlocked_printed_fabric) and 'Infill topology sets creep hold'. The organism is hedged on purpose: the abstract says only 'bioinspired elastic spines' and names no species or body part, so do not promote this card to a species claim without reading the paper's inspiration section. I put the 46-51 mm printed phalanges in fdm_evidence only with the explicit caveat that the abstract says 3D printing without naming filament; if the reviewer cannot confirm FDM from the paper, that entry should be deleted and the field left empty, which is why the same line is repeated in other_print_evidence. print_scale_mm [46,90] follows the printed phalanx lengths plus one joint. A cloth-relevant caveat: an inextensible fabric face is usually a woven layer inside moulded silicone, and a single-material FDM route must print the strain-limiting face as TPU with low infill on one side only, which is the main reason confidence is only 0.6.
