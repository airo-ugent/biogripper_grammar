---
id: blk_rolling_four_bar_adhesive_finger
name: Rolling four-bar adhesive finger
organism: Gekkonidae (gecko), toe roll-in and roll-out gait during adhesive locomotion
structure: Two opposed soft adhesive toes - a curved pneumatic elastic actuator carrying
  tabular bio-lamellae - mounted on a four-bar rolling module, with resistive strain-gauge
  pads embedded in the toe skin and read out live.
function: The hand approaches, envelops, adheres to and releases objects whose surfaces
  run from convex to flat, and reports whether the adhesive is actually in contact,
  so adhesion becomes a sensed and controlable quantity rather than a fixed grip.
mechanism: 'Rolling inward wraps the soft toe around the target and biases the interface
  into shear, the direction in which lamellar adhesives hold best; rolling outward
  lifts a trailing edge so the pad debonds at a peel angle needing little force. The
  curvature of the target helped rather than hurt: adhesion reached 23 N on a surface
  of curvature 18 per metre against 6.3 N on a flat surface, while release took under
  3 N and under 0.8 N on the flat surface. Embedded strain gauges give bending, adhesion
  and release state plus adhesive contact rate, closing the loop for autonomous approach
  and enveloping.'
bio_scale_mm:
- 8.0
- 25.0
print_scale_mm:
- 45.0
- 85.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- servo
- host_jaw
parameters:
- name: target_curvature_per_m
  min: 5
  max: 25
  unit: 1/m
  note: 18 per metre tested (radius about 56 mm), Advanced Intelligent Systems 2025
- name: target_radius_mm
  min: 40
  max: 200
  unit: mm
  note: reciprocal of the tested curvature range; sizes the concave/convex targets
    the brick suits
- name: adhesion_force_n
  min: 6.3
  max: 23
  unit: N
  note: 6.3 N flat surface, 23 N on the 18 per metre curved surface
- name: release_force_n
  min: 0
  max: 3
  unit: N
  note: under 3 N outward rolling, and under 0.8 N on the flat surface
- name: toe_length_mm
  min: 40
  max: 70
  unit: mm
  note: assumption; the read bio-toe actuator radius is 65 mm (Biomimetics 2023 Table
    1)
- name: actuator_curvature_radius_mm
  min: 40
  max: 65
  unit: mm
  note: R = 65 mm in Biomimetics 2023 Table 1; bending curvature is approximately
    linear with pressure
- name: lamella_contact_rate_pct
  min: 40
  max: 60
  unit: '%'
  note: 60 percent contact rate at under 0.5 N squeeze despite plus or minus 10 deg
    tilt (Biomimetics 2023)
- name: drive_pressure_kpa
  min: -20
  max: 60
  unit: kPa
  note: 'assumption: bidirectional pressure is the actuator input and the paper''s
    pressure axis is truncated from the text I read'
references:
- doi: 10.1002/aisy.202400864
  arxiv: null
  title: Gecko-Inspired Adhesive Grasping from Convex to Flat Surfaces with Contact
    Sensing
  year: 2025
  resolved: true
- doi: 10.3390/biomimetics8010040
  arxiv: null
  title: Reversible Adhesive Bio-Toe with Hierarchical Structure Inspired by Gecko
  year: 2023
  resolved: true
tags:
- adhere
- grasp
- conform
- reach
- capture
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: the rolling joint itself is covered by existing bricks (flexure,
  rolling_contact with its cam and band parameters) - the new content here is the
  inward-adhesion / outward-release direction bias plus measured force numbers, so
  this card should be read as a tip-and-motion pairing rather than a new hinge. Measured
  values: 6.3 N on flat and 23 N on an 18 per metre curved surface, release under
  3 N and under 0.8 N flat, real-time bending and adhesive-contact signals from resistive
  strain gauges (Advanced Intelligent Systems 2025); from Biomimetics 2023, bending
  curvature approximately linear with pressure, 60 percent contact rate at under 0.5
  N squeeze with plus or minus 10 deg tilt tolerance, 100 percent release success
  under negative pressure, shear adhesion to preload ratio about 12, and Table 1 values
  R = 65 mm, r = 6 mm, d2 = 1.5 mm, theta1 = 10 deg. Doubt: the whole advantage depends
  on the microstructured adhesive face, which is the part no FDM printer reproduces;
  the printable element is the rolling toe that carries it, so this card is scored
  for the mechanism''s kinematics. print_scale_mm [45, 85] is the rolling module plus
  one opposed toe on a cobot finger, chosen from the 65 mm actuator radius the source
  reports for its own prototype. No print process is stated in any source read, so
  both evidence lists are empty; the four-bar module is PLA or PETG and the toe is
  TPU by my proposal, not by evidence.'
provenance:
  query: gecko toe inspired gripper
  seed: c011
  source: s2
  worker: c011
  batch: 4
---

# Rolling four-bar adhesive finger

Organism: Gekkonidae (gecko), toe roll-in and roll-out gait during adhesive locomotion.

Structure. Two opposed soft adhesive toes - a curved pneumatic elastic actuator carrying tabular bio-lamellae - mounted on a four-bar rolling module, with resistive strain-gauge pads embedded in the toe skin and read out live.

Function. The hand approaches, envelops, adheres to and releases objects whose surfaces run from convex to flat, and reports whether the adhesive is actually in contact, so adhesion becomes a sensed and controlable quantity rather than a fixed grip.

Mechanism. Rolling inward wraps the soft toe around the target and biases the interface into shear, the direction in which lamellar adhesives hold best; rolling outward lifts a trailing edge so the pad debonds at a peel angle needing little force. The curvature of the target helped rather than hurt: adhesion reached 23 N on a surface of curvature 18 per metre against 6.3 N on a flat surface, while release took under 3 N and under 0.8 N on the flat surface. Embedded strain gauges give bending, adhesion and release state plus adhesive contact rate, closing the loop for autonomous approach and enveloping.

Scale: organism 8 to 25 mm; proposed brick 45 to 85 mm.

References:
- Gecko-Inspired Adhesive Grasping from Convex to Flat Surfaces with Contact Sensing (2025), doi:10.1002/aisy.202400864
- Reversible Adhesive Bio-Toe with Hierarchical Structure Inspired by Gecko (2023), doi:10.3390/biomimetics8010040

Notes. Overlap: the rolling joint itself is covered by existing bricks (flexure, rolling_contact with its cam and band parameters) - the new content here is the inward-adhesion / outward-release direction bias plus measured force numbers, so this card should be read as a tip-and-motion pairing rather than a new hinge. Measured values: 6.3 N on flat and 23 N on an 18 per metre curved surface, release under 3 N and under 0.8 N flat, real-time bending and adhesive-contact signals from resistive strain gauges (Advanced Intelligent Systems 2025); from Biomimetics 2023, bending curvature approximately linear with pressure, 60 percent contact rate at under 0.5 N squeeze with plus or minus 10 deg tilt tolerance, 100 percent release success under negative pressure, shear adhesion to preload ratio about 12, and Table 1 values R = 65 mm, r = 6 mm, d2 = 1.5 mm, theta1 = 10 deg. Doubt: the whole advantage depends on the microstructured adhesive face, which is the part no FDM printer reproduces; the printable element is the rolling toe that carries it, so this card is scored for the mechanism's kinematics. print_scale_mm [45, 85] is the rolling module plus one opposed toe on a cobot finger, chosen from the 65 mm actuator radius the source reports for its own prototype. No print process is stated in any source read, so both evidence lists are empty; the four-bar module is PLA or PETG and the toe is TPU by my proposal, not by evidence.
