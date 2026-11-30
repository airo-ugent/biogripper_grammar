---
id: blk_interphalangeal_tendon_coupled_hinge
name: Interphalangeal tendon-coupled hinge chain
organism: Homo sapiens (Primates) - finger PIP and DIP joints
structure: Two near-planar hinges in series, each braced by collateral ligaments and
  a fibrous volar plate, over which the long flexor tendons glide on annular pulleys
  so a single proximal pull curls both phalanges.
function: It curls the middle and terminal phalanx together from one muscle input
  and lets the ligaments spring the digit back toward neutral, giving a predictable
  wrap around a curved surface without separately commanding each joint.
mechanism: The robotic version drives the interphalangeal joint with one rear motor
  through a four-bar linkage and confines the travel to the linkage's linear region,
  which gives a 1:1 angular mapping between actuator and joint while keeping the chain
  away from the singularity that makes coupled motion unpredictable. Unpowered, that
  hinge chain is the softest axis of the finger at 9.5 N/m, so an external surface
  can push the phalanx aside instead of jamming the contact. With no gearbox in the
  way, the same motor current that drives the link also reports contact, which is
  why the design carries no tactile sensors.
bio_scale_mm:
- 18.0
- 60.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence:
- Majority-3D-printed two-finger quasi-direct-drive hand, printing process and material
  not stated in the thesis (Jay Best 2023, arXiv 2308.10409)
- Differential direct-drive gripper finger links and frame, resin-printed on a Formlabs
  Form 4 (Joon Lee, Ari Choi, Seokhwan Jeong 2026, arXiv 2608.09198)
actuation:
- servo
- passive
- tendon
parameters:
- name: actuator-to-joint angular mapping
  min: 1
  max: 1
  unit: ratio
  note: 1:1 achieved by staying inside the four-bar's linear region
- name: joints swept by one actuator
  min: 1
  max: 2
  unit: '-'
  note: one rear motor for the IP joint; a tendon route can sweep PIP and DIP together
- name: independently actuated joints per finger
  min: 1
  max: 3
  unit: '-'
  note: 1 (linkage-coupled) up to 3 (coaxial DD motor in every joint, arXiv 2609.29031)
- name: motor diameter in the link
  min: 46.5
  max: 46.5
  unit: mm
  note: GL40 used at PIP and DIP; drives segment wall and bore design
- name: unpowered joint impedance
  min: 9.5
  max: 9.5
  unit: N/m
  note: PIP flexion, the softest measured axis
- name: gear reduction ceiling
  min: 1
  max: 10
  unit: ratio
  note: quasi-direct-drive keeps torque control only below about 10:1 with negligible
    friction (arXiv 2308.10409)
references:
- doi: null
  arxiv: '2608.09198'
  title: Ultra-Low-Impedance Robotic Gripper for High-Bandwidth and Transparent Physical
    Interaction
  year: 2026
  resolved: true
- doi: null
  arxiv: '2308.10409'
  title: Development of a Novel Impedance-Controlled Quasi-Direct-Drive Robot Hand
  year: 2023
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'Overlaps the existing dxl_joint, vertebra and fin_ray segment bricks and the
  route tendon brick, but its distinctive contribution is a design rule rather than
  a shape: put the coupling in the linear region of a four-bar so one servo curls
  a two-phalanx chain with a 1:1 mapping, and leave the joint backdrivable. Highest
  confidence of this seed''s cards because a printed four-bar or a flexure-hinged
  hinge chain in PETG/PLA with a TPU pulley is routine at 30-70 mm and needs no gears.
  print_scale_mm is one phalanx plus its joint, sized from the 46.5 mm motor the source
  mounts coaxially in the interphalangeal joints. The biological description (collateral
  ligaments, volar plate, annular pulleys, tendon coupling of PIP and DIP) is my own
  framing from standard primate digit anatomy; neither cited source is an anatomical
  study and neither reports dimensions for the biological unit, so bio_scale_mm is
  my estimate. Third-party patent pending on the differential joint (KR 10-2026-0005274)
  does not cover the plain four-bar IP drive but is worth checking.'
provenance:
  query: direct drive gripper
  seed: s164
  source: arxiv
  worker: s164
  batch: 1
---

# Interphalangeal tendon-coupled hinge chain

Organism: Homo sapiens (Primates) - finger PIP and DIP joints.

Structure. Two near-planar hinges in series, each braced by collateral ligaments and a fibrous volar plate, over which the long flexor tendons glide on annular pulleys so a single proximal pull curls both phalanges.

Function. It curls the middle and terminal phalanx together from one muscle input and lets the ligaments spring the digit back toward neutral, giving a predictable wrap around a curved surface without separately commanding each joint.

Mechanism. The robotic version drives the interphalangeal joint with one rear motor through a four-bar linkage and confines the travel to the linkage's linear region, which gives a 1:1 angular mapping between actuator and joint while keeping the chain away from the singularity that makes coupled motion unpredictable. Unpowered, that hinge chain is the softest axis of the finger at 9.5 N/m, so an external surface can push the phalanx aside instead of jamming the contact. With no gearbox in the way, the same motor current that drives the link also reports contact, which is why the design carries no tactile sensors.

Scale: organism 18 to 60 mm; proposed brick 30 to 70 mm.

Other print evidence (not FDM):
- Majority-3D-printed two-finger quasi-direct-drive hand, printing process and material not stated in the thesis (Jay Best 2023, arXiv 2308.10409)
- Differential direct-drive gripper finger links and frame, resin-printed on a Formlabs Form 4 (Joon Lee, Ari Choi, Seokhwan Jeong 2026, arXiv 2608.09198)

References:
- Ultra-Low-Impedance Robotic Gripper for High-Bandwidth and Transparent Physical Interaction (2026), arXiv:2608.09198
- Development of a Novel Impedance-Controlled Quasi-Direct-Drive Robot Hand (2023), arXiv:2308.10409

Notes. Overlaps the existing dxl_joint, vertebra and fin_ray segment bricks and the route tendon brick, but its distinctive contribution is a design rule rather than a shape: put the coupling in the linear region of a four-bar so one servo curls a two-phalanx chain with a 1:1 mapping, and leave the joint backdrivable. Highest confidence of this seed's cards because a printed four-bar or a flexure-hinged hinge chain in PETG/PLA with a TPU pulley is routine at 30-70 mm and needs no gears. print_scale_mm is one phalanx plus its joint, sized from the 46.5 mm motor the source mounts coaxially in the interphalangeal joints. The biological description (collateral ligaments, volar plate, annular pulleys, tendon coupling of PIP and DIP) is my own framing from standard primate digit anatomy; neither cited source is an anatomical study and neither reports dimensions for the biological unit, so bio_scale_mm is my estimate. Third-party patent pending on the differential joint (KR 10-2026-0005274) does not cover the plain four-bar IP drive but is worth checking.
