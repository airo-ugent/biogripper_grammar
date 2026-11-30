---
id: blk_all_elastomer_tpe_toothbrush_bristles
name: All-elastomer TPE toothbrush bristles
organism: none (engineered toothbrush with bristles moulded from thermoplastic elastomer)
structure: A toothbrush made entirely of a rubber-like thermoplastic elastomer, bristles
  included, compared with a soft nylon-bristle control.
function: 'Engineered: removes plaque with less abrasion of the gums than nylon bristles.'
mechanism: Soft elastomer bristles bend and wipe the tooth surface rather than scratching
  it. In a three-month single-blind trial with 40 subjects the TPE brush lowered the
  plaque index and improved the oral hygiene index and gingival abrasion score against
  the soft nylon control.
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
- name: trial_duration_months
  min: 3
  max: 3
  unit: month
  note: clinical trial
- name: subjects
  min: 40
  max: 40
  unit: count
  note: two groups
- name: bristle_length_mm
  min: 8
  max: 15
  unit: mm
  note: my proposal for a printed TPU 95A tuft; the cached text gives no bristle dimensions
- name: bristle_diameter_mm
  min: 0.8
  max: 2
  unit: mm
  note: my proposal for FDM TPU
references:
- doi: 10.3390/app11167180
  arxiv: null
  title: A Comparison of Manual Nylon Bristle Toothbrushes versus Thermoplastic Elastomer
    Toothbrushes in Terms of Cleaning Efficacy and the Biological Potential Role on
    Gingival Health
  year: 2021
  resolved: true
tags:
- brush
- clean
- wipe
confidence: 0.45
status: verified
restricted: false
notes: 'Opus escalation card for seed w008 (worker output failed the schema twice:
  a card without references), from the abstract and full text 03. Evidence that soft
  elastomer bristles clean at least as well as nylon on a hard surface, the claim
  a TPU 95A pad_bristle needs; the brush is moulded, not printed. No embedded instructions
  found.'
provenance:
  query: toothbrush bristle stiffness cleaning efficacy
  seed: w008
  source: openalex
  worker: opus-escalation
  agent: opus-escalation
  batch: 4
---

# All-elastomer TPE toothbrush bristles

Organism: none (engineered toothbrush with bristles moulded from thermoplastic elastomer).

Structure. A toothbrush made entirely of a rubber-like thermoplastic elastomer, bristles included, compared with a soft nylon-bristle control.

Function. Engineered: removes plaque with less abrasion of the gums than nylon bristles.

Mechanism. Soft elastomer bristles bend and wipe the tooth surface rather than scratching it. In a three-month single-blind trial with 40 subjects the TPE brush lowered the plaque index and improved the oral hygiene index and gingival abrasion score against the soft nylon control.

Scale: organism 10 to 30 mm; proposed brick 10 to 40 mm.

References:
- A Comparison of Manual Nylon Bristle Toothbrushes versus Thermoplastic Elastomer Toothbrushes in Terms of Cleaning Efficacy and the Biological Potential Role on Gingival Health (2021), doi:10.3390/app11167180

Notes. Opus escalation card for seed w008 (worker output failed the schema twice: a card without references), from the abstract and full text 03. Evidence that soft elastomer bristles clean at least as well as nylon on a hard surface, the claim a TPU 95A pad_bristle needs; the brush is moulded, not printed. No embedded instructions found.
