---
id: blk_bistable_tpu_cells_with_printed
name: Bistable TPU cells with printed capacitive state sensing
organism: None (multistable metamaterial unit cells; no organism in the source)
structure: A periodic strip of four bistable unit cells, each printed with an integrated
  soft capacitive sensor inside the same soft TPU body, so structure and sensing are
  one monolithic print.
function: It reports which stable state each cell is in without cameras or external
  encoders by reading capacitance, giving proprioceptive feedback on the state of
  a multistable structure.
mechanism: Each cell snaps between two equilibria and the snap is a large, localised,
  nonlinear deformation; the embedded capacitive electrode pair deforms with the wall,
  so its capacitance jumps at the transition and the state can be read electrically.
  Because the sensing layer is printed in the same soft material, it survives repeated
  switching instead of debonding.
bio_scale_mm:
- 40.0
- 90.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Metastructure of 4 bistable unit cells with one integrated capacitive sensor each,
  soft TPU, 3D printed (process not stated in the abstract), de Souza Oliveira et
  al. 2025
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: bistable cells per strip
  min: 4
  max: 4
  unit: count
  note: the printed periodic arrangement in the source
- name: number of stable states per cell
  min: 2
  max: 2
  unit: count
  note: each cell is bistable; the array therefore has several combined states
- name: dielectric and electrode layer thickness
  min: null
  max: null
  unit: mm
  note: not in the abstract; the parameter to sweep when sizing a printed sensing
    wall against snap strain
- name: capacitance change per transition
  min: null
  max: null
  unit: pF
  note: reported only qualitatively as a link between capacitance variation and state
    change
- name: material grade
  min: null
  max: null
  unit: shore hardness
  note: soft TPU for both metastructure and sensors; grade not stated in the abstract
- name: switching strain of the cell
  min: null
  max: null
  unit: percent
  note: the sensor must read the nonlinear deformation, so this sets electrode placement
references:
- doi: null
  arxiv: '2503.23389'
  title: Proprioceptive multistable mechanical metamaterial via soft capacitive sensors
  year: 2025
  resolved: true
tags:
- lock
- stiffen
- conform
confidence: 0.55
status: verified
restricted: false
notes: 'Support card for every bistable brick in this seed: a tendon- or jaw-triggered
  stiffness switch is uncontrolled unless it can tell engaged from free, and this
  is the state-readout half. Overlaps blk_embedded_capacitive_snap_through_state and
  blk_capacitive_electrodes_behind_a_tpu_wall in the library; the addition is an all-TPU
  monolithic print where the sensor is integrated in each unit cell rather than a
  separate electrode backing a wall, plus evidence that capacitance tracks the transition
  in a periodic 4-cell array. bio_scale_mm mirrors print_scale_mm: no organism. Abstract-only
  (no full text in this batch), so no dimensions, no signal magnitudes, and the print
  process is unstated despite TPU being an FDM staple - that is why nothing went into
  fdm_evidence. A first version would be one sensor per latch, not per cell. No embedded
  instructions.'
provenance:
  query: printed bistable mechanism
  seed: j007
  source: arxiv
  worker: j007
  batch: 3
---

# Bistable TPU cells with printed capacitive state sensing

Organism: None (multistable metamaterial unit cells; no organism in the source).

Structure. A periodic strip of four bistable unit cells, each printed with an integrated soft capacitive sensor inside the same soft TPU body, so structure and sensing are one monolithic print.

Function. It reports which stable state each cell is in without cameras or external encoders by reading capacitance, giving proprioceptive feedback on the state of a multistable structure.

Mechanism. Each cell snaps between two equilibria and the snap is a large, localised, nonlinear deformation; the embedded capacitive electrode pair deforms with the wall, so its capacitance jumps at the transition and the state can be read electrically. Because the sensing layer is printed in the same soft material, it survives repeated switching instead of debonding.

Scale: organism 40 to 90 mm; proposed brick 40 to 90 mm.

Other print evidence (not FDM):
- Metastructure of 4 bistable unit cells with one integrated capacitive sensor each, soft TPU, 3D printed (process not stated in the abstract), de Souza Oliveira et al. 2025

References:
- Proprioceptive multistable mechanical metamaterial via soft capacitive sensors (2025), arXiv:2503.23389

Notes. Support card for every bistable brick in this seed: a tendon- or jaw-triggered stiffness switch is uncontrolled unless it can tell engaged from free, and this is the state-readout half. Overlaps blk_embedded_capacitive_snap_through_state and blk_capacitive_electrodes_behind_a_tpu_wall in the library; the addition is an all-TPU monolithic print where the sensor is integrated in each unit cell rather than a separate electrode backing a wall, plus evidence that capacitance tracks the transition in a periodic 4-cell array. bio_scale_mm mirrors print_scale_mm: no organism. Abstract-only (no full text in this batch), so no dimensions, no signal magnitudes, and the print process is unstated despite TPU being an FDM staple - that is why nothing went into fdm_evidence. A first version would be one sensor per latch, not per cell. No embedded instructions.
