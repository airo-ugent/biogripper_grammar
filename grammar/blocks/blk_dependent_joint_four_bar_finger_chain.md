---
id: blk_dependent_joint_four_bar_finger_chain
name: Dependent-joint four-bar finger chain
organism: Homo sapiens (finger MCP-PIP-DIP phalanx chain with dependent joints)
structure: 'One finger built as a row of rigid bars: a rocker on the drive shaft,
  a coupler bar, and a rocker fixed to each of the proximal, intermediate and distal
  phalanx. Three planar double-rocker loops sit in series between actuator, DP, IP
  and PP, with a printed stopper at every joint and a finger root that detaches from
  the palm frame.'
function: 'In the human finger the joints are dependent, so one flexor muscle curls
  all three phalanges along a correlated arc. The engineered copy keeps that one-motor-per-finger
  curl and still reaches the standard postures: open palm, thumb against four, three,
  two or one finger, and prismatic prehensile grips on spheres and cylinders.'
mechanism: Turning the input rocker drags the coupler, which rotates the output rocker
  of the next phalanx; chaining three such loops fixes the phase relation between
  the joints with no control effort. Because the links are solid bars rather than
  cables there is no stretch or slack, and the printed hand reproduced 70-98 percent
  of its CAD range of motion while holding 1.6 kg in test. A closed five-bar variant
  achieves the same geometric constraint from a single actuation point with no motor
  or electronics in the finger, holding 64.5-67.5 degrees of output rotation under
  0-100 N loads.
bio_scale_mm:
- 23.25
- 86.85
print_scale_mm:
- 35.0
- 95.0
fdm_evidence:
- servo-driven prosthetic hand with finger flexion and extension, PLA printed by FDM
  (stated as Fused Deposition Modeling with PLA filament), Bidkar et al. 2026
other_print_evidence:
- five-finger linkage prosthetic hand structure, ABS printed on a UP BOX+ 3D printer
  at average human hand size (the paper says 3D printing and ABS thermoplastic, not
  FDM or filament), Abdul Wahit et al. 2020
- passive five-bar prosthetic finger, 316L stainless steel and carbon-fibre composite
  by hybrid manufacturing, process partly unstated, Yaseen et al. 2025
actuation:
- servo
- passive
parameters:
- name: phalanx length (DP / IP / PP)
  min: 23.25
  max: 39.6
  unit: mm
  note: 'adult hand reference adopted for the printed finger (Wahit Table 2): DP 23.25,
    IP 24.00, PP 39.60'
- name: joint flexion range (DIP/PIP/MCP pooled)
  min: 85
  max: 105
  unit: deg
  note: Wahit Table 3 lists 85, 90 and 105; the extracted table is garbled so the
    mapping to DIP/PIP/MCP is uncertain. Tian 2017 gives DIP 0-90 deg
- name: four-bar loops in series per finger
  min: 1
  max: 3
  unit: count
  note: three double-rockers for a complete finger; the thumb has two phalanges so
    fewer
- name: five-bar output angular displacement
  min: 64.5
  max: 67.5
  unit: deg
  note: stable over 0-100 N applied load (Yaseen 2025)
- name: joint pin / screw diameter
  min: 1.6
  max: 2.6
  unit: mm
  note: 1.6 mm steel pivot pin and M2.6 hinge screw in the printed ABS finger chain
    of Yoshikawa 2022, a workable bore scale for the same joints
- name: stopper clearance at each joint
  min: null
  max: null
  unit: mm
  note: mechanical stoppers are used for joint protection but no dimension is reported
- name: detachable finger root fit
  min: null
  max: null
  unit: mm
  note: finger detaches from the palm frame for replacement; fixing not specified
- name: tip load carried
  min: 1.6
  max: 1.6
  unit: kg
  note: not geometric, but the ABS printed finger passed this in simulation and real
    test and sets wall and boss thickness
references:
- doi: 10.3390/s20154174
  arxiv: null
  title: 3D Printed Robot Hand Structure Using Four-Bar Linkage Mechanism for Prosthetic
    Application
  year: 2020
  resolved: true
- doi: 10.55549/epstem.1363
  arxiv: null
  title: 'Prosthetic Finger Design for Partial Hand Amputees: A Five-Bar Linkage Approach'
  year: 2025
  resolved: true
- doi: 10.64751/ajaccm.2026.v6.n1.pp8-12
  arxiv: null
  title: PROSTHETIC ARM
  year: 2026
  resolved: true
