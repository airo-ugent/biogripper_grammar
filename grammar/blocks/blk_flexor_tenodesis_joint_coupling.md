---
id: blk_flexor_tenodesis_joint_coupling
name: Flexor tenodesis joint coupling
organism: Homo sapiens (finger flexor tendons anchored to phalangeal bone)
structure: One continuous, nearly inextensible cable running from the forearm across
  the wrist and the proximal finger joint into the distal phalanx, with a superficial
  and a deep tendon crossing the finger joints in series. In the tenodesis operation
  the tendons are deliberately sutured onto the neck of the remaining proximal phalanx,
  giving the cable a fixed distal end.
function: Extending the proximal joint tightens the cable and closes the joints distal
  to it with no muscle or motor acting there; fingers flexing under passive wrist
  extension is the clinical sign that the cable is intact. A rock climber amputated
  at the proximal phalanx necks of all long fingers regained 10-0-100 deg of proximal-joint
  motion this way and did full body-weight pull-ups on a 10 mm deep edge.
mechanism: 'Cable inextensibility plus a wrapping path: opening the proximal joint
  lengthens the path the cable must span, and the extra length can only come from
  flexing the distal joint until the anchor, the wrap geometry or the joint ligaments
  stall it. Elongation or rupture of the cable abolishes the coupling (absent tenodesis
  effect on passive wrist extension), and restoring continuity restores the digital
  flexion cascade.'
bio_scale_mm:
- 10.0
- 100.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
- servo
- host_jaw
parameters:
- name: driving proximal-joint arc
  min: 10
  max: 100
  unit: deg
  note: 'Schweizer 2024: extension-flexion 10-0-100 deg at the metacarpophalangeal
    joint after tenodesis'
- name: held edge depth under load
  min: 10
  max: 20
  unit: mm
  note: 'Schweizer 2024: body-weight pull-ups on 1 cm deep holds, 50 kg on a 2 cm
    deep hold'
- name: total active motion of the coupled finger
  min: 105
  max: 230
  unit: deg
  note: 105 deg at one joint (Johnson 2023, 5/100) vs total active motion 230 deg
    after cable repair (Mungalpara 2025)
- name: anchor offset from the joint axis
  min: 2
  max: 10
  unit: mm
  note: 'my design parameter, estimate: sets the sign and size of the coupling'
- name: coupling gain
  min: 0.3
  max: 1.0
  unit: deg distal per deg proximal
  note: estimate; no source in this seed reports the ratio
- name: core strand count of the cable splice
  min: 4
  max: 6
  unit: strands
  note: 'four-strand cruciate core plus circumferential epitendinous suture (Mungalpara
    2025); printed analogue: braided cord terminated in a printed eye'
- name: segment pitch of the coupled chain
  min: 20
  max: 50
  unit: mm
  note: dxl_joint pitch_mm span (grammar/bricks/dxl_joint.yaml), which bounds how
    far a tendon anchor may sit from the last servo joint
references:
- doi: 10.1016/j.hansur.2024.101685
  arxiv: null
  title: Proximal phalanx flexor tendon tenodesis after severe frostbite in a rock
    climber.
  year: 2024
  resolved: true
- doi: 10.13107/jocr.2025.v15.i12.6450
  arxiv: null
  title: 'Flexor Tendon Injuries in Zone 3: A Comprehensive Review and Case Report
    on Flexor Digitorum Profundus Rupture of the Middle Finger'
  year: 2025
  resolved: true
- doi: 10.1016/j.jht.2022.12.005
  arxiv: null
  title: 'Use of a relative motion flexion orthosis with dorsal hood to protect a
    middle phalanx finger fracture and zone III extensor tendon repair, while correcting
    a secondary fixed flexion proximal interphalangeal joint flexion contracture:
    A case report.'
  year: 2023
  resolved: true
