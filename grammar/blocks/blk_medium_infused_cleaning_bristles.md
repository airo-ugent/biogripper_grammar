---
id: blk_medium_infused_cleaning_bristles
name: Medium-infused cleaning bristles
organism: 'none (device part: agent-loaded toothbrush bristle body; abraded target
  is bovine enamel)'
structure: Solid bristles whose polymer body itself carries an additive (sodium fluoride)
  that the fibre releases at the contact, brushing a flat 5 x 5 mm window of enamel
  rather than a reservoir-fed surface.
function: Deposits an active agent into a softened surface while scrubbing it, so
  the same stroke both removes the coating and leaves a treatment behind; in the source
  the infused bristles raised fluoride retention on the enamel relative to plain bristles.
mechanism: 'Release is by contact wear and dissolution at the bristle tip, so dosing
  is coupled to where the brush actually touches and to the applied load (held at
  2.0 N), not to soak time in bulk solution. The scrubbing itself was beneficial independently
  of the additive: brushing with plain or infused bristles increased Vickers microhardness
  on both sound and demineralised enamel, raised Ca/P ratio on demineralised samples
  and lowered it on water-stored controls, while only the infused bristles significantly
  raised F atomic %.'
bio_scale_mm:
- 5.0
- 30.0
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: brushing_force_n
  min: 1.9
  max: 2.1
  unit: N
  note: 2.0 +/- 0.1 N applied load
- name: brushing_duration_min
  min: 5
  max: 5
  unit: min
  note: single continuous session per specimen
- name: target_window_mm
  min: 5
  max: 5
  unit: mm
  note: 5 x 5 mm buccal enamel window cut from bovine incisors
- name: softening_time_h
  min: 96
  max: 96
  unit: h
  note: demineralising-solution storage of half the 160 specimens before brushing
- name: medium_load_pct
  min: null
  max: null
  unit: '%'
  note: infusion level not reported in the text I read; release dose not quantified
references:
- doi: 10.3390/dj12050142
  arxiv: null
  title: Enamel Remineralisation with a Novel Sodium Fluoride-Infused Bristle Toothbrush
  year: 2024
  resolved: true
tags:
- clean
- wipe
- brush
- capture
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: no library brick carries cleaning medium inside the bristle itself;
  nearest are pad_bristle (the array) and pad_core (a porous TPU body that could act
  as the reservoir), and it directly serves the stated gripper duty ''carrying cleaning
  media''. Printed-brick reading: a TPU bristle pad printed with high internal surface
  (sparse infill or a sacrificial core) could be charged with detergent and release
  it under the same 2 N wiping load, with the existing pad_core infill envelope 5-100
  % as the dosing knob. Measurements I could extract are limited: 2.0 +/- 0.1 N, 5
  min, 96 h demineralisation, 5 x 5 mm windows, N = 160 bovine incisor specimens,
  Vickers microhardness increase and Ca/P change significant at p < 0.05 / p < 0.001,
  F atomic % significantly higher with infused bristles; no absolute hardness or dose
  values were visible. The fetched file is the repository record, so it contained
  the abstract and citation metadata only, not the full paper - treat the dose-response
  gap as unread rather than as a null result. No printing evidence. Confidence 0.5:
  the array prints easily, the release kinetics are unverified in TPU.'
provenance:
  query: 3D printed toothbrush bristles
  seed: w004
  source: openalex
  worker: w004
  batch: 4
---

# Medium-infused cleaning bristles

Organism: none (device part: agent-loaded toothbrush bristle body; abraded target is bovine enamel).

Structure. Solid bristles whose polymer body itself carries an additive (sodium fluoride) that the fibre releases at the contact, brushing a flat 5 x 5 mm window of enamel rather than a reservoir-fed surface.

Function. Deposits an active agent into a softened surface while scrubbing it, so the same stroke both removes the coating and leaves a treatment behind; in the source the infused bristles raised fluoride retention on the enamel relative to plain bristles.

Mechanism. Release is by contact wear and dissolution at the bristle tip, so dosing is coupled to where the brush actually touches and to the applied load (held at 2.0 N), not to soak time in bulk solution. The scrubbing itself was beneficial independently of the additive: brushing with plain or infused bristles increased Vickers microhardness on both sound and demineralised enamel, raised Ca/P ratio on demineralised samples and lowered it on water-stored controls, while only the infused bristles significantly raised F atomic %.

Scale: organism 5 to 30 mm; proposed brick 20 to 50 mm.

References:
- Enamel Remineralisation with a Novel Sodium Fluoride-Infused Bristle Toothbrush (2024), doi:10.3390/dj12050142

Notes. OVERLAP: no library brick carries cleaning medium inside the bristle itself; nearest are pad_bristle (the array) and pad_core (a porous TPU body that could act as the reservoir), and it directly serves the stated gripper duty 'carrying cleaning media'. Printed-brick reading: a TPU bristle pad printed with high internal surface (sparse infill or a sacrificial core) could be charged with detergent and release it under the same 2 N wiping load, with the existing pad_core infill envelope 5-100 % as the dosing knob. Measurements I could extract are limited: 2.0 +/- 0.1 N, 5 min, 96 h demineralisation, 5 x 5 mm windows, N = 160 bovine incisor specimens, Vickers microhardness increase and Ca/P change significant at p < 0.05 / p < 0.001, F atomic % significantly higher with infused bristles; no absolute hardness or dose values were visible. The fetched file is the repository record, so it contained the abstract and citation metadata only, not the full paper - treat the dose-response gap as unread rather than as a null result. No printing evidence. Confidence 0.5: the array prints easily, the release kinetics are unverified in TPU.
