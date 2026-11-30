---
id: blk_costocutaneous_scale_erection_for
name: Costocutaneous scale erection for reptation
organism: Serpentes (snakes, the rectilinear gait described for Boidae and Pythonidae),
  ventral scales plus their segmental costocutaneous (scale-arrector) muscles
structure: 'Inside each ventral scale is a bony osteoderm that two small segmental
  muscles pull on: one tips the free rear edge up and backwards, the other lays it
  down and drags the whole scale forwards along the belly. The muscles act on individual
  scale rows, so a wave of raised and lowered scales travels along the animal while
  the body outline stays straight.'
function: It is the drive of reptation/rectilinear locomotion - the snake walks on
  its own skin, gripping with selected scales and sliding the skin over the ribs without
  the lateral bending other gaits need. It also lets the animal hold with one set
  of scales while others slide, dialing friction locally along the body.
mechanism: 'Erecting a scale converts a low-friction conforming contact into an engaged
  edge, so the step in friction coefficient is set actively by muscle rather than
  by geometry alone. A travelling row of erected scales is a moving strip of high
  friction that drags the skin, and anything pinched in it, one way while reverse
  slip stays blocked by the raised edges. The printed analogue is a row of scale flaps
  hinged into a TPU pad and gathered by a tendon: tension stands the flaps up and
  the pad bites, release lays them flat and the pad slides.'
bio_scale_mm:
- 10.0
- 120.0
print_scale_mm:
- 50.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: erected_flap_angle
  min: 10
  max: 45
  unit: deg
  note: tilt of the flap above the pad plane in the engaged state; two-state device
    with the flat state at 0 deg
- name: hinge_line_offset
  min: 1
  max: 6
  unit: mm
  note: distance of the flap hinge ahead of its contact edge; sets the mechanical
    advantage on the erection tendon
- name: flap_pitch
  min: 4
  max: 15
  unit: mm
  note: spacing of flaps along the stroke direction
- name: rows_per_module
  min: 2
  max: 8
  unit: flap rows
  note: number of scale rows a single tendon section serves; a travelling wave needs
    at least three
- name: hinge_wall_thickness
  min: 0.8
  max: 3
  unit: mm
  note: living-hinge wall that returns the flaps when tendon force is released
- name: tendon_stroke
  min: 1
  max: 8
  unit: mm
  note: pull needed to stand the row up; keep it inside one servo or tendon spool
    step
- name: module_length
  min: 40
  max: 120
  unit: mm
  note: finger- or segment-length skin patch carrying the rows
- name: target_friction_switch_ratio
  min: 2
  max: 6
  unit: ratio
  note: engaged over released friction; performance target, not geometry
references:
- doi: 10.1016/s0021-9290(99)00013-5
  arxiv: null
  title: Nanoscale design of snake skin for reptation locomotions via friction anisotropy
  year: 1999
  resolved: true
- doi: 10.1007/s11249-018-1072-4
  arxiv: null
  title: Numerical Model of the Slithering Snake Locomotion Based on the Friction
    Anisotropy of the Ventral Skin
  year: 2018
  resolved: true
- doi: 10.7763/ijmo.2011.v1.23
  arxiv: null
  title: Effect of Friction Models on Snake Robot Performance
  year: 2011
  resolved: true
- doi: 10.1109/robosoft67810.2026.11522876
  arxiv: null
  title: Characterization and Correlation of Robotic Snake Scale Friction and Locomotion
    Speed
  year: 2026
  resolved: true
tags:
- wipe
- clean
- adhere
- lock
- grasp
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: the gait side is already carried by blk_rectilinear_wave_snake_body_chain
  and by the pad_scales brick; the actively switched friction is carried by blk_actively_retractable_setae_friction_gate
  (earthworm setae gate) and by ''Stiffness-switchable hooked skin friction pad''
  and ''Variable-friction pinch-and-slide thumb pad''. Its distinct offering is the
  actuated half: a tendon that changes the friction of a pad in place, which is what
  class (a) wants and what a cloth-creeping wipe tip needs. EVIDENCE CAVEAT: none
  of the retrieved titles states the costocutaneous/arrector anatomy - only ''reptation
  locomotions'' in the 1999 title points at it - so the anatomy here is general squamate
  knowledge and the curator must confirm it against the full text of Hazel 1999 or
  a herpetology source before promotion. No FDM evidence in this seed''s records (fdm_evidence
  empty by rule). No numeric parameter is source-derived. Lowest-confidence element
  is a printed living hinge that survives repeated erection under shear.'
provenance:
  query: snake scale friction anisotropy
  seed: b025
  source: crossref
  worker: b025
  batch: 3
---

# Costocutaneous scale erection for reptation

Organism: Serpentes (snakes, the rectilinear gait described for Boidae and Pythonidae), ventral scales plus their segmental costocutaneous (scale-arrector) muscles.

Structure. Inside each ventral scale is a bony osteoderm that two small segmental muscles pull on: one tips the free rear edge up and backwards, the other lays it down and drags the whole scale forwards along the belly. The muscles act on individual scale rows, so a wave of raised and lowered scales travels along the animal while the body outline stays straight.

Function. It is the drive of reptation/rectilinear locomotion - the snake walks on its own skin, gripping with selected scales and sliding the skin over the ribs without the lateral bending other gaits need. It also lets the animal hold with one set of scales while others slide, dialing friction locally along the body.

Mechanism. Erecting a scale converts a low-friction conforming contact into an engaged edge, so the step in friction coefficient is set actively by muscle rather than by geometry alone. A travelling row of erected scales is a moving strip of high friction that drags the skin, and anything pinched in it, one way while reverse slip stays blocked by the raised edges. The printed analogue is a row of scale flaps hinged into a TPU pad and gathered by a tendon: tension stands the flaps up and the pad bites, release lays them flat and the pad slides.

Scale: organism 10 to 120 mm; proposed brick 50 to 120 mm.

References:
- Nanoscale design of snake skin for reptation locomotions via friction anisotropy (1999), doi:10.1016/s0021-9290(99)00013-5
- Numerical Model of the Slithering Snake Locomotion Based on the Friction Anisotropy of the Ventral Skin (2018), doi:10.1007/s11249-018-1072-4
- Effect of Friction Models on Snake Robot Performance (2011), doi:10.7763/ijmo.2011.v1.23
- Characterization and Correlation of Robotic Snake Scale Friction and Locomotion Speed (2026), doi:10.1109/robosoft67810.2026.11522876

Notes. OVERLAP: the gait side is already carried by blk_rectilinear_wave_snake_body_chain and by the pad_scales brick; the actively switched friction is carried by blk_actively_retractable_setae_friction_gate (earthworm setae gate) and by 'Stiffness-switchable hooked skin friction pad' and 'Variable-friction pinch-and-slide thumb pad'. Its distinct offering is the actuated half: a tendon that changes the friction of a pad in place, which is what class (a) wants and what a cloth-creeping wipe tip needs. EVIDENCE CAVEAT: none of the retrieved titles states the costocutaneous/arrector anatomy - only 'reptation locomotions' in the 1999 title points at it - so the anatomy here is general squamate knowledge and the curator must confirm it against the full text of Hazel 1999 or a herpetology source before promotion. No FDM evidence in this seed's records (fdm_evidence empty by rule). No numeric parameter is source-derived. Lowest-confidence element is a printed living hinge that survives repeated erection under shear.
