---
id: blk_crossed_versus_parallel_tuft_arrangement
name: Crossed versus parallel tuft arrangement
organism: none (engineered toothbrush heads with crossed or parallel tufts)
structure: Toothbrush heads whose tufts stand parallel or cross at an angle, in soft
  and medium stiffness.
function: 'Engineered: tuft geometry sets how much the brush abrades the surface.'
mechanism: On bovine dentine with three slurries, parallel tufts wore significantly
  more than crossed tufts at every abrasivity and stiffness; among crossed tufts the
  soft brush wore more than the medium one, while parallel soft and medium wore the
  same.
bio_scale_mm:
- 10.0
- 30.0
print_scale_mm:
- 10.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: tuft_cross_angle_deg
  min: 0
  max: 30
  unit: deg
  note: 0 for parallel; the crossed angle is my estimate, not in the abstract
- name: slurry_rda
  min: 67
  max: 174
  unit: RDA
  note: tested abrasivity levels
- name: samples_per_group
  min: 20
  max: 20
  unit: count
  note: twelve groups
references:
- doi: 10.1038/s41598-022-04884-x
  arxiv: null
  title: Effect of the toothbrush tuft arrangement and bristle stiffness on the abrasive
    dentin wear
  year: 2022
  resolved: true
tags:
- brush
- clean
confidence: 0.45
status: verified
restricted: false
notes: Opus escalation card for seed w008, from the abstract and full text 09. Tuft
  angle is a parameter a printed TPU bristle template can carry (pad_bristle merge
  candidate); no print evidence. No embedded instructions found.
provenance:
  query: toothbrush bristle stiffness cleaning efficacy
  seed: w008
  source: openalex
  worker: opus-escalation
  agent: opus-escalation
  batch: 4
---

# Crossed versus parallel tuft arrangement

Organism: none (engineered toothbrush heads with crossed or parallel tufts).

Structure. Toothbrush heads whose tufts stand parallel or cross at an angle, in soft and medium stiffness.

Function. Engineered: tuft geometry sets how much the brush abrades the surface.

Mechanism. On bovine dentine with three slurries, parallel tufts wore significantly more than crossed tufts at every abrasivity and stiffness; among crossed tufts the soft brush wore more than the medium one, while parallel soft and medium wore the same.

Scale: organism 10 to 30 mm; proposed brick 10 to 40 mm.

References:
- Effect of the toothbrush tuft arrangement and bristle stiffness on the abrasive dentin wear (2022), doi:10.1038/s41598-022-04884-x

Notes. Opus escalation card for seed w008, from the abstract and full text 09. Tuft angle is a parameter a printed TPU bristle template can carry (pad_bristle merge candidate); no print evidence. No embedded instructions found.
