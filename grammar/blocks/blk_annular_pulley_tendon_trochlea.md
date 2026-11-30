---
id: blk_annular_pulley_tendon_trochlea
name: Annular pulley tendon trochlea
organism: Homo sapiens (finger flexor sheath, A1 and A3 bands)
structure: 'Ring-like, essentially inextensible bands of the fibro-osseous flexor
  sheath crammed over the two gliding tendons against the bone: the A1 band at the
  level of the proximal joint and volar plate, the A3 band directly over the proximal
  interphalangeal joint, with cruciate bands C1 and C2 between them.'
function: They keep the tendons against the phalangeal contour so a straight cable
  pull becomes flexion at the joint, and let the tendons glide with little friction.
  The A3 band also works as a trochlea that pushes the volar plate palmarward and
  so reshapes the congruent surface of the joint.
mechanism: 'A hoop fixed to bone on both sides of the joint axis wraps a tensioned
  cable around a larger arc than the cable would take unsupported, and tendon tension
  tightens the hoop onto the curved bone, so the flexion moment arm stays near the
  phalangeal surface. Cut the band and the cable bows outward: excursion returns but
  the mechanical advantage and the smooth proximal-to-distal flexion cascade are lost,
  which is exactly what an A1 release trades away to stop a triggering tendon.'
bio_scale_mm:
- 4.0
- 25.0
print_scale_mm:
- 8.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: tendon channel diameter
  min: 1.0
  max: 3.0
  unit: mm
  note: band bore sized to route.yaml channel_mm and to TENDON_MIN_CHANNEL = 1.0 mm
    for nylon_0_7 (biogripper/grammar/validate.py:28)
- name: channel offset from the joint axis
  min: 0
  max: 6
  unit: mm
  note: route.yaml offset_mm span; this is the preserved flexion moment arm
- name: band width along the segment
  min: 2
  max: 6
  unit: mm
  note: estimate; no source in this seed gives the A1 or A3 band width
- name: constricting bands per joint
  min: 1
  max: 3
  unit: count
  note: annular band over the joint plus cruciate C1/C2 between (Ichigaya 2025, fig.
    1)
- name: band circumferential coverage of the channel
  min: 50
  max: 100
  unit: '%'
  note: design parameter; the anatomical band is a partial ring closed by bone and
    pad
- name: release slot length
  min: 0
  max: 100
  unit: '% of band width'
  note: A1 is released by a longitudinal cut (Mungalpara 2025); printed analogue is
    a slit band that snaps on for assembly
- name: spacing to the next band
  min: 8
  max: 25
  unit: mm
  note: estimate from human proximal and middle phalanx length
references:
- doi: 10.1007/s12565-025-00887-6
  arxiv: null
  title: 'Anatomical relationship between the vinculum breve derived from the flexor
    digitorum superficialis tendon and the volar plate in the proximal interphalangeal
    joint of the hand: variation in the distribution of attachments'
  year: 2025
  resolved: true
- doi: 10.1177/15589447251350167
  arxiv: null
  title: Evaluating Outcomes of Flexor Tendon Excision During Trigger Finger Release
  year: 2025
  resolved: true
- doi: 10.13107/jocr.2025.v15.i12.6450
  arxiv: null
  title: 'Flexor Tendon Injuries in Zone 3: A Comprehensive Review and Case Report
    on Flexor Digitorum Profundus Rupture of the Middle Finger'
  year: 2025
  resolved: true
tags:
- grasp
confidence: 0.8
status: verified
restricted: false
notes: 'Registry gap: route (tendon, biology ''intersegmental muscle bands'', sources
  empty) has no source card and this is the strongest candidate in the seed - an anatomical
  guide band over a joint rather than a plain channel. spool is the winch; the pulley
  is its biological counterpart. Honest attribution: the sources state that the A3
  trochlea transmits superficialis and profundus tension and protrudes the volar plate
  (Ichigaya 2025, citing Saito et al. 2012) and that A1 is cut lengthwise (Mungalpara
  2025; Baidya 2025, 8551 releases); the bowstringing and moment-arm reading in ''mechanism''
  is my mechanical interpretation, not a quoted finding. Criterion 1 is met only by
  a mechanical argument: a 2 mm PETG band around a 1.5 mm nylon cord prints as one
  part with a bored channel, TPU liner optional. No source printed a pulley here.'
provenance:
  query: hybrid servo tendon finger proximal joint
  seed: s166
  source: s2
  worker: s166
  batch: 1
---

# Annular pulley tendon trochlea

Organism: Homo sapiens (finger flexor sheath, A1 and A3 bands).

Structure. Ring-like, essentially inextensible bands of the fibro-osseous flexor sheath crammed over the two gliding tendons against the bone: the A1 band at the level of the proximal joint and volar plate, the A3 band directly over the proximal interphalangeal joint, with cruciate bands C1 and C2 between them.

Function. They keep the tendons against the phalangeal contour so a straight cable pull becomes flexion at the joint, and let the tendons glide with little friction. The A3 band also works as a trochlea that pushes the volar plate palmarward and so reshapes the congruent surface of the joint.

Mechanism. A hoop fixed to bone on both sides of the joint axis wraps a tensioned cable around a larger arc than the cable would take unsupported, and tendon tension tightens the hoop onto the curved bone, so the flexion moment arm stays near the phalangeal surface. Cut the band and the cable bows outward: excursion returns but the mechanical advantage and the smooth proximal-to-distal flexion cascade are lost, which is exactly what an A1 release trades away to stop a triggering tendon.

Scale: organism 4 to 25 mm; proposed brick 8 to 30 mm.

References:
- Anatomical relationship between the vinculum breve derived from the flexor digitorum superficialis tendon and the volar plate in the proximal interphalangeal joint of the hand: variation in the distribution of attachments (2025), doi:10.1007/s12565-025-00887-6
- Evaluating Outcomes of Flexor Tendon Excision During Trigger Finger Release (2025), doi:10.1177/15589447251350167
- Flexor Tendon Injuries in Zone 3: A Comprehensive Review and Case Report on Flexor Digitorum Profundus Rupture of the Middle Finger (2025), doi:10.13107/jocr.2025.v15.i12.6450

Notes. Registry gap: route (tendon, biology 'intersegmental muscle bands', sources empty) has no source card and this is the strongest candidate in the seed - an anatomical guide band over a joint rather than a plain channel. spool is the winch; the pulley is its biological counterpart. Honest attribution: the sources state that the A3 trochlea transmits superficialis and profundus tension and protrudes the volar plate (Ichigaya 2025, citing Saito et al. 2012) and that A1 is cut lengthwise (Mungalpara 2025; Baidya 2025, 8551 releases); the bowstringing and moment-arm reading in 'mechanism' is my mechanical interpretation, not a quoted finding. Criterion 1 is met only by a mechanical argument: a 2 mm PETG band around a 1.5 mm nylon cord prints as one part with a bored channel, TPU liner optional. No source printed a pulley here.
