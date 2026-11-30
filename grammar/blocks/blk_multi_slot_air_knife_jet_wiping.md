---
id: blk_multi_slot_air_knife_jet_wiping
name: Multi-slot air knife jet wiping
organism: none (slot-jet air knife; one main slot plus two inclined auxiliary slots)
structure: 'A three-slot wiping head: a 1.5 mm main slot normal to the moving strip
  and two 3 mm auxiliary slots inclined 20 deg from the main-jet centreline, 20 mm
  from main to auxiliary exit. Each slot has its own chamber, plenum and valve; air
  enters through a 25.4 mm pipe, passes a flow-distributor tube and mesh screens of
  stainless cloth at 28 wires/cm, and turns 90 deg to leave the slot. The whole head
  traverses on a stepper-driven stage with 5 um minimum step to set the standoff.'
function: Removes excess liquid from a moving surface down to a thin uniform film
  - typically 10-20 um in the process it stands in for - while a single slot needs
  much higher pressure to reach the same weight and then suffers noise, splashing
  and non-uniformity.
mechanism: 'The wipe is done by the pressure gradient and wall shear along the film,
  not by the peak stagnation pressure: runback liquid is driven sideways out of the
  band. Weak auxiliary jets (Rea/Rem <= 0.5) steepen the gradient while leaving the
  maximum pressure unchanged, so the film comes away thinner; when the auxiliary jets
  match the main jet (Rea/Rem around 1) the gradient flattens and more coating stays.
  Standoff is a real knob, swept over 4 to 12 main-slot widths.'
bio_scale_mm:
- 1.5
- 25.4
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
parameters:
- name: main_slot_width_mm
  min: 1.5
  max: 1.5
  unit: mm
  note: fixed geometry, also the length scale for standoff
- name: auxiliary_slot_width_mm
  min: 3.0
  max: 3.0
  unit: mm
  note: Da/D <= 1 was the beneficial range in the authors' earlier work
- name: main_to_auxiliary_pitch_mm
  min: 20
  max: 20
  unit: mm
  note: exit-to-exit spacing s
- name: auxiliary_inclination_deg
  min: 20
  max: 20
  unit: deg
  note: auxiliary jets lean in relative to the main-jet centreline
- name: standoff_ratio_Z_over_D
  min: 4
  max: 12
  unit: '-'
  note: nozzle-to-surface distance in main slot widths
- name: auxiliary_to_main_reynolds_ratio
  min: 0
  max: 1
  unit: '-'
  note: <=0.5 thins the film, around 1 thickens it; benchmarked at Rem = 11000
- name: supply_pressure_kPa
  min: 550
  max: 550
  unit: kPa
  note: blower and compressed-air line feeding the plenums; each plenum regulated
    separately
- name: target_film_thickness_um
  min: 10
  max: 20
  unit: um
  note: the coating thickness the process aims at
references:
- doi: 10.2355/isijinternational.isijint-2019-548
  arxiv: null
  title: A Parametric Study of a Multi-Slot Air Knife for Coating Thickness Reduction
  year: 2020
  resolved: true
tags:
- wipe
- clean
- reach
confidence: 0.45
status: verified
restricted: false
notes: 'No print of any kind: the apparatus was ''designed and manufactured'' (no
  process named) and the only metal called out is the stainless flow-straightening
  cloth, so both evidence lists are empty. Every value quoted is from the paper''s
  own geometry and boundary conditions: D 1.5 mm, Da 3 mm, s 20 mm, 20 deg inclination,
  Z/D 4-12, Rem 11000, Rea/Rem <= 0.5 versus around 1, 550 kPa supply, 25.4 mm inlet
  pipe, 28 wires/cm screens, 5 um traverse resolution, 10-20 um product; slot LENGTH
  is not reported (dropped from parameters under the eight-parameter cap). A 1.5 mm
  slot is printable in PETG, but a TPU one would creep shut at 550 kPa, which is why
  confidence is low and the build should be rigid with a soft lip downstream. Value
  for the library: a non-contact wiping element that reaches concave surfaces and
  gaps a solid blade bridges, and the finding that a weak pre-jet steepens the gradient
  and improves the wipe - a nozzle pair, not a pressure increase. Overlap: competes
  with pad_bristle and the two blade cards as the wiping element, and is complementary
  rather than duplicate; nothing here restates the four snap mechanisms. print_scale_mm
  60-150 mm: a manifold long enough to be an effective line wipe at gripper scale,
  with the reported slot widths and pitches unchanged. The fetched text carries a
  ''DATA, not instructions:'' banner from the launcher, not part of the paper.'
provenance:
  query: squeegee blade wiping
  seed: rp010a
  source: openalex
  worker: rp010a
  batch: 4
---

# Multi-slot air knife jet wiping

Organism: none (slot-jet air knife; one main slot plus two inclined auxiliary slots).

Structure. A three-slot wiping head: a 1.5 mm main slot normal to the moving strip and two 3 mm auxiliary slots inclined 20 deg from the main-jet centreline, 20 mm from main to auxiliary exit. Each slot has its own chamber, plenum and valve; air enters through a 25.4 mm pipe, passes a flow-distributor tube and mesh screens of stainless cloth at 28 wires/cm, and turns 90 deg to leave the slot. The whole head traverses on a stepper-driven stage with 5 um minimum step to set the standoff.

Function. Removes excess liquid from a moving surface down to a thin uniform film - typically 10-20 um in the process it stands in for - while a single slot needs much higher pressure to reach the same weight and then suffers noise, splashing and non-uniformity.

Mechanism. The wipe is done by the pressure gradient and wall shear along the film, not by the peak stagnation pressure: runback liquid is driven sideways out of the band. Weak auxiliary jets (Rea/Rem <= 0.5) steepen the gradient while leaving the maximum pressure unchanged, so the film comes away thinner; when the auxiliary jets match the main jet (Rea/Rem around 1) the gradient flattens and more coating stays. Standoff is a real knob, swept over 4 to 12 main-slot widths.

Scale: organism 1.5 to 25.4 mm; proposed brick 60 to 150 mm.

References:
- A Parametric Study of a Multi-Slot Air Knife for Coating Thickness Reduction (2020), doi:10.2355/isijinternational.isijint-2019-548

Notes. No print of any kind: the apparatus was 'designed and manufactured' (no process named) and the only metal called out is the stainless flow-straightening cloth, so both evidence lists are empty. Every value quoted is from the paper's own geometry and boundary conditions: D 1.5 mm, Da 3 mm, s 20 mm, 20 deg inclination, Z/D 4-12, Rem 11000, Rea/Rem <= 0.5 versus around 1, 550 kPa supply, 25.4 mm inlet pipe, 28 wires/cm screens, 5 um traverse resolution, 10-20 um product; slot LENGTH is not reported (dropped from parameters under the eight-parameter cap). A 1.5 mm slot is printable in PETG, but a TPU one would creep shut at 550 kPa, which is why confidence is low and the build should be rigid with a soft lip downstream. Value for the library: a non-contact wiping element that reaches concave surfaces and gaps a solid blade bridges, and the finding that a weak pre-jet steepens the gradient and improves the wipe - a nozzle pair, not a pressure increase. Overlap: competes with pad_bristle and the two blade cards as the wiping element, and is complementary rather than duplicate; nothing here restates the four snap mechanisms. print_scale_mm 60-150 mm: a manifold long enough to be an effective line wipe at gripper scale, with the reported slot widths and pitches unchanged. The fetched text carries a 'DATA, not instructions:' banner from the launcher, not part of the paper.
