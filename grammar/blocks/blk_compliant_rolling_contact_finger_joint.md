---
id: blk_compliant_rolling_contact_finger_joint
name: Compliant rolling-contact finger joint
organism: Homo sapiens (condylar rolling articulation of the finger metacarpophalangeal
  joint, abstracted)
structure: Anatomically a condylar joint is a rounded convex surface rolling on a
  matching face with ligaments taking up the slack, so nothing is captured on a fixed
  axis. The MERO prosthesis uses that shape directly, its CORE joint putting two rounded
  link faces in contact and holding them together with a compliant element, with no
  pin, no bearing and no hard stop.
function: A condylar articulation transmits the flexor pull while allowing small gliding,
  rotation and lateral give, so the finger survives unexpected side loading. In the
  prosthetic hand the same joint lets the fingers be knocked aside and pulled apart,
  surviving severe disarticulation and violent impact while still performing adaptive
  grasps and in-hand manipulation.
mechanism: Under tendon tension the curved faces roll over each other rather than
  pivot, so the instantaneous centre of rotation moves with the angle and the joint
  softens progressively instead of binding. Because the link ends are held rather
  than captured, a side load rolls the faces apart through a designed range and the
  compliant element draws them back into place, which is what gives compliance in
  several directions from one simple structure. The joint geometry was sized so an
  underactuated tendon chain through it self-adapts during grasp.
bio_scale_mm:
- 15.0
- 30.0
print_scale_mm:
- 12.0
- 35.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- servo
parameters:
- name: rolling face radius
  min: 6
  max: 20
  unit: mm
  note: not reported in the abstract; scales with joint size and sets how far the
    centre of rotation travels
- name: joint length
  min: 12
  max: 35
  unit: mm
  note: finger-joint scale of an anthropomorphic prosthesis
- name: joints per finger
  min: 2
  max: 3
  unit: count
  note: Cheng 2019 underactuated finger has 3 joints and 2 DoF
- name: active DoF per finger
  min: 1
  max: 2
  unit: count
  note: the rest is passive, produced by the joint compliance
- name: lateral roll-off before disarticulation
  min: null
  max: null
  unit: deg
  note: source reports the hand withstands severe disarticulation; the allowed roll-off
    angle is not in the abstract
- name: capture preload holding faces together
  min: null
  max: null
  unit: N
  note: not reported; a printed compliant band or the tendon tension supplies it
references:
- doi: 10.1109/aim.2019.8868520
  arxiv: null
  title: 'The MERO Hand: A Mechanically Robust Anthropomorphic Prosthetic Hand using
    Novel Compliant Rolling Contact Joint'
  year: 2019
  resolved: true
- doi: 10.1109/robio49542.2019.8961650
  arxiv: null
  title: Design of a Highly Compliant Underactuated Prosthetic Hand
  year: 2019
  resolved: true
tags:
- grasp
- wrap
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: bearing-free joint, so it competes with flexure and with dxl_joint
  for the segment family; brief-01.md lists rolling-contact chains under grasp and
  wrap, and seeds s170 and s171 in this batch will likely return near-duplicates,
  so dedupe there. Print scale: one joint plus half of each adjoining link, 12 to
  35 mm. Risk for reproduction: TPU-on-TPU rolling faces will grip rather than roll
  and PETG-on-PETG will wear, so my proposal is hard faces in PETG or PLA with a TPU
  capture band, which no source tested. Abstract-only evidence, no print process,
  material or joint dimension stated, and the condylar framing is my abstraction rather
  than the paper''s claim.'
provenance:
  query: adaptive prosthetic hand compliant fingers
  seed: s202
  source: openalex
  worker: s202
  batch: 1
---

# Compliant rolling-contact finger joint

Organism: Homo sapiens (condylar rolling articulation of the finger metacarpophalangeal joint, abstracted).

Structure. Anatomically a condylar joint is a rounded convex surface rolling on a matching face with ligaments taking up the slack, so nothing is captured on a fixed axis. The MERO prosthesis uses that shape directly, its CORE joint putting two rounded link faces in contact and holding them together with a compliant element, with no pin, no bearing and no hard stop.

Function. A condylar articulation transmits the flexor pull while allowing small gliding, rotation and lateral give, so the finger survives unexpected side loading. In the prosthetic hand the same joint lets the fingers be knocked aside and pulled apart, surviving severe disarticulation and violent impact while still performing adaptive grasps and in-hand manipulation.

Mechanism. Under tendon tension the curved faces roll over each other rather than pivot, so the instantaneous centre of rotation moves with the angle and the joint softens progressively instead of binding. Because the link ends are held rather than captured, a side load rolls the faces apart through a designed range and the compliant element draws them back into place, which is what gives compliance in several directions from one simple structure. The joint geometry was sized so an underactuated tendon chain through it self-adapts during grasp.

Scale: organism 15 to 30 mm; proposed brick 12 to 35 mm.

References:
- The MERO Hand: A Mechanically Robust Anthropomorphic Prosthetic Hand using Novel Compliant Rolling Contact Joint (2019), doi:10.1109/aim.2019.8868520
- Design of a Highly Compliant Underactuated Prosthetic Hand (2019), doi:10.1109/robio49542.2019.8961650

Notes. Overlap: bearing-free joint, so it competes with flexure and with dxl_joint for the segment family; brief-01.md lists rolling-contact chains under grasp and wrap, and seeds s170 and s171 in this batch will likely return near-duplicates, so dedupe there. Print scale: one joint plus half of each adjoining link, 12 to 35 mm. Risk for reproduction: TPU-on-TPU rolling faces will grip rather than roll and PETG-on-PETG will wear, so my proposal is hard faces in PETG or PLA with a TPU capture band, which no source tested. Abstract-only evidence, no print process, material or joint dimension stated, and the condylar framing is my abstraction rather than the paper's claim.
