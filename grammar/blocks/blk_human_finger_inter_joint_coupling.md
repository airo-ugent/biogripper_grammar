---
id: blk_human_finger_inter_joint_coupling
name: Human finger inter-joint coupling synergy
organism: Homo sapiens (intertendinous and retinacular connections of the finger)
structure: 'In a human finger the distal joint does not move independently of the
  middle one: the extensor expansion, the triangular ligament and the lumbricals tie
  the two hinges into one coordinated arc, and adjacent fingers share connective tissue
  so a single muscle pull yields a coupled posture across a ray.'
function: The coupling removes the need to command every joint separately, so closing
  the hand produces a stable wrap with one signal, and it spreads load across the
  digit instead of concentrating it at one joint.
mechanism: Encode the coupling in printed geometry so one actuator drives two joint
  angles at a fixed ratio. DexLink Hand does it with hybrid planar and spatial linkages
  (16 actuators for 20 joints, giving decoupled multidirectional motion plus biomimetic
  joint synergies and high passive load-bearing, meaning the linkage carries external
  load without motor torque); Bauer et al. do it with tendon routing and model each
  dependent joint as a fixed empirically determined linear function of an independent
  one, which is what lets an underactuated soft hand still be simulated as a rigid
  URDF chain; DELTAHANDS gives the same rationale, tuning dexterity through actuation
  synergies to cut control complexity, cost and energy. For a servo brick the transferable
  object is a printed cam or four-bar insert between horn and link, setting a coupling
  ratio and a load path that bypasses the motor.
bio_scale_mm:
- 20.0
- 60.0
print_scale_mm:
- 25.0
- 70.0
fdm_evidence:
- Underactuated fingers whose printed tendon channels and layered joint geometry fix
  the joint-coupling behaviour, Chinchilla 75A / Cheetah 95A TPU on dual-extrusion
  FDM, Bauer 2021
other_print_evidence:
- Linkage-driven hand with 16 actuators and 20 joints in a 320 g, sub-400 USD prototype,
  process unstated, Wu 2026
actuation:
- servo
- tendon
- passive
parameters:
- name: joints per actuator
  min: 1.2
  max: 1.6
  unit: ratio
  note: 'DexLink Hand: 20 joints driven by 16 independent actuators (Wu 2026)'
- name: dependent-to-independent joint gain
  min: null
  max: null
  unit: dimensionless
  note: Bauer 2021 models dependent joints as a fixed empirically determined linear
    map of independent ones but does not tabulate the constants in the accessible
    text
- name: actuators per tri-finger hand
  min: 11
  max: 11
  unit: count
  note: GEX GX11 fully actuated tri-finger hand - one end of the synergy-versus-full-actuation
    trade; DexLink uses 16 for a whole hand
- name: passive holding torque
  min: null
  max: null
  unit: Nmm
  note: DexLink claims high passive load-bearing from the linkage architecture but
    reports no force or torque figures; must be measured on the printed brick
references:
- doi: null
  arxiv: '2606.17418'
  title: 'DexLink Hand: A Compact, Affordable, 16-DOF Linkage-Driven Hand with Human-Like
    Dexterity'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2310.05266'
  title: 'DELTAHANDS: A Synergistic Dexterous Hand Framework Based on Delta Robots'
  year: 2023
  resolved: true
- doi: null
  arxiv: '2111.01869'
  title: Towards Very Low-Cost Iterative Prototyping for Fully Printable Dexterous
    Soft Robotic Hands
  year: 2021
  resolved: true
- doi: null
  arxiv: '2506.04982'
  title: 'GEX: Democratizing Dexterity with Fully-Actuated Dexterous Hand and Exoskeleton
    Glove'
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- lock
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: complements bricks route (tendon routing) and return_strip (antagonist)
  and is the mechanical way to reduce the servo count of dxl_joint; nothing in the
  library yet fixes a joint-to-joint ratio in printed geometry. Caveat: the named
  anatomy (extensor expansion, triangular ligament, lumbricals) is my own background
  framing - none of these sources describe it, they only say ''biomimetic joint synergies''
  or ''dependent joints'', so treat the structure field as a hypothesis to check against
  a morphology text before it drives a drawing. The linkage synergy is also the one
  mechanism here that gives a lock-like load path around a Dynamixel, so it may rank
  better under the ''lock and hold'' class than under this seed''s class.'
provenance:
  query: low-cost dexterous hand
  seed: s162
  source: arxiv
  worker: s162
  batch: 1
---

# Human finger inter-joint coupling synergy

Organism: Homo sapiens (intertendinous and retinacular connections of the finger).

Structure. In a human finger the distal joint does not move independently of the middle one: the extensor expansion, the triangular ligament and the lumbricals tie the two hinges into one coordinated arc, and adjacent fingers share connective tissue so a single muscle pull yields a coupled posture across a ray.

Function. The coupling removes the need to command every joint separately, so closing the hand produces a stable wrap with one signal, and it spreads load across the digit instead of concentrating it at one joint.

Mechanism. Encode the coupling in printed geometry so one actuator drives two joint angles at a fixed ratio. DexLink Hand does it with hybrid planar and spatial linkages (16 actuators for 20 joints, giving decoupled multidirectional motion plus biomimetic joint synergies and high passive load-bearing, meaning the linkage carries external load without motor torque); Bauer et al. do it with tendon routing and model each dependent joint as a fixed empirically determined linear function of an independent one, which is what lets an underactuated soft hand still be simulated as a rigid URDF chain; DELTAHANDS gives the same rationale, tuning dexterity through actuation synergies to cut control complexity, cost and energy. For a servo brick the transferable object is a printed cam or four-bar insert between horn and link, setting a coupling ratio and a load path that bypasses the motor.

Scale: organism 20 to 60 mm; proposed brick 25 to 70 mm.

FDM evidence:
- Underactuated fingers whose printed tendon channels and layered joint geometry fix the joint-coupling behaviour, Chinchilla 75A / Cheetah 95A TPU on dual-extrusion FDM, Bauer 2021

Other print evidence (not FDM):
- Linkage-driven hand with 16 actuators and 20 joints in a 320 g, sub-400 USD prototype, process unstated, Wu 2026

References:
- DexLink Hand: A Compact, Affordable, 16-DOF Linkage-Driven Hand with Human-Like Dexterity (2026), arXiv:2606.17418
- DELTAHANDS: A Synergistic Dexterous Hand Framework Based on Delta Robots (2023), arXiv:2310.05266
- Towards Very Low-Cost Iterative Prototyping for Fully Printable Dexterous Soft Robotic Hands (2021), arXiv:2111.01869
- GEX: Democratizing Dexterity with Fully-Actuated Dexterous Hand and Exoskeleton Glove (2025), arXiv:2506.04982

Notes. Overlap: complements bricks route (tendon routing) and return_strip (antagonist) and is the mechanical way to reduce the servo count of dxl_joint; nothing in the library yet fixes a joint-to-joint ratio in printed geometry. Caveat: the named anatomy (extensor expansion, triangular ligament, lumbricals) is my own background framing - none of these sources describe it, they only say 'biomimetic joint synergies' or 'dependent joints', so treat the structure field as a hypothesis to check against a morphology text before it drives a drawing. The linkage synergy is also the one mechanism here that gives a lock-like load path around a Dynamixel, so it may rank better under the 'lock and hold' class than under this seed's class.
