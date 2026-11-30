---
id: blk_overlapping_helical_fish_scale_lay_up
name: Overlapping helical fish-scale lay-up
organism: Actinopterygii (fish) scale hierarchy, copied into an overlapping helical
  laminate
structure: A shell of overlapping helical arms in two materials, laid up at a linear
  helical angle, with an optional nonlinear gradient of that angle through the wall
  so the lay-up twists progressively rather than repeating one angle.
function: 'It buys damage tolerance instead of peak stiffness: the structure survives
  a notch and keeps carrying load after the peak, which is the failure mode a scraping
  finger shell needs when it digs into an edge.'
mechanism: A crack meeting the overlapping helical arms is deflected along the interfaces
  and the overlapping arms must slide and friction-dissipate before the section separates,
  so catastrophic brittle failure turns into progressive damage with a stable post-peak
  stage. The linear helical angle governs the whole trade-off, and grading it nonlinearly
  moves more of the dissipation into the post-peak stage.
bio_scale_mm:
- 5.0
- 60.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence:
- overlapping helical single-edge notched bending specimens made by multi-material
  3D printing, filament or resin process not stated, Wei et al. 2026
actuation:
- passive
parameters:
- name: linear helical angle
  min: 19
  max: 19
  unit: deg
  note: reported as the best overall performance in their parametric study
- name: helical angle gradient exponent
  min: 1
  max: 1.75
  unit: '-'
  note: e = 1.75 reported as shifting energy dissipation into post-peak deformation
- name: arm overlap length
  min: 1
  max: 5
  unit: mm
  note: proposed; the overlapping fraction of successive arms
- name: arm width
  min: 2
  max: 10
  unit: mm
  note: proposed
- name: plies through wall
  min: 2
  max: 6
  unit: count
  note: proposed
- name: soft interlayer thickness
  min: 0.3
  max: 1.5
  unit: mm
  note: proposed; the TPU layer between stiff arms
references:
- doi: 10.3390/biomimetics11090633
  arxiv: null
  title: Toughening Behavior Investigation of Fish Scale-Inspired Composite Structure
    with Overlapping Helical Architecture
  year: 2026
  resolved: true
tags:
- stiffen
- scrape
- grasp
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Reported gains are 60.4 percent more apparent fracture toughness and 157.5
  percent more energy absorption than the stiff bulk reference, at the cost of lower
  flexural modulus and strength, so it is a trade card, not a stiffness-switch card.
  Overlap: blk_honeycomb_elastomer_interlayer_plate_armour, blk_zero_gap_overlapping_mortise_fingertips
  and blk_burr_hook_interlayer_lock_between_laminae share the interlayer-sliding idea;
  this one adds printed, numeric angle settings. Doubts: ''multi-material 3D printing''
  is stated without naming the process, so it goes in other_print_evidence and not
  in fdm_evidence; a dual-extruder TPU plus PLA or PETG build is my proposal and the
  effect depends on interface quality that a filament print may not reproduce. The
  seed''s other printed fish-scale hit, Energy absorption of composite 3D-printed
  fish scale inspired protective structures (Dura et al. 2024, doi 10.1016/j.compscitech.2024.110725),
  is left unreferenced because the hits file carries an empty abstract for it and
  I read no full text. print_scale_mm chosen as a finger shell (40 to 120 mm), the
  size at which a helical wall of 2 to 6 plies is printable.'
provenance:
  query: fish scale inspired variable stiffness structure printed
  seed: j018
  source: s2
  worker: j018
  batch: 3
---

# Overlapping helical fish-scale lay-up

Organism: Actinopterygii (fish) scale hierarchy, copied into an overlapping helical laminate.

Structure. A shell of overlapping helical arms in two materials, laid up at a linear helical angle, with an optional nonlinear gradient of that angle through the wall so the lay-up twists progressively rather than repeating one angle.

Function. It buys damage tolerance instead of peak stiffness: the structure survives a notch and keeps carrying load after the peak, which is the failure mode a scraping finger shell needs when it digs into an edge.

Mechanism. A crack meeting the overlapping helical arms is deflected along the interfaces and the overlapping arms must slide and friction-dissipate before the section separates, so catastrophic brittle failure turns into progressive damage with a stable post-peak stage. The linear helical angle governs the whole trade-off, and grading it nonlinearly moves more of the dissipation into the post-peak stage.

Scale: organism 5 to 60 mm; proposed brick 40 to 120 mm.

Other print evidence (not FDM):
- overlapping helical single-edge notched bending specimens made by multi-material 3D printing, filament or resin process not stated, Wei et al. 2026

References:
- Toughening Behavior Investigation of Fish Scale-Inspired Composite Structure with Overlapping Helical Architecture (2026), doi:10.3390/biomimetics11090633

Notes. Reported gains are 60.4 percent more apparent fracture toughness and 157.5 percent more energy absorption than the stiff bulk reference, at the cost of lower flexural modulus and strength, so it is a trade card, not a stiffness-switch card. Overlap: blk_honeycomb_elastomer_interlayer_plate_armour, blk_zero_gap_overlapping_mortise_fingertips and blk_burr_hook_interlayer_lock_between_laminae share the interlayer-sliding idea; this one adds printed, numeric angle settings. Doubts: 'multi-material 3D printing' is stated without naming the process, so it goes in other_print_evidence and not in fdm_evidence; a dual-extruder TPU plus PLA or PETG build is my proposal and the effect depends on interface quality that a filament print may not reproduce. The seed's other printed fish-scale hit, Energy absorption of composite 3D-printed fish scale inspired protective structures (Dura et al. 2024, doi 10.1016/j.compscitech.2024.110725), is left unreferenced because the hits file carries an empty abstract for it and I read no full text. print_scale_mm chosen as a finger shell (40 to 120 mm), the size at which a helical wall of 2 to 6 plies is printable.
