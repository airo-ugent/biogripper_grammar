---
id: blk_four_mode_ratchet_locking_phalange_joint
name: Four-mode ratchet-locking phalange joint
organism: None named by the source (it claims bioinspired joint and tissue stiffness
  with hybrid ratchet joints and phalanges; the library's biological counterpart is
  the avian digital tendon lock)
structure: An articulated finger whose joints are hybrid ratchet joints - several
  clutching pawl ratchets combined with soft-cell structures inside one joint - plus
  multi-layer hybrid phalanges that can lift by suction and vary their contact stiffness.
  Specific ratchets are engaged selectively to pick a mode.
function: Gives one tendon-driven finger a wide range of selectable joint stiffness
  and locking torque, including enveloping grasps and suction-pinch grasps of very
  thin and very wide objects, so the finger can hold a compliant load without continuously
  loading the tendon.
mechanism: 'Engaging a chosen subset of the ratchets sets which directions of rotation
  are arrested, so the joint can be switched between four modes with different flexion
  and extension locking torques; the soft-cell structures let the joint still conform
  before the ratchet takes load. Reported gain over a conventional configuration is
  +205.1% grasping force and +97.9% enveloping stiffness. For cloth and sponge wiping
  this matters because a wipe stroke reverses the shear direction every half-cycle:
  a joint whose lock can be selected per direction resists the reaction load in the
  pushing half of the stroke and stays free in the return, holding the pad posture
  with the latch rather than with tendon tension.'
bio_scale_mm:
- 15.0
- 45.0
print_scale_mm:
- 20.0
- 55.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- vacuum
- passive
parameters:
- name: locking modes per joint
  min: 4
  max: 4
  unit: count
  note: the hybrid ratchet joint switches selectively to four modes by activating
    specific clutching ratchets (source abstract)
- name: grasping force gain over conventional gripper
  min: 205.1
  max: 205.1
  unit: '%'
  note: reported improvement from HRJs plus hybrid phalanges
- name: enveloping stiffness gain over conventional gripper
  min: 97.9
  max: 97.9
  unit: '%'
  note: same comparison
- name: grasping primitives demonstrated
  min: 6
  max: 6
  unit: count
  note: six representative primitives including suction-lift and suction-pinch
- name: phalange layers in hybrid shell
  min: null
  max: null
  unit: count
  note: described as multi-layer but not counted in the abstract; layer count is the
    layer-jamming analogue of this brick
- name: soft-cell wall thickness
  min: null
  max: null
  unit: mm
  note: not reported; this is the parameter a printed template would sweep to trade
    conformance against locking torque
references:
- doi: 10.1109/tase.2023.3312296
  arxiv: null
  title: Design and Development of a New Bioinspired Hybrid Robotic Gripper for Multi-Mode
    Robust Grasping
  year: 2024
  resolved: true
tags:
- lock
- stiffen
- grasp
- wipe
confidence: 0.75
status: verified
restricted: false
notes: 'Overlap: the ratchet family brick blk_bird_tendon_lock and the library cards
  ''Offset dual ratchet-pawl joint lock'', ''Double-ratchet pawl one-way lock'', ''Printed
  ratchet pawl cyclic grip retention'' (blk_printed_ratchet_pawl_cyclic_grip) and
  ''Self-locking tendon-clutch power-off hold'' all cover one- or two-direction pawl
  locks. What this card adds is direction-selectable locking in four modes from one
  joint, plus suction-lift in the same phalange, which is the wiping-relevant combination
  (alternate shear with a pad under normal load). Pawls and ratchets print cleanly
  in PETG and a compliant TPU pawl is plausible, hence the high confidence; the abstract
  does not state the fabrication process, so both evidence lists are empty rather
  than inferred. bio_scale_mm is the digit-joint-plus-phalange unit the design imitates,
  not a source measurement (no organism is named). print_scale_mm [20,55] is one joint
  with its phalanges, sized to sit between our existing segment and lock bricks. No
  embedded instructions in any fetched text.'
provenance:
  query: bioinspired fabric gripper pinch
  seed: m008
  source: s2
  worker: m008
  batch: 3
---

# Four-mode ratchet-locking phalange joint

Organism: None named by the source (it claims bioinspired joint and tissue stiffness with hybrid ratchet joints and phalanges; the library's biological counterpart is the avian digital tendon lock).

Structure. An articulated finger whose joints are hybrid ratchet joints - several clutching pawl ratchets combined with soft-cell structures inside one joint - plus multi-layer hybrid phalanges that can lift by suction and vary their contact stiffness. Specific ratchets are engaged selectively to pick a mode.

Function. Gives one tendon-driven finger a wide range of selectable joint stiffness and locking torque, including enveloping grasps and suction-pinch grasps of very thin and very wide objects, so the finger can hold a compliant load without continuously loading the tendon.

Mechanism. Engaging a chosen subset of the ratchets sets which directions of rotation are arrested, so the joint can be switched between four modes with different flexion and extension locking torques; the soft-cell structures let the joint still conform before the ratchet takes load. Reported gain over a conventional configuration is +205.1% grasping force and +97.9% enveloping stiffness. For cloth and sponge wiping this matters because a wipe stroke reverses the shear direction every half-cycle: a joint whose lock can be selected per direction resists the reaction load in the pushing half of the stroke and stays free in the return, holding the pad posture with the latch rather than with tendon tension.

Scale: organism 15 to 45 mm; proposed brick 20 to 55 mm.

References:
- Design and Development of a New Bioinspired Hybrid Robotic Gripper for Multi-Mode Robust Grasping (2024), doi:10.1109/tase.2023.3312296

Notes. Overlap: the ratchet family brick blk_bird_tendon_lock and the library cards 'Offset dual ratchet-pawl joint lock', 'Double-ratchet pawl one-way lock', 'Printed ratchet pawl cyclic grip retention' (blk_printed_ratchet_pawl_cyclic_grip) and 'Self-locking tendon-clutch power-off hold' all cover one- or two-direction pawl locks. What this card adds is direction-selectable locking in four modes from one joint, plus suction-lift in the same phalange, which is the wiping-relevant combination (alternate shear with a pad under normal load). Pawls and ratchets print cleanly in PETG and a compliant TPU pawl is plausible, hence the high confidence; the abstract does not state the fabrication process, so both evidence lists are empty rather than inferred. bio_scale_mm is the digit-joint-plus-phalange unit the design imitates, not a source measurement (no organism is named). print_scale_mm [20,55] is one joint with its phalanges, sized to sit between our existing segment and lock bricks. No embedded instructions in any fetched text.
