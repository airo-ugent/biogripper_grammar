---
id: blk_servo_bent_vacuum_jammed_printed_lamina
name: Servo-bent vacuum-jammed printed lamina finger
organism: Homo sapiens (the finger is copied from the human finger in shape, three
  phalanges and dimensions, per El-Sayed 2024); the stacked-plate stiffening itself
  is unnamed biology, carried elsewhere as overlapping dermal plates
structure: A compliant backbone of printed rigid links hinged like a finger, sandwiched
  inside a stack of thin film sheets and sealed in an airtight skin, with a cable
  running the length of the backbone to a servo at its root.
function: It curls around irregular or fragile objects while free, then, once the
  shape is reached, becomes a stiff beam that carries the load, so one finger does
  both the conforming and the force-carrying half of a wipe or a scrape.
mechanism: 'The cable sets the shape and the vacuum only freezes it. Pumping the sealed
  stack down pulls atmospheric pressure onto the layers, and friction at every film
  interface stops the relative sliding that bending requires, giving about a 180-fold
  stiffness rise in a single finger and about a 30-fold payload rise for the gripper
  (Gao 2019). The same trick bolted on as a detachable shell beat granular jamming
  outright: +80 percent stiffness for a layer-jamming chamber against +20 percent
  for a particle chamber on the identical cable-driven finger, i.e. 28 percent better
  (El-Sayed 2024).'
bio_scale_mm:
- 25.0
- 70.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Compliant finger backbone printed from PLA and sandwiched between thin film sheets,
  stated only as 3D-printed PLA without naming the process, Gao 2019
actuation:
- servo
- tendon
- vacuum
parameters:
- name: finger_stiffness_ratio
  min: 180
  max: 180
  unit: x
  note: jammed vs unjammed single finger (Gao 2019)
- name: gripper_payload_gain
  min: 30
  max: 30
  unit: x
  note: three-finger gripper load capacity, unjammed vs jammed (Gao 2019)
- name: layer_vs_particle_gain
  min: 28
  max: 80
  unit: '%'
  note: layer jamming beats the bare cable finger by 80 percent, and beats particle
    jamming by 28 percent (El-Sayed 2024)
- name: phalanges_per_finger
  min: 3
  max: 3
  unit: '-'
  note: three-link finger in both sources
- name: link_length
  min: 20
  max: 45
  unit: mm
  note: 'proposal, not in the sources: split the human finger dimensions the sources
    copy into three printed links'
- name: lamina_count
  min: null
  max: null
  unit: '-'
  note: not stated; each extra interface adds friction, so a template should sweep
    it
- name: lamina_thickness
  min: null
  max: null
  unit: mm
  note: not stated in the retrieved text
- name: chamber_vacuum
  min: null
  max: null
  unit: kPa
  note: negative pressure only, value in the full paper, which was not open access
    here
references:
- doi: 10.1115/detc2019-98294
  arxiv: null
  title: A Novel Variable Stiffness Compliant Robotic Gripper Based on Layer Jamming
  year: 2019
  resolved: true
- doi: 10.1007/s41315-024-00398-z
  arxiv: null
  title: A novel approach to enhancing smart stiffness of soft robotic gripper fingers
    for wider grasping capability
  year: 2024
  resolved: true
