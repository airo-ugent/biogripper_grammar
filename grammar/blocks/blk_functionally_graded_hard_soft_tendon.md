---
id: blk_functionally_graded_hard_soft_tendon
name: Functionally graded hard-soft tendon finger
organism: 'None named in the source (an FDM finger of intermixed rigid and soft thermoplastics).
  My analogy only, not the source''s claim: a vertebrate digit where soft pulp tissue
  grades into a stiff phalanx'
structure: A one-piece printed finger whose body transitions between a rigid thermoplastic
  and a soft stretchable thermoplastic, made by pushing the two filaments through
  a static intermixer fitted inside the nozzle of a multi-input fused deposition printer,
  with two tendon channels running along opposite sides of the bend.
function: For the gripper, the stiff side carries tendon tension and returns the finger
  while the soft side conforms to the held object; the graded body lets one two-tendon
  finger wrap irregular objects larger than its own holding volume.
mechanism: 'The two tendons form a balanced agonist-antagonist pair, so equal tension
  on both raises the finger''s apparent stiffness during operation and differential
  tension bends it. For that switch to survive cycling the two polymers must not peel
  apart at the interface: the intermixer mechanically interlocks the nearly three-orders-of-magnitude-modulus
  pair, giving at least 12x the adjacent-fibre bond strength of side-by-side coextrusion,
  and the intermixed fingers showed no noticeable interface failure after 10,000 cycles
  where side-by-side samples delaminated before 10,000.'
bio_scale_mm:
- 40.0
- 90.0
print_scale_mm:
- 50.0
- 110.0
fdm_evidence:
- Tendon-driven soft robotic fingers with functionally graded material, rigid and
  soft thermoplastics co-extruded by multi-input FDM through a static intermixer in
  the nozzle, Khondoker Baheri Sameoto 2019 (specific filament brands not named in
  the abstract I read)
other_print_evidence: []
actuation:
- tendon
- servo
parameters:
- name: interfacial bond strength, intermixed vs side-by-side coextrusion
  min: 12
  max: null
  unit: x
  note: '''at least 12 times higher'' per the source'
- name: bending cycles without visible interface failure
  min: 10000
  max: null
  unit: cycles
  note: source reports no failure at 10,000; side-by-side samples delaminated before
    10,000
- name: elastic modulus contrast, rigid side to soft side
  min: 1000
  max: null
  unit: x
  note: 'source: ''nearly three orders of magnitude'''
- name: tendon count per finger (agonist and antagonist)
  min: 2
  max: 2
  unit: count
  note: two-tendon balanced structure used for stiffness control
- name: extrusion mode flag, side-by-side vs intermixed
  min: 0
  max: 1
  unit: boolean
  note: 0 = side-by-side (failed early), 1 = intermixed via replaceable static-mixer
    insert; the insert also permits side-by-side comparison prints
- name: gradient band width along the finger
  min: 2
  max: 15
  unit: mm
  note: proposed; the abstract gives no transition length
- name: finger length
  min: 40
  max: 110
  unit: mm
  note: proposed for a cobot gripper brick; source gives no dimension
- name: soft-side wall thickness
  min: 1
  max: 4
  unit: mm
  note: proposed
references:
- doi: 10.1089/3dp.2018.0102
  arxiv: null
  title: Tendon-Driven Functionally Gradient Soft Robotic Gripper 3D Printed with
    Intermixed Extrudate of Hard and Soft Thermoplastics
  year: 2019
  resolved: true
