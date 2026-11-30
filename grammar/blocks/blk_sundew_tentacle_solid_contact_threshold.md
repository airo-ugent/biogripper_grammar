---
id: blk_sundew_tentacle_solid_contact_threshold
name: Sundew tentacle solid-contact threshold gate
organism: Drosera capensis (Cape sundew) — tentacle head receptor and its bending
  trigger
structure: The swollen glandular head at the tip of each mobile tentacle generates
  a receptor potential that must fire a short train of action potentials before the
  stalk inflects; marginal tentacles give fast local signals, central inner tentacles
  a slower signal that spreads into the blade.
function: 'It filters which loads are worth a bending response, so rain does not spend
  the trap''s movement: a water drop gives a hyperpolarisation, few or no action potentials
  and no enzyme release, while touch, chitin, ammonium or live prey give a depolarising
  receptor potential, a train of spikes and bending.'
mechanism: 'Threshold plus repetition gates the output: one event is not enough, a
  series of action potentials is required to start an inflection, a touched tentacle
  keeps a calcium memory of the touch, and the number of incoming signals decides
  whether the response stays local or becomes a global convulsive closing. The gate
  is biochemical — an inactive jasmonate pathway leaves water unresponded to — not
  a surface texture.'
bio_scale_mm:
- 0.5
- 3.0
print_scale_mm:
- 10.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: flag_length_mm
  min: 6
  max: 20
  unit: mm
  note: printed sensing element that replaces the tentacle head
- name: flag_thickness_mm
  min: 0.8
  max: 2
  unit: mm
  note: sets the solid-versus-liquid discrimination through bending stiffness
- name: trip_deflection_mm
  min: 1
  max: 5
  unit: mm
  note: proposed travel before the latch engages
- name: arming_stroke_count
  min: 2
  max: 5
  unit: count
  note: the sources say a series of action potentials is needed and that repeated
    wounding makes the response non-localised, but give no number
- name: latch_reset_travel_mm
  min: 0.5
  max: 3
  unit: mm
  note: backlash before the ratchet pawl can re-engage
- name: memory_hold_time_s
  min: null
  max: null
  unit: s
  note: the touched tentacle memorised its stimulus and answered during recovery;
    the sources give no duration
references:
- doi: 10.3390/plants12091820
  arxiv: null
  title: 'Water Cannot Activate Traps of the Carnivorous Sundew Plant Drosera capensis:
    On the Trail of Darwin’s 150-Years-Old Mystery'
  year: 2023
  resolved: true
- doi: 10.1111/nph.14352
  arxiv: null
  title: The role of electrical and jasmonate signalling in the recognition of captured
    prey in the carnivorous sundew plant Drosera capensis.
  year: 2017
  resolved: true
- doi: 10.1016/j.jplph.2026.154832
  arxiv: null
  title: Different types of electrical and calcium signals have different susceptibility
    to diethyl ether anaesthesia in carnivorous sundew plants.
  year: 2026
  resolved: true
- doi: 10.3390/plants11233212
  arxiv: null
  title: Snatching Sundews—Analysis of Tentacle Movement in Two Species of Drosera
    in Terms of Response Rate, Response Time, and Speed of Movement
  year: 2022
  resolved: true
tags:
- lock
- clean
- scrape
- brush
confidence: 0.45
status: verified
restricted: false
notes: 'Overlaps blk_bird_tendon_lock and the ratchet family on the counting element,
  and blk_tendril_apical_touch_sensitivity (Passiflora) on graded touch sensitivity,
  but adds a negative filter the library does not have: a pure ratchet ignores every
  under-threshold tap, where the sundew still keeps a memory of them. Printed as a
  monolithic TPU compliant flag with a pawl, sized so a cloth or liquid load cannot
  deflect it to the trip point while a solid obstruction can; the use case is a wiping
  scraper that drops to full scrape only on repeated solid contact and never on a
  wet stroke, so the pad does not dig into a soft surface. Confidence is capped because
  the biological discrimination lives in signal transduction, not mechanics — a print
  can copy the force threshold and the stroke counter, but a water bead can still
  wet and pull the flag, so the analogue is imperfect. No print evidence, so both
  evidence lists are empty.'
provenance:
  query: sundew tentacle prey capture bending
  seed: b020
  source: s2
  worker: b020
  batch: 3
---

# Sundew tentacle solid-contact threshold gate

Organism: Drosera capensis (Cape sundew) — tentacle head receptor and its bending trigger.

Structure. The swollen glandular head at the tip of each mobile tentacle generates a receptor potential that must fire a short train of action potentials before the stalk inflects; marginal tentacles give fast local signals, central inner tentacles a slower signal that spreads into the blade.

Function. It filters which loads are worth a bending response, so rain does not spend the trap's movement: a water drop gives a hyperpolarisation, few or no action potentials and no enzyme release, while touch, chitin, ammonium or live prey give a depolarising receptor potential, a train of spikes and bending.

Mechanism. Threshold plus repetition gates the output: one event is not enough, a series of action potentials is required to start an inflection, a touched tentacle keeps a calcium memory of the touch, and the number of incoming signals decides whether the response stays local or becomes a global convulsive closing. The gate is biochemical — an inactive jasmonate pathway leaves water unresponded to — not a surface texture.

Scale: organism 0.5 to 3 mm; proposed brick 10 to 30 mm.

References:
- Water Cannot Activate Traps of the Carnivorous Sundew Plant Drosera capensis: On the Trail of Darwin’s 150-Years-Old Mystery (2023), doi:10.3390/plants12091820
- The role of electrical and jasmonate signalling in the recognition of captured prey in the carnivorous sundew plant Drosera capensis. (2017), doi:10.1111/nph.14352
- Different types of electrical and calcium signals have different susceptibility to diethyl ether anaesthesia in carnivorous sundew plants. (2026), doi:10.1016/j.jplph.2026.154832
- Snatching Sundews—Analysis of Tentacle Movement in Two Species of Drosera in Terms of Response Rate, Response Time, and Speed of Movement (2022), doi:10.3390/plants11233212

Notes. Overlaps blk_bird_tendon_lock and the ratchet family on the counting element, and blk_tendril_apical_touch_sensitivity (Passiflora) on graded touch sensitivity, but adds a negative filter the library does not have: a pure ratchet ignores every under-threshold tap, where the sundew still keeps a memory of them. Printed as a monolithic TPU compliant flag with a pawl, sized so a cloth or liquid load cannot deflect it to the trip point while a solid obstruction can; the use case is a wiping scraper that drops to full scrape only on repeated solid contact and never on a wet stroke, so the pad does not dig into a soft surface. Confidence is capped because the biological discrimination lives in signal transduction, not mechanics — a print can copy the force threshold and the stroke counter, but a water bead can still wet and pull the flag, so the analogue is imperfect. No print evidence, so both evidence lists are empty.
