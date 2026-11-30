---
id: blk_bistable_waterbomb_stiffness_locking
name: Bistable waterbomb stiffness-locking stack
organism: none; three stacked Waterbomb bistable units forming a soft robotic arm
  segment
structure: Tri-WOB, three Waterbomb-origami-based units that can each be latched in
  one of two stable geometries, stacked into a modular arm so the stack is addressed
  as discrete stiffness levels rather than as a continuum. Hybrid states are possible,
  with some units stiff while others stay compliant.
function: 'For the device: a soft arm that holds a pushed-out pose against a surface
  without power, the fully stiff configuration carrying loads an order of magnitude
  greater than the compliant state, with better positioning accuracy and repeatability.
  Hybrid states keep load-bearing during controlled directional bending.'
mechanism: Each unit stores strain energy in its creases and snaps through to a second
  stable geometry whose facets are load-bearing along the arm axis; the stack stiffness
  is the sum of the latched states, so a discrete snap reconfiguration replaces a
  powered or pressurised stiffener entirely. Because bistability holds the state,
  stiffness programming costs no energy between switches.
bio_scale_mm:
- 40.0
- 100.0
print_scale_mm:
- 40.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: wob_units
  min: 3
  max: 3
  unit: '-'
  note: three Waterbomb-based units per Tri-WOB element
- name: stack_elements
  min: 1
  max: 6
  unit: '-'
  note: modular arm built by stacking elements; count proposed
- name: load_ratio_stiff_to_compliant
  min: 10
  max: 10
  unit: '-'
  note: an order of magnitude more load in the fully stiff configuration
- name: module_h_mm
  min: 20
  max: 50
  unit: mm
  note: proposed per-unit height for a printed wrist segment
- name: crease_t_mm
  min: 0.8
  max: 2.0
  unit: mm
  note: printed hinge that must survive repeated snap-through, proposed
- name: switch_stroke_mm
  min: 5
  max: 20
  unit: mm
  note: facets must travel through the snap peak; proposed
references:
- doi: 10.1002/advs.76898
  arxiv: null
  title: 'Tri-WOB: A Bistability-Driven Variable Stiffness Origami Structure for Soft
    Robotic Arms'
  year: 2026
  resolved: true
- doi: 10.1063/5.0181085
  arxiv: null
  title: Graded in-plane Miura origami as crawling robots and grippers
  year: 2024
  resolved: true
- doi: 10.1002/adfm.202201891
  arxiv: null
  title: 'Inflatable Origami: Multimodal Deformation via Multistability'
  year: 2022
  resolved: true
tags:
- stiffen
- lock
- reach
- wipe
- scrape
confidence: 0.5
status: verified
restricted: false
notes: 'Abstract only, no text_file: no fabrication route, material, snap force or
  snap time could be read, so both evidence lists are empty rather than guessed, and
  the input that switches the units is not stated (hence passive plus other). Reported
  numbers: three-unit stack, loads an order of magnitude greater in the stiff configuration,
  energy-free stiffness reconfiguration. Value for the library: the wrist-side brick
  for holding a scraping or wiping pose against a curved surface with no power and
  no pressure line. Overlap: competes directly with wrist_buckle_ring (buckling honeycomb
  bimodal-stiffness wrist, TPU 95A, 8-12 modules, 0.8-1.6 mm beams, 52-63 mm outer
  diameter) - this is crease-snap rather than post-buckling and needs no sustained
  load; also relates to wrist_waterbomb and to jamming_string for powered stiffening.
  Melancon 2022 shows the general recipe for setting distinct snap thresholds by module
  geometry, and Fang 2024 (graded in-plane Miura arch driven by a one-way SMA spring,
  gripper lifting 518.5 g at over 4.5 times self-weight, crawling at 2.72 mm/s, arches
  made of silicone rubber, no FDM build stated) is a printed curved-strip snap analogue
  held here as a reference rather than carded.'
provenance:
  query: bistable origami gripper printed
  seed: s018
  source: openalex
  worker: s018
  batch: 4
---

# Bistable waterbomb stiffness-locking stack

Organism: none; three stacked Waterbomb bistable units forming a soft robotic arm segment.

Structure. Tri-WOB, three Waterbomb-origami-based units that can each be latched in one of two stable geometries, stacked into a modular arm so the stack is addressed as discrete stiffness levels rather than as a continuum. Hybrid states are possible, with some units stiff while others stay compliant.

Function. For the device: a soft arm that holds a pushed-out pose against a surface without power, the fully stiff configuration carrying loads an order of magnitude greater than the compliant state, with better positioning accuracy and repeatability. Hybrid states keep load-bearing during controlled directional bending.

Mechanism. Each unit stores strain energy in its creases and snaps through to a second stable geometry whose facets are load-bearing along the arm axis; the stack stiffness is the sum of the latched states, so a discrete snap reconfiguration replaces a powered or pressurised stiffener entirely. Because bistability holds the state, stiffness programming costs no energy between switches.

Scale: organism 40 to 100 mm; proposed brick 40 to 100 mm.

References:
- Tri-WOB: A Bistability-Driven Variable Stiffness Origami Structure for Soft Robotic Arms (2026), doi:10.1002/advs.76898
- Graded in-plane Miura origami as crawling robots and grippers (2024), doi:10.1063/5.0181085
- Inflatable Origami: Multimodal Deformation via Multistability (2022), doi:10.1002/adfm.202201891

Notes. Abstract only, no text_file: no fabrication route, material, snap force or snap time could be read, so both evidence lists are empty rather than guessed, and the input that switches the units is not stated (hence passive plus other). Reported numbers: three-unit stack, loads an order of magnitude greater in the stiff configuration, energy-free stiffness reconfiguration. Value for the library: the wrist-side brick for holding a scraping or wiping pose against a curved surface with no power and no pressure line. Overlap: competes directly with wrist_buckle_ring (buckling honeycomb bimodal-stiffness wrist, TPU 95A, 8-12 modules, 0.8-1.6 mm beams, 52-63 mm outer diameter) - this is crease-snap rather than post-buckling and needs no sustained load; also relates to wrist_waterbomb and to jamming_string for powered stiffening. Melancon 2022 shows the general recipe for setting distinct snap thresholds by module geometry, and Fang 2024 (graded in-plane Miura arch driven by a one-way SMA spring, gripper lifting 518.5 g at over 4.5 times self-weight, crawling at 2.72 mm/s, arches made of silicone rubber, no FDM build stated) is a printed curved-strip snap analogue held here as a reference rather than carded.
