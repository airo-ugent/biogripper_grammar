---
id: blk_cable_duct_inside_printed_finger_link
name: Cable duct inside printed finger link
organism: None reported (printed harness duct in a servo finger link; engineering
  analogue of a tendon sheath)
structure: 'Each finger link is a two-layer print: the layer bolted to the motor carries
  a channel that takes the three-wire cable from the proximal motor underneath the
  link and from the distal motor over the top, and a second layer snaps over it as
  a cover. Links chain along the finger back to a central hub on the palm, with slack
  left in the duct for extra wiring.'
function: Keeps servo wiring out of the contact surface so it cannot snag, abrade
  or fatigue as the finger twists into gaps and round objects, and lets a broken motor
  be swapped by opening one link.
mechanism: The duct fixes the cable's bend direction and pre-bends the wires along
  the actuation axis, so joint rotation cycles the wire where it was formed instead
  of at a free exit. The cover layer turns the duct into a closed section, which also
  stiffens the link and spreads load symmetrically on the motor shaft.
bio_scale_mm:
- 20.0
- 115.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence:
- Finger linkages and palm segments printed as a two-layer link with the motor cable
  routed in the first layer and covered by the second, CPE HG100 filament (also specified
  in PLA, PLA+, PCTG, Onyx, TPU), Richardson 2025
other_print_evidence:
- 23 direct-drive servo 3D-printed ambidextrous hand on an Arduino Mega with two PCA9685
  boards, CAD released; process stated only as 3D-printed, Gonzalez Amador 2025
actuation:
- passive
parameters:
- name: link layers
  min: 2
  max: 2
  unit: null
  note: routing layer plus protective cover layer
- name: conductors per daisy-chained motor cable
  min: 3
  max: 3
  unit: null
  note: null
- name: servos per finger routed through the duct
  min: 3
  max: 3
  unit: null
  note: three XL330-class on-joint motors per finger and thumb
- name: carrier hand length
  min: 255
  max: 255
  unit: mm
  note: the reported envelope the duct is designed into
- name: carrier hand thickness
  min: 38
  max: 38
  unit: mm
  note: depth budget shared by motors, duct and palm hub
- name: spare wiring capacity in duct
  min: null
  max: null
  unit: null
  note: 'stated qualitatively: space designed in for additional wiring and fingertip
    sensors'
- name: joint disassembly and reassembly time
  min: 3.4
  max: 7.4
  unit: min
  note: expert, five representative joints, mean 5:08; shortest index distal 3:22,
    longest outer palm 7:26
- name: flat mounting faces for sensors
  min: null
  max: null
  unit: null
  note: palm and finger surfaces left flat so thin tactile sensors can be added without
    redesign
references:
- doi: 10.1109/humanoids65713.2025.11203015
  arxiv: '2509.26236'
  title: 'ISyHand: A Dexterous Multi-Finger Robot Hand with an Articulated Palm'
  year: 2025
  resolved: true
- doi: 10.48550/arxiv.2509.03690
  arxiv: '2509.03690'
  title: Low-Cost Open-Source Ambidextrous Robotic Hand with 23 Direct-Drive servos
    for American Sign Language Alphabet
  year: 2025
  resolved: true
tags:
- reach
- clean
- grasp
confidence: 0.85
status: merged
restricted: false
notes: 'Overlap: closest library entries are the tendon-sheath bricks (blk_fibrous_flexor_tendon_sheath,
  annular pulley trochlea, extensor retinacular restraint against bowstringing) -
  the same job of holding a force-transmission line on path and shielding it, but
  here the line is a servo harness; this is the brick that makes any servo-integrated
  finger survive a gap. No link-level dimension is reported, so 40-80 mm is my estimate
  for a cobot finger link inside the 255 x 38 mm envelope the source does give, and
  bio_scale_mm reuses the reported 20 mm finger width / 115 mm finger length of the
  SoftHand-A printed finger as the nearest sourced appendage. VulcanV3 is cited to
  show the scale of the problem (23 direct-drive servos, per-joint wiring on two PWM
  boards); its own print process is not stated, hence other_print_evidence.'
provenance:
  query: open-source robot hand Dynamixel XC330 3D printed
  seed: v019
  source: s2
  worker: v019
  batch: 2
---

# Cable duct inside printed finger link

Organism: None reported (printed harness duct in a servo finger link; engineering analogue of a tendon sheath).

Structure. Each finger link is a two-layer print: the layer bolted to the motor carries a channel that takes the three-wire cable from the proximal motor underneath the link and from the distal motor over the top, and a second layer snaps over it as a cover. Links chain along the finger back to a central hub on the palm, with slack left in the duct for extra wiring.

Function. Keeps servo wiring out of the contact surface so it cannot snag, abrade or fatigue as the finger twists into gaps and round objects, and lets a broken motor be swapped by opening one link.

Mechanism. The duct fixes the cable's bend direction and pre-bends the wires along the actuation axis, so joint rotation cycles the wire where it was formed instead of at a free exit. The cover layer turns the duct into a closed section, which also stiffens the link and spreads load symmetrically on the motor shaft.

Scale: organism 20 to 115 mm; proposed brick 40 to 80 mm.

FDM evidence:
- Finger linkages and palm segments printed as a two-layer link with the motor cable routed in the first layer and covered by the second, CPE HG100 filament (also specified in PLA, PLA+, PCTG, Onyx, TPU), Richardson 2025

Other print evidence (not FDM):
- 23 direct-drive servo 3D-printed ambidextrous hand on an Arduino Mega with two PCA9685 boards, CAD released; process stated only as 3D-printed, Gonzalez Amador 2025

References:
- ISyHand: A Dexterous Multi-Finger Robot Hand with an Articulated Palm (2025), doi:10.1109/humanoids65713.2025.11203015
- Low-Cost Open-Source Ambidextrous Robotic Hand with 23 Direct-Drive servos for American Sign Language Alphabet (2025), doi:10.48550/arxiv.2509.03690

Notes. Overlap: closest library entries are the tendon-sheath bricks (blk_fibrous_flexor_tendon_sheath, annular pulley trochlea, extensor retinacular restraint against bowstringing) - the same job of holding a force-transmission line on path and shielding it, but here the line is a servo harness; this is the brick that makes any servo-integrated finger survive a gap. No link-level dimension is reported, so 40-80 mm is my estimate for a cobot finger link inside the 255 x 38 mm envelope the source does give, and bio_scale_mm reuses the reported 20 mm finger width / 115 mm finger length of the SoftHand-A printed finger as the nearest sourced appendage. VulcanV3 is cited to show the scale of the problem (23 direct-drive servos, per-joint wiring on two PWM boards); its own print process is not stated, hence other_print_evidence.
