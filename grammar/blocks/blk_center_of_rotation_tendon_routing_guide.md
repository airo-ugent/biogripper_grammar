---
id: blk_center_of_rotation_tendon_routing_guide
name: Center-of-rotation tendon routing guide
organism: Homo sapiens (finger flexor tendon running over its joint centre; annular-pulley
  analog)
structure: At each joint the tendon is deflected around a smooth metal pin or rod
  and held in a printed channel that crosses the joint's rotation centre, with PTFE
  (Teflon) tube for any non-linear run and a bearing-supported routing plate where
  the tendons leave the wrist; sensor wires go through the same internal channels
  in separate PTFE tube.
function: Turns motor rotation into an almost linear, decoupled joint angle with minimal
  slack, and stops the tendon bowstringing off the printed wall, wearing a groove
  into it, or changing its effective length when the wrist bends - the failure mode
  that makes tendon hands drift out of calibration.
mechanism: 'With the tendon''s line of action passing through the axis, the moment
  arm is constant, so a measured motor travel maps to a known joint travel; ORCA exploits
  that linearity by driving each joint into both mechanical stops, detecting the stall,
  and computing the motor-to-joint ratio with no joint sensors at all. Metal pins
  and PTFE liner carry the rubbing so the printed plastic never sees tendon-on-plastic
  wear. Ruka-v2 puts the same idea at the wrist: a through-hole in the ball joint
  passes the finger tendons near the wrist rotation centre and a bearing-supported
  plate fans them out into the forearm without a sharp bend, which limits wrist-induced
  change in tendon length.'
bio_scale_mm:
- 60.0
- 100.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence:
- ORCA fingers and palm with internal tendon channels, 3D-printed PLA, tendons deflected
  around metal pins and rods, PTFE tubing for nonlinear routing, Christoph et al.
  2025
- Ruka-v2 palm and wrist guides plus the bearing-supported tendon routing plate, all
  major structural components 3D-printed (filament unstated), Liu et al. 2026
actuation:
- tendon
- servo
parameters:
- name: tendon diameter
  min: 0.4
  max: 0.4
  unit: mm
  note: braided nylon, ORCA; sizes the channel and the through-hole
- name: tendon line offset from joint centre
  min: 0
  max: null
  unit: mm
  note: source aim is passage through the centre of rotation (no tolerance published);
    the residual error term is what ORCA's calibration leaves behind
- name: deflection pin diameter
  min: null
  max: null
  unit: mm
  note: off-the-shelf metal pin/rod in the source, no size given; it exists to keep
    the tendon off printed plastic
- name: sensor wire diameter
  min: 0.2
  max: 0.2
  unit: mm
  note: copper wire routed through the finger and palm in PTFE tubing, ORCA - a second
    channel to budget in the same brick
- name: wrist rotation-axis tendon through-hole
  min: null
  max: null
  unit: mm
  note: Ruka-v2 drills the ball joint to pass finger tendons near the axis; diameter
    not reported
- name: joint range of motion (flexion)
  min: 110
  max: 140
  unit: deg
  note: MCP 110-115 deg ORCA Table I; MCP 140 deg Ruka-v2 Table 2 - the travel a constant
    moment arm must cover
- name: channel bend radius
  min: null
  max: null
  unit: mm
  note: both sources require avoiding sharp bends (Ruka-v2) and direct tendon-PLA
    contact (ORCA); no radius published
references:
- doi: null
  arxiv: '2504.04259'
  title: 'ORCA: An Open-Source, Reliable, Cost-Effective, Anthropomorphic Robotic
    Hand for Uninterrupted Dexterous Task Learning'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2603.26660'
  title: 'Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction
    for Robot Learning'
  year: 2026
  resolved: true
tags:
- grasp
- reach
- conform
confidence: 0.8
status: verified
restricted: false
notes: 'Overlap: fills the empty route brick (family tendon, biology listed there
  as ''intersegmental muscle bands'' - this card proposes the flexor-pulley/centre-of-rotation
  homolog instead and is the source a curator can cite for its channel geometry).
  The stall-based self-calibration it enables is control software, not a brick, so
  it is folded into this card''s mechanism paragraph rather than given its own card.
  The human annular-pulley (A2/A4) homolog is my own analogy - none of these hits
  cites flexor-pulley biomechanics, so no biological reference is attached and organism
  is worded as a form description. Print scale assumes a printed guide with pressed-in
  metal pin/PTFE liner, which is the reliable combination; an all-TPU printed channel
  is where abrasion will bite. bio_scale_mm is the human digit span (my estimate;
  the sources report angles and mm only for tendons and wires). Both sources state
  3D printing without naming FDM or a filament, so fdm_evidence is empty.'
provenance:
  query: open-source robot hand
  seed: s161
  source: arxiv
  worker: s161
  batch: 1
---

# Center-of-rotation tendon routing guide

Organism: Homo sapiens (finger flexor tendon running over its joint centre; annular-pulley analog).

Structure. At each joint the tendon is deflected around a smooth metal pin or rod and held in a printed channel that crosses the joint's rotation centre, with PTFE (Teflon) tube for any non-linear run and a bearing-supported routing plate where the tendons leave the wrist; sensor wires go through the same internal channels in separate PTFE tube.

Function. Turns motor rotation into an almost linear, decoupled joint angle with minimal slack, and stops the tendon bowstringing off the printed wall, wearing a groove into it, or changing its effective length when the wrist bends - the failure mode that makes tendon hands drift out of calibration.

Mechanism. With the tendon's line of action passing through the axis, the moment arm is constant, so a measured motor travel maps to a known joint travel; ORCA exploits that linearity by driving each joint into both mechanical stops, detecting the stall, and computing the motor-to-joint ratio with no joint sensors at all. Metal pins and PTFE liner carry the rubbing so the printed plastic never sees tendon-on-plastic wear. Ruka-v2 puts the same idea at the wrist: a through-hole in the ball joint passes the finger tendons near the wrist rotation centre and a bearing-supported plate fans them out into the forearm without a sharp bend, which limits wrist-induced change in tendon length.

Scale: organism 60 to 100 mm; proposed brick 20 to 60 mm.

Other print evidence (not FDM):
- ORCA fingers and palm with internal tendon channels, 3D-printed PLA, tendons deflected around metal pins and rods, PTFE tubing for nonlinear routing, Christoph et al. 2025
- Ruka-v2 palm and wrist guides plus the bearing-supported tendon routing plate, all major structural components 3D-printed (filament unstated), Liu et al. 2026

References:
- ORCA: An Open-Source, Reliable, Cost-Effective, Anthropomorphic Robotic Hand for Uninterrupted Dexterous Task Learning (2025), arXiv:2504.04259
- Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction for Robot Learning (2026), arXiv:2603.26660

Notes. Overlap: fills the empty route brick (family tendon, biology listed there as 'intersegmental muscle bands' - this card proposes the flexor-pulley/centre-of-rotation homolog instead and is the source a curator can cite for its channel geometry). The stall-based self-calibration it enables is control software, not a brick, so it is folded into this card's mechanism paragraph rather than given its own card. The human annular-pulley (A2/A4) homolog is my own analogy - none of these hits cites flexor-pulley biomechanics, so no biological reference is attached and organism is worded as a form description. Print scale assumes a printed guide with pressed-in metal pin/PTFE liner, which is the reliable combination; an all-TPU printed channel is where abrasion will bite. bio_scale_mm is the human digit span (my estimate; the sources report angles and mm only for tendons and wires). Both sources state 3D printing without naming FDM or a filament, so fdm_evidence is empty.
