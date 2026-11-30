---
id: blk_tendon_locked_ribbon_ratchet
name: Tendon-locked ribbon ratchet
organism: Passer Aves (perching birds), digital flexor tendons with the flexor perforation
  and ridged pulley groove of the tarsus
structure: One flexor tendon runs through a bony groove with a ridged floor while
  a second tendon crosses it through the flexor perforation, so one muscle mass pulls
  several digits in sequence. The uninnervated toes are held by passive elastic connective
  tissue rather than dedicated muscles.
function: Sitting down tensions the flexor tendons and locks the toes around a branch,
  holding a perch grip all but muscle-free; an extensor contraction lifting the tendon
  out of the groove releases it. The routing also lets a single actuator close several
  digits, with grip scaling to body mass.
mechanism: 'Grip is self-triggered by joint angle - the bird sinks onto the perch
  and geometry tensions the tendon, which is the passive trigger a tendon-pulled snap
  ribbon wants. Locking is directional and friction-based: tendon feeds out through
  the perforation but cannot back over the ridged groove floor, so the loop shortens
  and the digits fold until ridge friction carries the tension.'
bio_scale_mm:
- 20.0
- 150.0
print_scale_mm:
- 25.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- host_jaw
parameters:
- name: ridge_pitch_mm
  min: 1.6
  max: 3
  unit: mm
  note: carried from the library ratchet brick as a printable starting range, NOT
    from this review
- name: tooth_count
  min: 6
  max: 24
  unit: count
  note: my proposal for a printed strip ratchet
- name: ridge_depth_mm
  unit: mm
  note: sets slip load of the groove; not reported
- name: wrap_angle_deg
  unit: deg
  note: friction-based lock, so wrap angle is the free variable in a print
- name: release_force_N
  unit: N
  note: review states only that perching force scales with body mass
references:
- doi: 10.3390/mi14091772
  arxiv: null
  title: Bioinspiration and Biomimetic Art in Robotic Grippers
  year: 2023
  resolved: true
tags:
- grasp
- lock
- stiffen
- wrap
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: restates brick ratchet (blk_bird_tendon_lock, blk_resettable_perching_tendon_lock_ratchet).
  Kept because the seed''s most on-query hit - Li et al. 2024, ''A tendon-driven actuator
  with cantilever initiated variable stiffness used for robotic fingers'', doi 10.1016/j.mechmachtheory.2024.105730
  - arrived with an EMPTY abstract and no text_file, so the session rule forbids citing
  it: this review is the only citable tendon-driven evidence here. Useful transfer:
  pair a tendon-pulled snap with a perching lock so a PETG/PLA snap ribbon holds closed
  with no current. No geometry, force, print process or timing anywhere in this survey,
  so no snap force (N) or snap time (ms) is recorded; primary perching-mechanics papers
  are not in this hit list.'
provenance:
  query: tendon-driven snap-through gripper
  seed: s017
  source: openalex
  worker: s017
  batch: 4
---

# Tendon-locked ribbon ratchet

Organism: Passer Aves (perching birds), digital flexor tendons with the flexor perforation and ridged pulley groove of the tarsus.

Structure. One flexor tendon runs through a bony groove with a ridged floor while a second tendon crosses it through the flexor perforation, so one muscle mass pulls several digits in sequence. The uninnervated toes are held by passive elastic connective tissue rather than dedicated muscles.

Function. Sitting down tensions the flexor tendons and locks the toes around a branch, holding a perch grip all but muscle-free; an extensor contraction lifting the tendon out of the groove releases it. The routing also lets a single actuator close several digits, with grip scaling to body mass.

Mechanism. Grip is self-triggered by joint angle - the bird sinks onto the perch and geometry tensions the tendon, which is the passive trigger a tendon-pulled snap ribbon wants. Locking is directional and friction-based: tendon feeds out through the perforation but cannot back over the ridged groove floor, so the loop shortens and the digits fold until ridge friction carries the tension.

Scale: organism 20 to 150 mm; proposed brick 25 to 90 mm.

References:
- Bioinspiration and Biomimetic Art in Robotic Grippers (2023), doi:10.3390/mi14091772

Notes. Overlap: restates brick ratchet (blk_bird_tendon_lock, blk_resettable_perching_tendon_lock_ratchet). Kept because the seed's most on-query hit - Li et al. 2024, 'A tendon-driven actuator with cantilever initiated variable stiffness used for robotic fingers', doi 10.1016/j.mechmachtheory.2024.105730 - arrived with an EMPTY abstract and no text_file, so the session rule forbids citing it: this review is the only citable tendon-driven evidence here. Useful transfer: pair a tendon-pulled snap with a perching lock so a PETG/PLA snap ribbon holds closed with no current. No geometry, force, print process or timing anywhere in this survey, so no snap force (N) or snap time (ms) is recorded; primary perching-mechanics papers are not in this hit list.
