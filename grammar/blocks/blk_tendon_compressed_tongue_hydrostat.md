---
id: blk_tendon_compressed_tongue_hydrostat
name: Tendon-compressed tongue hydrostat column
organism: Mammalian tongue (lingual muscular hydrostat)
structure: A soft rectangular body of very low-durometer elastomer with two air chambers
  and a fibre strain-limiting skin, plus a small rigid block (20 x 4 x 7 mm) buried
  at one end with three steel tendons anchored to it by fishing tackle and led back
  through low-friction hoses to motor pulleys.
function: The tongue has no bone, so the animal pulls its own length in against its
  sheath to shorten, thicken and stiffen it and thereby push, probe and hold food.
mechanism: Bending is set by air pressure in the two chambers; separately, pulling
  the tendons squeezes the body axially, and because the elastomer is nearly incompressible
  it bulges against the strain-limiting layer, giving a non-linear stiffness rise
  along the whole length (up to 145 percent of the initial value). Shape and stiffness
  are decoupled, so the finger wraps first and then hardens, which is what let the
  three-finger gripper lift 2.075 kg.
bio_scale_mm:
- 40.0
- 150.0
print_scale_mm:
- 50.0
- 70.0
fdm_evidence:
- 'Mawah & Park 2023: moulds printed with PLA filament on an FDM machine (upper mould
  64 x 22 x 12 mm outer, cavity 56 x 12 x 6 mm, base mould 2 mm high) plus a separate
  chamber mould; the 20 x 4 x 7 mm rigid PLA tendon-anchor block is stated only as
  ''via 3D printing'''
other_print_evidence:
- 'Mawah & Park 2023: EcoFlex 0050 two-layer actuator body cast in those PLA-printed
  moulds and cured 40 min, with a fibre strain-limiting layer bonded before embedding'
actuation:
- tendon
- pneumatic
- servo
parameters:
- name: body_length_mm
  min: 56.0
  max: 64.0
  unit: mm
  note: mould cavity 56 mm, mould outer 64 mm; they had to shorten an initially longer
    body that buckled under tendon pull
- name: body_width_mm
  min: 12.0
  max: 22.0
  unit: mm
  note: 'rectangular section: 12 mm cavity, 22 mm mould outer'
- name: body_thickness_mm
  min: 6.0
  max: 8.0
  unit: mm
  note: 6 mm cavity height; base mould plate 2 mm
- name: insert_block_length_mm
  min: 20.0
  max: 20.0
  unit: mm
  note: rigid printed block the tendons pull on, shaped to match the actuator for
    embedding
- name: insert_block_width_mm
  min: 4.0
  max: 4.0
  unit: mm
  note: null
- name: insert_block_height_mm
  min: 7.0
  max: 7.0
  unit: mm
  note: null
- name: tendon_count
  min: 3.0
  max: 3.0
  unit: null
  note: AISI 304 steel tendons on stepper-motor pulleys; diameter not reported
- name: air_chambers
  min: 2.0
  max: 2.0
  unit: null
  note: two chambers for bending, driven separately from the stiffening tendons
references:
- doi: 10.3390/robotics12050128
  arxiv: null
  title: Tendon-Driven Variable-Stiffness Pneumatic Soft Gripper Robot
  year: 2023
  resolved: true
tags:
- stiffen
- grasp
- lock
- wipe
confidence: 0.7
status: verified
restricted: false
notes: 'Print scale taken straight from the source''s own actuator (56 mm cavity)
  because it is already fingertip-segment sized. Overlaps: jamming_string stiffens
  by bead-on-bead contact and needs a vacuum envelope, this one stiffens by bulk axial
  compression of an elastomer between a printed rigid insert and a strain-limiting
  skin, so it is a genuinely different route to the same class; ratchet locks a posture
  mechanically instead of tuning stiffness. Design constraints worth copying: the
  body buckled when it was long, so keep a compressed segment short; a tendon hose
  was needed because repeated pulling abraded the silicone. Abstraction warning: Mawah
  & Park 2023 names no organism (it cites octopus, caterpillar and jellyfish only
  as general soft-robotics inspiration); the tongue/hydrostat mapping and the bio
  scale are mine. Their UTM stiffness table is beyond the 20k-character truncation
  of the fetched text, so only the 145 percent figure is used.'
provenance:
  query: variable stiffness mechanism tendon-driven soft robot
  seed: s043
  source: s2
  worker: s043
  batch: 1
---

# Tendon-compressed tongue hydrostat column

Organism: Mammalian tongue (lingual muscular hydrostat).

Structure. A soft rectangular body of very low-durometer elastomer with two air chambers and a fibre strain-limiting skin, plus a small rigid block (20 x 4 x 7 mm) buried at one end with three steel tendons anchored to it by fishing tackle and led back through low-friction hoses to motor pulleys.

Function. The tongue has no bone, so the animal pulls its own length in against its sheath to shorten, thicken and stiffen it and thereby push, probe and hold food.

Mechanism. Bending is set by air pressure in the two chambers; separately, pulling the tendons squeezes the body axially, and because the elastomer is nearly incompressible it bulges against the strain-limiting layer, giving a non-linear stiffness rise along the whole length (up to 145 percent of the initial value). Shape and stiffness are decoupled, so the finger wraps first and then hardens, which is what let the three-finger gripper lift 2.075 kg.

Scale: organism 40 to 150 mm; proposed brick 50 to 70 mm.

FDM evidence:
- Mawah & Park 2023: moulds printed with PLA filament on an FDM machine (upper mould 64 x 22 x 12 mm outer, cavity 56 x 12 x 6 mm, base mould 2 mm high) plus a separate chamber mould; the 20 x 4 x 7 mm rigid PLA tendon-anchor block is stated only as 'via 3D printing'

Other print evidence (not FDM):
- Mawah & Park 2023: EcoFlex 0050 two-layer actuator body cast in those PLA-printed moulds and cured 40 min, with a fibre strain-limiting layer bonded before embedding

References:
- Tendon-Driven Variable-Stiffness Pneumatic Soft Gripper Robot (2023), doi:10.3390/robotics12050128

Notes. Print scale taken straight from the source's own actuator (56 mm cavity) because it is already fingertip-segment sized. Overlaps: jamming_string stiffens by bead-on-bead contact and needs a vacuum envelope, this one stiffens by bulk axial compression of an elastomer between a printed rigid insert and a strain-limiting skin, so it is a genuinely different route to the same class; ratchet locks a posture mechanically instead of tuning stiffness. Design constraints worth copying: the body buckled when it was long, so keep a compressed segment short; a tendon hose was needed because repeated pulling abraded the silicone. Abstraction warning: Mawah & Park 2023 names no organism (it cites octopus, caterpillar and jellyfish only as general soft-robotics inspiration); the tongue/hydrostat mapping and the bio scale are mine. Their UTM stiffness table is beyond the 20k-character truncation of the fetched text, so only the 145 percent figure is used.
