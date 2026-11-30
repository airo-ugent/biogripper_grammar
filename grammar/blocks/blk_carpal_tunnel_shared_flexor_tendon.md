---
id: blk_carpal_tunnel_shared_flexor_tendon
name: Carpal-tunnel shared flexor tendon routing
organism: 'Homo sapiens (human hand: shared digital flexor tendons through the carpal
  tunnel, one muscle belly driving several digits)'
structure: A single tendon line is drawn through a constrained tunnel at the wrist
  base, then split across the digits and looped through every joint of each finger;
  the split sits on a differential (parallel slider, moving pulley, fixed pulley or
  a spring group) rather than on fixed anchorages. In the SoftHand Model-W both the
  closing and opening lines are guided through a carpal-tunnel-inspired channel so
  all motors sit in the forearm.
function: One or two motors close several fingers around objects of unlike shape,
  and the palm stays thin and light because the actuators are proximal. The human
  version also lets one muscle share its force between fingers, so a blocked finger
  passes effort to its neighbours.
mechanism: 'The differential equalises tension between the digit lines, so underactuation
  comes for free: the line takes up slack where the object is not and the fingers
  conform to the shape they meet. Compliance in the actuator coupling absorbs routing
  friction and the slack that a printed guide path inevitably adds. Friction is the
  real cost, and it is directional: a cable that wraps a moving pulley transfers load
  by the Capstan ratio, and the SpiRobs case in MuJoCable shows friction-driven load
  growth plus a proximal shift of joint rotation that an ideal tendon model misses.'
bio_scale_mm:
- 90.0
- 215.0
print_scale_mm:
- 80.0
- 100.0
fdm_evidence: []
other_print_evidence:
- 3D-printed five-finger hand, overall length 200 mm, palm width 90 mm and 26 mm palm-to-back-cover
  depth, tendon routing printed into the structure (process not stated), Li 2024 (arXiv
  2406.12731)
- 3D-printed underactuated hand with integrated carpal-tunnel tendon routing, antagonistic
  mechanism and 2-DOF tendon-driven wrist, 4 degrees of actuation (process not stated),
  Merritt 2026 (arXiv 2604.00738)
actuation:
- tendon
- servo
- passive
parameters:
- name: palm/hub width
  min: 80
  max: 95
  unit: mm
  note: 90 mm in arXiv 2406.12731
- name: hub depth
  min: 20
  max: 30
  unit: mm
  note: 26 mm palm to back cover in arXiv 2406.12731; sets the room for the differential
    and the tunnel
- name: appendage length (hand)
  min: 200
  max: 215
  unit: mm
  note: 200 mm arXiv 2406.12731, 213.5 mm arXiv 2509.12969
- name: actuators
  min: 2
  max: 6
  unit: count
  note: 2 (open+close) in arXiv 2406.12731, 4 degrees of actuation in arXiv 2604.00738,
    6 for 10 joints in arXiv 2509.12969
- name: joints driven per actuator
  min: 1.7
  max: 5
  unit: ratio
  note: 10 joints / 6 actuators = 1.7 (arXiv 2509.12969); one tendon through all joints
    of a hand is the extreme in arXiv 2406.12731
- name: differential type
  min: null
  max: null
  unit: option
  note: parallel slider, moving pulley, fixed pulley or spring group, all listed in
    arXiv 2406.12731; a printed template could switch these
- name: coupling compliance
  min: null
  max: null
  unit: N/mm
  note: soft-synergy spring in the tendon-actuator coupling; the value is not in the
    fetched text
- name: capstan wrap angle on routing pulleys
  min: null
  max: null
  unit: deg
  note: not given; MuJoCable (arXiv 2609.09612) resolves directional Capstan propagation
    and reports pulley-benchmark Capstan-ratio error below 0.5%
references:
- doi: null
  arxiv: '2406.12731'
  title: 'Tactile SoftHand-A: 3D-Printed, Tactile, Highly-underactuated, Anthropomorphic
    Robot Hand with an Antagonistic Tendon Mechanism'
  year: 2024
  resolved: true
