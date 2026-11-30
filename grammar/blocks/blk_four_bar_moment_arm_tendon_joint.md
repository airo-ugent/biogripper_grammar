---
id: blk_four_bar_moment_arm_tendon_joint
name: Four-bar moment-arm tendon joint
organism: Mammalia hindlimb (e.g. Homo sapiens knee with patellar tendon)
structure: 'Vertebrate limb muscles generate a nearly linear pull along a bone, and
  the joint is driven by the tendon wrapping over the joint at a moment arm that changes
  through the swing, which is a biological four-bar rather than a direct rotary drive.
  The brick is the same topology: a linear elastic actuator (a spool-and-route tendon
  or a lead-screw with an in-line spring) anchored on one link and clipped to an adjustable
  lever on the neighbouring link.'
function: The moment arm decides how much joint torque a given muscle force yields
  and how much joint rotation a given fibre shortening buys, so an animal re-gears
  force against range by routing tendons over pulley-like bone ridges. In a printed
  gripper finger it lets one stock linear stroke be re-geared per joint without changing
  the motor, and it keeps the actuator mass out of the fingertip.
mechanism: 'Bruce runs 18 Apptronik P170 Orion linear series elastic actuators (3200
  N peak, 847 N continuous, 0.277 m/s max) through a four bar output linkage and states
  explicitly that joint-space performance is set by the length of the lever arm in
  that linkage; lever lengths were physically revised during testing to recover femur
  torque as the robot mass grew. The price is limited and non-linear motion: joint
  ranges settled at coxa -0.9 to 0.9 rad, femur -1.1 to 0.6 rad, tibia 0.4 to 2.4
  rad, with the performance envelope worst toward the limits. Because force is still
  read from spring deflection, high transmission ratios stay force-controllable, which
  is why this is the compliant-joint route that suits a position-only Dynamixel.'
bio_scale_mm:
- 5.0
- 60.0
print_scale_mm:
- 20.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Approximately 80% of the structural joint and link parts of a 47.18 kg (without
  battery) hexapod were 3D printed, material and process not stated in the text read,
  Steindl et al. 2020
actuation:
- servo
- tendon
- passive
parameters:
- name: lever_arm_length
  min: null
  max: null
  unit: mm
  note: the primary tuning knob per the source; no numeric value in the text read,
    it was adjusted empirically during testing
- name: joint_range_coxa
  min: -51.6
  max: 51.6
  unit: degree
  note: converted from -0.9 to 0.9 rad; limited by the linear SEA stroke
- name: joint_range_femur
  min: -63
  max: 34
  unit: degree
  note: converted from -1.1 to 0.6 rad
- name: joint_range_tibia
  min: 23
  max: 137
  unit: degree
  note: converted from 0.4 to 2.4 rad; widest range where the lever geometry is favourable
- name: peak_joint_torque
  min: 80
  max: 112
  unit: Nm
  note: theoretical per joint (coxa/tibia 80, femur 112) after lever gearing
- name: continuous_joint_torque
  min: 21
  max: 30
  unit: Nm
  note: theoretical per joint
- name: linear_sea_force
  min: 847
  max: 3200
  unit: N
  note: continuous to peak actuator force feeding the linkage
- name: link_length
  min: 65
  max: 365
  unit: mm
  note: source leg links (coxa 65, femur 275, tibia 365 mm); far above gripper scale,
    listed only as the ratio between proximal and distal links
references:
- doi: null
  arxiv: '2011.00523'
  title: Bruce -- Design and Development of a Dynamic Hexapod Robot
  year: 2020
  resolved: true
- doi: null
  arxiv: '2609.19367'
  title: Design and Experimental Validation of a 3D Printed Torsional Series Elastic
    Actuator for Safe Human Robot Interaction
  year: 2026
  resolved: true
