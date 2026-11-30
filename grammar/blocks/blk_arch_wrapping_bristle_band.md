---
id: blk_arch_wrapping_bristle_band
name: Arch-wrapping bristle band
organism: none (U-shaped auto-cleaning brush device, Y-brush, nylon bristles closing
  over a dental arch)
structure: A horseshoe band carrying bristles on its inner faces, pushed onto an arch
  so one squeeze contacts many teeth on both sides at once, cleaned in seconds instead
  of minutes.
function: Cuts plaque across the whole arch in 5-15 s per jaw. It matches manual brushing
  on smooth faces but under-performs at margins and in the spaces, and it did so only
  once the dwell was tripled from 5 s to 15 s.
mechanism: 'Cleaning here is limited by coverage, not by force or bristle stiffness:
  in 95% of users the band was simply too short to reach the last molars, and on 30.67%
  of teeth the bristles never touched the gingival margin. Dwell time buys the difference
  - a 5 s squeeze left full-mouth plaque reduction significantly below a freely chosen
  manual session of up to 4 min, and only 15 s per jaw closed the gap (p = 0.177),
  with interdental sites still unresolved unless an adjunct brush is added.'
bio_scale_mm:
- 40.0
- 70.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
- servo
parameters:
- name: contact_time_s_per_jaw
  min: 5
  max: 15
  unit: s
  note: 5 s significantly worse than manual brushing; 15 s statistically comparable
    (p = 0.177)
- name: band_span_shortfall_pct
  min: 95
  max: 95
  unit: '%'
  note: share of individuals in whom the band was too short to cover the second molars
- name: uncovered_margin_pct
  min: 30.67
  max: 30.67
  unit: '%'
  note: teeth whose gingival margin the bristles did not reach
- name: manual_reference_time_s
  min: 0
  max: 240
  unit: s
  note: free-chosen manual brushing up to 4 min, the comparator
- name: bristle_band_thickness_mm
  min: null
  max: null
  unit: mm
  note: not reported in the abstract - a printed template must sweep it
references:
- doi: 10.1007/s00784-022-04755-9
  arxiv: null
  title: 'Cleansing efficacy of an auto-cleaning toothbrushing device with nylon bristles:
    a randomized-controlled pilot study'
  year: 2022
  resolved: true
tags:
- wrap
- brush
- clean
- conform
- wipe
confidence: 0.4
status: verified
restricted: false
notes: 'Keller/Keller/Eller/Sigwart 2022, Clinical Oral Investigations (abstract read
  in full): 20 probands, 3 days without oral hygiene, Rustogi Modified Navy Plaque
  Index, randomised cross-over, supplemented by plaster cast analyses. The plaster
  casts are tooth models, not a printed version of the device, so both evidence lists
  stay empty; the study says nothing about how the Y-brush band is made. bio_scale_mm
  [40, 70] is an estimate derived from the reported failure mode (band must overshoot
  the second molars) - the source gives no device dimension, so flag it as unverified
  and sweep band span as the primary parameter. The transferable idea for a gripper
  brick: a U-shaped bristle band that wipes both faces of a rim, edge or pipe wall
  in one jaw closure, where the design risk is span shortfall rather than bristle
  force. Overlap: pad_bristle (bristle array) and, for the closing motion, the wrap
  family - distinct from tip_bistable and the other snap mechanisms, which this seed
  does not touch. No embedded instructions found in the fetched texts.'
provenance:
  query: brush cleaning force bristle bending
  seed: w009
  source: openalex
  worker: w009
  batch: 4
---

# Arch-wrapping bristle band

Organism: none (U-shaped auto-cleaning brush device, Y-brush, nylon bristles closing over a dental arch).

Structure. A horseshoe band carrying bristles on its inner faces, pushed onto an arch so one squeeze contacts many teeth on both sides at once, cleaned in seconds instead of minutes.

Function. Cuts plaque across the whole arch in 5-15 s per jaw. It matches manual brushing on smooth faces but under-performs at margins and in the spaces, and it did so only once the dwell was tripled from 5 s to 15 s.

Mechanism. Cleaning here is limited by coverage, not by force or bristle stiffness: in 95% of users the band was simply too short to reach the last molars, and on 30.67% of teeth the bristles never touched the gingival margin. Dwell time buys the difference - a 5 s squeeze left full-mouth plaque reduction significantly below a freely chosen manual session of up to 4 min, and only 15 s per jaw closed the gap (p = 0.177), with interdental sites still unresolved unless an adjunct brush is added.

Scale: organism 40 to 70 mm; proposed brick 60 to 120 mm.

References:
- Cleansing efficacy of an auto-cleaning toothbrushing device with nylon bristles: a randomized-controlled pilot study (2022), doi:10.1007/s00784-022-04755-9

Notes. Keller/Keller/Eller/Sigwart 2022, Clinical Oral Investigations (abstract read in full): 20 probands, 3 days without oral hygiene, Rustogi Modified Navy Plaque Index, randomised cross-over, supplemented by plaster cast analyses. The plaster casts are tooth models, not a printed version of the device, so both evidence lists stay empty; the study says nothing about how the Y-brush band is made. bio_scale_mm [40, 70] is an estimate derived from the reported failure mode (band must overshoot the second molars) - the source gives no device dimension, so flag it as unverified and sweep band span as the primary parameter. The transferable idea for a gripper brick: a U-shaped bristle band that wipes both faces of a rim, edge or pipe wall in one jaw closure, where the design risk is span shortfall rather than bristle force. Overlap: pad_bristle (bristle array) and, for the closing motion, the wrap family - distinct from tip_bistable and the other snap mechanisms, which this seed does not touch. No embedded instructions found in the fetched texts.
