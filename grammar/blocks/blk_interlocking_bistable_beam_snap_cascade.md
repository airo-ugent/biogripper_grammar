---
id: blk_interlocking_bistable_beam_snap_cascade
name: Interlocking bistable beam snap cascade
organism: none (multistable metamaterial column of series-connected bistable beam
  unit cells, with interlocking features between cells)
structure: A unit cell of curved beams that snap through under compression, stacked
  in series so the column is a chain of identical or gradient-tuned snap elements.
  The improved variant adds an interlocking feature between neighbouring cells that
  engages once a cell has inverted.
function: The column collapses cell by cell at a nearly flat load, absorbing impact
  without rebounding, and can be reset in tension. For a gripper this is a finger
  or wrist segment that yields progressively when a jaw over-closes on a fragile object
  and then holds the crushed stroke instead of springing back.
mechanism: Each cell stores bending energy until its beams snap through to an inverted
  shape at a plateau load, and series connection multiplies those plateaus into a
  stepped, programmable curve. The interlock raises absorbed energy by 44.8 percent
  over the same bistable cell without interlocking while keeping the bistable character,
  because neighbours then share load after the snap instead of sliding apart. A unit-cell
  theory plus quasi-static compression and tension tests and FEM show strength and
  energy absorption tunable over a wide range at almost unchanged mass, so the tuning
  is geometric rather than additive.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence:
- bistable unit cells and multistable metamaterial specimens, fused deposition modeling,
  filament not named, Fan 2020
other_print_evidence:
- beam-unit and interlocking multistable specimens prepared by 3D printing technology,
  process and material not stated, Xu 2026
actuation:
- host_jaw
- passive
parameters:
- name: energy_absorption_gain_pct
  min: 44.8
  max: 44.8
  unit: '%'
  note: interlocking bistable unit versus the same unit without interlocking, quasi-static
    compression (Xu 2026)
- name: loading_modes
  min: null
  max: null
  unit: '-'
  note: quasi-static compression AND tension both tested on the FDM cells (Fan 2020),
    so the stack can be reset in tension by a tendon release
- name: mass_penalty_pct
  min: 0
  max: 5
  unit: '%'
  note: Fan 2020 reports tuning with little change in total mass; no number is given,
    so this band is my reading of little and should be treated as soft, not measured
- name: serial_cells
  min: 2
  max: 8
  unit: count
  note: series connection of bistable units builds the multistable stack; neither
    abstract states how many cells
- name: gradient_design
  min: null
  max: null
  unit: '-'
  note: a gradient of cell strengths programmes the snapping sequence and the energy-absorption
    levels (Xu 2026)
- name: rebound
  min: 0
  max: 0
  unit: '-'
  note: claimed impact-no-rebound plus reusability, which is exactly what a crush-protective
    fingertip wants
- name: cell_size_mm
  min: null
  max: null
  unit: mm
  note: no absolute cell dimension in either abstract; measure off a print before
    templating
- name: wall_thickness_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: my proposal from the library's existing FDM wall range and the FFF cellular-lattice
    review, not a value from these sources
references:
- doi: 10.1080/15376494.2020.1834653
  arxiv: null
  title: Multistable mechanical metamaterials with highly tunable strength and energy
    absorption performance
  year: 2020
  resolved: true
- doi: 10.1088/1742-6596/3270/1/012011
  arxiv: null
  title: Structural design and energy absorption characteristics of novel multistable
    mechanical metamaterials
  year: 2026
  resolved: true
- doi: 10.1080/17452759.2023.2224300
  arxiv: null
  title: 'Fused Filament Fabrication of cellular, lattice and porous mechanical metamaterials:
    a review'
  year: 2023
  resolved: true
- doi: 10.1063/5.0346520
  arxiv: null
  title: Mechanical metamaterials
  year: 2026
  resolved: true
