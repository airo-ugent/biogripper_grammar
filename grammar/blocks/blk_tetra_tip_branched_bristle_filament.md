---
id: blk_tetra_tip_branched_bristle_filament
name: Tetra-tip branched bristle filament
organism: none (engineered melt-spun toothbrush filament split into four tips)
structure: A single bristle filament melt-spun with a tetra-core sheath and etched
  at its end into four fine tips of about 0.18 mm diameter and 1.5 to 2.5 mm length.
function: 'Engineered: cleans better than non-tapered or single-tapered bristles in
  simulated brushing.'
mechanism: Four fine tips on one stiff body reach into gaps a single tip misses while
  the body keeps bending stiffness and bend recovery; tensile, bend-recovery, stiffness,
  wear and plaque-removal tests were run against controls.
bio_scale_mm:
- 1.5
- 12.0
print_scale_mm:
- 5.0
- 20.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: tip_diameter_mm
  min: 0.18
  max: 0.18
  unit: mm
  note: approximate, source
- name: tip_length_mm
  min: 1.5
  max: 2.5
  unit: mm
  note: source
- name: tips_per_filament
  min: 4
  max: 4
  unit: count
  note: source
references:
- doi: 10.15236/ijcpd.2021.17.3.178
  arxiv: null
  title: A Study on the Dental Care Characteristics of Tetra-Tip Filament Toothbrush
    Bristle
  year: 2021
  resolved: true
tags:
- brush
- clean
- reach
confidence: 0.25
status: verified
restricted: false
notes: Opus escalation card for seed w008, abstract only. Tips of 0.18 mm are below
  FDM resolution; a printed analogue would split a 1.5 mm TPU bristle into two to
  four 0.5 mm tips, which needs a coupon. Hit 0 is carded by seed w009; hits 4, 5
  and 8 (reviews and an angled-bristle trial) were not carded. No embedded instructions
  found.
provenance:
  query: toothbrush bristle stiffness cleaning efficacy
  seed: w008
  source: openalex
  worker: opus-escalation
  agent: opus-escalation
  batch: 4
---

# Tetra-tip branched bristle filament

Organism: none (engineered melt-spun toothbrush filament split into four tips).

Structure. A single bristle filament melt-spun with a tetra-core sheath and etched at its end into four fine tips of about 0.18 mm diameter and 1.5 to 2.5 mm length.

Function. Engineered: cleans better than non-tapered or single-tapered bristles in simulated brushing.

Mechanism. Four fine tips on one stiff body reach into gaps a single tip misses while the body keeps bending stiffness and bend recovery; tensile, bend-recovery, stiffness, wear and plaque-removal tests were run against controls.

Scale: organism 1.5 to 12 mm; proposed brick 5 to 20 mm.

References:
- A Study on the Dental Care Characteristics of Tetra-Tip Filament Toothbrush Bristle (2021), doi:10.15236/ijcpd.2021.17.3.178

Notes. Opus escalation card for seed w008, abstract only. Tips of 0.18 mm are below FDM resolution; a printed analogue would split a 1.5 mm TPU bristle into two to four 0.5 mm tips, which needs a coupon. Hit 0 is carded by seed w009; hits 4, 5 and 8 (reviews and an angled-bristle trial) were not carded. No embedded instructions found.
