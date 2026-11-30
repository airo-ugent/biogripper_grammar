---
id: blk_gear_shifted_stepped_stiffness_spring
name: Gear-shifted stepped stiffness spring seat
organism: Homo sapiens (hip assist in a leg-swing test); no anatomical structure claimed
  - the source's own analogy is a bicycle gear cluster
structure: A variable-stiffness spring whose setting the user selects by hand between
  discrete positions, described by its authors as switching gears on a bicycle, tested
  on a leg-swing rig acting at the hip. The abstract gives no geometry, so the implied
  structure of a spring anchor re-seating in one of several notches is my inference,
  flagged here.
function: Assistive springs must serve different tasks (walking versus running) and
  different users (strong legs versus weak legs), so the same deflection has to deliver
  more or less joint torque on request. The leg-swing experiment shows a person can
  increment and decrement the spring stiffness over a large range and thereby assist
  the hip during leg oscillations.
mechanism: Stiffness is changed by re-seating the spring rather than by working against
  it, so selection needs no motor and the chosen setting holds passively while the
  joint is deflected. For an end effector that means the gripper's own motion, the
  host jaw, or a hand could step a wiping pad between a soft and a stiff compliance
  and it would stay there without power. Which element moves, and how far the stiffness
  steps, are not stated in the text available to me.
bio_scale_mm:
- 40.0
- 120.0
print_scale_mm:
- 35.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
- other
parameters:
- name: discrete stiffness steps
  min: null
  max: null
  unit: gears
  note: the abstract says the user increments and decrements stiffness; a step count
    or notch layout would make this printable and is not given
- name: stiffness ratio across the selected range
  min: null
  max: null
  unit: ratio
  note: described only as 'a large range'; the value is in the paper body, unavailable
    in this seed
- name: anchor travel per step
  min: null
  max: null
  unit: mm
  note: my inferred design variable (notch pitch), not a source number; this is the
    parameter a build123d template would sweep
- name: holding load between steps
  min: null
  max: null
  unit: N mm
  note: hip assist during leg oscillation; the torque the seat must hold is not reported
    in the abstract
references:
- doi: null
  arxiv: '2302.13471'
  title: Design of a Variable Stiffness Spring with Human-Selectable Stiffness
  year: 2023
  resolved: true
tags:
- stiffen
- lock
confidence: 0.45
status: verified
restricted: false
notes: 'UNDER-SOURCED - do not promote without the full text; no text_file exists
  for this hit, so structure and mechanism rest on the abstract''s gear analogy plus
  one inference of mine (a notched re-seated spring anchor), stated as such above.
  Kept because it is the only hit in the seed whose stiffness change costs no actuator
  and no continuous power, which is what a long wipe stroke needs - the other cards
  burn a motor to hold a stiffness. bio_scale_mm and print_scale_mm are placeholders
  at hip-spring and segment scale; no millimetre figure appears in the text I read,
  and nothing printed by any process is reported, so both evidence lists are empty.
  OVERLAP: ratchet (avian digital tendon lock) shares the power-free detent, but that
  locks a pose while this locks a compliance, and that difference is the card''s whole
  value.'
provenance:
  query: variable stiffness joint
  seed: s046
  source: arxiv
  worker: s046
  batch: 1
---

# Gear-shifted stepped stiffness spring seat

Organism: Homo sapiens (hip assist in a leg-swing test); no anatomical structure claimed - the source's own analogy is a bicycle gear cluster.

Structure. A variable-stiffness spring whose setting the user selects by hand between discrete positions, described by its authors as switching gears on a bicycle, tested on a leg-swing rig acting at the hip. The abstract gives no geometry, so the implied structure of a spring anchor re-seating in one of several notches is my inference, flagged here.

Function. Assistive springs must serve different tasks (walking versus running) and different users (strong legs versus weak legs), so the same deflection has to deliver more or less joint torque on request. The leg-swing experiment shows a person can increment and decrement the spring stiffness over a large range and thereby assist the hip during leg oscillations.

Mechanism. Stiffness is changed by re-seating the spring rather than by working against it, so selection needs no motor and the chosen setting holds passively while the joint is deflected. For an end effector that means the gripper's own motion, the host jaw, or a hand could step a wiping pad between a soft and a stiff compliance and it would stay there without power. Which element moves, and how far the stiffness steps, are not stated in the text available to me.

Scale: organism 40 to 120 mm; proposed brick 35 to 90 mm.

References:
- Design of a Variable Stiffness Spring with Human-Selectable Stiffness (2023), arXiv:2302.13471

Notes. UNDER-SOURCED - do not promote without the full text; no text_file exists for this hit, so structure and mechanism rest on the abstract's gear analogy plus one inference of mine (a notched re-seated spring anchor), stated as such above. Kept because it is the only hit in the seed whose stiffness change costs no actuator and no continuous power, which is what a long wipe stroke needs - the other cards burn a motor to hold a stiffness. bio_scale_mm and print_scale_mm are placeholders at hip-spring and segment scale; no millimetre figure appears in the text I read, and nothing printed by any process is reported, so both evidence lists are empty. OVERLAP: ratchet (avian digital tendon lock) shares the power-free detent, but that locks a pose while this locks a compliance, and that difference is the card's whole value.
