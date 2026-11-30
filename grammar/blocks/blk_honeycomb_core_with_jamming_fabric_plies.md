---
id: blk_honeycomb_core_with_jamming_fabric_plies
name: Honeycomb core with jamming fabric plies
organism: Apis mellifera (honeybee comb) as the geometry; Nomex and aluminium trade
  honeycomb in the robot
structure: 'A comb is a sandwich of prismatic cells sharing thin walls: compliant
  when loaded inside the cell plane, stiff across the cell axis. Chung et al.''s finger
  core is a 10 mm thick honeycomb sandwich with a reinforcement layer jammed against
  each in-plane face, wrapped in a 0.3 mm fabric sheet and sealed inside an elastic
  latex or silicone membrane.'
function: In the comb this gives maximum stored volume and bending resistance for
  minimum wax. In the finger the orthotropy lets the wall conform to an object by
  deforming in its soft plane while refusing to stretch out of plane, so contact pressure
  spreads evenly over a curved object without crushing it.
mechanism: Bending a finger means shearing the core in its compliant plane, and whether
  the sandwich behaves as one thick beam or as loose sheets depends on inter-ply sliding.
  Evacuating the bag to about 20 kPa clamps the plies onto the core, which raises
  bending stiffness and surface friction; in air the same stack is floppy and only
  fabric friction resists sliding, which is the dry baseline a vacuum-free brick must
  beat. Nomex deforms under a tip load as low as 0.3 N and returns nonlinearly with
  no permanent set, whereas aluminium barely moves below 0.6 N, then yields past about
  1 N and cannot spring back.
bio_scale_mm:
- 10.0
- 10.0
print_scale_mm:
- 10.0
- 120.0
fdm_evidence:
- Gripper palm, finger base and frame printed in PLA on an Ender-3 filament printer;
  the honeycomb cores themselves were commercial Nomex and aluminium sheet, Chung
  2024
other_print_evidence: []
actuation:
- servo
- vacuum
- passive
parameters:
- name: honeycomb core thickness
  min: 10
  max: 10
  unit: mm
  note: chosen by the authors as the point where deformation still occurs but stiffness
    is sufficient; thinner is flimsy, thicker is too stiff
- name: outer fabric ply thickness
  min: 0.3
  max: 0.32
  unit: mm
  note: 0.3 mm knitted cotton and 0.32 mm fibreglass fabric; the two gave almost identical
    stiffness
- name: stiff reinforcement plate thickness
  min: 0.2
  max: 1.0
  unit: mm
  note: stainless steel at 0.2, 0.5 and 1 mm; +87.5% and +650% force at 3 mm deflection
    for 0.2 and 0.5 mm
- name: vacuum pressure used to clamp the plies
  min: 20
  max: 20
  unit: kPa
  note: the comparator state, not needed in a hook-locked version
- name: cell size / wall thickness of the core
  min: null
  max: null
  unit: mm
  note: not reported; a printed PETG or TPU hexagonal core would set this freely
- name: finger (laminate) length
  min: null
  max: null
  unit: mm
  note: not reported in the accessible text
- name: bending load at first visible deformation
  min: 0.3
  max: 1.0
  unit: N
  note: 0.3 N for Nomex; aluminium needs over 0.6 N unloaded and over 1 N under vacuum
    before deforming, then plastically yields
- name: test tip loads
  min: 10
  max: 100
  unit: g
  note: bending load stack used to compare the with- and without-vacuum states
references:
- doi: 10.3390/act13090359
  arxiv: null
  title: Soft Robotic Honeycomb-Velcro Jamming Gripper Design
  year: 2024
  resolved: true
