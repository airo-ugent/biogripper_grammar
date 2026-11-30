---
id: blk_double_rocker_finger_phalanx_chain
name: Double-rocker finger phalanx chain
organism: 'Homo sapiens (adult finger: MCP, PIP and DIP joints with proximal, intermediate
  and distal phalanges)'
structure: Three rigid four-bar loops in series inside one finger, each loop bridging
  two neighbouring parts - actuator mount to proximal phalanx, proximal to intermediate,
  intermediate to distal. In every loop both driven links are rockers, so nothing
  ever makes a full turn, and a printed abutment caps each joint's travel.
function: In a human finger the three joints curl in a fixed order because tendons
  and ligaments couple them, which lets one muscle pull wrap the whole finger. The
  chain reproduces that coupling so one motor per finger drives all three joints,
  and the finished finger detaches from the palm for replacement.
mechanism: Motor rotation of the input rocker pushes the coupler, which tilts the
  output rocker and hands the motion to the next loop, so the phalanges follow one
  another at a fixed angle ratio. Because the bars are solid links rather than cables,
  cable stretch and slack disappear and the printed joint angles track the CAD motion,
  while a stopper face takes the end-of-travel load instead of the actuator. A body-powered
  version of the same 1-DOF chain replaces the motor with a tether pulled by the user's
  remaining finger.
bio_scale_mm:
- 23.25
- 39.6
print_scale_mm:
- 60.0
- 110.0
fdm_evidence:
- Body-powered single-DOF four-bar finger prosthesis, PLA, Ramadani 2026 (abstract
  names fused deposition modelling)
other_print_evidence:
- Five-finger prosthetic hand structure with four-bar fingers, ABS on a UPBOX+ printer,
  Wahit 2020 (process named only as 3D printing with ABS thermoplastic, not FDM)
actuation:
- servo
- tendon
- host_jaw
- other
parameters:
- name: distal phalanx length
  min: 23.25
  max: 23.25
  unit: mm
  note: Wahit 2020 Table 2, adult human reference; thumb and all four other fingers
    share this value
- name: intermediate phalanx length
  min: 24.0
  max: 24.0
  unit: mm
  note: Wahit 2020 Table 2; the thumb has none
- name: proximal phalanx length
  min: 39.6
  max: 39.6
  unit: mm
  note: Wahit 2020 Table 2
- name: joint rotation range
  min: 85
  max: 105
  unit: deg
  note: 'Wahit 2020 Table 3: DIP 85-90, MCP 90, PIP 105'
- name: four-bar loops per finger
  min: 3
  max: 3
  unit: count
  note: double-rocker loops in series joining actuator mount, DP, IP, PP
- name: proof load without failure
  min: 1.6
  max: 1.6
  unit: kg
  note: same value in simulation and in the real load test
- name: motion fidelity to CAD
  min: 70
  max: 98
  unit: '%'
  note: measured on the printed hand by motion capture; the loss is print and assembly
    slop
- name: tether slip load
  min: null
  max: null
  unit: kg
  note: Ramadani reports only 'on the order of a few kilograms' before mechanical
    slip; no numeric bound
references:
- doi: 10.3390/s20154174
  arxiv: null
  title: 3D Printed Robot Hand Structure Using Four-Bar Linkage Mechanism for Prosthetic
    Application
  year: 2020
  resolved: true
