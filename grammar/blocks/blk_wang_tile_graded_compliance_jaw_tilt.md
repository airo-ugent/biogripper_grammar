---
id: blk_wang_tile_graded_compliance_jaw_tilt
name: Wang-tile graded compliance jaw tilt
organism: None reported (the source's inspiration is a scissor-like soft gripper,
  not an organism)
structure: A handful of square building blocks, each a 3x3 grid of elliptical holes
  with a particular semi-axis ratio and orientation, cut so that neighbouring blocks
  mate edge-to-edge by a Wang-tile rule; the blocks are distributed non-periodically
  inside one domain shaped like an L, with a handle at one end and a jaw at the other.
function: No biology in the source. Function is to write a spatial compliance map
  - soft where the jaw must rotate, stiff where the handle must push - out of stock
  parts instead of one bespoke geometry, and to let a robot arm assemble the mould
  for it.
mechanism: Each tile type has its own anisotropic stretching and bending response,
  so the local load path is chosen by which tile sits where; edge compatibility keeps
  stress transferring across the interfaces, which is what usually fails in modular
  materials. Uniform compression of the handle therefore concentrates into an extreme
  tilt of the jaw tip. The distribution is found by enumeration plus factorial search
  rather than by topology optimisation, and checked on the open-hardware Thymos rig
  with digital image correlation.
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Silicone rubber cast into modular moulds automatically assembled by a robotic arm;
  the process used to make the mould modules is not stated in the abstract
actuation:
- passive
- pneumatic
- host_jaw
parameters:
- name: hole grid per module
  min: 3
  max: 3
  unit: count
  note: 3x3 array of elliptical holes in every module
- name: ellipse semi-axis ratio
  min: null
  max: null
  unit: '-'
  note: varied between module types to set the anisotropy; values not in the abstract
- name: module orientation alternation
  min: null
  max: null
  unit: deg
  note: alternating orientations among the tile set
- name: stock tile types
  min: null
  max: null
  unit: count
  note: '''a handful'' in the abstract; the design space is the placement distribution,
    not the geometry'
- name: jaw tip tilt
  min: null
  max: null
  unit: deg
  note: the objective function under uniform handle compression
- name: module edge compatibility rule
  min: null
  max: null
  unit: '-'
  note: the Wang rule that removes weak seams between modules
references:
- doi: 10.1016/j.eml.2023.102087
  arxiv: '2305.09280'
  title: Wang tiles enable combinatorial design and robot-assisted manufacturing of
    modular mechanical metamaterials
  year: 2023
  resolved: true
tags:
- stiffen
- conform
- grasp
- wrap
confidence: 0.55
status: verified
restricted: false
notes: 'Abstract only, no full text supplied. Overlap: blk_regional_stiffening_patches_select_joints
  and blk_impedance_matched_soft_module_cascade both place stiff and soft regions,
  but this is the one reference in the seed where the regions are a small closed set
  of interlocking STOCK bricks with a compatibility rule - directly the shape of a
  brick grammar, which is why I kept it despite the missing numbers. Also neighbours
  blk_auxetic_lattice_orientation_tuned_caging_finger and blk_heel_pad_compartmented_lattice.
  Evidence gap: the validated parts are cast silicone, so an FDM version (TPU tiles
  with 3x3 elliptical holes and tongue-and-groove edges) is a proposal, not a replication;
  print-to-print edge play in FDM will be the risk. bio_scale_mm [10, 40] and print_scale_mm
  [40, 120] are both my proposals - the abstract reports no absolute dimensions, so
  bio_scale_mm here records an engineered tile size, not an organism measurement.
  No embedded instructions found.'
provenance:
  query: mechanical metamaterial gripper
  seed: r044
  source: arxiv
  worker: r044
  batch: 2
---

# Wang-tile graded compliance jaw tilt

Organism: None reported (the source's inspiration is a scissor-like soft gripper, not an organism).

Structure. A handful of square building blocks, each a 3x3 grid of elliptical holes with a particular semi-axis ratio and orientation, cut so that neighbouring blocks mate edge-to-edge by a Wang-tile rule; the blocks are distributed non-periodically inside one domain shaped like an L, with a handle at one end and a jaw at the other.

Function. No biology in the source. Function is to write a spatial compliance map - soft where the jaw must rotate, stiff where the handle must push - out of stock parts instead of one bespoke geometry, and to let a robot arm assemble the mould for it.

Mechanism. Each tile type has its own anisotropic stretching and bending response, so the local load path is chosen by which tile sits where; edge compatibility keeps stress transferring across the interfaces, which is what usually fails in modular materials. Uniform compression of the handle therefore concentrates into an extreme tilt of the jaw tip. The distribution is found by enumeration plus factorial search rather than by topology optimisation, and checked on the open-hardware Thymos rig with digital image correlation.

Scale: organism 10 to 40 mm; proposed brick 40 to 120 mm.

Other print evidence (not FDM):
- Silicone rubber cast into modular moulds automatically assembled by a robotic arm; the process used to make the mould modules is not stated in the abstract

References:
- Wang tiles enable combinatorial design and robot-assisted manufacturing of modular mechanical metamaterials (2023), doi:10.1016/j.eml.2023.102087

Notes. Abstract only, no full text supplied. Overlap: blk_regional_stiffening_patches_select_joints and blk_impedance_matched_soft_module_cascade both place stiff and soft regions, but this is the one reference in the seed where the regions are a small closed set of interlocking STOCK bricks with a compatibility rule - directly the shape of a brick grammar, which is why I kept it despite the missing numbers. Also neighbours blk_auxetic_lattice_orientation_tuned_caging_finger and blk_heel_pad_compartmented_lattice. Evidence gap: the validated parts are cast silicone, so an FDM version (TPU tiles with 3x3 elliptical holes and tongue-and-groove edges) is a proposal, not a replication; print-to-print edge play in FDM will be the risk. bio_scale_mm [10, 40] and print_scale_mm [40, 120] are both my proposals - the abstract reports no absolute dimensions, so bio_scale_mm here records an engineered tile size, not an organism measurement. No embedded instructions found.
