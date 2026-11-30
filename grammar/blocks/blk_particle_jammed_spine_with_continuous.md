---
id: blk_particle_jammed_spine_with_continuous
name: Particle-jammed spine with continuous curvature
organism: Loxodonta africana (elephant trunk) and Struthio camelus (ostrich neck),
  named in the source abstract as the inspiration for multiple curvatures along one
  appendage
structure: A hollow spine tube that grows and retracts through its own sheath and
  is packed with loose glass bubbles; segment-level curvature is set by how much spine
  is extended where and by how firmly the particles are jammed, rather than by a row
  of discrete locks or manual reconfiguration.
function: Gives a soft arm continuously variable, self-set curvature so it can thread
  a curved passage and then press against it, the elephant-trunk and ostrich-neck
  capability of several curvatures on one limb at once. The 2024 papers demonstrate
  grasping fruit at different curvature configurations.
mechanism: Evacuating the sheath pulls its wall in around the granular pack; the particles
  wedge, the pack's effective modulus jumps, and the local curvature freezes, which
  is the shape-locking phenomenon. Wang and Rojas model the jammed growing spine as
  a variable-stiffness rod by combining spine and sheath stiffness inside a Cosserat
  rod formulation, and match experiments to within 3.3 percent of the robot's length.
  Because growth moves which part of the spine sits inside the sheath, the curvature
  profile reconfigures continuously as the arm extends, instead of stepping between
  locks.
bio_scale_mm:
- 30.0
- 200.0
print_scale_mm:
- 60.0
- 160.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- vacuum
- passive
parameters:
- name: jamming particle size
  min: null
  max: null
  unit: mm
  note: the two 2024 papers of one programme describe the same pack differently, milli-size
    glass bubbles in the Robosoft paper and micro-particle jamming in the RA-L paper;
    that discrepancy is the useful signal, since milli beads will not clog or cake
    in a printed channel and are visible during assembly, while micro particles jam
    better in a small shell
- name: model error versus experiment
  min: null
  max: 3.3
  unit: '% of length'
  note: Cosserat rod model with combined stiffness; a ready acceptance target for
    a printed spine
- name: curvature set range
  min: null
  max: null
  unit: 1/m
  note: continuous rather than discrete is the claim; no value in the abstracts
- name: spine extension length
  min: null
  max: null
  unit: mm
  note: grow and retract; not dimensioned in the abstracts
- name: sheath (inner channel) diameter
  min: 10
  max: 30
  unit: mm
  note: my estimate for a gripper finger carrying instruments or media
- name: vacuum level
  min: null
  max: null
  unit: kPa
  note: not in the abstracts
- name: number of lock states
  min: null
  max: null
  unit: '-'
  note: the point of the design is that this is not a count; earlier designs step
    with the number of locking mechanisms
references:
- doi: 10.1109/lra.2024.3352359
  arxiv: '2401.01739'
  title: A Soft Continuum Robot with Self-Controllable Variable Curvature
  year: 2024
  resolved: true
- doi: 10.1109/robosoft60065.2024.10522028
  arxiv: '2402.12315'
  title: Cosserat Rod Modeling and Validation for a Soft Continuum Robot with Self-Controllable
    Variable Curvature
  year: 2024
  resolved: true
tags:
- conform
- stiffen
- lock
- reach
- grasp
confidence: 0.65
status: verified
restricted: false
notes: 'Direct overlap with existing blk_granular_jamming_growing_spine, same mechanism
  and same author lineage (Wang, Rojas, Gan), so this card earns its place only on
  additions: (a) the milli- versus micro-particle wording difference across the two
  2024 papers, which is an assembly and FDM-channel decision rather than a physics
  one; (b) a quoted model-versus-experiment error (3.3 percent of robot length) usable
  as an acceptance criterion for a printed spine; (c) a demonstrated task, grasping
  fruit at several configurations. Both hits are abstract-only here, no text_file,
  so no fabrication detail: nothing about the sheath, particles or a printed version
  could go in either evidence list. It is also the card most likely to duplicate a
  future seed, so merging it into the existing granular-jamming brick rather than
  promoting it separately is a reasonable call for the curator. Vacuum is still required.'
provenance:
  query: variable stiffness continuum
  seed: j009
  source: arxiv
  worker: j009
  batch: 3
---

# Particle-jammed spine with continuous curvature

Organism: Loxodonta africana (elephant trunk) and Struthio camelus (ostrich neck), named in the source abstract as the inspiration for multiple curvatures along one appendage.

Structure. A hollow spine tube that grows and retracts through its own sheath and is packed with loose glass bubbles; segment-level curvature is set by how much spine is extended where and by how firmly the particles are jammed, rather than by a row of discrete locks or manual reconfiguration.

Function. Gives a soft arm continuously variable, self-set curvature so it can thread a curved passage and then press against it, the elephant-trunk and ostrich-neck capability of several curvatures on one limb at once. The 2024 papers demonstrate grasping fruit at different curvature configurations.

Mechanism. Evacuating the sheath pulls its wall in around the granular pack; the particles wedge, the pack's effective modulus jumps, and the local curvature freezes, which is the shape-locking phenomenon. Wang and Rojas model the jammed growing spine as a variable-stiffness rod by combining spine and sheath stiffness inside a Cosserat rod formulation, and match experiments to within 3.3 percent of the robot's length. Because growth moves which part of the spine sits inside the sheath, the curvature profile reconfigures continuously as the arm extends, instead of stepping between locks.

Scale: organism 30 to 200 mm; proposed brick 60 to 160 mm.

References:
- A Soft Continuum Robot with Self-Controllable Variable Curvature (2024), doi:10.1109/lra.2024.3352359
- Cosserat Rod Modeling and Validation for a Soft Continuum Robot with Self-Controllable Variable Curvature (2024), doi:10.1109/robosoft60065.2024.10522028

Notes. Direct overlap with existing blk_granular_jamming_growing_spine, same mechanism and same author lineage (Wang, Rojas, Gan), so this card earns its place only on additions: (a) the milli- versus micro-particle wording difference across the two 2024 papers, which is an assembly and FDM-channel decision rather than a physics one; (b) a quoted model-versus-experiment error (3.3 percent of robot length) usable as an acceptance criterion for a printed spine; (c) a demonstrated task, grasping fruit at several configurations. Both hits are abstract-only here, no text_file, so no fabrication detail: nothing about the sheath, particles or a printed version could go in either evidence list. It is also the card most likely to duplicate a future seed, so merging it into the existing granular-jamming brick rather than promoting it separately is a reasonable call for the curator. Vacuum is still required.
