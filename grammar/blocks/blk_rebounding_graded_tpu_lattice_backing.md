---
id: blk_rebounding_graded_tpu_lattice_backing
name: Rebounding graded TPU lattice backing
organism: None reported (FDM-printed TPU lattices for vascular stents and UAV landing
  gear)
structure: 'A periodic cellular bed rather than a solid pad: FDM-printed TPU tubular
  auxetic lattices (12 mm outer diameter, 1.0-1.6 mm wall, planar porosity 55-70%,
  a 4 x 4 cell array 37.68 mm on a side, arc radius 8 mm), and homogeneous or gradient
  cell lattices in 98A TPU scored on energy absorption and rebound. In a brush brick
  this is the springy bed the bristle roots sit in.'
function: 'It decouples two properties a solid pad couples: radial or normal support
  force against the surface versus bending compliance along it, so a wiping band can
  press evenly on a convex pipe while still wrapping it. The landing-gear study scores
  the same family on total and specific energy absorption, hysteresis loop area, energy
  recovery ratio, residual displacement ratio and stiffness degradation ratio, and
  reports high absorption with good rebound and structural stability.'
mechanism: Cell walls bend instead of the material stretching, so load sinks in as
  elastic strain in the struts and comes back on unload; the recovery ratio and residual
  displacement say how much of the stroke is returned, which is what a reciprocating
  brush needs. Curvature polarity and the symmetry of the cell boundary steer whether
  the tube necks or expands axially (negative Poisson's ratio) and promote arch-like
  radial load transfer, with planar porosity the dominant macroscopic knob and wall
  thickness a finer one with more sensitivity to local stress. Grading cell size through
  the thickness lets a single print carry a stiff bristle root over a soft bed.
bio_scale_mm:
- 12.0
- 38.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence:
- Tubular auxetic lattices, PolyFlex TPU90 filament (Polymaker, neat Covestro TPU
  base) with PolyLite PLA as sacrificial support, FDM, planar porosity 55-70% and
  wall 1.0-1.6 mm, Zhai 2026
- Homogeneous and gradient lattice specimens, TPU 98A, FDM, quasi-static compression
  with energy-absorption and rebound metrics, Wu 2026
- Triply periodic minimal surface lattice blocks at about 60% porosity, TPU, FDM,
  alongside PLA blocks at 20 and 40% infill, Choudhary 2025
other_print_evidence: []
actuation:
- passive
parameters:
- name: planar porosity
  min: 55.0
  max: 70.0
  unit: '%'
  note: the dominant macroscopic tuning knob in the source; 55/60/65/70% levels
- name: strut or wall thickness
  min: 1.0
  max: 1.6
  unit: mm
  note: secondary fine-tuning knob, more sensitive to local stress; stepped 1.0/1.2/1.4/1.6
    mm
- name: arc radius of the cell boundary
  min: 8.0
  max: 8.0
  unit: mm
  note: held constant across all five topologies, which is why curvature polarity
    rather than radius is the variable
- name: tube outer diameter
  min: 12.0
  max: 12.0
  unit: mm
  note: printed scale; the analogue is a sleeve over a finger link
- name: flat lattice panel size
  min: 37.68
  max: 37.68
  unit: mm
  note: 4 x 4 cell array, printed and rolled into the tube
- name: peak contact force of the bed
  min: 80.0
  max: 200.0
  unit: N
  note: 'from a companion FDM study: TPU TPMS at about 60% porosity about 80 N versus
    PLA 40% about 200 N, so a TPU lattice bed is the soft-tissue end of the range'
- name: energy recovery ratio
  min: null
  max: null
  unit: '%'
  note: defined as an acceptance metric in the source but the values are not in the
    20k-character text; read them out before promoting
- name: residual displacement ratio
  min: null
  max: null
  unit: '%'
  note: the creep-per-stroke metric for a brush backing; same caveat
references:
- doi: 10.3390/mi17091092
  arxiv: null
  title: Topology-Driven Mechanical Tuning of FDM-Printed TPU Tubular Lattices with
    Auxetic Architectures
  year: 2026
  resolved: true
- doi: 10.1038/s41598-026-36271-1
  arxiv: null
  title: Energy absorption and rebound behavior of 3D-printed TPU lattice structures
  year: 2026
  resolved: true
- doi: 10.1109/icecst66106.2025.11307559
  arxiv: null
  title: Evaluation of Cannulation Forces in FDM 3D Printed Models for Surgical Training
  year: 2025
  resolved: true
tags:
- conform
- wipe
- brush
- clean
confidence: 0.6
status: merged
restricted: false
notes: 'CLASS FIT: this belongs to ''TPU and PETG compliant elements'' more than to
  my assigned bristle/hook/scraper class - it is the backing, not the bristle - so
  flag it for curator refile; I kept it because a brush brick needs a bed that rebounds
  every stroke and this is the only FDM evidence in the seed that measures rebound.
  OVERLAP: pad_plain already carries a large cluster on compliant pads (blk_spring_array_tpu_fingertip_pad,
  blk_spring_lamella_tpu_fingertip_pad, blk_heel_pad_compartmented_lattice, blk_paw_pad_trilayer_hydrostatic_cushion,
  blk_auxetic_rib_conforming_contact_liner, blk_infill_graded_tpu_friction_face, blk_septal_strain_stiffening_heel_fat_pad).
  New to that cluster: hard printable ranges (porosity 55-70%, wall 1.0-1.6 mm, arc
  radius 8 mm, 12 mm tube) and a named acceptance test set (energy recovery ratio,
  residual displacement ratio, stiffness degradation ratio) that the pad cluster does
  not use. Also a materials plus: the first reference reports printed TPU keeping
  modulus and strength over three months of accelerated hydrolytic aging at 37 C in
  NaOH and low mass loss in PBS, which is directly relevant to a gripper that works
  wet and warm. No organism anywhere in the evidence, so bio_scale_mm [12, 38] is
  the printed specimen scale used as a flagged placeholder. print_scale_mm [30, 90]
  is my proposal: a fingertip backing pad, i.e. about one to two cell-array panels
  wide, deliberately larger than the proven 37.68 mm panel and 12 mm tube. I read
  the first 20,000 characters only (through Table 1), so nozzle temperature, layer
  height and the stiffness and Poisson-ratio result tables were unreachable; the second
  and third references are abstract-level, not full text.'
provenance:
  query: FDM printed TPU bristle brush stiffness
  seed: p007
  source: s2
  worker: p007
  batch: 3
---

# Rebounding graded TPU lattice backing

Organism: None reported (FDM-printed TPU lattices for vascular stents and UAV landing gear).

Structure. A periodic cellular bed rather than a solid pad: FDM-printed TPU tubular auxetic lattices (12 mm outer diameter, 1.0-1.6 mm wall, planar porosity 55-70%, a 4 x 4 cell array 37.68 mm on a side, arc radius 8 mm), and homogeneous or gradient cell lattices in 98A TPU scored on energy absorption and rebound. In a brush brick this is the springy bed the bristle roots sit in.

Function. It decouples two properties a solid pad couples: radial or normal support force against the surface versus bending compliance along it, so a wiping band can press evenly on a convex pipe while still wrapping it. The landing-gear study scores the same family on total and specific energy absorption, hysteresis loop area, energy recovery ratio, residual displacement ratio and stiffness degradation ratio, and reports high absorption with good rebound and structural stability.

Mechanism. Cell walls bend instead of the material stretching, so load sinks in as elastic strain in the struts and comes back on unload; the recovery ratio and residual displacement say how much of the stroke is returned, which is what a reciprocating brush needs. Curvature polarity and the symmetry of the cell boundary steer whether the tube necks or expands axially (negative Poisson's ratio) and promote arch-like radial load transfer, with planar porosity the dominant macroscopic knob and wall thickness a finer one with more sensitivity to local stress. Grading cell size through the thickness lets a single print carry a stiff bristle root over a soft bed.

Scale: organism 12 to 38 mm; proposed brick 30 to 90 mm.

FDM evidence:
- Tubular auxetic lattices, PolyFlex TPU90 filament (Polymaker, neat Covestro TPU base) with PolyLite PLA as sacrificial support, FDM, planar porosity 55-70% and wall 1.0-1.6 mm, Zhai 2026
- Homogeneous and gradient lattice specimens, TPU 98A, FDM, quasi-static compression with energy-absorption and rebound metrics, Wu 2026
- Triply periodic minimal surface lattice blocks at about 60% porosity, TPU, FDM, alongside PLA blocks at 20 and 40% infill, Choudhary 2025

References:
- Topology-Driven Mechanical Tuning of FDM-Printed TPU Tubular Lattices with Auxetic Architectures (2026), doi:10.3390/mi17091092
- Energy absorption and rebound behavior of 3D-printed TPU lattice structures (2026), doi:10.1038/s41598-026-36271-1
- Evaluation of Cannulation Forces in FDM 3D Printed Models for Surgical Training (2025), doi:10.1109/icecst66106.2025.11307559

Notes. CLASS FIT: this belongs to 'TPU and PETG compliant elements' more than to my assigned bristle/hook/scraper class - it is the backing, not the bristle - so flag it for curator refile; I kept it because a brush brick needs a bed that rebounds every stroke and this is the only FDM evidence in the seed that measures rebound. OVERLAP: pad_plain already carries a large cluster on compliant pads (blk_spring_array_tpu_fingertip_pad, blk_spring_lamella_tpu_fingertip_pad, blk_heel_pad_compartmented_lattice, blk_paw_pad_trilayer_hydrostatic_cushion, blk_auxetic_rib_conforming_contact_liner, blk_infill_graded_tpu_friction_face, blk_septal_strain_stiffening_heel_fat_pad). New to that cluster: hard printable ranges (porosity 55-70%, wall 1.0-1.6 mm, arc radius 8 mm, 12 mm tube) and a named acceptance test set (energy recovery ratio, residual displacement ratio, stiffness degradation ratio) that the pad cluster does not use. Also a materials plus: the first reference reports printed TPU keeping modulus and strength over three months of accelerated hydrolytic aging at 37 C in NaOH and low mass loss in PBS, which is directly relevant to a gripper that works wet and warm. No organism anywhere in the evidence, so bio_scale_mm [12, 38] is the printed specimen scale used as a flagged placeholder. print_scale_mm [30, 90] is my proposal: a fingertip backing pad, i.e. about one to two cell-array panels wide, deliberately larger than the proven 37.68 mm panel and 12 mm tube. I read the first 20,000 characters only (through Table 1), so nozzle temperature, layer height and the stiffness and Poisson-ratio result tables were unreachable; the second and third references are abstract-level, not full text.
