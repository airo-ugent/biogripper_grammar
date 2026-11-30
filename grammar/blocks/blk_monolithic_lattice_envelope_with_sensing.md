---
id: blk_monolithic_lattice_envelope_with_sensing
name: Monolithic lattice envelope with sensing
organism: 'No organism in source (my loose analogue: receptors embedded in a compliant
  muscular-hydrostat arm)'
structure: 'One printed body per building block: a pneumatic actuator chamber wrapped
  in a compliant lattice envelope, with candidate optical-waveguide sensor paths running
  along the lattice nodes.'
function: Gives a reproducible, scalable soft-robot unit that carries its own sensing
  without adding a rigid sensor housing that would spoil the compliance.
mechanism: Deterministic parametric rules tie the chamber dimensions to the lattice
  unit-cell size so repeats come out the same. The lattice is homogenised to effective
  material properties for finite-element simulation, and sensing placement becomes
  a discrete search over waveguide routes taken from lattice nodes, each scored by
  the local stiffening it introduces, keeping the response close to the unstiffened
  baseline. Scaled copies and a two-finger gripper show the rules transfer between
  sizes.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 20.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Actuator-lattice units, optimised sensor variants, scaled units and a two-finger
  gripper printed as single bodies (filament vs resin not stated in the abstract),
  Exley et al. 2025
actuation:
- pneumatic
parameters:
- name: chamber_to_unit_cell_rule
  min: null
  max: null
  unit: null
  note: deterministic rules link actuator chamber dimensions to lattice unit-cell
    size; the ratio itself is not in the abstract
- name: waveguide_candidate_paths
  min: null
  max: null
  unit: null
  note: candidate sensor routes are derived from lattice nodes; selected to minimise
    deviation from baseline mechanical response
- name: unit_scale_factor
  min: null
  max: null
  unit: null
  note: workflow extended to scaled units; scale factors not stated in the abstract
references:
- doi: null
  arxiv: '2511.13120'
  title: 'Monolithic Units: Actuation, Sensing, and Simulation for Integrated Soft
    Robot Design'
  year: 2025
  resolved: true
tags:
- grasp
- conform
confidence: 0.3
status: verified
restricted: false
notes: 'Recorded with pneumatic actuation as the brief requires even though criterion
  2 excludes pneumatics, so expect the curator to drop it; its transferable content
  is design-rule, not actuator. The useful piece for this library is the sensor-placement
  argument: route an embedded channel along lattice nodes and choose the path that
  adds the least local stiffening - directly relevant to `pad_pocket` (Hall taxel
  pocket) and to any pad that must carry a Hall array in a compliant lattice. bio_scale_mm
  [0, 0] and print_scale_mm [20, 90] mm are placeholders/proposal respectively: the
  abstract gives no dimensions and no organism. No print evidence lists a process,
  so it sits in other_print_evidence under ''unstated process''; nothing goes in fdm_evidence.
  Abstract-only card - no text_file was provided for this hit, so parameters are thin
  by construction.'
provenance:
  query: lattice finger soft
  seed: s206
  source: arxiv
  worker: s206
  batch: 1
---

# Monolithic lattice envelope with sensing

Organism: No organism in source (my loose analogue: receptors embedded in a compliant muscular-hydrostat arm).

Structure. One printed body per building block: a pneumatic actuator chamber wrapped in a compliant lattice envelope, with candidate optical-waveguide sensor paths running along the lattice nodes.

Function. Gives a reproducible, scalable soft-robot unit that carries its own sensing without adding a rigid sensor housing that would spoil the compliance.

Mechanism. Deterministic parametric rules tie the chamber dimensions to the lattice unit-cell size so repeats come out the same. The lattice is homogenised to effective material properties for finite-element simulation, and sensing placement becomes a discrete search over waveguide routes taken from lattice nodes, each scored by the local stiffening it introduces, keeping the response close to the unstiffened baseline. Scaled copies and a two-finger gripper show the rules transfer between sizes.

Scale: organism 0 to 0 mm; proposed brick 20 to 90 mm.

Other print evidence (not FDM):
- Actuator-lattice units, optimised sensor variants, scaled units and a two-finger gripper printed as single bodies (filament vs resin not stated in the abstract), Exley et al. 2025

References:
- Monolithic Units: Actuation, Sensing, and Simulation for Integrated Soft Robot Design (2025), arXiv:2511.13120

Notes. Recorded with pneumatic actuation as the brief requires even though criterion 2 excludes pneumatics, so expect the curator to drop it; its transferable content is design-rule, not actuator. The useful piece for this library is the sensor-placement argument: route an embedded channel along lattice nodes and choose the path that adds the least local stiffening - directly relevant to `pad_pocket` (Hall taxel pocket) and to any pad that must carry a Hall array in a compliant lattice. bio_scale_mm [0, 0] and print_scale_mm [20, 90] mm are placeholders/proposal respectively: the abstract gives no dimensions and no organism. No print evidence lists a process, so it sits in other_print_evidence under 'unstated process'; nothing goes in fdm_evidence. Abstract-only card - no text_file was provided for this hit, so parameters are thin by construction.
