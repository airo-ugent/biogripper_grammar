---
id: blk_spooled_cable_cinch_drive_mount
name: Spooled cable cinch drive mount
organism: None reported (printed PLA servo base and cable-guide block; the library
  analogue is a flexor sheath or pulley guiding a tendon)
structure: A printed mount carries the two serial-bus servos whose spools wind the
  steel cinch cables, and an upper guide block with a support beam on each prong that
  turns the wire runs from the spools into the cushion tubes of the pockets. Wire
  ends are joined in pairs with aluminium crimps, so a single pull closes and a second
  cable opens; the whole drive counts as part of a nine-component gripper.
function: It converts the rotary output of servos mounted inside the gripper body
  into the radial squeeze of the envelope, and reacts the upward load the tensioned
  cables apply while fruit is held. It also gives the gripper both directions of motion
  from two motors, which is how the source keeps component count and control requirements
  low.
mechanism: Cable wound on a servo spool pays in when the motor turns one way and pays
  out to release the other, so the same spool both cinches and lets the pocket open.
  The per-prong guide beams fix each run's direction, so the pull gathers the two
  pockets toward each other instead of dragging them sideways and spoiling the grip
  geometry. The rigid base takes the reaction force from the tensioned wires, which
  would otherwise bend the pocket mount and change the envelope's centre.
bio_scale_mm:
- 30.0
- 61.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Motor base, upper pocket mount and circuit-board mount in PLA (print process unstated),
  Patel et al. 2025
actuation:
- servo
- tendon
parameters:
- name: actuating cables
  min: 2
  max: 2
  unit: count
  note: one closes, one opens; each acts on both pockets because the wire ends are
    crimped into a pair
- name: servos in the gripper body
  min: 2
  max: 2
  unit: count
  note: Dynamixel XL330-M288T, with position, velocity and current control
- name: gripper component count
  min: 9
  max: 9
  unit: count
  note: the source's own measure of mechanical simplicity, useful as a design budget
    for a brick
- name: cable support beams per prong
  min: null
  max: null
  unit: count
  note: stated to exist and to set the pull direction; number and size not reported
- name: mount block envelope
  min: 30
  max: 90
  unit: mm
  note: 'assumed: the 61 mm pocket arc is source-reported, the 30 mm floor is my allowance
    for a small serial-bus servo'
- name: servo grip set-point current
  min: 100
  max: 100
  unit: mA
  note: the spool's tensioning limit, tunable for grip strength
references:
- doi: null
  arxiv: '2510.18127'
  title: 'ANGEL: A Novel Gripper for Versatile and Light-touch Fruit Harvesting'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2510.21771'
  title: Improving the performance of AI-powered Affordable Robotics for Assistive
    Tasks
  year: 2025
  resolved: true
tags:
- grasp
- wrap
confidence: 0.85
status: merged
restricted: false
notes: 'OVERLAP: this is the tendon/mount side of the same gripper as the first card,
  so it overlaps library bricks route (tendon routing) and spool (actuator), the rm49
  and rq85_finger mounts, and cards blk_ratcheting_tendon_tensioning_spool, blk_carpal_tunnel_tendon_guide,
  blk_center_of_rotation_tendon_routing_guide and blk_converging_palmar_flexor_tendon_routing.
  It adds printed PLA evidence for a servo base that reacts cable tension inside the
  gripper body, and the crimped-pair trick by which one linear pull closes both pockets.
  Kept as a separate card because it lands in a different brick family (tendon and
  mount, not tip). Scale fields are partly assumed: the source reports no mount dimensions,
  and 61 mm is its pocket arc. The PACT hit (arXiv 2510.21771, abstract only) is cited
  as further evidence that a six-servo arm with 3D-printed grippers is used for cleaning
  spills and feeding, i.e. this drive architecture is viable for the cleaning cobot,
  but it reports no mechanism detail, so it earns no card of its own.'
provenance:
  query: printed gripper servo
  seed: v009
  source: arxiv
  worker: v009
  batch: 2
---

# Spooled cable cinch drive mount

Organism: None reported (printed PLA servo base and cable-guide block; the library analogue is a flexor sheath or pulley guiding a tendon).

Structure. A printed mount carries the two serial-bus servos whose spools wind the steel cinch cables, and an upper guide block with a support beam on each prong that turns the wire runs from the spools into the cushion tubes of the pockets. Wire ends are joined in pairs with aluminium crimps, so a single pull closes and a second cable opens; the whole drive counts as part of a nine-component gripper.

Function. It converts the rotary output of servos mounted inside the gripper body into the radial squeeze of the envelope, and reacts the upward load the tensioned cables apply while fruit is held. It also gives the gripper both directions of motion from two motors, which is how the source keeps component count and control requirements low.

Mechanism. Cable wound on a servo spool pays in when the motor turns one way and pays out to release the other, so the same spool both cinches and lets the pocket open. The per-prong guide beams fix each run's direction, so the pull gathers the two pockets toward each other instead of dragging them sideways and spoiling the grip geometry. The rigid base takes the reaction force from the tensioned wires, which would otherwise bend the pocket mount and change the envelope's centre.

Scale: organism 30 to 61 mm; proposed brick 30 to 90 mm.

Other print evidence (not FDM):
- Motor base, upper pocket mount and circuit-board mount in PLA (print process unstated), Patel et al. 2025

References:
- ANGEL: A Novel Gripper for Versatile and Light-touch Fruit Harvesting (2025), arXiv:2510.18127
- Improving the performance of AI-powered Affordable Robotics for Assistive Tasks (2025), arXiv:2510.21771

Notes. OVERLAP: this is the tendon/mount side of the same gripper as the first card, so it overlaps library bricks route (tendon routing) and spool (actuator), the rm49 and rq85_finger mounts, and cards blk_ratcheting_tendon_tensioning_spool, blk_carpal_tunnel_tendon_guide, blk_center_of_rotation_tendon_routing_guide and blk_converging_palmar_flexor_tendon_routing. It adds printed PLA evidence for a servo base that reacts cable tension inside the gripper body, and the crimped-pair trick by which one linear pull closes both pockets. Kept as a separate card because it lands in a different brick family (tendon and mount, not tip). Scale fields are partly assumed: the source reports no mount dimensions, and 61 mm is its pocket arc. The PACT hit (arXiv 2510.21771, abstract only) is cited as further evidence that a six-servo arm with 3D-printed grippers is used for cleaning spills and feeding, i.e. this drive architecture is viable for the cleaning cobot, but it reports no mechanism detail, so it earns no card of its own.
