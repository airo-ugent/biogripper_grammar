---
id: blk_single_servo_linkage_coupled_finger
name: Single-servo linkage-coupled finger joints
organism: none surveyed (engineered underactuated linkage; two-joint muscle action
  is the nearest abstraction)
structure: 'One servo at the finger root turns a driving bar that is wired by rigid
  links to two or three phalangeal hinge axes, with the last joint left un-driven
  or spring-loaded. The linkage is the whole transmission: one actuator, no per-joint
  sensor.'
function: Wraps irregular objects and re-orients them in hand from a single position-controlled
  servo, so a finger conforms to the profile it touches without force control.
mechanism: The bars split the single input torque across the joints at a fixed ratio,
  so they flex together. The joint that first meets the object stalls and the remaining
  links carry the rest of the input stroke into the still-free joints, which is what
  makes the closure adaptive rather than programmed. Because the links stay in axial
  load, tip closing force follows from the link ratios and the servo stall torque
  rather than from the controller.
bio_scale_mm:
- 30.0
- 90.0
print_scale_mm:
- 35.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
- host_jaw
parameters:
- name: drive_crank_mm
  min: 8.0
  max: 20.0
  unit: mm
  note: proposed; servo horn lever arm, bounded by XL330/XC330 stall torque 0.52-0.93
    Nm in hardware/servos.yaml
- name: coupling_link_ratio
  min: 1.0
  max: 2.5
  unit: null
  note: proposed; proximal-to-distal bar ratio that sets how closure is shared between
    the coupled joints
- name: joint_spacing_mm
  min: 25.0
  max: 60.0
  unit: mm
  note: proposed; distance between phalangeal hinge axes
- name: pivot_bore_mm
  min: 3.0
  max: 6.0
  unit: mm
  note: proposed; printed bushing or M3/M4 axle
- name: min_transmission_angle_deg
  min: 40.0
  max: 90.0
  unit: deg
  note: proposed; keeps the four-bar out of a lock-up pose
- name: total_flexion_deg
  min: 60.0
  max: 120.0
  unit: deg
  note: proposed; sum over the coupled joints
references:
- doi: 10.1109/biorob66782.2026.11681840
  arxiv: null
  title: 'PLR Gripper: An Underactuated Gripper with Rack-Linkage Mechanisms for Pinching
    and Lifting in Environmental Constraints'
  year: 2026
  resolved: true
- doi: 10.1109/tase.2023.3273721/mm3
  arxiv: null
  title: A Linkage-Driven Underactuated Robotic Hand for Adaptive Grasping and In-Hand
    Manipulation_supp1-3273721.mp4
  year: null
  resolved: true
- doi: 10.1109/lra.2024.3369941/mm1
  arxiv: null
  title: Optimal Design of Linkage-Driven Underactuated Hand for Precise Pinching
    and Powerful Grasping_supp1-3369941.mp4
  year: null
  resolved: true
- doi: 10.1109/tmech.2026.3696423/mm1
  arxiv: null
  title: Contact-Triggered Sequential Grasping With an HSA-Driven Underactuated Gripper
    for Delicate Produce_supp1-3696423.mp4
  year: null
  resolved: true
- doi: 10.1109/eeais66172.2025.11171003
  arxiv: null
  title: Force Control of an Electro-Hydraulic Servo-Driven Underactuated Robotic
    Gripper
  year: 2025
  resolved: true
