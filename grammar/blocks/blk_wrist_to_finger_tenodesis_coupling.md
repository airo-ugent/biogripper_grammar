---
id: blk_wrist_to_finger_tenodesis_coupling
name: Wrist-to-finger tenodesis coupling
organism: Homo sapiens / Primates (human hand)
structure: 'The long finger tendons are biarticular: flexors and extensors cross the
  wrist as well as the metacarpophalangeal joints, so one wrist posture lengthens
  the flexor set and shortens the extensor set. MCR-Bionic Hand reproduces them as
  anatomical flexor routing plus cross-wrist tendons over a two-row, eight-bone carpus.'
function: Wrist posture pre-shapes the fingers into a default grasp with no finger
  actuator, so low-dimensional input (a single wrist joint) becomes a multi-joint
  hand configuration. For this gripper it means the arm's wrist pitch closes the fingers
  while they press into a surface.
mechanism: A cable spanning two rotational axes converts motion on the proximal axis
  into displacement on the distal one, so the resting finger state is a function of
  wrist angle rather than of a command. The coupling is purely geometric and needs
  no sensing; MCR's demonstrations report that wrist posture induces multi-joint pre-shaping,
  and the printed hands of this batch place the motors proximally (forearm or palm)
  to make such a route cheap.
bio_scale_mm:
- 170.0
- 200.0
print_scale_mm:
- 40.0
- 200.0
fdm_evidence:
- Aero Hand Open palm, phalanges and servo frames in PLA on a Bambu Lab X1C (FDM),
  with the seven motors behind the palm driving 16 joints and a flat wrist-side mounting
  face with four M3 inserts, Wang 2026 (realises the proximal motor placement that
  tenodesis needs, but prints no wrist joint, so the loop is not closed)
other_print_evidence:
- SoftHand Model-W, 3D-printed underactuated hand with an integrated antagonistic
  tendon mechanism and a 2-DoF tendon-driven wrist, process not stated, Merritt 2026
- BPI SoftHand, single-actuator tendon-driven hand with joint system and tendon routing
  for soft and adaptive synergies, printed for a home 3D-printer, process and material
  not stated, Li 2022
- UTRF-RoboHand, fingers in a resin-based print and palm and back-of-hand in PA6-CF
  with the process unstated, Yuan 2025
actuation:
- tendon
- passive
- servo
- other
parameters:
- name: tendon path length, motor to distal phalanx
  min: 100
  max: 1000
  unit: mm
  note: 100 mm actuating tendon on the UTRF single finger (Yuan 2025); MM-Hand still
    gives 25 N at the fingertip through a 1 m remote sheath
- name: joints driven by one cable
  min: 2
  max: 3
  unit: count
  note: one Aero cable drives MCP, PIP and DIP flexion; Model-W gives five fingers
    and a 2-DoF wrist from four actuators
- name: actuators for a 15-16 joint hand
  min: 6
  max: 7
  unit: count
  note: H-PAC 6 actuators / 15 joint DoF; Aero 7 motors / 16 joints at 374 g and a
    USD 314 bill of materials (Table 1 of Wang 2026)
- name: restoring-spring stiffness on the coupled joint
  min: null
  max: null
  unit: N/m
  note: Aero grades the music-wire springs, softer at the MCP than distally; the printed
    values are blank in our text scrape
- name: joint error before elasticity compensation
  min: 0.18
  max: 1.15
  unit: deg
  note: 'index DIP, H-PAC: 1.15 deg uncompensated falling to 0.18 deg with tendon-elongation
    compensation; all nine evaluated joints under 0.23 deg'
- name: motor-to-joint transmission error
  min: 3.0
  max: 3.0
  unit: percent
  note: bidirectional antagonistic tendon hand, Lee 2026
- name: fingertip force
  min: 25
  max: 29
  unit: N
  note: 25 N at 1 m of remote sheath (MM-Hand); 29 N maximum (Lee 2026)
references:
- doi: null
  arxiv: '2606.13601'
  title: 'MCR-Bionic Hand: Anatomical Structural Priors for Dexterous Manipulation'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2604.00738'
  title: 'SoftHand Model-W: A 3D-Printed, Anthropomorphic, Underactuated Robot Hand
    with Integrated Wrist and Carpal Tunnel'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2608.28578'
  title: 'Aero Hand Open: A Simulation-Ready Tendon-Driven Hand for Dexterous Manipulation
    Learning'
  year: 2026
  resolved: true
- doi: 10.1109/lra.2022.3187876
  arxiv: '2206.12655'
  title: 'BRL/Pisa/IIT SoftHand: A Low-cost, 3D-Printed, Underactuated, Tendon-Driven
    Hand with Soft and Adaptive Synergies'
  year: 2022
  resolved: true
- doi: null
  arxiv: '2512.10349'
  title: Design and Validation of an Under-actuated Robotic Finger with Synchronous
    Tendon Routing
  year: 2025
  resolved: true