tags:
- grasp
- wrap
- stiffen
- conform
- wipe
confidence: 0.7
status: merged
restricted: false
notes: 'OVERLAP: this is the same paper as blk_functionally_graded_hard_soft_printed,
  so it adds no new mechanism. Value added is the stiffness-switching framing (the
  abstract''s explicit agonist-antagonist two-tendon balance ''to control its stiffness
  during operation'', which that card''s summary line does not carry) plus the quantitative
  durability numbers - 12x bond strength, 10,000 cycles, three-orders-of-magnitude
  modulus contrast - which are what make a graded brick reusable as a stiffness element
  rather than just a soft finger. Also overlaps blk_balanced_two_tendon_stiffness_control
  and blk_merged blk_two_motor_pretensioned_tpu_finger on the drive side. DOUBT ON
  CONFIDENCE: 0.7 is for the two-tendon stiffness switch in a graded body; reproducing
  the gradient needs a multi-input print head with an in-nozzle static mixer, not
  a stock single-extruder TPU/PETG/PLA print, so a template brick may have to fake
  the grading with discrete hard/soft inserts or infill contrast (cf. blk_infill_graded_tpu_friction_face).
  SCALES: the abstract reports no mm; I read only the abstract for this one, so both
  scale ranges are my proposals, and any parameter I could not ground is labelled
  ''proposed''.'
provenance:
  query: antagonistic tendon preload stiffness modulation printed finger
  seed: j013
  source: s2
  worker: j013
  batch: 3
---

# Functionally graded hard-soft tendon finger

Organism: None named in the source (an FDM finger of intermixed rigid and soft thermoplastics). My analogy only, not the source's claim: a vertebrate digit where soft pulp tissue grades into a stiff phalanx.

Structure. A one-piece printed finger whose body transitions between a rigid thermoplastic and a soft stretchable thermoplastic, made by pushing the two filaments through a static intermixer fitted inside the nozzle of a multi-input fused deposition printer, with two tendon channels running along opposite sides of the bend.

Function. For the gripper, the stiff side carries tendon tension and returns the finger while the soft side conforms to the held object; the graded body lets one two-tendon finger wrap irregular objects larger than its own holding volume.

Mechanism. The two tendons form a balanced agonist-antagonist pair, so equal tension on both raises the finger's apparent stiffness during operation and differential tension bends it. For that switch to survive cycling the two polymers must not peel apart at the interface: the intermixer mechanically interlocks the nearly three-orders-of-magnitude-modulus pair, giving at least 12x the adjacent-fibre bond strength of side-by-side coextrusion, and the intermixed fingers showed no noticeable interface failure after 10,000 cycles where side-by-side samples delaminated before 10,000.

Scale: organism 40 to 90 mm; proposed brick 50 to 110 mm.

FDM evidence:
- Tendon-driven soft robotic fingers with functionally graded material, rigid and soft thermoplastics co-extruded by multi-input FDM through a static intermixer in the nozzle, Khondoker Baheri Sameoto 2019 (specific filament brands not named in the abstract I read)

References:
- Tendon-Driven Functionally Gradient Soft Robotic Gripper 3D Printed with Intermixed Extrudate of Hard and Soft Thermoplastics (2019), doi:10.1089/3dp.2018.0102

Notes. OVERLAP: this is the same paper as blk_functionally_graded_hard_soft_printed, so it adds no new mechanism. Value added is the stiffness-switching framing (the abstract's explicit agonist-antagonist two-tendon balance 'to control its stiffness during operation', which that card's summary line does not carry) plus the quantitative durability numbers - 12x bond strength, 10,000 cycles, three-orders-of-magnitude modulus contrast - which are what make a graded brick reusable as a stiffness element rather than just a soft finger. Also overlaps blk_balanced_two_tendon_stiffness_control and blk_merged blk_two_motor_pretensioned_tpu_finger on the drive side. DOUBT ON CONFIDENCE: 0.7 is for the two-tendon stiffness switch in a graded body; reproducing the gradient needs a multi-input print head with an in-nozzle static mixer, not a stock single-extruder TPU/PETG/PLA print, so a template brick may have to fake the grading with discrete hard/soft inserts or infill contrast (cf. blk_infill_graded_tpu_friction_face). SCALES: the abstract reports no mm; I read only the abstract for this one, so both scale ranges are my proposals, and any parameter I could not ground is labelled 'proposed'.