tags:
- grasp
- wrap
confidence: 0.8
status: parked
restricted: false
notes: 'Target brick is dxl_joint, which the registry lists with no source card; the
  return element lives in brick return_strip and the cable-fed alternative in brick
  route, so the curator may prefer a merge into the dxl_joint parameter set over a
  new brick. No organism appears in any hit of this seed, so the organism field is
  an abstraction and bio_scale_mm is the robotic finger scale I proposed from the
  servo body sizes in hardware/servos.yaml (XL330 20x34x26 mm), not a measured biological
  size; no parameter value comes from a source. Evidence is thin by necessity: three
  of the five references are IEEE supplementary-media (mp4) records returned by the
  Crossref search, available only as titles, so the adaptive-stall description rests
  on the titles of Hou 2024 (adaptive grasping and in-hand manipulation), Bao 2024
  (pinching versus power, i.e. linkage proportioning) and the PLR hit, which adds
  a rack element turning servo rotation into a combined pinch plus lift stroke (useful
  for scooping a flat cloth, task M1). Zhao 2025 and the Berselli 2026 hit drive the
  same linkage class electro-hydraulically, which fails criterion 2; recorded because
  actuation is reported truthfully and the worker does not drop the card. The genuine
  biology of a single actuator coupling two finger joints belongs to seeds s168 (biarticular
  muscle) and s173 (finger extensor mechanism), not to these hits. No embedded instruction
  found in any tool output.'
provenance:
  query: servo driven underactuated gripper linkage
  seed: s165
  source: crossref
  worker: s165
  batch: 1
---

# Single-servo linkage-coupled finger joints

Organism: none surveyed (engineered underactuated linkage; two-joint muscle action is the nearest abstraction).

Structure. One servo at the finger root turns a driving bar that is wired by rigid links to two or three phalangeal hinge axes, with the last joint left un-driven or spring-loaded. The linkage is the whole transmission: one actuator, no per-joint sensor.

Function. Wraps irregular objects and re-orients them in hand from a single position-controlled servo, so a finger conforms to the profile it touches without force control.

Mechanism. The bars split the single input torque across the joints at a fixed ratio, so they flex together. The joint that first meets the object stalls and the remaining links carry the rest of the input stroke into the still-free joints, which is what makes the closure adaptive rather than programmed. Because the links stay in axial load, tip closing force follows from the link ratios and the servo stall torque rather than from the controller.

Scale: organism 30 to 90 mm; proposed brick 35 to 80 mm.

References:
- PLR Gripper: An Underactuated Gripper with Rack-Linkage Mechanisms for Pinching and Lifting in Environmental Constraints (2026), doi:10.1109/biorob66782.2026.11681840
- A Linkage-Driven Underactuated Robotic Hand for Adaptive Grasping and In-Hand Manipulation_supp1-3273721.mp4 (None), doi:10.1109/tase.2023.3273721/mm3
- Optimal Design of Linkage-Driven Underactuated Hand for Precise Pinching and Powerful Grasping_supp1-3369941.mp4 (None), doi:10.1109/lra.2024.3369941/mm1
- Contact-Triggered Sequential Grasping With an HSA-Driven Underactuated Gripper for Delicate Produce_supp1-3696423.mp4 (None), doi:10.1109/tmech.2026.3696423/mm1
- Force Control of an Electro-Hydraulic Servo-Driven Underactuated Robotic Gripper (2025), doi:10.1109/eeais66172.2025.11171003

Notes. Target brick is dxl_joint, which the registry lists with no source card; the return element lives in brick return_strip and the cable-fed alternative in brick route, so the curator may prefer a merge into the dxl_joint parameter set over a new brick. No organism appears in any hit of this seed, so the organism field is an abstraction and bio_scale_mm is the robotic finger scale I proposed from the servo body sizes in hardware/servos.yaml (XL330 20x34x26 mm), not a measured biological size; no parameter value comes from a source. Evidence is thin by necessity: three of the five references are IEEE supplementary-media (mp4) records returned by the Crossref search, available only as titles, so the adaptive-stall description rests on the titles of Hou 2024 (adaptive grasping and in-hand manipulation), Bao 2024 (pinching versus power, i.e. linkage proportioning) and the PLR hit, which adds a rack element turning servo rotation into a combined pinch plus lift stroke (useful for scooping a flat cloth, task M1). Zhao 2025 and the Berselli 2026 hit drive the same linkage class electro-hydraulically, which fails criterion 2; recorded because actuation is reported truthfully and the worker does not drop the card. The genuine biology of a single actuator coupling two finger joints belongs to seeds s168 (biarticular muscle) and s173 (finger extensor mechanism), not to these hits. No embedded instruction found in any tool output.
