---
id: blk_scotch_yoke_spring_centred_wrist_mount
name: Scotch-yoke spring-centred wrist mount
organism: Vertebrate limb joint (human wrist); ligament elastic centring, abstracted
structure: A flexion/extension stage whose rotation is taken off through a slot-and-pin
  yoke that pushes a crossbeam into two opposed compression springs, plus a piston
  that slides in to bypass the springs, and a separate rotary stage for pronation/supination
  in the socket.
function: Gives the joint an elastic return toward neutral over a wide arc while still
  holding a firm grip when the compliance is disengaged, so the same module can pre-position
  a hand against a surface and then carry a load.
mechanism: 'The yoke converts rotation into linear spring compression, so the restoring
  torque is produced along a straight guide and always points back to neutral, and
  the spring can be sized independently of the joint diameter. Engaging the piston
  turns the elastic stage into a structurally rigid one, which is the switch that
  lets a compliant mount hold heavy objects. Reported envelope: +/-75 deg of elastic
  travel, or a fixed mode that keeps firm grasps, with 3 kg of external load rotating
  at 2.6 rad/s.'
bio_scale_mm:
- 38.0
- 50.0
print_scale_mm:
- 60.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
parameters:
- name: elastic travel about neutral
  min: 45
  max: 75
  unit: deg
  note: +/-75 deg range of motion in compliant mode (Demofonti 2022)
- name: yoke stroke per unit angle
  min: null
  max: null
  unit: mm/rad
  note: not reported; this ratio sets the whole torque curve slope and is the natural
    swept parameter of the template
- name: spring pretension at neutral
  min: null
  max: null
  unit: N
  note: not reported; removes free play and fixes the centring point
- name: payload
  min: 1
  max: 3
  unit: kg
  note: the rotary submodule turns a prosthetic hand plus 3 kg of external load
- name: rotation speed under load
  min: 1.3
  max: 2.6
  unit: rad/s
  note: 2.6 rad/s at 3 kg (Demofonti 2022)
- name: mount outer diameter
  min: 38
  max: 50
  unit: mm
  note: the module is stated to fit anthropometry; numeric envelope taken from Cappello
    2023
references:
- doi: 10.1002/ar.24911
  arxiv: null
  title: Design of a modular and compliant wrist module for upper limb prosthetics
  year: 2022
  resolved: true
- doi: 10.1109/lra.2022.3208692
  arxiv: null
  title: A 2-Degree-of-Freedom Quasi-Passive Prosthetic Wrist With Two Levels of Compliance
  year: 2023
  resolved: true
tags:
- conform
- reach
- grasp
- stiffen
confidence: 0.6
status: verified
restricted: false
notes: 'Sizing: bio 38-50 mm as in the other cards (the source only claims it fits
  anthropometry). Print 60-100 mm because +/-75 deg of elastic travel and a 3 kg load
  path want a larger yoke radius than the prosthetic module used. Library fit: best
  match is the registry gap return_strip (elastic antagonist, no source card) - this
  is a concrete way to get large-travel centring torque without laying a spring across
  the joint axis, which is what a compliant wiping mount needs to keep a pad flush
  on a bowl rim. Overlaps card 3 in behaviour (compliant until a pin or piston engages)
  but not in structure. Doubt: abstract only - no full text was available for this
  DOI in the pre-fetch, so no fabrication process is known and ''piston'' implies
  machined parts; both evidence lists are empty and confidence rests on the mechanical
  argument (printed PETG crossbeam and yoke with commercial compression springs in
  a 60-100 mm mount), which is why it is 0.6 and not higher.'
provenance:
  query: prosthetic wrist flexion passive compliant
  seed: s154
  source: s2
  worker: s154
  batch: 1
---

# Scotch-yoke spring-centred wrist mount

Organism: Vertebrate limb joint (human wrist); ligament elastic centring, abstracted.

Structure. A flexion/extension stage whose rotation is taken off through a slot-and-pin yoke that pushes a crossbeam into two opposed compression springs, plus a piston that slides in to bypass the springs, and a separate rotary stage for pronation/supination in the socket.

Function. Gives the joint an elastic return toward neutral over a wide arc while still holding a firm grip when the compliance is disengaged, so the same module can pre-position a hand against a surface and then carry a load.

Mechanism. The yoke converts rotation into linear spring compression, so the restoring torque is produced along a straight guide and always points back to neutral, and the spring can be sized independently of the joint diameter. Engaging the piston turns the elastic stage into a structurally rigid one, which is the switch that lets a compliant mount hold heavy objects. Reported envelope: +/-75 deg of elastic travel, or a fixed mode that keeps firm grasps, with 3 kg of external load rotating at 2.6 rad/s.

Scale: organism 38 to 50 mm; proposed brick 60 to 100 mm.

References:
- Design of a modular and compliant wrist module for upper limb prosthetics (2022), doi:10.1002/ar.24911
- A 2-Degree-of-Freedom Quasi-Passive Prosthetic Wrist With Two Levels of Compliance (2023), doi:10.1109/lra.2022.3208692

Notes. Sizing: bio 38-50 mm as in the other cards (the source only claims it fits anthropometry). Print 60-100 mm because +/-75 deg of elastic travel and a 3 kg load path want a larger yoke radius than the prosthetic module used. Library fit: best match is the registry gap return_strip (elastic antagonist, no source card) - this is a concrete way to get large-travel centring torque without laying a spring across the joint axis, which is what a compliant wiping mount needs to keep a pad flush on a bowl rim. Overlaps card 3 in behaviour (compliant until a pin or piston engages) but not in structure. Doubt: abstract only - no full text was available for this DOI in the pre-fetch, so no fabrication process is known and 'piston' implies machined parts; both evidence lists are empty and confidence rests on the mechanical argument (printed PETG crossbeam and yoke with commercial compression springs in a 60-100 mm mount), which is why it is 0.6 and not higher.