tags:
- stiffen
- lock
- conform
- grasp
confidence: 0.7
status: rejected
restricted: false
notes: 'The only quantitative value in the accessible text is 44.8 percent higher
  energy absorption for the interlocking design (Xu 2026). Fan 2020 states FDM fabrication,
  quasi-static compression and tension and a unit-cell theory but gives no numbers
  in its abstract, so no snap force, no plateau load. Fan''s abstract names fused
  deposition modeling without a filament, so per the batch rule the fdm_evidence entry
  names the process and flags the missing filament. The 2023 FFF review is cited only
  as printability context for thin-walled cellular FDM lattices; it is not a mechanism
  source. The 2026 editorial is cited because it flags bistable lattices with negative
  stiffness under multi-modal loading and hierarchically porous lattices made by foaming
  fused deposition modeling, the latter touching the foamed-FDM pad rows already under
  pad_plain. bio_scale_mm [0, 0] means no functional-unit size is reported; print_scale_mm
  [40, 80] is a finger-segment column of 4-8 cells at about 10 mm each, the range
  where FDM beam buckling is reliable. OVERLAP: restates none of the four excluded
  snap mechanisms; nearest neighbours are wrist_waterbomb (constant-force post-buckling
  panel, also a plateau absorber) and intervertebral (geometric interlock limiting
  rebound), and this card''s distinct contribution is the measured 44.8 percent interlock
  gain plus the tension-reset result.'
provenance:
  query: multistable mechanical metamaterial fused deposition modeling
  seed: s013
  source: openalex
  worker: s013
  batch: 4
---

# Interlocking bistable beam snap cascade

Organism: none (multistable metamaterial column of series-connected bistable beam unit cells, with interlocking features between cells).

Structure. A unit cell of curved beams that snap through under compression, stacked in series so the column is a chain of identical or gradient-tuned snap elements. The improved variant adds an interlocking feature between neighbouring cells that engages once a cell has inverted.

Function. The column collapses cell by cell at a nearly flat load, absorbing impact without rebounding, and can be reset in tension. For a gripper this is a finger or wrist segment that yields progressively when a jaw over-closes on a fragile object and then holds the crushed stroke instead of springing back.

Mechanism. Each cell stores bending energy until its beams snap through to an inverted shape at a plateau load, and series connection multiplies those plateaus into a stepped, programmable curve. The interlock raises absorbed energy by 44.8 percent over the same bistable cell without interlocking while keeping the bistable character, because neighbours then share load after the snap instead of sliding apart. A unit-cell theory plus quasi-static compression and tension tests and FEM show strength and energy absorption tunable over a wide range at almost unchanged mass, so the tuning is geometric rather than additive.

Scale: organism 0 to 0 mm; proposed brick 40 to 80 mm.

FDM evidence:
- bistable unit cells and multistable metamaterial specimens, fused deposition modeling, filament not named, Fan 2020

Other print evidence (not FDM):
- beam-unit and interlocking multistable specimens prepared by 3D printing technology, process and material not stated, Xu 2026

References:
- Multistable mechanical metamaterials with highly tunable strength and energy absorption performance (2020), doi:10.1080/15376494.2020.1834653
- Structural design and energy absorption characteristics of novel multistable mechanical metamaterials (2026), doi:10.1088/1742-6596/3270/1/012011
- Fused Filament Fabrication of cellular, lattice and porous mechanical metamaterials: a review (2023), doi:10.1080/17452759.2023.2224300
- Mechanical metamaterials (2026), doi:10.1063/5.0346520

Notes. The only quantitative value in the accessible text is 44.8 percent higher energy absorption for the interlocking design (Xu 2026). Fan 2020 states FDM fabrication, quasi-static compression and tension and a unit-cell theory but gives no numbers in its abstract, so no snap force, no plateau load. Fan's abstract names fused deposition modeling without a filament, so per the batch rule the fdm_evidence entry names the process and flags the missing filament. The 2023 FFF review is cited only as printability context for thin-walled cellular FDM lattices; it is not a mechanism source. The 2026 editorial is cited because it flags bistable lattices with negative stiffness under multi-modal loading and hierarchically porous lattices made by foaming fused deposition modeling, the latter touching the foamed-FDM pad rows already under pad_plain. bio_scale_mm [0, 0] means no functional-unit size is reported; print_scale_mm [40, 80] is a finger-segment column of 4-8 cells at about 10 mm each, the range where FDM beam buckling is reliable. OVERLAP: restates none of the four excluded snap mechanisms; nearest neighbours are wrist_waterbomb (constant-force post-buckling panel, also a plateau absorber) and intervertebral (geometric interlock limiting rebound), and this card's distinct contribution is the measured 44.8 percent interlock gain plus the tension-reset result.
