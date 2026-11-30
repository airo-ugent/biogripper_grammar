---
id: blk_tendon_and_spring_knuckle_abduction
name: Tendon-and-spring knuckle abduction module
organism: Homo sapiens (metacarpophalangeal abduction/adduction at the finger base)
structure: 'Ruka-v2 puts two axes in one printed knuckle housing bolted in the palm:
  the finger-flexion hinge and, orthogonal to it, a lateral rotation axis at the finger
  base. Each mobile knuckle carries its own tendon and a small extension spring; the
  middle knuckle is printed fixed to act as the geometric reference for aligning the
  others.'
function: Adjusting finger spacing is what lets a hand pinch a thin object, wrap an
  irregular one, or roll something in place; the interossei produce this at the human
  MCP joint, and the module reproduces it as an actuated axis.
mechanism: Pulling the adduction tendon rotates the knuckle module inward against
  the spring; when the tendon goes slack the spring retorque the finger back to a
  well-defined neutral and yields under lateral contact load. One actuator per axis
  is enough because the spring closes the loop, and the default posture makes the
  tendon-to-joint mapping reproducible after a collision. Fixing the middle knuckle
  turns it into a stiff backbone that keeps the arch geometry from drifting during
  assembly.
bio_scale_mm:
- 18.0
- 30.0
print_scale_mm:
- 22.0
- 45.0
fdm_evidence:
- Finger joints, palm, wrist and motor base of the Ruka hand (lineage of the v2 knuckle
  module), PLA on a Bambu Lab X1C filament printer, Zorin and Guzey 2025
other_print_evidence:
- Independent knuckle modules and all major structural components of Ruka-v2 3D printed,
  process and filament unstated, Liu and Hu 2026
actuation:
- tendon
- servo
- passive
parameters:
- name: index_abduction_ROM
  min: 20
  max: 25
  unit: deg
  note: Human requirement per Table 2 of the 2026 paper; Ruka-v2 reaches 20 deg
- name: ring_abduction_ROM
  min: 20
  max: 25
  unit: deg
  note: Human range; Ruka-v2 reaches 23 deg
- name: little_finger_abduction_ROM
  min: 30
  max: 45
  unit: deg
  note: Human 30-35 deg, Ruka-v2 45 deg; outer fingers want the widest bracket
- name: reference_finger_abduction_ROM
  min: 0
  max: 0
  unit: deg
  note: 'Middle knuckle printed rigid: alignment datum plus stiff backbone'
- name: actuators_per_abduction_axis
  min: 1
  max: 1
  unit: count
  note: Single tendon plus spring return instead of an agonist-antagonist pair
- name: return_spring_preload_torque
  min: null
  max: null
  unit: Nmm
  note: Described only as a small extension spring; value not reported, template knob
- name: tendon_rated_break_load
  min: 200
  max: 200
  unit: lbf
  note: Braided fishing line rating used for Ruka tendons (2025 paper), carried over
    by the v2 lineage
references:
- doi: null
  arxiv: '2603.26660'
  title: 'Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction
    for Robot Learning'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2504.13165'
  title: 'RUKA: Rethinking the Design of Humanoid Hands with Learning'
  year: 2025
  resolved: true
tags:
- grasp
- conform
- reach
- lock
confidence: 0.8
status: verified
restricted: false
notes: 'Overlap: complements the previous card (same biological joint, active instead
  of geometric answer) and sits near blk_primate_mcp_two_axis_differential_joint,
  blk_human_mcp_joint_lateral_compliant_finger, blk_cable_spring_passive_finger_extension_return
  and blk_coaxial_direct_driven_thumb_cmc; the distinct contribution is the spring-to-neutral
  single-tendon abduction axis plus the fixed reference knuckle, with ROM brackets
  taken from the 2026 paper. Reported gains over the 2025 hand are teleoperation task
  time -51.3 percent and success +21.2 percent, evidence that abduction and wrist
  mobility matter more than raw DOF count. bio_scale_mm is my estimate for one human
  MCP knuckle unit, print_scale_mm a printed knuckle module for a cobot finger.'
provenance:
  query: RUKA tendon hand
  seed: v010
  source: arxiv
  worker: v010
  batch: 2
---

# Tendon-and-spring knuckle abduction module

Organism: Homo sapiens (metacarpophalangeal abduction/adduction at the finger base).

Structure. Ruka-v2 puts two axes in one printed knuckle housing bolted in the palm: the finger-flexion hinge and, orthogonal to it, a lateral rotation axis at the finger base. Each mobile knuckle carries its own tendon and a small extension spring; the middle knuckle is printed fixed to act as the geometric reference for aligning the others.

Function. Adjusting finger spacing is what lets a hand pinch a thin object, wrap an irregular one, or roll something in place; the interossei produce this at the human MCP joint, and the module reproduces it as an actuated axis.

Mechanism. Pulling the adduction tendon rotates the knuckle module inward against the spring; when the tendon goes slack the spring retorque the finger back to a well-defined neutral and yields under lateral contact load. One actuator per axis is enough because the spring closes the loop, and the default posture makes the tendon-to-joint mapping reproducible after a collision. Fixing the middle knuckle turns it into a stiff backbone that keeps the arch geometry from drifting during assembly.

Scale: organism 18 to 30 mm; proposed brick 22 to 45 mm.

FDM evidence:
- Finger joints, palm, wrist and motor base of the Ruka hand (lineage of the v2 knuckle module), PLA on a Bambu Lab X1C filament printer, Zorin and Guzey 2025

Other print evidence (not FDM):
- Independent knuckle modules and all major structural components of Ruka-v2 3D printed, process and filament unstated, Liu and Hu 2026

References:
- Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction for Robot Learning (2026), arXiv:2603.26660
- RUKA: Rethinking the Design of Humanoid Hands with Learning (2025), arXiv:2504.13165

Notes. Overlap: complements the previous card (same biological joint, active instead of geometric answer) and sits near blk_primate_mcp_two_axis_differential_joint, blk_human_mcp_joint_lateral_compliant_finger, blk_cable_spring_passive_finger_extension_return and blk_coaxial_direct_driven_thumb_cmc; the distinct contribution is the spring-to-neutral single-tendon abduction axis plus the fixed reference knuckle, with ROM brackets taken from the 2026 paper. Reported gains over the 2025 hand are teleoperation task time -51.3 percent and success +21.2 percent, evidence that abduction and wrist mobility matter more than raw DOF count. bio_scale_mm is my estimate for one human MCP knuckle unit, print_scale_mm a printed knuckle module for a cobot finger.
