---
id: blk_cable_triggered_bistable_shell_snap
name: Cable-triggered bistable shell snap finger
organism: none (multistable elastic shell along an exosuit finger, bench mock-up)
structure: A slender elastic shell mounted along a finger link, straight in one stable
  equilibrium and curled in the other, with a cable routed to load it past the snap-through
  point. The shell is the spring, the posture holder and the transmission element
  at once.
function: 'It gives fast finger closure and then holds the new posture with essentially
  no motor effort, decoupling static posture maintenance from active motor control
  - the point of the design is to stop a cable-driven glove from burning current just
  to keep a joint bent. Bench tests on a mock-up finger: closure time 0.53 +/- 0.13
  s across repeated snap-through events, at near-zero motor power while holding.'
mechanism: The cable is used only to trigger snap-through between the stable equilibrium
  states of the shell; once past the energy barrier the shell moves and rests on its
  own, so the motion is governed primarily by shell dynamics rather than by the actuator
  profile. Because the curled state is a true minimum, the joint needs no continuous
  torque to stay closed, and the same trigger in reverse resets it.
bio_scale_mm:
- 40.0
- 80.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: shell length
  min: 40
  max: 90
  unit: mm
  note: one finger link; chosen for a cobot finger, the source gives a mock-up finger
    without dimensions
- name: shell thickness
  min: 0.8
  max: 2.5
  unit: mm
  note: sets the snap barrier and the closure time together with length
- name: curled-state radius
  min: 15
  max: 45
  unit: mm
  note: the closed posture; match to the object diameter to be held
- name: shell width
  min: 6
  max: 20
  unit: mm
  note: wider raises the energy of both states and the force needed to trigger
- name: cable anchor offset
  min: 0
  max: 10
  unit: mm
  note: where the cable pulls relative to the neutral line decides whether the trigger
    loads bending or stretching
- name: trigger stroke
  min: 2
  max: 15
  unit: mm
  note: cable travel needed to cross the barrier; derived from the snap-through geometry
- name: number of stable states
  min: 2
  max: 3
  unit: count
  note: multistable shells can hold more than two postures, which is what makes the
    power saving
references:
- doi: 10.1109/biorob66782.2026.11681207
  arxiv: null
  title: 'A Hybrid Cable-Driven Actuation System for Exosuits Exploiting Multistable
    Elastic Shells: Design and Preliminary Validation'
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- lock
- stiffen
confidence: 0.7
status: verified
restricted: false
notes: 'This is the seed''s mechanism class written as a gripper element, and it is
  the only hit here that reports a timing measurement: finger closure time 0.53 +/-
  0.13 s over repeated snap-through events, with posture holding at near-zero motor
  power. No snap force in N is given in the abstract, and no geometry, material or
  print process is stated (bench tests on a mock-up finger; the shell material is
  not named in what I have), so both print-evidence lists are empty rather than guessed.
  Overlap: it is the slap-strip mechanism with the trigger built in, and it sits between
  the library''s route (tendon) bricks and tip_bistable, but unlike tip_bistable the
  two states are a whole-link straight-versus-curl of the finger, not a lobe pinch,
  and it is tendon-triggered rather than host-jaw triggered. Carded from the abstract
  alone - the venue field lists a 2022 BioRob conference while the record year is
  2026 and the DOI is a 2026 IEEE BioRob id, so I have taken the year and DOI verbatim
  from the hit and flag the venue mismatch as a metadata doubt. Confidence is the
  highest in this set because a straight-to-curled bistable strip printed in PETG
  or TPU 95A along a finger link is a routine print and the payoff (holding a posture
  with no torque) is directly useful for a cleaning gripper that must stay closed
  for a long wipe stroke.'
provenance:
  query: slap bracelet bistable
  seed: s019
  source: openalex
  worker: s019
  batch: 4
---

# Cable-triggered bistable shell snap finger

Organism: none (multistable elastic shell along an exosuit finger, bench mock-up).

Structure. A slender elastic shell mounted along a finger link, straight in one stable equilibrium and curled in the other, with a cable routed to load it past the snap-through point. The shell is the spring, the posture holder and the transmission element at once.

Function. It gives fast finger closure and then holds the new posture with essentially no motor effort, decoupling static posture maintenance from active motor control - the point of the design is to stop a cable-driven glove from burning current just to keep a joint bent. Bench tests on a mock-up finger: closure time 0.53 +/- 0.13 s across repeated snap-through events, at near-zero motor power while holding.

Mechanism. The cable is used only to trigger snap-through between the stable equilibrium states of the shell; once past the energy barrier the shell moves and rests on its own, so the motion is governed primarily by shell dynamics rather than by the actuator profile. Because the curled state is a true minimum, the joint needs no continuous torque to stay closed, and the same trigger in reverse resets it.

Scale: organism 40 to 80 mm; proposed brick 40 to 90 mm.

References:
- A Hybrid Cable-Driven Actuation System for Exosuits Exploiting Multistable Elastic Shells: Design and Preliminary Validation (2026), doi:10.1109/biorob66782.2026.11681207

Notes. This is the seed's mechanism class written as a gripper element, and it is the only hit here that reports a timing measurement: finger closure time 0.53 +/- 0.13 s over repeated snap-through events, with posture holding at near-zero motor power. No snap force in N is given in the abstract, and no geometry, material or print process is stated (bench tests on a mock-up finger; the shell material is not named in what I have), so both print-evidence lists are empty rather than guessed. Overlap: it is the slap-strip mechanism with the trigger built in, and it sits between the library's route (tendon) bricks and tip_bistable, but unlike tip_bistable the two states are a whole-link straight-versus-curl of the finger, not a lobe pinch, and it is tendon-triggered rather than host-jaw triggered. Carded from the abstract alone - the venue field lists a 2022 BioRob conference while the record year is 2026 and the DOI is a 2026 IEEE BioRob id, so I have taken the year and DOI verbatim from the hit and flag the venue mismatch as a metadata doubt. Confidence is the highest in this set because a straight-to-curled bistable strip printed in PETG or TPU 95A along a finger link is a routine print and the payoff (holding a posture with no torque) is directly useful for a cleaning gripper that must stay closed for a long wipe stroke.
