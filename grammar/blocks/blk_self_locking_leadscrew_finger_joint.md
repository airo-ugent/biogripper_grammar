---
id: blk_self_locking_leadscrew_finger_joint
name: Self-locking leadscrew finger joint
organism: None (engineered joint lock; functional analog of the avian digital tendon
  lock)
structure: 'A miniature power-screw stage inside every finger joint: a stainless M2.5
  leadscrew that doubles as the motor output shaft, driving a custom nut whose lateral
  pins seat in the pivot of the phalanx above. Nut, phalanx and palm link form a two-link
  rocker with one variable-length leg.'
function: It flexes and extends the joint under motor power and then holds the pose
  with the motor de-energised, so the hand carries a payload or sustains a squeeze
  with no current. In the Krysalis Hand this moves the load limit from motor torque
  to the mechanical strength of the structure.
mechanism: 'The lock is pure screw geometry: a 0.35 mm lead on a 2.50 mm mean diameter
  gives a 2.55-degree lead angle, far below the roughly 21.8-degree friction angle
  of the dry steel-on-steel pair (µ ≈ 0.42), so fingertip reaction torque cannot back-drive
  the nut. External load is carried as thread compression plus friction rather than
  as motor current, and release requires the motor to overcome that same friction.'
bio_scale_mm:
- 2.5
- 20.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: screw lead
  min: 0.35
  max: 2.0
  unit: mm
  note: 0.35 mm in source; printed version needs a coarser lead, still small compared
    with pi x diameter
- name: screw mean diameter
  min: 2.5
  max: 12.0
  unit: mm
  note: 2.5 mm (M2.5) in source; 6-12 mm proposed for an FDM-printed screw
- name: lead angle
  min: 2.55
  max: 6.0
  unit: deg
  note: source computes 2.55 deg; the printed template should keep it a small fraction
    of the pair's friction angle
- name: friction angle of nut/screw pair
  min: 11.0
  max: 21.83
  unit: deg
  note: 21.83 deg for dry stainless on stainless in source; printed-on-printed pairs
    are lower and must be measured, not assumed
- name: screw length per joint
  min: 16
  max: 20
  unit: mm
  note: 16 mm at DIP/PIP, 20 mm at MCP in source, to trade range of motion against
    joint length
- name: printed segment length
  min: 20
  max: 60
  unit: mm
  note: proposed brick envelope carrying one locked joint
- name: hold capacity
  min: 10
  max: 4530
  unit: g-force
  note: source reports 10 N active squeeze per finger and more than 4.53 kg (10 lb)
    passive payload with motors idle
references:
- doi: 10.48550/arxiv.2504.12967
  arxiv: '2504.12967'
  title: 'Krysalis Hand: A Lightweight, High-Payload, 18-DoF Anthropomorphic End-Effector
    for Robotic Learning and Dexterous Manipulation'
  year: 2025
  resolved: true
- doi: 10.1109/sii58957.2024.10417552
  arxiv: null
  title: External Sensor-less Fingertip Force/Position Estimation Framework for a
    Linkage-based Under-actuated Hand with Self-locking Mechanism
  year: 2024
  resolved: true
tags:
- lock
- grasp
confidence: 0.7
status: verified
restricted: false
notes: 'No organism in this source; kept because it is the closest built joint-lock
  to the mechanism class this seed asked for, and it is the strongest lock-and-hold
  candidate in the whole hit list. bio_scale_mm is the source''s screw (2.50 mm mean
  diameter to 20 mm length) because no specimen is involved; print_scale_mm is my
  proposal. An FDM print cannot resolve a 0.35 mm lead, so the lock must be scaled
  up keeping lead angle well under the printed pair''s friction angle, and verified
  by hand-back-driving the printed nut. No print evidence: the fetched Krysalis full
  text (first 20,000 characters, read here) never names a manufacturing process, material
  or printer, so both evidence lists are deliberately empty. The paper carries a ''Patent
  pending'' notice (UC Davis); flag the IP status. Second reference is abstract-only:
  it detects in real time whether a linkage finger''s passive lock is engaged, which
  is how a printed brick would report its own hold state. Overlaps: parallel function
  to blk_bird_tendon_lock (brick `ratchet`) and to blk_beaded_string jamming (geometric/interference
  holds); no batch-0 card covers a friction-angle lock.'
provenance:
  query: tendon locking mechanism robotic hand passive hold
  seed: s019
  source: s2
  worker: s019
  batch: 1
---

# Self-locking leadscrew finger joint

Organism: None (engineered joint lock; functional analog of the avian digital tendon lock).

Structure. A miniature power-screw stage inside every finger joint: a stainless M2.5 leadscrew that doubles as the motor output shaft, driving a custom nut whose lateral pins seat in the pivot of the phalanx above. Nut, phalanx and palm link form a two-link rocker with one variable-length leg.

Function. It flexes and extends the joint under motor power and then holds the pose with the motor de-energised, so the hand carries a payload or sustains a squeeze with no current. In the Krysalis Hand this moves the load limit from motor torque to the mechanical strength of the structure.

Mechanism. The lock is pure screw geometry: a 0.35 mm lead on a 2.50 mm mean diameter gives a 2.55-degree lead angle, far below the roughly 21.8-degree friction angle of the dry steel-on-steel pair (µ ≈ 0.42), so fingertip reaction torque cannot back-drive the nut. External load is carried as thread compression plus friction rather than as motor current, and release requires the motor to overcome that same friction.

Scale: organism 2.5 to 20 mm; proposed brick 20 to 60 mm.

References:
- Krysalis Hand: A Lightweight, High-Payload, 18-DoF Anthropomorphic End-Effector for Robotic Learning and Dexterous Manipulation (2025), doi:10.48550/arxiv.2504.12967
- External Sensor-less Fingertip Force/Position Estimation Framework for a Linkage-based Under-actuated Hand with Self-locking Mechanism (2024), doi:10.1109/sii58957.2024.10417552

Notes. No organism in this source; kept because it is the closest built joint-lock to the mechanism class this seed asked for, and it is the strongest lock-and-hold candidate in the whole hit list. bio_scale_mm is the source's screw (2.50 mm mean diameter to 20 mm length) because no specimen is involved; print_scale_mm is my proposal. An FDM print cannot resolve a 0.35 mm lead, so the lock must be scaled up keeping lead angle well under the printed pair's friction angle, and verified by hand-back-driving the printed nut. No print evidence: the fetched Krysalis full text (first 20,000 characters, read here) never names a manufacturing process, material or printer, so both evidence lists are deliberately empty. The paper carries a 'Patent pending' notice (UC Davis); flag the IP status. Second reference is abstract-only: it detects in real time whether a linkage finger's passive lock is engaged, which is how a printed brick would report its own hold state. Overlaps: parallel function to blk_bird_tendon_lock (brick `ratchet`) and to blk_beaded_string jamming (geometric/interference holds); no batch-0 card covers a friction-angle lock.
