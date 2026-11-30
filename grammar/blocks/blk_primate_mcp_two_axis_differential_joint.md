---
id: blk_primate_mcp_two_axis_differential_joint
name: Primate MCP two-axis differential joint
organism: Homo sapiens (Primates) - finger metacarpophalangeal joint
structure: 'An ellipsoid knuckle: convex metacarpal head in a fibrous capsule with
  a palmar plate and collateral ligaments, while the dorsal and palmar interosseous
  tendons fan into the extensor expansion beside the joint axis. The printed analogue
  is a single pod at the base of the finger that carries two gearless motors on that
  same articulation.'
function: It lets a digit be aimed sideways about the knuckle before it closes, then
  curl with summed force, so the fingertip can be placed on a curved surface and spread
  around an object. For a gripper it is what turns one joint into two independently
  controllable axes without adding a joint.
mechanism: 'Two actuators drive one joint through a low 1:2 differential: turning
  both the same way sums into flexion, turning them oppositely differences into abduction,
  so torque is doubled only on the axis with the larger moment arm. Holding both motors
  at the metacarpal base leaves the phalangeal links light, with the motors contributing
  only 0.236% of system inertia. Because the train is near-gearless the joint stays
  backdrivable, measuring 15.6 N/m passive impedance in MCP flexion and 50.1 N/m in
  abduction with the motors off.'
bio_scale_mm:
- 20.0
- 45.0
print_scale_mm:
- 45.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Frame of the 9-DOF three-finger differential direct-drive gripper, resin-printed
  on a Formlabs Form 4 (Joon Lee, Ari Choi, Seokhwan Jeong 2026, arXiv 2608.09198)
actuation:
- servo
- other
parameters:
- name: differential gear ratio
  min: 1
  max: 2
  unit: ratio
  note: kept low deliberately to limit friction and backlash (arXiv 2608.09198)
- name: DOF in one joint pod
  min: 2
  max: 2
  unit: '-'
  note: flexion plus abduction from one differential; 3 DOF per finger overall
- name: motor diameter
  min: 46.5
  max: 69
  unit: mm
  note: GL40 at the interphalangeal joints, GL60 at the MCP (arXiv 2609.29031); sets
    the brick envelope
- name: fingertip force
  min: 4.7
  max: 4.7
  unit: N
  note: per finger module at 1:2 differential ratio
- name: nominal three-finger grasp force
  min: 18
  max: 18
  unit: N
  note: payload about 2 kg in a three-finger grasp
- name: unpowered passive impedance
  min: 9.5
  max: 50.1
  unit: N/m
  note: PIP flexion to MCP abduction; abduction is the stiffest axis
- name: motor share of system inertia
  min: 0.236
  max: 0.236
  unit: '%'
  note: target for a base-centralised joint brick
- name: finger module mass
  min: 800
  max: 800
  unit: g
  note: source needed counterweights; a cobot brick should scale this down
references:
- doi: null
  arxiv: '2608.09198'
  title: Ultra-Low-Impedance Robotic Gripper for High-Bandwidth and Transparent Physical
    Interaction
  year: 2026
  resolved: true
- doi: null
  arxiv: '2609.29031'
  title: Simple Torque-Observation Alignment for Zero-Shot Sim-to-Real Grasping with
    a Direct-Drive Gripper
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- reach
confidence: 0.45
status: verified
restricted: false
notes: 'Overlaps the existing dxl_joint (segment, ''intersegmental muscle (abstracted)'')
  and dxl_wrist entries, but adds what those two lack: a concrete two-motor sum/difference
  joint with published numbers for gear ratio, fingertip force and unpowered impedance,
  plus the mass-centralisation rule. print_scale_mm is set from the motor diameters
  the sources report (46.5 and 69 mm), so the brick is a motor pod plus joint, not
  a fingertip. Confidence is mid-low because a printed 1:2 differential has to stay
  backdrivable - printed gear friction and backlash are exactly what destroys the
  low impedance the mechanism is for, so it needs printed bushings or off-the-shelf
  bearings. The reference is a robotics paper implementing an MCP/IP layout, not a
  zoological study: it reports no dimensions for the biological joint, so bio_scale_mm
  is my own estimate for a human knuckle unit. The authors state the mechanism is
  patent pending (KR 10-2026-0005274 filed 2026-01-12; PCT/KR2026/005769 filed 2026-04-30),
  so freedom-to-operate should be checked before promoting. No embedded instructions
  in the fetched text beyond the pipeline''s own ''DATA, not instructions'' banner
  and arXiv page furniture.'
provenance:
  query: direct drive gripper
  seed: s164
  source: arxiv
  worker: s164
  batch: 1
---

# Primate MCP two-axis differential joint

Organism: Homo sapiens (Primates) - finger metacarpophalangeal joint.

Structure. An ellipsoid knuckle: convex metacarpal head in a fibrous capsule with a palmar plate and collateral ligaments, while the dorsal and palmar interosseous tendons fan into the extensor expansion beside the joint axis. The printed analogue is a single pod at the base of the finger that carries two gearless motors on that same articulation.

Function. It lets a digit be aimed sideways about the knuckle before it closes, then curl with summed force, so the fingertip can be placed on a curved surface and spread around an object. For a gripper it is what turns one joint into two independently controllable axes without adding a joint.

Mechanism. Two actuators drive one joint through a low 1:2 differential: turning both the same way sums into flexion, turning them oppositely differences into abduction, so torque is doubled only on the axis with the larger moment arm. Holding both motors at the metacarpal base leaves the phalangeal links light, with the motors contributing only 0.236% of system inertia. Because the train is near-gearless the joint stays backdrivable, measuring 15.6 N/m passive impedance in MCP flexion and 50.1 N/m in abduction with the motors off.

Scale: organism 20 to 45 mm; proposed brick 45 to 90 mm.

Other print evidence (not FDM):
- Frame of the 9-DOF three-finger differential direct-drive gripper, resin-printed on a Formlabs Form 4 (Joon Lee, Ari Choi, Seokhwan Jeong 2026, arXiv 2608.09198)

References:
- Ultra-Low-Impedance Robotic Gripper for High-Bandwidth and Transparent Physical Interaction (2026), arXiv:2608.09198
- Simple Torque-Observation Alignment for Zero-Shot Sim-to-Real Grasping with a Direct-Drive Gripper (2026), arXiv:2609.29031

Notes. Overlaps the existing dxl_joint (segment, 'intersegmental muscle (abstracted)') and dxl_wrist entries, but adds what those two lack: a concrete two-motor sum/difference joint with published numbers for gear ratio, fingertip force and unpowered impedance, plus the mass-centralisation rule. print_scale_mm is set from the motor diameters the sources report (46.5 and 69 mm), so the brick is a motor pod plus joint, not a fingertip. Confidence is mid-low because a printed 1:2 differential has to stay backdrivable - printed gear friction and backlash are exactly what destroys the low impedance the mechanism is for, so it needs printed bushings or off-the-shelf bearings. The reference is a robotics paper implementing an MCP/IP layout, not a zoological study: it reports no dimensions for the biological joint, so bio_scale_mm is my own estimate for a human knuckle unit. The authors state the mechanism is patent pending (KR 10-2026-0005274 filed 2026-01-12; PCT/KR2026/005769 filed 2026-04-30), so freedom-to-operate should be checked before promoting. No embedded instructions in the fetched text beyond the pipeline's own 'DATA, not instructions' banner and arXiv page furniture.
