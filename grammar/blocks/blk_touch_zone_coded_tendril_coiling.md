---
id: blk_touch_zone_coded_tendril_coiling
name: Touch-zone-coded tendril coiling
organism: Passiflora caerulea (blue passion flower), mature tendril
structure: A slender filamentous climbing organ whose length exceeds its diameter
  by more than 100:1, hanging free from the node until it finds a support and functionally
  divisible into four equal zones from base (S1) to apex (S4). The most excitable
  and most compliant tissue sits in the apical zone.
function: Rubbing against a support makes it curl tightly around it, anchoring the
  vine so the stem can grow upward toward light. Between stimuli the same organ sweeps
  through space by circumnutation while elongating, which enlarges the volume it can
  search for a perch.
mechanism: 'Repeated stroking of one zone triggers asymmetric contraction/growth on
  the stimulated side, giving visible movement within seconds and a curl that continues
  for minutes. Fan et al. measured the strongest response in the apical zone, and
  found the stimulated location selects the geometry of the grasp: S1, S2 and S4 stimuli
  curl in a plane while the mid zone S3 produces out-of-plane curling with a self-crossing
  loop. Sensitivity therefore falls with distance from the tip and rises with stimulus
  frequency (Jaffe 1970), which is the control law a zone-tendon printed finger would
  copy.'
bio_scale_mm:
- 20.0
- 150.0
print_scale_mm:
- 40.0
- 140.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
- pneumatic
parameters:
- name: stimulated zone position
  min: 0.25
  max: 1.0
  unit: fraction of length from base
  note: four equal zones S1-S4; planar curl at S1, S2, S4 and out-of-plane self-crossing
    curl at S3 (0.50-0.75)
- name: length-to-diameter ratio
  min: 100
  max: 200
  unit: :1
  note: source states extreme aspect ratios exceeding 100:1
- name: stimulus duration to trigger
  min: 120
  max: 120
  unit: s
  note: back-and-forth rubbing of one zone for 2 min
- name: response onset
  min: 5
  max: 60
  unit: s
  note: 'source: initial movement ''a few seconds'' after stimulus'
- name: response completion window
  min: 300
  max: 900
  unit: s
  note: 15 min of video was needed to cover the whole motion; longer where contact
    was farther from the tip
- name: tendril unit diameter
  min: 1
  max: 2
  unit: mm
  note: from the >100:1 aspect ratio at the reported adult length
- name: number of independently stimulated zones
  min: 2
  max: 4
  unit: count
  note: 'my proposal for a printed finger: one tendon or one chamber per zone, 4 matching
    the biological partition'
references:
- doi: null
  arxiv: '2511.11639'
  title: Image-based Morphological Characterization of Filamentous Biological Structures
    with Non-constant Curvature Shape Feature
  year: 2025
  resolved: true
tags:
- wrap
- conform
- grasp
- reach
confidence: 0.4
status: verified
restricted: false
notes: 'Overlaps blk_tendril_apical_touch_sensitivity (same species, same apical-gradient
  finding) and blk_passion_flower_tendril_thigmotropic_coil: what arXiv 2511.11639
  adds is the stimulus-zone rule (mid-portion touch gives out-of-plane curl with self-crossing,
  base/apex touch gives planar curl) plus the timings, which is a localization law
  for a multi-zone finger rather than a new structure. No source in this seed printed
  anything, so both evidence lists are empty and confidence is for reproducing the
  *response shape*, not the growth actuation. Caveat: the extracted full text has
  numerals stripped by the HTML conversion (tendril length reads ''a length of about  cm'',
  stroking force and frequency blank), so bio_scale_mm [20, 150] mm is my estimate
  from the stated >100:1 aspect ratio plus a typical adult Passiflora tendril, and
  only the aspect ratio, 2 min stimulus, seconds-scale onset and 15 min window are
  hard numbers from the paper. Actuation list is my proposal for a printed analog;
  the paper builds no robot. print_scale_mm 40-140 mm is a cobot continuum finger
  that can encircle 20-60 mm supports. No embedded instructions in the fetched text.'
provenance:
  query: tendril robot
  seed: b022
  source: arxiv
  worker: b022
  batch: 3
---

# Touch-zone-coded tendril coiling

Organism: Passiflora caerulea (blue passion flower), mature tendril.

Structure. A slender filamentous climbing organ whose length exceeds its diameter by more than 100:1, hanging free from the node until it finds a support and functionally divisible into four equal zones from base (S1) to apex (S4). The most excitable and most compliant tissue sits in the apical zone.

Function. Rubbing against a support makes it curl tightly around it, anchoring the vine so the stem can grow upward toward light. Between stimuli the same organ sweeps through space by circumnutation while elongating, which enlarges the volume it can search for a perch.

Mechanism. Repeated stroking of one zone triggers asymmetric contraction/growth on the stimulated side, giving visible movement within seconds and a curl that continues for minutes. Fan et al. measured the strongest response in the apical zone, and found the stimulated location selects the geometry of the grasp: S1, S2 and S4 stimuli curl in a plane while the mid zone S3 produces out-of-plane curling with a self-crossing loop. Sensitivity therefore falls with distance from the tip and rises with stimulus frequency (Jaffe 1970), which is the control law a zone-tendon printed finger would copy.

Scale: organism 20 to 150 mm; proposed brick 40 to 140 mm.

References:
- Image-based Morphological Characterization of Filamentous Biological Structures with Non-constant Curvature Shape Feature (2025), arXiv:2511.11639

Notes. Overlaps blk_tendril_apical_touch_sensitivity (same species, same apical-gradient finding) and blk_passion_flower_tendril_thigmotropic_coil: what arXiv 2511.11639 adds is the stimulus-zone rule (mid-portion touch gives out-of-plane curl with self-crossing, base/apex touch gives planar curl) plus the timings, which is a localization law for a multi-zone finger rather than a new structure. No source in this seed printed anything, so both evidence lists are empty and confidence is for reproducing the *response shape*, not the growth actuation. Caveat: the extracted full text has numerals stripped by the HTML conversion (tendril length reads 'a length of about  cm', stroking force and frequency blank), so bio_scale_mm [20, 150] mm is my estimate from the stated >100:1 aspect ratio plus a typical adult Passiflora tendril, and only the aspect ratio, 2 min stimulus, seconds-scale onset and 15 min window are hard numbers from the paper. Actuation list is my proposal for a printed analog; the paper builds no robot. print_scale_mm 40-140 mm is a cobot continuum finger that can encircle 20-60 mm supports. No embedded instructions in the fetched text.
