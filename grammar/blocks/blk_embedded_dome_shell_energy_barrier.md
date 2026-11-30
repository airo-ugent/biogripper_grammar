---
id: blk_embedded_dome_shell_energy_barrier
name: Embedded dome shell energy-barrier asymmetry
organism: none (engineered bistable dome shell embedded in a flat plate)
structure: A shallow dome shell embedded in a surrounding plate, printed in a rubber-like
  material; dome geometry varied systematically.
function: 'Engineered: a bistable dome whose snap-through and snap-back energies differ,
  for energy harvesting and shape morphing.'
mechanism: 'The strain energy to switch the dome is path dependent: snap-through on
  loading and snap-back on unloading need different energies. Finite-element maps
  give the mono- and bistable domains over the dome parameters, and a simple asymmetry
  indicator ranks dome designs; experiments on printed domes match the simulations.'
bio_scale_mm:
- 10.0
- 50.0
print_scale_mm:
- 10.0
- 50.0
fdm_evidence: []
other_print_evidence:
- Rubber-like dome shells 3D printed and tested on a dedicated set-up, process not
  stated in the abstract, 2023
actuation:
- passive
parameters:
- name: dome_height_over_thickness
  min: null
  max: null
  unit: ratio
  note: main bistability parameter; values in the full paper
- name: dome_diameter_mm
  min: 10
  max: 50
  unit: mm
  note: my proposal
- name: asymmetry_indicator
  min: null
  max: null
  unit: ratio
  note: defined in the source
references:
- doi: 10.1016/j.ijmecsci.2023.108762
  arxiv: null
  title: Mechanical behavior of embedded bistable dome shell with tunable energy barrier
    asymmetry
  year: 2023
  resolved: true
tags:
- lock
- conform
confidence: 0.45
status: verified
restricted: false
notes: Opus escalation card for seed s020, abstract only (cached text 05 is image
  data). A dome in a TPU pad that snaps in under contact and needs a larger force
  to snap back is a tip_bistable variant (merge candidate). No embedded instructions
  found. Hits 0, 1 and 7 are carded elsewhere; 4 (bandgaps), 6 (MEMS) and 9 (beam
  model) were not carded.
provenance:
  query: bistable beam fused deposition snap force
  seed: s020
  source: openalex
  worker: opus-escalation
  agent: opus-escalation
  batch: 4
---

# Embedded dome shell energy-barrier asymmetry

Organism: none (engineered bistable dome shell embedded in a flat plate).

Structure. A shallow dome shell embedded in a surrounding plate, printed in a rubber-like material; dome geometry varied systematically.

Function. Engineered: a bistable dome whose snap-through and snap-back energies differ, for energy harvesting and shape morphing.

Mechanism. The strain energy to switch the dome is path dependent: snap-through on loading and snap-back on unloading need different energies. Finite-element maps give the mono- and bistable domains over the dome parameters, and a simple asymmetry indicator ranks dome designs; experiments on printed domes match the simulations.

Scale: organism 10 to 50 mm; proposed brick 10 to 50 mm.

Other print evidence (not FDM):
- Rubber-like dome shells 3D printed and tested on a dedicated set-up, process not stated in the abstract, 2023

References:
- Mechanical behavior of embedded bistable dome shell with tunable energy barrier asymmetry (2023), doi:10.1016/j.ijmecsci.2023.108762

Notes. Opus escalation card for seed s020, abstract only (cached text 05 is image data). A dome in a TPU pad that snaps in under contact and needs a larger force to snap back is a tip_bistable variant (merge candidate). No embedded instructions found. Hits 0, 1 and 7 are carded elsewhere; 4 (bandgaps), 6 (MEMS) and 9 (beam model) were not carded.
