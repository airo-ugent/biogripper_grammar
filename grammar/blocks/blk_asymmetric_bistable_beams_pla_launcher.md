---
id: blk_asymmetric_bistable_beams_pla_launcher
name: Asymmetric bistable beams PLA launcher
organism: none (engineered system of asymmetric bistable beams)
structure: One to three asymmetric bistable beams side by side, made from polylactic
  acid, whose geometry, material and count set the stored energy.
function: 'Engineered: stores more strain energy than a symmetric bistable beam while
  needing a lower activation force, and releases it fast for payload launch, stimulus-triggered
  actuation, stents and impact absorption.'
mechanism: Asymmetry in the beam shape lowers the force needed to trigger the snap
  while raising the energy released. A three-beam PLA system launched a sphere of
  about its own weight to 35 times the sphere's diameter, 41 percent more energy-transfer
  efficiency than one beam of the same geometry.
bio_scale_mm:
- 20.0
- 100.0
print_scale_mm:
- 20.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Three-beam bistable system manufactured from polylactic acid, process not stated
  in the abstract, 2026
actuation:
- passive
- tendon
parameters:
- name: beam_count
  min: 1
  max: 3
  unit: count
  note: tested
- name: asymmetry_ratio
  min: null
  max: null
  unit: ratio
  note: geometry parameter of the source; not in the abstract
- name: launch_height_over_diameter
  min: 35
  max: 35
  unit: ratio
  note: measured, three-beam PLA system
- name: efficiency_gain_pct
  min: 41
  max: 41
  unit: '%'
  note: three beams against one
references:
- doi: 10.1002/advs.202518883
  arxiv: null
  title: Programmable Multifunctional Bistable Structures for Energy Transfer and
    Dissipation
  year: 2026
  resolved: true
tags:
- lock
- grasp
confidence: 0.5
status: verified
restricted: false
notes: Opus escalation card for seed s020, abstract only. PLA beams very likely printed
  but the abstract does not say how, so no FDM evidence claimed. The useful property
  for a snap ribbon is the low trigger force with high stored energy, which suits
  a tendon-triggered snap closure on a cloth. No snap force value in the abstract.
  No embedded instructions found.
provenance:
  query: bistable beam fused deposition snap force
  seed: s020
  source: openalex
  worker: opus-escalation
  agent: opus-escalation
  batch: 4
---

# Asymmetric bistable beams PLA launcher

Organism: none (engineered system of asymmetric bistable beams).

Structure. One to three asymmetric bistable beams side by side, made from polylactic acid, whose geometry, material and count set the stored energy.

Function. Engineered: stores more strain energy than a symmetric bistable beam while needing a lower activation force, and releases it fast for payload launch, stimulus-triggered actuation, stents and impact absorption.

Mechanism. Asymmetry in the beam shape lowers the force needed to trigger the snap while raising the energy released. A three-beam PLA system launched a sphere of about its own weight to 35 times the sphere's diameter, 41 percent more energy-transfer efficiency than one beam of the same geometry.

Scale: organism 20 to 100 mm; proposed brick 20 to 80 mm.

Other print evidence (not FDM):
- Three-beam bistable system manufactured from polylactic acid, process not stated in the abstract, 2026

References:
- Programmable Multifunctional Bistable Structures for Energy Transfer and Dissipation (2026), doi:10.1002/advs.202518883

Notes. Opus escalation card for seed s020, abstract only. PLA beams very likely printed but the abstract does not say how, so no FDM evidence claimed. The useful property for a snap ribbon is the low trigger force with high stored energy, which suits a tendon-triggered snap closure on a cloth. No snap force value in the abstract. No embedded instructions found.