- doi: null
  arxiv: '2604.17245'
  title: 'MM-Hand: A 21-DOF Multi-modal Modular Dexterous Robotic Hand with Remote
    Actuation'
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.8
status: verified
restricted: false
notes: 'Overlaps the ''route'' brick (tendon family, intersegmental muscle bands)
  and the ''return_strip'' antagonist brick: this card proposes making the coupling
  explicit at the wrist end, so dxl_wrist / wrist rotation pulls a finger cable instead
  of only reorienting the palm. Partly overlaps ''ratchet'' (passive hold) but tenodesis
  sets posture, it does not lock load. bio_scale_mm 170-200 mm is human hand length
  taken from the anthropomorphic scale of the printed hands (Lee 2026 states a 200
  mm human-scale hand; H-PAC uses 1:1 human proportions), not from an anatomy source.
  print_scale_mm 40 mm is a standalone wrist block that carries the crossing cables,
  200 mm the whole wrist-plus-fingers assembly. The clinical wrist-driven tenodesis
  orthosis is general background and is not stated by any hit here, so it carries
  no reference.'
provenance:
  query: tendon routing hand
  seed: s200
  source: arxiv
  worker: s200
  batch: 1
---

# Wrist-to-finger tenodesis coupling

Organism: Homo sapiens / Primates (human hand).

Structure. The long finger tendons are biarticular: flexors and extensors cross the wrist as well as the metacarpophalangeal joints, so one wrist posture lengthens the flexor set and shortens the extensor set. MCR-Bionic Hand reproduces them as anatomical flexor routing plus cross-wrist tendons over a two-row, eight-bone carpus.

Function. Wrist posture pre-shapes the fingers into a default grasp with no finger actuator, so low-dimensional input (a single wrist joint) becomes a multi-joint hand configuration. For this gripper it means the arm's wrist pitch closes the fingers while they press into a surface.

Mechanism. A cable spanning two rotational axes converts motion on the proximal axis into displacement on the distal one, so the resting finger state is a function of wrist angle rather than of a command. The coupling is purely geometric and needs no sensing; MCR's demonstrations report that wrist posture induces multi-joint pre-shaping, and the printed hands of this batch place the motors proximally (forearm or palm) to make such a route cheap.

Scale: organism 170 to 200 mm; proposed brick 40 to 200 mm.

FDM evidence:
- Aero Hand Open palm, phalanges and servo frames in PLA on a Bambu Lab X1C (FDM), with the seven motors behind the palm driving 16 joints and a flat wrist-side mounting face with four M3 inserts, Wang 2026 (realises the proximal motor placement that tenodesis needs, but prints no wrist joint, so the loop is not closed)

Other print evidence (not FDM):
- SoftHand Model-W, 3D-printed underactuated hand with an integrated antagonistic tendon mechanism and a 2-DoF tendon-driven wrist, process not stated, Merritt 2026
- BPI SoftHand, single-actuator tendon-driven hand with joint system and tendon routing for soft and adaptive synergies, printed for a home 3D-printer, process and material not stated, Li 2022
- UTRF-RoboHand, fingers in a resin-based print and palm and back-of-hand in PA6-CF with the process unstated, Yuan 2025

References:
- MCR-Bionic Hand: Anatomical Structural Priors for Dexterous Manipulation (2026), arXiv:2606.13601
- SoftHand Model-W: A 3D-Printed, Anthropomorphic, Underactuated Robot Hand with Integrated Wrist and Carpal Tunnel (2026), arXiv:2604.00738
- Aero Hand Open: A Simulation-Ready Tendon-Driven Hand for Dexterous Manipulation Learning (2026), arXiv:2608.28578
- BRL/Pisa/IIT SoftHand: A Low-cost, 3D-Printed, Underactuated, Tendon-Driven Hand with Soft and Adaptive Synergies (2022), doi:10.1109/lra.2022.3187876
- Design and Validation of an Under-actuated Robotic Finger with Synchronous Tendon Routing (2025), arXiv:2512.10349
- MM-Hand: A 21-DOF Multi-modal Modular Dexterous Robotic Hand with Remote Actuation (2026), arXiv:2604.17245

Notes. Overlaps the 'route' brick (tendon family, intersegmental muscle bands) and the 'return_strip' antagonist brick: this card proposes making the coupling explicit at the wrist end, so dxl_wrist / wrist rotation pulls a finger cable instead of only reorienting the palm. Partly overlaps 'ratchet' (passive hold) but tenodesis sets posture, it does not lock load. bio_scale_mm 170-200 mm is human hand length taken from the anthropomorphic scale of the printed hands (Lee 2026 states a 200 mm human-scale hand; H-PAC uses 1:1 human proportions), not from an anatomy source. print_scale_mm 40 mm is a standalone wrist block that carries the crossing cables, 200 mm the whole wrist-plus-fingers assembly. The clinical wrist-driven tenodesis orthosis is general background and is not stated by any hit here, so it carries no reference.
