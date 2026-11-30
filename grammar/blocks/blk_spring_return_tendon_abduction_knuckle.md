---
id: blk_spring_return_tendon_abduction_knuckle
name: Spring-return tendon abduction knuckle
organism: Homo sapiens (finger abduction/adduction at the MCP of digits 2-5, per-finger
  ranges)
structure: A knuckle module at the base of each finger that carries the main flexion
  axis plus a second axis rotated about 90 degrees, so the finger can turn sideways
  in its own socket; one tendon pulls the finger inward and an off-the-shelf extension
  spring pulls it back out to a set splay. The middle knuckle is bolted solid to act
  as the palm's geometric reference.
function: Lets the hand open its spacing to pinch a thin object, close round an irregular
  outline, and roll an object between the fingers; for a cleaning gripper it is how
  a finger fan adapts to a rim, a corner or a handle.
mechanism: 'Unilateral tendon plus linear spring gives a bidirectional-looking joint
  from a single actuator: the tendon wins against the spring to adduct, and spring
  torque returns the finger to neutral the moment tension is released, which also
  fixes a repeatable rest pose and adds compliance at impact. DELTAHANDS argues the
  same synergy idea from the other side, that shared and passive action cuts actuator
  count, cost and energy while keeping the dexterity needed for cloth folding.'
bio_scale_mm:
- 15.0
- 30.0
print_scale_mm:
- 18.0
- 35.0
fdm_evidence: []
other_print_evidence:
- Independent knuckle modules and palm in 3D-printed parts with off-the-shelf bearings,
  fasteners and springs; the paper names only 'a 3D printer' as the required equipment,
  no filament, Liu 2026
- ORCA abduction (ABD) joint printed into a 3D-printed anthropomorphic hand (PLA stated
  as the printed structural material, process stated only as 3D printing), Christoph
  2025
- Soft silicone fingertips of the DELTAHANDS framework, print process for the rigid
  parts unstated, Si 2023 (abstract only)
actuation:
- tendon
- passive
- servo
parameters:
- name: Index abduction/adduction
  min: 20
  max: 25
  unit: deg
  note: human 20-25, Ruka-v2 prints 20 (Table 2)
- name: Middle-finger abduction
  min: 0
  max: 12
  unit: deg
  note: human 10-12; Ruka-v2 fixes this knuckle (0 deg) as the structural reference
    for alignment and a stiff backbone
- name: Ring abduction
  min: 20
  max: 25
  unit: deg
  note: human 20-25; Ruka-v2 prints 23
- name: Little-finger abduction
  min: 30
  max: 45
  unit: deg
  note: human 30-35; Ruka-v2 prints 45. ORCA uses one 30/30 deg ABD joint per finger
    and 45/45 deg on the thumb
- name: Actuators per abduction axis
  min: 1
  max: 1
  unit: count
  note: one forearm motor plus a passive return spring, not a pull-pull pair