- doi: 10.51510/siest.v1i2.3059
  arxiv: null
  title: Design and Fabrication of a Body-Powered 3D-Printed Finger Prosthesis for
    Trans-Phalangeal Amputation
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- capture
confidence: 0.85
status: parked
restricted: false
notes: Overlaps blk_single_dof_four_bar_finger_linkage and the parked blk_single_servo_linkage_coupled_finger
  and blk_four_bar_knuckle_with_tendon_phalanges; it earns its place by supplying
  the human phalanx-length and joint-ROM parameter table, the 3-loops-per-finger arrangement,
  a 1.6 kg proof load, 70-98% measured motion fidelity, and the only explicit FDM
  evidence in this seed (Ramadani, PLA). The printed mechanical stopper is the engineered
  twin of blk_elbow_olecranon_bony_end_stop - both stop a joint on bone/abutment rather
  than on the actuator - and the detachable finger root is a candidate interface for
  the existing finger_root brick. host_jaw is listed because Ramadani's finger is
  driven by the motion of the wearer's own remaining finger, i.e. by the host mechanism
  rather than an onboard actuator; 'other' covers that tether. Both sources exclude
  abduction/adduction, so the chain is a pure curl. Full text of Wahit was truncated
  at 20k characters, so I never saw the stopper geometry, link lengths, wall thicknesses
  or print orientation - only Tables 2 and 3 and the feature list.
provenance:
  query: four-bar linkage robotic finger 3D printed
  seed: k013
  source: openalex
  worker: k013
  batch: 2
---

# Double-rocker finger phalanx chain

Organism: Homo sapiens (adult finger: MCP, PIP and DIP joints with proximal, intermediate and distal phalanges).

Structure. Three rigid four-bar loops in series inside one finger, each loop bridging two neighbouring parts - actuator mount to proximal phalanx, proximal to intermediate, intermediate to distal. In every loop both driven links are rockers, so nothing ever makes a full turn, and a printed abutment caps each joint's travel.

Function. In a human finger the three joints curl in a fixed order because tendons and ligaments couple them, which lets one muscle pull wrap the whole finger. The chain reproduces that coupling so one motor per finger drives all three joints, and the finished finger detaches from the palm for replacement.

Mechanism. Motor rotation of the input rocker pushes the coupler, which tilts the output rocker and hands the motion to the next loop, so the phalanges follow one another at a fixed angle ratio. Because the bars are solid links rather than cables, cable stretch and slack disappear and the printed joint angles track the CAD motion, while a stopper face takes the end-of-travel load instead of the actuator. A body-powered version of the same 1-DOF chain replaces the motor with a tether pulled by the user's remaining finger.

Scale: organism 23.25 to 39.6 mm; proposed brick 60 to 110 mm.

FDM evidence:
- Body-powered single-DOF four-bar finger prosthesis, PLA, Ramadani 2026 (abstract names fused deposition modelling)

Other print evidence (not FDM):
- Five-finger prosthetic hand structure with four-bar fingers, ABS on a UPBOX+ printer, Wahit 2020 (process named only as 3D printing with ABS thermoplastic, not FDM)

References:
- 3D Printed Robot Hand Structure Using Four-Bar Linkage Mechanism for Prosthetic Application (2020), doi:10.3390/s20154174
- Design and Fabrication of a Body-Powered 3D-Printed Finger Prosthesis for Trans-Phalangeal Amputation (2026), doi:10.51510/siest.v1i2.3059

Notes. Overlaps blk_single_dof_four_bar_finger_linkage and the parked blk_single_servo_linkage_coupled_finger and blk_four_bar_knuckle_with_tendon_phalanges; it earns its place by supplying the human phalanx-length and joint-ROM parameter table, the 3-loops-per-finger arrangement, a 1.6 kg proof load, 70-98% measured motion fidelity, and the only explicit FDM evidence in this seed (Ramadani, PLA). The printed mechanical stopper is the engineered twin of blk_elbow_olecranon_bony_end_stop - both stop a joint on bone/abutment rather than on the actuator - and the detachable finger root is a candidate interface for the existing finger_root brick. host_jaw is listed because Ramadani's finger is driven by the motion of the wearer's own remaining finger, i.e. by the host mechanism rather than an onboard actuator; 'other' covers that tether. Both sources exclude abduction/adduction, so the chain is a pure curl. Full text of Wahit was truncated at 20k characters, so I never saw the stopper geometry, link lengths, wall thicknesses or print orientation - only Tables 2 and 3 and the feature list.
