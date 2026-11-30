---
id: blk_series_elastic_tendon_tension_block
name: Series-elastic tendon tension block
organism: 'Homo sapiens (mammalian muscle-tendon unit: series elasticity in tendon
  and aponeurosis, with Golgi-tendon-organ style force feedback)'
structure: 'A short compliant stage sits in line between the motor spool and the tendon:
  cable winds on a motor spool, reeves through a moving pulley held in a sliding block,
  and the block compresses a group of four parallel springs on oilless bushings and
  guide pins while a film potentiometer with a spring-loaded plunger reads its travel.'
function: It turns tendon tension into a measurable linear displacement, so the grip
  knows force without any sensor in the finger. Biologically the series elastic element
  does the same job for the nervous system, stretching in proportion to muscle force
  and giving a cheap, robust read on what the digit is pulling against.
mechanism: Tension follows from Hooke's law on the block displacement, scaled by the
  parallel-spring group and the 2:1 pulley; excursion comes from the motor encoder,
  so the pair gives a tension-versus-excursion curve whose features are physically
  interpretable. A slight upward shift marks proximal contact, a sharp slope increase
  with an inflection marks distal contact, and the residual slope after that is how
  much excursion is going into deforming the object, hence relative stiffness. The
  same compliance lets an external disturbance move the block instead of the motor,
  so the finger gives way safely and the joint angles can be reconstructed from the
  model.
bio_scale_mm:
- 70.0
- 115.0
print_scale_mm:
- 30.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
parameters:
- name: module length
  min: 40
  max: 49
  unit: mm
  note: 48.8 mm SEA dimension, arXiv 2509.12969 Table I (unit bracket empty in the
    extracted text; mm inferred)
- name: module width
  min: 24
  max: 29
  unit: mm
  note: 29.0 mm, same table
- name: module height
  min: 14
  max: 18
  unit: mm
  note: 17.6 mm, same table; the target is a 37.1 g module
- name: series spring constant
  min: 2
  max: 5.5
  unit: N/mm
  note: 5.44 effective (four parallel springs times a 2:1 pulley); a printed flexure
    must be designed to a value in this band
- name: max tendon tension
  min: 10
  max: 49
  unit: N
  note: 49 in Table I, unit not printed in the extracted text; N inferred
- name: no-load cable speed
  min: 10
  max: 29
  unit: mm/s
  note: 28.9 in Table I, unit inferred from the label 'No-Load Speed'
- name: pulley ratio on the moving block
  min: 2
  max: 2
  unit: ratio
  note: two-to-one, doubles displacement sensitivity per unit spring travel
- name: block travel (sensing stroke)
  min: null
  max: null
  unit: mm
  note: set by the film potentiometer length and initial position in eq. (2); value
    not in the fetched text, and it caps measurable tension
references:
- doi: null
  arxiv: '2509.12969'
  title: Underactuated Robotic Hand with Grasp State Estimation Using Tendon-Based
    Proprioception
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.8
status: verified
restricted: false
notes: 'Both print-evidence lists are empty because the module in arXiv 2509.12969
  is built from commercial parts (Pololu 380:1 gearmotor with magnetic encoder, Spectra
  Symbol ThinPot, oilless bushings, Dynext PU cable from Amare Ropes) and nothing
  states that any part was printed; the finger''s fingertip surface is cast silicone
  (Shin-Etsu KE-1300T). This is the missing source card for the registry gap spool
  (actuator family) and it is also the force-sensing half of a dxl_joint design. For
  a printed brick the metal springs and ball-screw-free slide would become one PETG
  or TPU leaf-flexure stage, which the sources never tested: the risk is drift and
  creep in a printed flexure, so the spring constant should be re-calibrated on the
  print. The biological framing (series elasticity, Golgi tendon organ) is my own
  analogy; the source only says proprioception is ''internal information about force
  or position in the human muscle-tendon system''. Only one reference because only
  this paper reports the mechanism.'
provenance:
  query: underactuated tendon finger
  seed: s006
  source: arxiv
  worker: s006
  batch: 1
---

# Series-elastic tendon tension block

Organism: Homo sapiens (mammalian muscle-tendon unit: series elasticity in tendon and aponeurosis, with Golgi-tendon-organ style force feedback).

Structure. A short compliant stage sits in line between the motor spool and the tendon: cable winds on a motor spool, reeves through a moving pulley held in a sliding block, and the block compresses a group of four parallel springs on oilless bushings and guide pins while a film potentiometer with a spring-loaded plunger reads its travel.

Function. It turns tendon tension into a measurable linear displacement, so the grip knows force without any sensor in the finger. Biologically the series elastic element does the same job for the nervous system, stretching in proportion to muscle force and giving a cheap, robust read on what the digit is pulling against.

Mechanism. Tension follows from Hooke's law on the block displacement, scaled by the parallel-spring group and the 2:1 pulley; excursion comes from the motor encoder, so the pair gives a tension-versus-excursion curve whose features are physically interpretable. A slight upward shift marks proximal contact, a sharp slope increase with an inflection marks distal contact, and the residual slope after that is how much excursion is going into deforming the object, hence relative stiffness. The same compliance lets an external disturbance move the block instead of the motor, so the finger gives way safely and the joint angles can be reconstructed from the model.

Scale: organism 70 to 115 mm; proposed brick 30 to 50 mm.

References:
- Underactuated Robotic Hand with Grasp State Estimation Using Tendon-Based Proprioception (2025), arXiv:2509.12969

Notes. Both print-evidence lists are empty because the module in arXiv 2509.12969 is built from commercial parts (Pololu 380:1 gearmotor with magnetic encoder, Spectra Symbol ThinPot, oilless bushings, Dynext PU cable from Amare Ropes) and nothing states that any part was printed; the finger's fingertip surface is cast silicone (Shin-Etsu KE-1300T). This is the missing source card for the registry gap spool (actuator family) and it is also the force-sensing half of a dxl_joint design. For a printed brick the metal springs and ball-screw-free slide would become one PETG or TPU leaf-flexure stage, which the sources never tested: the risk is drift and creep in a printed flexure, so the spring constant should be re-calibrated on the print. The biological framing (series elasticity, Golgi tendon organ) is my own analogy; the source only says proprioception is 'internal information about force or position in the human muscle-tendon system'. Only one reference because only this paper reports the mechanism.
