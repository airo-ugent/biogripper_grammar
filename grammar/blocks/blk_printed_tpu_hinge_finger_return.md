---
id: blk_printed_tpu_hinge_finger_return
name: Printed TPU hinge finger return
organism: Mammalia (digital extensor apparatus and elastic ligaments of the finger)
structure: The finger hinge itself printed as a compliant TPU band (NinjaFlex joints,
  Filaflex pads) between PLA-Soft phalanges, rather than a pin joint with a separate
  spring; the alternative printed form is an elastic cord stretched along the dorsum
  of a one-DOF ABS finger.
function: Restores the finger to extension as soon as tendon tension is released,
  and deletes the extra extension hardware, which is the usual source of assembly
  and failure work in printed hands.
mechanism: Bending the finger stretches the printed elastic band across the joint,
  and its recovery pulls the digit straight again; the compliant-material joint can
  replace the whole extension system, which is why some designs print only the joints
  in TPU. The cord version stores the same energy over one rotary DOF and is only
  used where the finger has no other motion. Both returns are weak and passive, so
  they cannot push an object out or grip with antagonistic force, and in the fully
  monolithic alternative the compliance is designed into the whole print instead.
bio_scale_mm:
- 70.0
- 110.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence:
- IMMA and Limbitless hands with FDM-printed NinjaFlex elastic joints plus PLA / PLA-Soft
  phalanges and Filaflex pads at 25-40 per cent infill, Llop-Harillo 2020
- entirely 3-D-printed ABS hand with elastic-cord finger extension and one DOF per
  finger, Beachy 2022
other_print_evidence: []
actuation:
- tendon
- passive
- servo
parameters:
- name: elastic joint infill
  min: 25
  max: 40
  unit: '%'
  note: 'NinjaFlex joints: 25 per cent in Limbitless, 40 per cent in IMMA'
- name: contact pad infill
  min: 20
  max: 30
  unit: '%'
  note: Filaflex finger and palm pads in IMMA
- name: phalanx infill
  min: 25
  max: 30
  unit: '%'
  note: PLA-Soft 20-40 per cent and PLA 30 per cent across the hands
- name: finger DOF supported by one cord return
  min: 1
  max: 1
  unit: count
  note: Beachy 2022 uses elastic cord only for single-DOF fingers
- name: joints per elastic-jointed finger
  min: 3
  max: 3
  unit: count
  note: DIP, PIP, MCP, all in the same underactuated tendon line
- name: grippable object size range
  min: null
  max: null
  unit: null
  note: stated only as golf-ball to tennis-ball sized and irregular objects (Beachy
    2022); no diameters given
references:
- doi: 10.3389/fnbot.2020.00057
  arxiv: null
  title: Grasping Ability and Motion Synergies in Affordable Tendon-Driven Prosthetic
    Hands Controlled by Able-Bodied Subjects
  year: 2020
  resolved: true
- doi: 10.51390/vajbts.v1i2.23
  arxiv: null
  title: Robotic Hand Wirelessly Controlled by User Worn Glove
  year: 2022
  resolved: true
tags:
- grasp
- conform
- wrap
confidence: 0.8
status: merged
restricted: false
notes: 'Overlap: sits on ''Dorsal elastic cord finger extensor'', ''Cable-spring passive
  finger extension'', ''Monolithic compliant-jointed soft finger'', ''Graded-density
  printed joint carrier'' and the library brick return_strip (family antagonist);
  also shares ground with the TPU/PETG compliant-element class of this batch. The
  new contribution is a printed-materials recipe by zone - stiff body, TPU hinge,
  TPU pad, with infill percentages - which the existing cards do not carry; that is
  a filament-change template rather than a new geometry. No source measures the restoring
  moment or the hinge cycle life, and none gives a hinge web thickness, so the brick''s
  plateau stiffness is unvalidated. bio_scale_mm is the digit whose extensor apparatus
  is being copied (estimated from the reported 184-200 mm anthropomorphic hand); print_scale_mm
  15-60 mm is one printed phalanx including its compliant hinge.'
provenance:
  query: InMoov hand MG996R servo tendon printed
  seed: v024
  source: s2
  worker: v024
  batch: 2
---

# Printed TPU hinge finger return

Organism: Mammalia (digital extensor apparatus and elastic ligaments of the finger).

Structure. The finger hinge itself printed as a compliant TPU band (NinjaFlex joints, Filaflex pads) between PLA-Soft phalanges, rather than a pin joint with a separate spring; the alternative printed form is an elastic cord stretched along the dorsum of a one-DOF ABS finger.

Function. Restores the finger to extension as soon as tendon tension is released, and deletes the extra extension hardware, which is the usual source of assembly and failure work in printed hands.

Mechanism. Bending the finger stretches the printed elastic band across the joint, and its recovery pulls the digit straight again; the compliant-material joint can replace the whole extension system, which is why some designs print only the joints in TPU. The cord version stores the same energy over one rotary DOF and is only used where the finger has no other motion. Both returns are weak and passive, so they cannot push an object out or grip with antagonistic force, and in the fully monolithic alternative the compliance is designed into the whole print instead.

Scale: organism 70 to 110 mm; proposed brick 15 to 60 mm.

FDM evidence:
- IMMA and Limbitless hands with FDM-printed NinjaFlex elastic joints plus PLA / PLA-Soft phalanges and Filaflex pads at 25-40 per cent infill, Llop-Harillo 2020
- entirely 3-D-printed ABS hand with elastic-cord finger extension and one DOF per finger, Beachy 2022

References:
- Grasping Ability and Motion Synergies in Affordable Tendon-Driven Prosthetic Hands Controlled by Able-Bodied Subjects (2020), doi:10.3389/fnbot.2020.00057
- Robotic Hand Wirelessly Controlled by User Worn Glove (2022), doi:10.51390/vajbts.v1i2.23

Notes. Overlap: sits on 'Dorsal elastic cord finger extensor', 'Cable-spring passive finger extension', 'Monolithic compliant-jointed soft finger', 'Graded-density printed joint carrier' and the library brick return_strip (family antagonist); also shares ground with the TPU/PETG compliant-element class of this batch. The new contribution is a printed-materials recipe by zone - stiff body, TPU hinge, TPU pad, with infill percentages - which the existing cards do not carry; that is a filament-change template rather than a new geometry. No source measures the restoring moment or the hinge cycle life, and none gives a hinge web thickness, so the brick's plateau stiffness is unvalidated. bio_scale_mm is the digit whose extensor apparatus is being copied (estimated from the reported 184-200 mm anthropomorphic hand); print_scale_mm 15-60 mm is one printed phalanx including its compliant hinge.
