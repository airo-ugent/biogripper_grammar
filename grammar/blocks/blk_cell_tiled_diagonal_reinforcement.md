---
id: blk_cell_tiled_diagonal_reinforcement
name: Cell-tiled diagonal-reinforcement directional compliance
organism: None reported (compliant-mechanism metamaterial; digitised cell tiling)
structure: A design domain subdivided into square and parallelogram unit cells; each
  cell is left bare or braced with one forward diagonal, one backward diagonal, or
  both, giving twelve selectable subtypes. Double-diagonal cells form the rigid axle,
  latch and boundaries, while the rest of the domain is filled with the compliant
  subtypes. Demonstrated on a door latch and on a soft gripper.
function: 'No organism in the source. It converts one input into a chosen output motion
  without assembly or joints: torque on the printed axle produces horizontal travel
  of the latch, uniform compression produces a chosen jaw compliance in the gripper.'
mechanism: A diagonal brace turns a cell from a shear hinge into an essentially rigid
  member, so the sequence of cell types along the load path decides where bending
  localises - a stiffness contrast that is printed in, not switched by hardware. Finite-element
  data on the twelve cell behaviours feed a dueling Deep Q-Network that places cells
  one at a time; inward spiral tiling with minimal human guidance tripled the reward
  against the human-designed layout. For the gripper, penalising hinge connections
  in the reward pushed the solution towards markedly higher compliance, and the optimised
  gripper was printed and bench-tested.
bio_scale_mm:
- 2.0
- 15.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence:
- TPU (eTPU-95A, 1.75 mm filament, Shore 95A, E = 24.1 MPa, 800 % elongation) FFF-printed
  cell-tiled compliant door-latch and soft gripper; Cubicon Neo-A22C, 0.4 mm nozzle,
  0.2 mm layer thickness, 230 C nozzle / 65 C bed, 40 C chamber, 60 mm/s; Choi, Kim
  and Park 2024
- PLA (PLA-i21, Cubicon) FFF-printed rigid fixture and door-handle counterparts, 210
  C nozzle / 60 C bed, 60 mm/s; Choi, Kim and Park 2024
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: unit-cell edge length
  min: null
  max: null
  unit: mm
  note: the paper sets one cell size for the domain but the number is inline maths
    and was dropped by the text extraction - re-read from the PDF before templating
- name: cell wall thickness
  min: null
  max: null
  unit: mm
  note: likewise lost in extraction; single value used across all cells
- name: diagonal braces per cell
  min: 0
  max: 2
  unit: count
  note: none, forward, backward or both - this is the hinge-versus-rigid switch
- name: selectable cell subtypes
  min: 8
  max: 12
  unit: count
  note: square and parallelogram families x four reinforcement states; the text names
    twelve candidates per position
- name: layer height
  min: 0.2
  max: 0.2
  unit: mm
  note: used for both TPU and PLA parts
- name: nozzle diameter
  min: 0.4
  max: 0.4
  unit: mm
  note: sets the minimum printable brace width
- name: latch slot width
  min: 15
  max: 15
  unit: mm
  note: rigid printed hole the compliant latch slides in
- name: latch deflection gap
  min: 2
  max: 2
  unit: mm
  note: clearance left above and below the latch for vertical parasitic deflection
references:
- doi: null
  arxiv: '2408.04376'
  title: Deep Reinforcement Learning for the Design of Metamaterial Mechanisms with
    Functional Compliance Control
  year: 2024
  resolved: true
