---
id: blk_human_metacarpophalangeal_knuckle_joint
name: Human metacarpophalangeal knuckle joint
organism: Homo sapiens (human hand)
structure: 'The knuckle (MCP) is a condylar joint between the convex metacarpal head
  and the shallow cup at the base of the proximal phalanx, enclosed by a capsule and
  volar plate. It carries two axes at once: a transverse one for flexion/extension
  and a longitudinal one that spreads the finger away from or toward the middle finger.'
function: It gives each ray the spread needed to enclose objects of different width
  and to place fingertips around a tool handle. Its placement also sets the thumb-to-finger
  opposition volume the hand can reach.
mechanism: 'Cheap direct-driven hands approximate the ball joint with two closely
  spaced servo axes: one bends the finger, the next swings it sideways. When the sideways
  axis stays fixed to the palm it degenerates once the finger link becomes parallel
  to it (LEAP-C Hand puts that axis normal to the palm and loses the DoF when flexed,
  Allegro puts it in the palm plane and loses it when extended), so LEAP Hand re-references
  it into the frame of the first finger joint and keeps it perpendicular to the link,
  holding both DoFs curled or straight. Reproduced as a brick, that means the adduction
  servo and its horn sit inside the printed link, not the palm.'
bio_scale_mm:
- 12.0
- 28.0
print_scale_mm:
- 30.0
- 55.0
fdm_evidence:
- Hard palm plus soft rubber fingertips printed on a commodity (~200-250 USD) filament
  printer using Ninjaflex-type flexible filament, Shaw 2023
other_print_evidence:
- Modular 3D-printed fingers with independent joint motors on all 23 DoF, process
  unstated, Dong 2025
- 20-DoA hand combining 3D-printed parts with custom gears, process unstated, Wan
  2025
- Hand built from off-the-shelf Dynamixel servos, fasteners and 3D-printed parts,
  process unstated, Richardson 2025
actuation:
- servo
- passive
parameters:
- name: abduction axis to first-joint axis angle
  min: 90
  max: 90
  unit: deg
  note: LEAP Hand keeps the spread axis perpendicular to the proximal-joint frame;
    a palm-fixed axis loses the DoF in one finger pose
- name: servo axes per knuckle module
  min: 2
  max: 2
  unit: count
  note: ball joint approximated by two motors arranged close together (Shaw 2023)
- name: DoFs per finger ray
  min: 3
  max: 4
  unit: count
  note: MCP flexion/extension plus MCP spread plus hinge PIP and hinge DIP in the
    human hand; the hinges take one actuator each
- name: finger-to-thumb opposable volume
  min: 204281
  max: 1125556
  unit: mm^3
  note: extremes of Shaw 2023 Table II (Allegro ring finger to LEAP index finger),
    sampled over 25,000 joint configurations; a CAD-scoring target for template variants
    at fixed hand size
- name: printable layout freedom
  min: null
  max: null
  unit: null
  note: LEAP's palm is modular in finger length, number of fingers and inter-finger
    spacing, but the paper gives no mm values for them
references:
- doi: null
  arxiv: '2309.06440'
  title: 'LEAP Hand: Low-Cost, Efficient, and Anthropomorphic Hand for Robot Learning'
  year: 2023
  resolved: true
- doi: null
  arxiv: '2506.04982'
  title: 'GEX: Democratizing Dexterity with Fully-Actuated Dexterous Hand and Exoskeleton
    Glove'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2510.16931'
  title: 'RAPID Hand Prototype: Design of an Affordable, Fully-Actuated Biomimetic
    Hand for Dexterous Teleoperation'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2509.26236'
  title: 'ISyHand: A Dexterous Multi-finger Robot Hand with an Articulated Palm'
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- reach
confidence: 0.7
status: merged
restricted: false
notes: 'Overlap: refines existing bricks dxl_joint and finger_root - this is a knuckle
  brick that carries a second bus servo inside the link frame instead of the palm,
  which no library brick covers. The biology is the source''s own framing (Shaw 2023
  names the MCP ball joint and the two-motor approximation and draws the human hand
  for comparison). bio_scale_mm [12, 28] is my anatomical estimate for the metacarpal-head
  plus phalanx-base unit; the paper shows hands to scale but reports no mm for the
  joint. print_scale_mm [30, 55] chosen as the module that sandwiches two Dynamixel-class
  servo bodies and horns on a human-plus-scale hand (LEAP is drawn larger than a human
  hand, ~2000 USD, 4 h assembly). FDM entry rests on the paper''s statement that Reprap-derived
  extruders/hot-ends let it print flexible filaments such as Ninjaflex for the palm
  and soft fingertips; per-part materials are not tabulated, so read that entry as
  process-level, not part-level. No embedded instructions found.'