tags:
- grasp
- wrap
- lock
confidence: 0.85
status: verified
restricted: false
notes: 'Directly on-class: the grammar allows a servo proximal joint with a tendon-driven
  distal chain by requiring the tendon anchor to be distal of the last dxl_joint (biogripper/grammar/validate.py:442),
  and a tenodesis anchor is precisely that element - the Dynamixel sets the proximal
  angle and the cable closes the rest with zero motor there. Decision D7 says a dxl_joint
  segment carries its servo and needs no tendon (grammar/rules.py:26), so this card
  belongs on the segment distal to it. Overlaps: ratchet (avian tendon lock) also
  holds without power but by a catch, not by wrap geometry; route and spool are its
  hardware; also relevant to the biarticular-coupling seed s168. Doubts: the clinical
  sources give angles and outcomes but no tension, pretension or stiffness, so cable
  pretension is a free parameter to sweep, and a printed tenodesis needs a positive
  anchor boss rather than a suture knot. Johnson 2023 is a hand-therapy splint (relative
  motion orthosis with dorsal hood) that runs on this coupling; cited for the joint-angle
  numbers, not as anatomy.'
provenance:
  query: hybrid servo tendon finger proximal joint
  seed: s166
  source: s2
  worker: s166
  batch: 1
---

# Flexor tenodesis joint coupling

Organism: Homo sapiens (finger flexor tendons anchored to phalangeal bone).

Structure. One continuous, nearly inextensible cable running from the forearm across the wrist and the proximal finger joint into the distal phalanx, with a superficial and a deep tendon crossing the finger joints in series. In the tenodesis operation the tendons are deliberately sutured onto the neck of the remaining proximal phalanx, giving the cable a fixed distal end.

Function. Extending the proximal joint tightens the cable and closes the joints distal to it with no muscle or motor acting there; fingers flexing under passive wrist extension is the clinical sign that the cable is intact. A rock climber amputated at the proximal phalanx necks of all long fingers regained 10-0-100 deg of proximal-joint motion this way and did full body-weight pull-ups on a 10 mm deep edge.

Mechanism. Cable inextensibility plus a wrapping path: opening the proximal joint lengthens the path the cable must span, and the extra length can only come from flexing the distal joint until the anchor, the wrap geometry or the joint ligaments stall it. Elongation or rupture of the cable abolishes the coupling (absent tenodesis effect on passive wrist extension), and restoring continuity restores the digital flexion cascade.

Scale: organism 10 to 100 mm; proposed brick 40 to 120 mm.

References:
- Proximal phalanx flexor tendon tenodesis after severe frostbite in a rock climber. (2024), doi:10.1016/j.hansur.2024.101685
- Flexor Tendon Injuries in Zone 3: A Comprehensive Review and Case Report on Flexor Digitorum Profundus Rupture of the Middle Finger (2025), doi:10.13107/jocr.2025.v15.i12.6450
- Use of a relative motion flexion orthosis with dorsal hood to protect a middle phalanx finger fracture and zone III extensor tendon repair, while correcting a secondary fixed flexion proximal interphalangeal joint flexion contracture: A case report. (2023), doi:10.1016/j.jht.2022.12.005

Notes. Directly on-class: the grammar allows a servo proximal joint with a tendon-driven distal chain by requiring the tendon anchor to be distal of the last dxl_joint (biogripper/grammar/validate.py:442), and a tenodesis anchor is precisely that element - the Dynamixel sets the proximal angle and the cable closes the rest with zero motor there. Decision D7 says a dxl_joint segment carries its servo and needs no tendon (grammar/rules.py:26), so this card belongs on the segment distal to it. Overlaps: ratchet (avian tendon lock) also holds without power but by a catch, not by wrap geometry; route and spool are its hardware; also relevant to the biarticular-coupling seed s168. Doubts: the clinical sources give angles and outcomes but no tension, pretension or stiffness, so cable pretension is a free parameter to sweep, and a printed tenodesis needs a positive anchor boss rather than a suture knot. Johnson 2023 is a hand-therapy splint (relative motion orthosis with dorsal hood) that runs on this coupling; cited for the joint-angle numbers, not as anatomy.