tags:
- grasp
- stiffen
- lock
- conform
- wipe
confidence: 0.7
status: verified
restricted: false
notes: 'Closest match to the seed query: a servo pulls a tension cable to bend a printed
  finger and jamming of sliding layers freezes it. OVERLAP: heavy. blk_layer_jammed_printed_lamina_finger
  already exists and was REJECTED, so the curator has already turned this family down
  once - read that verdict before promoting. Also overlaps blk_cross_layer_jamming_finger_body,
  blk_rotational_layer_jamming_printed_finger and blk_conform_then_lock_dual_layer_jamming
  (all verified), plus blk_cable_underactuated_soft_bending_finger for the drive side.
  What this card adds is the measured servo-plus-layer numbers above, which the existing
  cards summarise only qualitatively, and the layer-vs-particle comparison. Print
  scale is a proposal, not evidence: a 60-120 mm finger for a cobot gripper, taking
  the three-phalanx human proportions El-Sayed states. Practical risk for a printed
  version: the stack must be gas-tight, so either print the skin as one sealed TPU
  shell or pot the PLA laminae; PLA links alone will leak. PLA is a material, not
  a process, so that print went to other_print_evidence under the no-inference rule.
  Gao 2019 abstract only (no open-access text); El-Sayed 2024 read to its 20 k char
  cut, which stops in section 2.2, so its own jamming-chamber construction and materials
  were never reached - the finger body it does state is moulded Dragon Skin 30 silicone,
  not printed.'
provenance:
  query: servo-driven variable stiffness finger sliding layers
  seed: j016
  source: s2
  worker: j016
  batch: 3
---

# Servo-bent vacuum-jammed printed lamina finger

Organism: Homo sapiens (the finger is copied from the human finger in shape, three phalanges and dimensions, per El-Sayed 2024); the stacked-plate stiffening itself is unnamed biology, carried elsewhere as overlapping dermal plates.

Structure. A compliant backbone of printed rigid links hinged like a finger, sandwiched inside a stack of thin film sheets and sealed in an airtight skin, with a cable running the length of the backbone to a servo at its root.

Function. It curls around irregular or fragile objects while free, then, once the shape is reached, becomes a stiff beam that carries the load, so one finger does both the conforming and the force-carrying half of a wipe or a scrape.

Mechanism. The cable sets the shape and the vacuum only freezes it. Pumping the sealed stack down pulls atmospheric pressure onto the layers, and friction at every film interface stops the relative sliding that bending requires, giving about a 180-fold stiffness rise in a single finger and about a 30-fold payload rise for the gripper (Gao 2019). The same trick bolted on as a detachable shell beat granular jamming outright: +80 percent stiffness for a layer-jamming chamber against +20 percent for a particle chamber on the identical cable-driven finger, i.e. 28 percent better (El-Sayed 2024).

Scale: organism 25 to 70 mm; proposed brick 60 to 120 mm.

Other print evidence (not FDM):
- Compliant finger backbone printed from PLA and sandwiched between thin film sheets, stated only as 3D-printed PLA without naming the process, Gao 2019

References:
- A Novel Variable Stiffness Compliant Robotic Gripper Based on Layer Jamming (2019), doi:10.1115/detc2019-98294
- A novel approach to enhancing smart stiffness of soft robotic gripper fingers for wider grasping capability (2024), doi:10.1007/s41315-024-00398-z

Notes. Closest match to the seed query: a servo pulls a tension cable to bend a printed finger and jamming of sliding layers freezes it. OVERLAP: heavy. blk_layer_jammed_printed_lamina_finger already exists and was REJECTED, so the curator has already turned this family down once - read that verdict before promoting. Also overlaps blk_cross_layer_jamming_finger_body, blk_rotational_layer_jamming_printed_finger and blk_conform_then_lock_dual_layer_jamming (all verified), plus blk_cable_underactuated_soft_bending_finger for the drive side. What this card adds is the measured servo-plus-layer numbers above, which the existing cards summarise only qualitatively, and the layer-vs-particle comparison. Print scale is a proposal, not evidence: a 60-120 mm finger for a cobot gripper, taking the three-phalanx human proportions El-Sayed states. Practical risk for a printed version: the stack must be gas-tight, so either print the skin as one sealed TPU shell or pot the PLA laminae; PLA links alone will leak. PLA is a material, not a process, so that print went to other_print_evidence under the no-inference rule. Gao 2019 abstract only (no open-access text); El-Sayed 2024 read to its 20 k char cut, which stops in section 2.2, so its own jamming-chamber construction and materials were never reached - the finger body it does state is moulded Dragon Skin 30 silicone, not printed.
