---
id: blk_preload_stinger_for_hook_pads
name: Preload stinger for hook pads
organism: None named by the source (a climbing-robot tail); the source's own biological
  model is a cockroach whose body weight preloads its foot-hair array
structure: A second, smooth single-point arm mounted on the body at the end opposite
  the hook pads and driven by its own rotary servo (Dynamixel MX-106), pressing the
  surface behind and below the hooked feet while the six hook carriers hold.
function: Keeps every hook loaded so the whole set shares the body load, instead of
  the nearest hooks carrying it all. It also cancels the tipping moment that lifts
  the far hooks off the surface, and during climbing it lets the recirculating rear
  legs swing free without catching or levering the body away from the wall.
mechanism: 'The hooked feet failed by peel rather than by slip: past a small tipping
  angle the front and middle hooks stood centimetres off the wall while the rear hooks
  alone carried the weight, so a preload contact behind the pad restores load sharing
  and raises maximum static cling on every surface tested. Because hooks cannot resist
  torque in the plane of the surface, the load path has to stay symmetric left-right,
  and asymmetric gaits failed quickly. Near vertical the same element reverses sign,
  the ''vaulting'' failure, where pressing the front points onto the wall pushes the
  body away and disengages the rear hooks.'
bio_scale_mm:
- 1.0
- 5.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: sting contact
  min: null
  max: null
  unit: null
  note: smooth point contact, deliberately unhooked, so it slides rather than anchors
- name: preload direction
  min: null
  max: null
  unit: null
  note: normal to the surface, applied behind and below the hooked pads; shear adhesion
    is roughly proportional to it
- name: stinger servo
  min: null
  max: null
  unit: null
  note: Dynamixel MX-106, rotation range lost in the text extraction
- name: carrier servos
  min: 6
  max: 6
  unit: count
  note: one continuous-rotation Dynamixel MX-64 per leg, cassette bolted directly
    to the servo horn with the blade pivot concentric to it
- name: machine mass
  min: 2500
  max: 2500
  unit: g
  note: fully assembled platform, the load the preload has to overcome
- name: span between hook pads and stinger
  min: 254
  max: 254
  unit: mm
  note: front-to-back leg spacing, the moment arm the stinger works against
- name: in-plane torque tolerance
  min: 0
  max: 0
  unit: Nmm
  note: hooks cannot resist torque in the plane of the surface; loading must stay
    symmetric
- name: static cling gain from preload
  min: 10.4
  max: 22.8
  unit: deg
  note: 'Table I, microspine legs with tail minus without tail at the same posture:
    plywood -150 36.2 to 57.2, cork 52 to 60.4, brick 52.6 to 69.8; gains shrink or
    invert on the softest substrate and at -120'
references:
- doi: null
  arxiv: '1906.04811'
  title: Enhancing the Vertical Mobility of a Robot Hexapod Using Microspines
  year: 2019
  resolved: true
tags:
- adhere
- lock
- grasp
confidence: 0.8
status: rejected
restricted: false
notes: 'Overlaps nothing in the library exactly: the nearest are blk_hooked_toes_for_dynamic_perch_capture
  and the pad_microspine family (which assume the hook geometry and not the load path),
  so this is a companion brick, a passive or servo-actuated normal-preload bar that
  makes any hooked pad work. It is directly transferable to a gripper: hooked fingers
  need the media pressed onto them before shear, and the peel-not-slip failure mode
  says the jaw must stop the pad rolling off its own anchor. I also flag it against
  brief gap 1 because it names servos truthfully (MX-106 stinger, MX-64 carriers,
  horn-concentric direct bolt-up) while giving no bracket, bearing or load-shoulder
  detail and no grip force, so it is a partial servo card at best and belongs to the
  hooks class. No print evidence: the extracted text describes the tail only as actuated
  and lightweight, never as printed, so both evidence lists are empty and confidence
  0.8 rests on the plain mechanical argument that a printed bar with a point contact
  and a horn-bolted pivot prints easily in PETG or PLA. bio_scale_mm [1,5] is nominal,
  the source measures no organism; print_scale_mm [60,120] is a proposal scaled from
  the 254 mm spacing it works across, reduced to a cobot palm width. One design warning
  worth carrying into the template: a preload element that engages before the hooks
  are set can eject the whole pad (vaulting), so the stinger must land after, or with,
  the hooks.'
provenance:
  query: microspine fabric
  seed: o001
  source: arxiv
  worker: o001
  batch: 2
---

# Preload stinger for hook pads

Organism: None named by the source (a climbing-robot tail); the source's own biological model is a cockroach whose body weight preloads its foot-hair array.

Structure. A second, smooth single-point arm mounted on the body at the end opposite the hook pads and driven by its own rotary servo (Dynamixel MX-106), pressing the surface behind and below the hooked feet while the six hook carriers hold.

Function. Keeps every hook loaded so the whole set shares the body load, instead of the nearest hooks carrying it all. It also cancels the tipping moment that lifts the far hooks off the surface, and during climbing it lets the recirculating rear legs swing free without catching or levering the body away from the wall.

Mechanism. The hooked feet failed by peel rather than by slip: past a small tipping angle the front and middle hooks stood centimetres off the wall while the rear hooks alone carried the weight, so a preload contact behind the pad restores load sharing and raises maximum static cling on every surface tested. Because hooks cannot resist torque in the plane of the surface, the load path has to stay symmetric left-right, and asymmetric gaits failed quickly. Near vertical the same element reverses sign, the 'vaulting' failure, where pressing the front points onto the wall pushes the body away and disengages the rear hooks.

Scale: organism 1 to 5 mm; proposed brick 60 to 120 mm.

References:
- Enhancing the Vertical Mobility of a Robot Hexapod Using Microspines (2019), arXiv:1906.04811

Notes. Overlaps nothing in the library exactly: the nearest are blk_hooked_toes_for_dynamic_perch_capture and the pad_microspine family (which assume the hook geometry and not the load path), so this is a companion brick, a passive or servo-actuated normal-preload bar that makes any hooked pad work. It is directly transferable to a gripper: hooked fingers need the media pressed onto them before shear, and the peel-not-slip failure mode says the jaw must stop the pad rolling off its own anchor. I also flag it against brief gap 1 because it names servos truthfully (MX-106 stinger, MX-64 carriers, horn-concentric direct bolt-up) while giving no bracket, bearing or load-shoulder detail and no grip force, so it is a partial servo card at best and belongs to the hooks class. No print evidence: the extracted text describes the tail only as actuated and lightweight, never as printed, so both evidence lists are empty and confidence 0.8 rests on the plain mechanical argument that a printed bar with a point contact and a horn-bolted pivot prints easily in PETG or PLA. bio_scale_mm [1,5] is nominal, the source measures no organism; print_scale_mm [60,120] is a proposal scaled from the 254 mm spacing it works across, reduced to a cobot palm width. One design warning worth carrying into the template: a preload element that engages before the hooks are set can eject the whole pad (vaulting), so the stinger must land after, or with, the hooks.