tags:
- grasp
- wrap
confidence: 0.85
status: parked
restricted: false
notes: 'Overlaps blk_single_dof_four_bar_finger_linkage (promoted) and blk_single_servo_linkage_coupled_finger
  (parked): what this card adds is printed evidence with measured fidelity - ABS printed
  finger chains reproducing 70-98 percent of designed ROM, the adult phalanx length
  and joint-range tables, and the closed five-bar variant as a motor-free one-input
  finger. End-stop and pin-bore geometry overlap blk_elbow_olecranon_bony_end_stop
  and blk_phalangeal_collateral_ligament_joint_stiffness, so treat the stopper as
  a feature of this brick, not a new one. print_scale_mm 35-95 mm: a 35 mm brick is
  a two-loop short finger and 95 mm a full three-loop finger, taken directly from
  the 86.85 mm summed human phalanx lengths the sources themselves adopt, so no scaling
  guess is needed; that range also spans the dxl_joint segment pitch. Doubt: the joint-range
  table mapping is garbled in extraction, and neither linkage paper names FDM, so
  the FDM evidence here comes only from the servo/PLA hand of Bidkar 2026, which gives
  no linkage detail.'
provenance:
  query: linkage-driven prosthetic finger 3D printed servo
  seed: k015
  source: openalex
  worker: k015
  batch: 2
---

# Dependent-joint four-bar finger chain

Organism: Homo sapiens (finger MCP-PIP-DIP phalanx chain with dependent joints).

Structure. One finger built as a row of rigid bars: a rocker on the drive shaft, a coupler bar, and a rocker fixed to each of the proximal, intermediate and distal phalanx. Three planar double-rocker loops sit in series between actuator, DP, IP and PP, with a printed stopper at every joint and a finger root that detaches from the palm frame.

Function. In the human finger the joints are dependent, so one flexor muscle curls all three phalanges along a correlated arc. The engineered copy keeps that one-motor-per-finger curl and still reaches the standard postures: open palm, thumb against four, three, two or one finger, and prismatic prehensile grips on spheres and cylinders.

Mechanism. Turning the input rocker drags the coupler, which rotates the output rocker of the next phalanx; chaining three such loops fixes the phase relation between the joints with no control effort. Because the links are solid bars rather than cables there is no stretch or slack, and the printed hand reproduced 70-98 percent of its CAD range of motion while holding 1.6 kg in test. A closed five-bar variant achieves the same geometric constraint from a single actuation point with no motor or electronics in the finger, holding 64.5-67.5 degrees of output rotation under 0-100 N loads.

Scale: organism 23.25 to 86.85 mm; proposed brick 35 to 95 mm.

FDM evidence:
- servo-driven prosthetic hand with finger flexion and extension, PLA printed by FDM (stated as Fused Deposition Modeling with PLA filament), Bidkar et al. 2026

Other print evidence (not FDM):
- five-finger linkage prosthetic hand structure, ABS printed on a UP BOX+ 3D printer at average human hand size (the paper says 3D printing and ABS thermoplastic, not FDM or filament), Abdul Wahit et al. 2020
- passive five-bar prosthetic finger, 316L stainless steel and carbon-fibre composite by hybrid manufacturing, process partly unstated, Yaseen et al. 2025

References:
- 3D Printed Robot Hand Structure Using Four-Bar Linkage Mechanism for Prosthetic Application (2020), doi:10.3390/s20154174
- Prosthetic Finger Design for Partial Hand Amputees: A Five-Bar Linkage Approach (2025), doi:10.55549/epstem.1363
- PROSTHETIC ARM (2026), doi:10.64751/ajaccm.2026.v6.n1.pp8-12

Notes. Overlaps blk_single_dof_four_bar_finger_linkage (promoted) and blk_single_servo_linkage_coupled_finger (parked): what this card adds is printed evidence with measured fidelity - ABS printed finger chains reproducing 70-98 percent of designed ROM, the adult phalanx length and joint-range tables, and the closed five-bar variant as a motor-free one-input finger. End-stop and pin-bore geometry overlap blk_elbow_olecranon_bony_end_stop and blk_phalangeal_collateral_ligament_joint_stiffness, so treat the stopper as a feature of this brick, not a new one. print_scale_mm 35-95 mm: a 35 mm brick is a two-loop short finger and 95 mm a full three-loop finger, taken directly from the 86.85 mm summed human phalanx lengths the sources themselves adopt, so no scaling guess is needed; that range also spans the dxl_joint segment pitch. Doubt: the joint-range table mapping is garbled in extraction, and neither linkage paper names FDM, so the FDM evidence here comes only from the servo/PLA hand of Bidkar 2026, which gives no linkage detail.