provenance:
  query: low-cost dexterous hand
  seed: s162
  source: arxiv
  worker: s162
  batch: 1
---

# Human metacarpophalangeal knuckle joint

Organism: Homo sapiens (human hand).

Structure. The knuckle (MCP) is a condylar joint between the convex metacarpal head and the shallow cup at the base of the proximal phalanx, enclosed by a capsule and volar plate. It carries two axes at once: a transverse one for flexion/extension and a longitudinal one that spreads the finger away from or toward the middle finger.

Function. It gives each ray the spread needed to enclose objects of different width and to place fingertips around a tool handle. Its placement also sets the thumb-to-finger opposition volume the hand can reach.

Mechanism. Cheap direct-driven hands approximate the ball joint with two closely spaced servo axes: one bends the finger, the next swings it sideways. When the sideways axis stays fixed to the palm it degenerates once the finger link becomes parallel to it (LEAP-C Hand puts that axis normal to the palm and loses the DoF when flexed, Allegro puts it in the palm plane and loses it when extended), so LEAP Hand re-references it into the frame of the first finger joint and keeps it perpendicular to the link, holding both DoFs curled or straight. Reproduced as a brick, that means the adduction servo and its horn sit inside the printed link, not the palm.

Scale: organism 12 to 28 mm; proposed brick 30 to 55 mm.

FDM evidence:
- Hard palm plus soft rubber fingertips printed on a commodity (~200-250 USD) filament printer using Ninjaflex-type flexible filament, Shaw 2023

Other print evidence (not FDM):
- Modular 3D-printed fingers with independent joint motors on all 23 DoF, process unstated, Dong 2025
- 20-DoA hand combining 3D-printed parts with custom gears, process unstated, Wan 2025
- Hand built from off-the-shelf Dynamixel servos, fasteners and 3D-printed parts, process unstated, Richardson 2025

References:
- LEAP Hand: Low-Cost, Efficient, and Anthropomorphic Hand for Robot Learning (2023), arXiv:2309.06440
- GEX: Democratizing Dexterity with Fully-Actuated Dexterous Hand and Exoskeleton Glove (2025), arXiv:2506.04982
- RAPID Hand Prototype: Design of an Affordable, Fully-Actuated Biomimetic Hand for Dexterous Teleoperation (2025), arXiv:2510.16931
- ISyHand: A Dexterous Multi-finger Robot Hand with an Articulated Palm (2025), arXiv:2509.26236

Notes. Overlap: refines existing bricks dxl_joint and finger_root - this is a knuckle brick that carries a second bus servo inside the link frame instead of the palm, which no library brick covers. The biology is the source's own framing (Shaw 2023 names the MCP ball joint and the two-motor approximation and draws the human hand for comparison). bio_scale_mm [12, 28] is my anatomical estimate for the metacarpal-head plus phalanx-base unit; the paper shows hands to scale but reports no mm for the joint. print_scale_mm [30, 55] chosen as the module that sandwiches two Dynamixel-class servo bodies and horns on a human-plus-scale hand (LEAP is drawn larger than a human hand, ~2000 USD, 4 h assembly). FDM entry rests on the paper's statement that Reprap-derived extruders/hot-ends let it print flexible filaments such as Ninjaflex for the palm and soft fingertips; per-part materials are not tabulated, so read that entry as process-level, not part-level. No embedded instructions found.