tags:
- reach
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: this is the rotary-output geometry that pairs with the existing spool
  (actuator) and route (tendon) bricks and with dxl_joint; it adds the evidence that
  a linear elastic stroke plus a tunable lever replaces a rotary elastic element,
  and that the lever is the design knob. It is not the same mechanism as log_spiral
  (continuous bending vs. discrete linkage). fdm_evidence is empty on purpose: the
  source says only ''3D printed'' with no filament/process in the text read, and the
  FDM spring in the other paper is a torsional element, not a four-bar. print_scale_mm
  20-80 mm is my proposal, not the source''s: the reported links are 65-365 mm on
  a 47 kg animal-scale robot, so I kept only the lever-plus-two-pivots feature and
  shrank it to fit a cobot fingertip/segment with an MX-28 or DG2F-class motor mounted
  proximally. Biological moment-arm numbers are my own abstraction; no anatomical
  dimension appears in either source.'
provenance:
  query: series elastic actuator printed
  seed: s167
  source: arxiv
  worker: s167
  batch: 1
---

# Four-bar moment-arm tendon joint

Organism: Mammalia hindlimb (e.g. Homo sapiens knee with patellar tendon).

Structure. Vertebrate limb muscles generate a nearly linear pull along a bone, and the joint is driven by the tendon wrapping over the joint at a moment arm that changes through the swing, which is a biological four-bar rather than a direct rotary drive. The brick is the same topology: a linear elastic actuator (a spool-and-route tendon or a lead-screw with an in-line spring) anchored on one link and clipped to an adjustable lever on the neighbouring link.

Function. The moment arm decides how much joint torque a given muscle force yields and how much joint rotation a given fibre shortening buys, so an animal re-gears force against range by routing tendons over pulley-like bone ridges. In a printed gripper finger it lets one stock linear stroke be re-geared per joint without changing the motor, and it keeps the actuator mass out of the fingertip.

Mechanism. Bruce runs 18 Apptronik P170 Orion linear series elastic actuators (3200 N peak, 847 N continuous, 0.277 m/s max) through a four bar output linkage and states explicitly that joint-space performance is set by the length of the lever arm in that linkage; lever lengths were physically revised during testing to recover femur torque as the robot mass grew. The price is limited and non-linear motion: joint ranges settled at coxa -0.9 to 0.9 rad, femur -1.1 to 0.6 rad, tibia 0.4 to 2.4 rad, with the performance envelope worst toward the limits. Because force is still read from spring deflection, high transmission ratios stay force-controllable, which is why this is the compliant-joint route that suits a position-only Dynamixel.

Scale: organism 5 to 60 mm; proposed brick 20 to 80 mm.

Other print evidence (not FDM):
- Approximately 80% of the structural joint and link parts of a 47.18 kg (without battery) hexapod were 3D printed, material and process not stated in the text read, Steindl et al. 2020

References:
- Bruce -- Design and Development of a Dynamic Hexapod Robot (2020), arXiv:2011.00523
- Design and Experimental Validation of a 3D Printed Torsional Series Elastic Actuator for Safe Human Robot Interaction (2026), arXiv:2609.19367

Notes. Overlap: this is the rotary-output geometry that pairs with the existing spool (actuator) and route (tendon) bricks and with dxl_joint; it adds the evidence that a linear elastic stroke plus a tunable lever replaces a rotary elastic element, and that the lever is the design knob. It is not the same mechanism as log_spiral (continuous bending vs. discrete linkage). fdm_evidence is empty on purpose: the source says only '3D printed' with no filament/process in the text read, and the FDM spring in the other paper is a torsional element, not a four-bar. print_scale_mm 20-80 mm is my proposal, not the source's: the reported links are 65-365 mm on a 47 kg animal-scale robot, so I kept only the lever-plus-two-pivots feature and shrank it to fit a cobot fingertip/segment with an MX-28 or DG2F-class motor mounted proximally. Biological moment-arm numbers are my own abstraction; no anatomical dimension appears in either source.
