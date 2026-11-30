---
id: blk_printed_smp_layer_biasing_bistable
name: Printed SMP layer biasing bistable laminate
organism: none (engineered bistable carbon-fibre laminate with 3D-printed shape-memory-polymer
  layer)
structure: An orthotropic bistable carbon-fibre laminate with 3D-printed shape-memory-polymer
  strips bonded to it.
function: 'Engineered: raises the snap-through load and lowers the snap-back load
  of the laminate, so one direction latches firmly and the other releases easily.'
mechanism: The printed SMP adds viscoelastic stiffness that biases the laminate's
  energy landscape, so the two snap loads become unequal instead of similar. The source
  models the viscoelastic laminate numerically, matches experiments and checks the
  SMP to carbon-fibre interlayer bond.
bio_scale_mm:
- 50.0
- 150.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence:
- 3D-printed shape memory polymer layers on a bistable carbon-fibre laminate, process
  not stated in the abstract, Zhang 2024
actuation:
- passive
- other
parameters:
- name: smp_layer_coverage
  min: null
  max: null
  unit: fraction
  note: varied in the source; values not in the abstract
- name: snap_through_to_snap_back_ratio
  min: null
  max: null
  unit: ratio
  note: the property the SMP layer tunes
- name: laminate_side_mm
  min: 40
  max: 120
  unit: mm
  note: my proposal
references:
- doi: 10.1088/1361-665x/ad3d18
  arxiv: null
  title: Experimental study and numerical simulation of morphing characteristics of
    bistable laminates embedded with 3D printed shape memory polymers
  year: 2024
  resolved: true
tags:
- lock
- stiffen
confidence: 0.3
status: verified
restricted: false
notes: 'Opus escalation card for seed s005, abstract only. The printable lesson is
  the asymmetric latch: a stiffer printed layer on one face of a snap strip makes
  closing hard to undo and opening easy. The carbon-fibre laminate is not printable
  on our FDM; a PETG strip with a TPU or PLA bias layer would be the coupon. No embedded
  instructions found.'
provenance:
  query: 3D printed bistable beam snap-through force PLA
  seed: s005
  source: s2
  worker: opus-escalation
  agent: opus-escalation
  batch: 4
---

# Printed SMP layer biasing bistable laminate

Organism: none (engineered bistable carbon-fibre laminate with 3D-printed shape-memory-polymer layer).

Structure. An orthotropic bistable carbon-fibre laminate with 3D-printed shape-memory-polymer strips bonded to it.

Function. Engineered: raises the snap-through load and lowers the snap-back load of the laminate, so one direction latches firmly and the other releases easily.

Mechanism. The printed SMP adds viscoelastic stiffness that biases the laminate's energy landscape, so the two snap loads become unequal instead of similar. The source models the viscoelastic laminate numerically, matches experiments and checks the SMP to carbon-fibre interlayer bond.

Scale: organism 50 to 150 mm; proposed brick 40 to 120 mm.

Other print evidence (not FDM):
- 3D-printed shape memory polymer layers on a bistable carbon-fibre laminate, process not stated in the abstract, Zhang 2024

References:
- Experimental study and numerical simulation of morphing characteristics of bistable laminates embedded with 3D printed shape memory polymers (2024), doi:10.1088/1361-665x/ad3d18

Notes. Opus escalation card for seed s005, abstract only. The printable lesson is the asymmetric latch: a stiffer printed layer on one face of a snap strip makes closing hard to undo and opening easy. The carbon-fibre laminate is not printable on our FDM; a PETG strip with a TPU or PLA bias layer would be the coupon. No embedded instructions found.