tags:
- conform
- stiffen
- grasp
- wipe
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: sits with ''Rotational layer jamming printed finger'', ''Cross-layer
  jamming finger body'' and ''Vacuum-jammed interlocked printed fabric palm'' in the
  jamming family, and ''Dog pad honeycomb with papillae cones'' uses honeycomb geometry
  for a contact surface rather than a structural core, so this is a different role
  for the same motif. What it adds for the seed is a measured WITHOUT-vacuum stiffness
  baseline for a layered sandwich, and printed PLA finger hardware. bio_scale_mm carries
  the source''s only stated dimension for the comb-derived core (10 mm thickness);
  no bee-comb size is reported, so the bounds are equal and this is an engineered
  stand-in. print_scale_mm [10, 120] mm: the 10 mm core thickness is the source''s
  own choice, the 120 mm upper length follows an adult finger stack (about 72-91 mm
  of phalanges in Zhao 2026 plus a base), so a printed finger wall of 10 mm core by
  up to 120 mm long. Caveat the authors report: the aluminium core takes permanent
  plastic set past its threshold, so a printed PETG/TPU core is the safer choice for
  repeated conform-and-lock cycles. The finger''s own bending is servo-driven at a
  direct-drive base shaft here, not tendon-driven.'
provenance:
  query: tendon-driven layer jamming finger without vacuum
  seed: r033
  source: s2
  worker: r033
  batch: 2
---

# Honeycomb core with jamming fabric plies

Organism: Apis mellifera (honeybee comb) as the geometry; Nomex and aluminium trade honeycomb in the robot.

Structure. A comb is a sandwich of prismatic cells sharing thin walls: compliant when loaded inside the cell plane, stiff across the cell axis. Chung et al.'s finger core is a 10 mm thick honeycomb sandwich with a reinforcement layer jammed against each in-plane face, wrapped in a 0.3 mm fabric sheet and sealed inside an elastic latex or silicone membrane.

Function. In the comb this gives maximum stored volume and bending resistance for minimum wax. In the finger the orthotropy lets the wall conform to an object by deforming in its soft plane while refusing to stretch out of plane, so contact pressure spreads evenly over a curved object without crushing it.

Mechanism. Bending a finger means shearing the core in its compliant plane, and whether the sandwich behaves as one thick beam or as loose sheets depends on inter-ply sliding. Evacuating the bag to about 20 kPa clamps the plies onto the core, which raises bending stiffness and surface friction; in air the same stack is floppy and only fabric friction resists sliding, which is the dry baseline a vacuum-free brick must beat. Nomex deforms under a tip load as low as 0.3 N and returns nonlinearly with no permanent set, whereas aluminium barely moves below 0.6 N, then yields past about 1 N and cannot spring back.

Scale: organism 10 to 10 mm; proposed brick 10 to 120 mm.

FDM evidence:
- Gripper palm, finger base and frame printed in PLA on an Ender-3 filament printer; the honeycomb cores themselves were commercial Nomex and aluminium sheet, Chung 2024

References:
- Soft Robotic Honeycomb-Velcro Jamming Gripper Design (2024), doi:10.3390/act13090359

Notes. Overlap: sits with 'Rotational layer jamming printed finger', 'Cross-layer jamming finger body' and 'Vacuum-jammed interlocked printed fabric palm' in the jamming family, and 'Dog pad honeycomb with papillae cones' uses honeycomb geometry for a contact surface rather than a structural core, so this is a different role for the same motif. What it adds for the seed is a measured WITHOUT-vacuum stiffness baseline for a layered sandwich, and printed PLA finger hardware. bio_scale_mm carries the source's only stated dimension for the comb-derived core (10 mm thickness); no bee-comb size is reported, so the bounds are equal and this is an engineered stand-in. print_scale_mm [10, 120] mm: the 10 mm core thickness is the source's own choice, the 120 mm upper length follows an adult finger stack (about 72-91 mm of phalanges in Zhao 2026 plus a base), so a printed finger wall of 10 mm core by up to 120 mm long. Caveat the authors report: the aluminium core takes permanent plastic set past its threshold, so a printed PETG/TPU core is the safer choice for repeated conform-and-lock cycles. The finger's own bending is servo-driven at a direct-drive base shaft here, not tendon-driven.