- doi: null
  arxiv: '2604.00738'
  title: 'SoftHand Model-W: A 3D-Printed, Anthropomorphic, Underactuated Robot Hand
    with Integrated Wrist and Carpal Tunnel'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2609.09612'
  title: 'MuJoCable: Reduced-Order Surface-Routed Cable Transmission for Tendon-Driven
    Robots'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2509.12969'
  title: Underactuated Robotic Hand with Grasp State Estimation Using Tendon-Based
    Proprioception
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'Best candidate source card for the registry gap route (tendon family, no source
  card) and it also carries the human carpal-tunnel framing the brief wants for grasp-and-wrap
  routing. Only 2406.12731 and 2509.12969 were read in full; 2604.00738 and 2609.09612
  are cited from their abstracts in the hits file. bio_scale_mm is palm width to hand
  length from the anthropomorphic robots, not an anatomy paper. Main printed-realisation
  risk: routing friction and slack (MuJoCable''s whole point), so a printed guide
  needs low-friction inserts or a bearing surface, and the tension margin from card
  3 should be budgeted against it. No FDM evidence in any of these texts.'
provenance:
  query: underactuated tendon finger
  seed: s006
  source: arxiv
  worker: s006
  batch: 1
---

# Carpal-tunnel shared flexor tendon routing

Organism: Homo sapiens (human hand: shared digital flexor tendons through the carpal tunnel, one muscle belly driving several digits).

Structure. A single tendon line is drawn through a constrained tunnel at the wrist base, then split across the digits and looped through every joint of each finger; the split sits on a differential (parallel slider, moving pulley, fixed pulley or a spring group) rather than on fixed anchorages. In the SoftHand Model-W both the closing and opening lines are guided through a carpal-tunnel-inspired channel so all motors sit in the forearm.

Function. One or two motors close several fingers around objects of unlike shape, and the palm stays thin and light because the actuators are proximal. The human version also lets one muscle share its force between fingers, so a blocked finger passes effort to its neighbours.

Mechanism. The differential equalises tension between the digit lines, so underactuation comes for free: the line takes up slack where the object is not and the fingers conform to the shape they meet. Compliance in the actuator coupling absorbs routing friction and the slack that a printed guide path inevitably adds. Friction is the real cost, and it is directional: a cable that wraps a moving pulley transfers load by the Capstan ratio, and the SpiRobs case in MuJoCable shows friction-driven load growth plus a proximal shift of joint rotation that an ideal tendon model misses.

Scale: organism 90 to 215 mm; proposed brick 80 to 100 mm.

Other print evidence (not FDM):
- 3D-printed five-finger hand, overall length 200 mm, palm width 90 mm and 26 mm palm-to-back-cover depth, tendon routing printed into the structure (process not stated), Li 2024 (arXiv 2406.12731)
- 3D-printed underactuated hand with integrated carpal-tunnel tendon routing, antagonistic mechanism and 2-DOF tendon-driven wrist, 4 degrees of actuation (process not stated), Merritt 2026 (arXiv 2604.00738)

References:
- Tactile SoftHand-A: 3D-Printed, Tactile, Highly-underactuated, Anthropomorphic Robot Hand with an Antagonistic Tendon Mechanism (2024), arXiv:2406.12731
- SoftHand Model-W: A 3D-Printed, Anthropomorphic, Underactuated Robot Hand with Integrated Wrist and Carpal Tunnel (2026), arXiv:2604.00738
- MuJoCable: Reduced-Order Surface-Routed Cable Transmission for Tendon-Driven Robots (2026), arXiv:2609.09612
- Underactuated Robotic Hand with Grasp State Estimation Using Tendon-Based Proprioception (2025), arXiv:2509.12969

Notes. Best candidate source card for the registry gap route (tendon family, no source card) and it also carries the human carpal-tunnel framing the brief wants for grasp-and-wrap routing. Only 2406.12731 and 2509.12969 were read in full; 2604.00738 and 2609.09612 are cited from their abstracts in the hits file. bio_scale_mm is palm width to hand length from the anthropomorphic robots, not an anatomy paper. Main printed-realisation risk: routing friction and slack (MuJoCable's whole point), so a printed guide needs low-friction inserts or a bearing surface, and the tension margin from card 3 should be budgeted against it. No FDM evidence in any of these texts.
