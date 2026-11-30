---
id: blk_enclosed_daisy_chain_cable_conduit_link
name: Enclosed daisy-chain cable conduit link
organism: Homo sapiens (digital flexor sheath and retinacular pulleys that keep a
  tendon inside the digit); the source reports only a robot's cable routing
structure: 'Each finger link prints as two stacked layers: a base layer whose topography
  routes the three-wire servo cable from the proximal motor to the underside of the
  link and from the distal motor to the top, and a cover layer that closes over and
  shields the wire. The link is the same part the joint servo bolts to, so the conduit
  and the joint axis are one printed geometry.'
function: 'A flexor sheath holds its tendon on the line of action and stops it bowstringing,
  snagging or wearing against the joint. Here the same idea protects the actuator
  wiring: on comparable on-joint servo hands the exposed motor wiring snags, breaks
  and takes the whole circuit down with it.'
mechanism: Fixing the cable path inside the link sets its bend radius and pre-bends
  the wires along the primary actuation direction, so each flexion cycles the insulation
  far less; the printed cover takes abrasion and contact instead of the wire. With
  twelve finger-mounted servos daisy-chained in a hand that opens and closes on a
  roughly 1 s cycle, the conduit is what keeps a wear-out failure from disabling the
  entire digit, and the two-layer split keeps every joint serviceable in 3:22 to 7:26.
bio_scale_mm:
- 20.0
- 70.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence:
- ISyHand finger linkages with integrated cable routing plus protective cover layer,
  CPE HG100 (design also stated robust in PLA, PLA+, PCTG, Onyx and flexible TPU)
  - Richardson 2025
other_print_evidence: []
actuation:
- passive
- servo
- tendon
parameters:
- name: printed layers per link
  min: 2
  max: 2
  unit: layer
  note: routing base layer plus cover layer; source-stated as the link's two layers
- name: conduit channel width
  min: 4
  max: 8
  unit: mm
  note: my proposal for a three-wire servo cable; the source gives no channel dimension
- name: link length
  min: 40
  max: 80
  unit: mm
  note: my proposal from the 255 mm hand carrying three joints per digit
- name: servo DoF routed per digit
  min: 3
  max: 3
  unit: servo
  note: daisy-chain of XL330-M288-T flexion motors along each finger and thumb
- name: cable pre-bend
  min: null
  max: null
  unit: null
  note: wires pre-bent in the primary actuation direction before the cover is fitted;
    no radius reported
- name: joint service time
  min: 202
  max: 446
  unit: s
  note: index distal 3:22 to outer palm 7:26, mean 5:08; the two-layer link is what
    makes this repeatable
references:
- doi: null
  arxiv: '2509.26236'
  title: 'ISyHand: A Dexterous Multi-finger Robot Hand with an Articulated Palm'
  year: 2025
  resolved: true
tags:
- reach
- grasp
confidence: 0.85
status: merged
restricted: false
notes: 'OVERLAP: brick ''route'' (tendon family; blk_annular_pulley_tendon_trochlea,
  blk_finger_flexor_sheath_annular_pulleys) and blk_saddle_thumb_with_cable_crossed.
  Difference worth keeping: the existing cards route TENDONS through a sheath; this
  routes ELECTRIC CABLE in a two-layer printed link, which is the servo-integrated
  analogue the library needs for any on-joint brick, and it is the failure mode named
  against existing hands. tags are indirect: the conduit is not itself a contact feature;
  it earns ''reach'' because snagging is what breaks a hand inserted into a confined
  space. ORGANISM IS MY ATTRIBUTION - the source says nothing about sheath anatomy.
  Channel and link dimensions are my proposals, not source data.'
provenance:
  query: Dynamixel hand
  seed: v002
  source: arxiv
  worker: v002
  batch: 2
---

# Enclosed daisy-chain cable conduit link

Organism: Homo sapiens (digital flexor sheath and retinacular pulleys that keep a tendon inside the digit); the source reports only a robot's cable routing.

Structure. Each finger link prints as two stacked layers: a base layer whose topography routes the three-wire servo cable from the proximal motor to the underside of the link and from the distal motor to the top, and a cover layer that closes over and shields the wire. The link is the same part the joint servo bolts to, so the conduit and the joint axis are one printed geometry.

Function. A flexor sheath holds its tendon on the line of action and stops it bowstringing, snagging or wearing against the joint. Here the same idea protects the actuator wiring: on comparable on-joint servo hands the exposed motor wiring snags, breaks and takes the whole circuit down with it.

Mechanism. Fixing the cable path inside the link sets its bend radius and pre-bends the wires along the primary actuation direction, so each flexion cycles the insulation far less; the printed cover takes abrasion and contact instead of the wire. With twelve finger-mounted servos daisy-chained in a hand that opens and closes on a roughly 1 s cycle, the conduit is what keeps a wear-out failure from disabling the entire digit, and the two-layer split keeps every joint serviceable in 3:22 to 7:26.

Scale: organism 20 to 70 mm; proposed brick 40 to 80 mm.

FDM evidence:
- ISyHand finger linkages with integrated cable routing plus protective cover layer, CPE HG100 (design also stated robust in PLA, PLA+, PCTG, Onyx and flexible TPU) - Richardson 2025

References:
- ISyHand: A Dexterous Multi-finger Robot Hand with an Articulated Palm (2025), arXiv:2509.26236

Notes. OVERLAP: brick 'route' (tendon family; blk_annular_pulley_tendon_trochlea, blk_finger_flexor_sheath_annular_pulleys) and blk_saddle_thumb_with_cable_crossed. Difference worth keeping: the existing cards route TENDONS through a sheath; this routes ELECTRIC CABLE in a two-layer printed link, which is the servo-integrated analogue the library needs for any on-joint brick, and it is the failure mode named against existing hands. tags are indirect: the conduit is not itself a contact feature; it earns 'reach' because snagging is what breaks a hand inserted into a confined space. ORGANISM IS MY ATTRIBUTION - the source says nothing about sheath anatomy. Channel and link dimensions are my proposals, not source data.
