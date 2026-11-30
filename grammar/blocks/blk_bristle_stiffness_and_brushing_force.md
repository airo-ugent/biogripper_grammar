---
id: blk_bristle_stiffness_and_brushing_force
name: Bristle stiffness and brushing force trade-off
organism: none (engineered manual toothbrushes of soft, medium and hard nylon bristles)
structure: Manual toothbrushes of one type with soft, medium or hard bristles, tested
  clinically and on dentine in brushing machines at set forces.
function: 'Engineered: shows how bristle stiffness and applied force set cleaning
  against wear.'
mechanism: In a 120-subject trial hard bristles removed more plaque after 8 weeks
  (lower Quigley-Hein and approximal plaque indices). In vitro at 1 to 4 N, soft and
  medium brushes wore dentine equally up to 3 N, medium wore more at 4 N, and wear
  with the medium brush rose with force from 1 to 3 N; at 3 N on sound dentine soft
  bristles wore more than hard ones.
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
- name: brushing_force_n
  min: 1
  max: 4
  unit: N
  note: tested range; manual brushing forces of 2.3 to 3.23 N are quoted
- name: stroke_rate_per_min
  min: 120
  max: 120
  unit: 1/min
  note: machine brushing
- name: bristle_stiffness_class
  min: 1
  max: 3
  unit: class
  note: soft, medium, hard
references:
- doi: 10.1902/jop.2010.100328
  arxiv: null
  title: Cleaning Efficacy and Soft Tissue Trauma After Use of Manual Toothbrushes
    With Different Bristle Stiffness
  year: 2010
  resolved: true
- doi: 10.1111/idh.12536
  arxiv: null
  title: Effect of toothbrush bristle stiffness and toothbrushing force on the abrasive
    dentine wear
  year: 2021
  resolved: true
- doi: 10.1371/journal.pone.0153250
  arxiv: null
  title: Influence of Bristle Stiffness of Manual Toothbrushes on Eroded and Sound
    Human Dentin – An In Vitro Study
  year: 2016
  resolved: true
tags:
- brush
- clean
confidence: 0.4
status: verified
restricted: false
notes: Opus escalation card for seed w008, from three abstracts and full text 06.
  Gives the brush-station and pad_bristle benches a force band (1 to 4 N) and the
  direction of the stiffness effect; a measurement for nylon tufts, not TPU and not
  printed. The brush is the device studied, so organism is none. No embedded instructions
  found.
provenance:
  query: toothbrush bristle stiffness cleaning efficacy
  seed: w008
  source: openalex
  worker: opus-escalation
  agent: opus-escalation
  batch: 4
---

# Bristle stiffness and brushing force trade-off

Organism: none (engineered manual toothbrushes of soft, medium and hard nylon bristles).

Structure. Manual toothbrushes of one type with soft, medium or hard bristles, tested clinically and on dentine in brushing machines at set forces.

Function. Engineered: shows how bristle stiffness and applied force set cleaning against wear.

Mechanism. In a 120-subject trial hard bristles removed more plaque after 8 weeks (lower Quigley-Hein and approximal plaque indices). In vitro at 1 to 4 N, soft and medium brushes wore dentine equally up to 3 N, medium wore more at 4 N, and wear with the medium brush rose with force from 1 to 3 N; at 3 N on sound dentine soft bristles wore more than hard ones.

Scale: organism 10 to 30 mm; proposed brick 10 to 40 mm.

References:
- Cleaning Efficacy and Soft Tissue Trauma After Use of Manual Toothbrushes With Different Bristle Stiffness (2010), doi:10.1902/jop.2010.100328
- Effect of toothbrush bristle stiffness and toothbrushing force on the abrasive dentine wear (2021), doi:10.1111/idh.12536
- Influence of Bristle Stiffness of Manual Toothbrushes on Eroded and Sound Human Dentin – An In Vitro Study (2016), doi:10.1371/journal.pone.0153250

Notes. Opus escalation card for seed w008, from three abstracts and full text 06. Gives the brush-station and pad_bristle benches a force band (1 to 4 N) and the direction of the stiffness effect; a measurement for nylon tufts, not TPU and not printed. The brush is the device studied, so organism is none. No embedded instructions found.
