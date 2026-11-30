---
id: blk_integral_cable_conduit_finger_link
name: Integral cable-conduit finger link
organism: Homo sapiens (digital flexor sheath / osteofibrous tunnel over the phalanx)
structure: 'A two-layer printed finger link: the layer bolted to the motor carries
  channels that route the three-wire motor cable to the underside on its way in and
  to the top on its way out, and the second layer is a cover that closes the channel
  over the wire.'
function: It keeps the power and signal lines that feed the joints from snagging on
  the grasped object or the work surface, and stops them chafing where the finger
  bends over and over.
mechanism: The channel holds the cable on a fixed arc and the wires are pre-bent in
  the primary actuation direction, so they never have to straighten fully and fatigue
  slowly, while the cover takes the contact and snag load. The authors present this
  as the remedy for the exposed-wiring failures that degrade other on-joint servo
  hands, where one snagged wire can take out the whole daisy chain.
bio_scale_mm:
- 25.0
- 45.0
print_scale_mm:
- 40.0
- 60.0
fdm_evidence:
- ISyHand two-layer finger linkages with internal cable routing and protective covers,
  Fillamentum CPE HG100 filament, Richardson 2025
other_print_evidence: []
actuation:
- servo
- tendon
parameters:
- name: layers per link
  min: 2
  max: 2
  unit: layers
  note: routing layer plus covering layer that protects the wires
- name: wires per cable
  min: 3
  max: 3
  unit: conductors
  note: the paper's own description of the motor cable as three-wire
- name: cables daisy-chained per digit
  min: 3
  max: 3
  unit: links
  note: one per joint servo, routed down the sides of the finger
- name: channel bend radius
  min: null
  max: null
  unit: mm
  note: not reported; the mechanism is a fixed arc plus a pre-bend in the actuation
    direction
- name: routing side
  min: null
  max: null
  unit: n/a
  note: cabling routed along the sides of the finger to reduce wear and damage risk
- name: cover fastening
  min: null
  max: null
  unit: n/a
  note: second layer shown detached from the motor in Fig. 5; fixings not specified
references:
- doi: null
  arxiv: '2509.26236'
  title: 'ISyHand: A Dexterous Multi-finger Robot Hand with an Articulated Palm'
  year: 2025
  resolved: true
tags:
- grasp
- reach
confidence: 0.85
status: verified
restricted: false
notes: 'OVERLAP: a cable-conduit version of the tendon-routing mechanism class already
  carried by library brick route (sources blk_split_tendon_chiasma_with_shared_sheath,
  blk_spider_monkey_prehensile_tail_chain) and by blk_annular_pulley_tendon_trochlea
  and blk_carpal_tunnel_tendon_guide. The new contribution is printed evidence that
  an integral conduit on the sides of a link, with a pre-bent line, replaces the exposed
  wiring that fails on comparable servo hands; the biological reading (osteofibrous
  sheath constraining a tendon to a constant arc) is mine, the source only claims
  the engineering fix. For the brick library this is a wall/channel feature to embed
  in any finger or wrist segment rather than a standalone appendage, and it equally
  protects a real tendon or a Bowden line. bio_scale_mm 25-45 mm is one human phalanx
  plus its sheath, derived from the source''s ''about 50% larger than an average adult
  male hand''; print_scale_mm is the printed link length.'
provenance:
  query: ISyHand
  seed: v013
  source: arxiv
  worker: v013
  batch: 2
---

# Integral cable-conduit finger link

Organism: Homo sapiens (digital flexor sheath / osteofibrous tunnel over the phalanx).

Structure. A two-layer printed finger link: the layer bolted to the motor carries channels that route the three-wire motor cable to the underside on its way in and to the top on its way out, and the second layer is a cover that closes the channel over the wire.

Function. It keeps the power and signal lines that feed the joints from snagging on the grasped object or the work surface, and stops them chafing where the finger bends over and over.

Mechanism. The channel holds the cable on a fixed arc and the wires are pre-bent in the primary actuation direction, so they never have to straighten fully and fatigue slowly, while the cover takes the contact and snag load. The authors present this as the remedy for the exposed-wiring failures that degrade other on-joint servo hands, where one snagged wire can take out the whole daisy chain.

Scale: organism 25 to 45 mm; proposed brick 40 to 60 mm.

FDM evidence:
- ISyHand two-layer finger linkages with internal cable routing and protective covers, Fillamentum CPE HG100 filament, Richardson 2025

References:
- ISyHand: A Dexterous Multi-finger Robot Hand with an Articulated Palm (2025), arXiv:2509.26236

Notes. OVERLAP: a cable-conduit version of the tendon-routing mechanism class already carried by library brick route (sources blk_split_tendon_chiasma_with_shared_sheath, blk_spider_monkey_prehensile_tail_chain) and by blk_annular_pulley_tendon_trochlea and blk_carpal_tunnel_tendon_guide. The new contribution is printed evidence that an integral conduit on the sides of a link, with a pre-bent line, replaces the exposed wiring that fails on comparable servo hands; the biological reading (osteofibrous sheath constraining a tendon to a constant arc) is mine, the source only claims the engineering fix. For the brick library this is a wall/channel feature to embed in any finger or wrist segment rather than a standalone appendage, and it equally protects a real tendon or a Bowden line. bio_scale_mm 25-45 mm is one human phalanx plus its sheath, derived from the source's 'about 50% larger than an average adult male hand'; print_scale_mm is the printed link length.