tags:
- stiffen
- conform
- grasp
confidence: 0.9
status: verified
restricted: false
notes: 'The seed''s only card with a real FDM record in both materials, and the whole
  print recipe is stated. Overlap: shares the compliant-hinge idea with the library''s
  flexure brick (blk_mammalian_digit_condylar_hinge_joint) and with blk_kirigami_cut_pattern_finger_shell
  and blk_regional_stiffening_patches_select_joints; what is new is that the stock
  vocabulary is a closed set of twelve braceable cells and the placement is chosen
  by FEA-plus-RL, which maps onto a brick grammar where a finger shell is filled by
  tiling. Two numbers a template needs - cell edge and wall thickness - were inline
  maths and are absent from the fetched text, so those parameters are null by design
  rather than estimated; bio_scale_mm [2, 15] carries the only two absolute lengths
  that survived extraction (2 mm deflection gap, 15 mm latch slot), and print_scale_mm
  [60, 120] is my proposal for a finger-segment brick. Actuation list is an extension:
  the paper drives the latch by a handle torque and does not state how its gripper
  version is driven. The fetched file is arXiv HTML with page chrome (''Content selection
  saved'', ''arXiv is now an independent nonprofit''); no instructions directed at
  me.'
provenance:
  query: mechanical metamaterial gripper
  seed: r044
  source: arxiv
  worker: r044
  batch: 2
---

# Cell-tiled diagonal-reinforcement directional compliance

Organism: None reported (compliant-mechanism metamaterial; digitised cell tiling).

Structure. A design domain subdivided into square and parallelogram unit cells; each cell is left bare or braced with one forward diagonal, one backward diagonal, or both, giving twelve selectable subtypes. Double-diagonal cells form the rigid axle, latch and boundaries, while the rest of the domain is filled with the compliant subtypes. Demonstrated on a door latch and on a soft gripper.

Function. No organism in the source. It converts one input into a chosen output motion without assembly or joints: torque on the printed axle produces horizontal travel of the latch, uniform compression produces a chosen jaw compliance in the gripper.

Mechanism. A diagonal brace turns a cell from a shear hinge into an essentially rigid member, so the sequence of cell types along the load path decides where bending localises - a stiffness contrast that is printed in, not switched by hardware. Finite-element data on the twelve cell behaviours feed a dueling Deep Q-Network that places cells one at a time; inward spiral tiling with minimal human guidance tripled the reward against the human-designed layout. For the gripper, penalising hinge connections in the reward pushed the solution towards markedly higher compliance, and the optimised gripper was printed and bench-tested.

Scale: organism 2 to 15 mm; proposed brick 60 to 120 mm.

FDM evidence:
- TPU (eTPU-95A, 1.75 mm filament, Shore 95A, E = 24.1 MPa, 800 % elongation) FFF-printed cell-tiled compliant door-latch and soft gripper; Cubicon Neo-A22C, 0.4 mm nozzle, 0.2 mm layer thickness, 230 C nozzle / 65 C bed, 40 C chamber, 60 mm/s; Choi, Kim and Park 2024
- PLA (PLA-i21, Cubicon) FFF-printed rigid fixture and door-handle counterparts, 210 C nozzle / 60 C bed, 60 mm/s; Choi, Kim and Park 2024

References:
- Deep Reinforcement Learning for the Design of Metamaterial Mechanisms with Functional Compliance Control (2024), arXiv:2408.04376

Notes. The seed's only card with a real FDM record in both materials, and the whole print recipe is stated. Overlap: shares the compliant-hinge idea with the library's flexure brick (blk_mammalian_digit_condylar_hinge_joint) and with blk_kirigami_cut_pattern_finger_shell and blk_regional_stiffening_patches_select_joints; what is new is that the stock vocabulary is a closed set of twelve braceable cells and the placement is chosen by FEA-plus-RL, which maps onto a brick grammar where a finger shell is filled by tiling. Two numbers a template needs - cell edge and wall thickness - were inline maths and are absent from the fetched text, so those parameters are null by design rather than estimated; bio_scale_mm [2, 15] carries the only two absolute lengths that survived extraction (2 mm deflection gap, 15 mm latch slot), and print_scale_mm [60, 120] is my proposal for a finger-segment brick. Actuation list is an extension: the paper drives the latch by a handle torque and does not state how its gripper version is driven. The fetched file is arXiv HTML with page chrome ('Content selection saved', 'arXiv is now an independent nonprofit'); no instructions directed at me.