- name: Return spring rate
  min: null
  max: null
  unit: N/mm
  note: '''a small extension spring'' sets the neutral splay and the contact compliance;
    no rate, wire or preload published'
- name: Knuckle module width
  min: 15
  max: 30
  unit: mm
  note: 'my sizing, not the source''s: four modules plus a fixed one must sit across
    an anthropomorphic metacarpal row'
- name: Tendon diameter
  min: 0.4
  max: 0.4
  unit: mm
  note: ORCA's single-line tendon size, offered as the starting guide bore for the
    abduction line
references:
- doi: null
  arxiv: '2603.26660'
  title: 'Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction
    for Robot Learning'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2504.04259'
  title: 'ORCA: An Open-Source, Reliable, Cost-Effective, Anthropomorphic Robotic
    Hand for Uninterrupted Dexterous Task Learning'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2310.05266'
  title: 'DELTAHANDS: A Synergistic Dexterous Hand Framework Based on Delta Robots'
  year: 2023
  resolved: true
tags:
- grasp
- conform
- reach
confidence: 0.85
status: verified
restricted: false
notes: 'OVERLAP: nearest existing cards are blk_articulated_primate_palm_carpus, blk_human_mcp_joint_lateral_compliant_finger
  and blk_juncta_tendinum_inter_digit_extensor_web; the library brick `palm` and the
  card blk_thumb_abduction_palm_plane_scoop cover thumb-plane splay only. New content:
  a printable single-axis-plus-spring module and a per-finger abduction angle table,
  which no existing card carries, plus the fixed-reference-knuckle trick (one knuckle
  rigid, the rest free) that a template needs to stay assemblable. Ruka-v2 reports
  a 51.3 percent cut in teleoperated completion time and 21.2 percent higher success
  from adding this axis plus a wrist, which is the performance case for spending a
  brick slot on it. DELTAHANDS and the ORCA ABD joint were consulted for the synergy
  rationale and the angle convention; DELTAHANDS is abstract-only here. print_scale_mm
  is the module envelope for a human-scale printed palm; spring rate deliberately
  left open because nothing is published. No servo model named.'
provenance:
  query: open-source dexterous hand
  seed: v012
  source: arxiv
  worker: v012
  batch: 2
---

# Spring-return tendon abduction knuckle

Organism: Homo sapiens (finger abduction/adduction at the MCP of digits 2-5, per-finger ranges).

Structure. A knuckle module at the base of each finger that carries the main flexion axis plus a second axis rotated about 90 degrees, so the finger can turn sideways in its own socket; one tendon pulls the finger inward and an off-the-shelf extension spring pulls it back out to a set splay. The middle knuckle is bolted solid to act as the palm's geometric reference.

Function. Lets the hand open its spacing to pinch a thin object, close round an irregular outline, and roll an object between the fingers; for a cleaning gripper it is how a finger fan adapts to a rim, a corner or a handle.

Mechanism. Unilateral tendon plus linear spring gives a bidirectional-looking joint from a single actuator: the tendon wins against the spring to adduct, and spring torque returns the finger to neutral the moment tension is released, which also fixes a repeatable rest pose and adds compliance at impact. DELTAHANDS argues the same synergy idea from the other side, that shared and passive action cuts actuator count, cost and energy while keeping the dexterity needed for cloth folding.

Scale: organism 15 to 30 mm; proposed brick 18 to 35 mm.

Other print evidence (not FDM):
- Independent knuckle modules and palm in 3D-printed parts with off-the-shelf bearings, fasteners and springs; the paper names only 'a 3D printer' as the required equipment, no filament, Liu 2026
- ORCA abduction (ABD) joint printed into a 3D-printed anthropomorphic hand (PLA stated as the printed structural material, process stated only as 3D printing), Christoph 2025
- Soft silicone fingertips of the DELTAHANDS framework, print process for the rigid parts unstated, Si 2023 (abstract only)

References:
- Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction for Robot Learning (2026), arXiv:2603.26660
- ORCA: An Open-Source, Reliable, Cost-Effective, Anthropomorphic Robotic Hand for Uninterrupted Dexterous Task Learning (2025), arXiv:2504.04259
- DELTAHANDS: A Synergistic Dexterous Hand Framework Based on Delta Robots (2023), arXiv:2310.05266

Notes. OVERLAP: nearest existing cards are blk_articulated_primate_palm_carpus, blk_human_mcp_joint_lateral_compliant_finger and blk_juncta_tendinum_inter_digit_extensor_web; the library brick `palm` and the card blk_thumb_abduction_palm_plane_scoop cover thumb-plane splay only. New content: a printable single-axis-plus-spring module and a per-finger abduction angle table, which no existing card carries, plus the fixed-reference-knuckle trick (one knuckle rigid, the rest free) that a template needs to stay assemblable. Ruka-v2 reports a 51.3 percent cut in teleoperated completion time and 21.2 percent higher success from adding this axis plus a wrist, which is the performance case for spending a brick slot on it. DELTAHANDS and the ORCA ABD joint were consulted for the synergy rationale and the angle convention; DELTAHANDS is abstract-only here. print_scale_mm is the module envelope for a human-scale printed palm; spring rate deliberately left open because nothing is published. No servo model named.
