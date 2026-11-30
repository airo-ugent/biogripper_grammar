---
id: blk_impact_latched_bistable_arch_gripper
name: Impact-latched bistable arch gripper
organism: none (engineered bistable compliant-arch gripper; zero-power perching analogue
  of the avian tendon lock)
structure: Palm-size two-finger gripper printed as one compliant body, each finger
  a curved arch with two stable states, open and closed around a cylinder. The abstract
  is the only text available for this hit, so no dimensions, wall thickness, material
  or arch rise are reported.
function: 'No organism: the device lets a quadcopter perch on walls, trees or power
  lines and can also grasp cylindrical objects aerially. It is easy to close, stable
  to hold and easy to adjust, holding the vehicle''s weight with zero sustained power.'
mechanism: 'The arch pair snaps through an energy barrier, and the impact force of
  contact is enough to drive the open-to-closed transition, so no actuator work is
  needed to latch. The barrier is asymmetric: the force needed to snap back open is
  larger than the robot weight, so the closed state carries the payload indefinitely
  until someone pulls deliberately hard.'
bio_scale_mm:
- 80.0
- 120.0
print_scale_mm:
- 50.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Monolithic 3D-printed compliant bistable gripper, printer process and material not
  stated in the abstract, Zhang 2019
actuation:
- passive
parameters:
- name: opening_force_over_payload_weight
  min: 1.0
  max: null
  unit: ratio
  note: 'design rule stated qualitatively: force to open must exceed the robot weight;
    the number is in the full paper'
- name: closing_impact_force_N
  min: null
  max: null
  unit: N
  note: '''easy to close'' by contact impact; no value in the abstract'
- name: arch_finger_span_mm
  min: null
  max: null
  unit: mm
  note: not reported; gripper described only as palm-size
- name: perch_cylinder_diameter_mm
  min: null
  max: null
  unit: mm
  note: source demonstrates cylinders only, no diameter range in the abstract
references:
- doi: 10.1109/icra.2019.8793936
  arxiv: null
  title: Compliant Bistable Gripper for Aerial Perching and Grasping
  year: 2019
  resolved: true
tags:
- lock
- grasp
- capture
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: the hold without power is the same job as blk_bird_tendon_lock /
  the ratchet brick, but achieved by snap-through curvature instead of a tendon pulley,
  so it needs no route brick and no tensioning; the fast-tip brick tip_bistable shares
  the bistable principle at fingertip scale while this one is a whole two-finger lock.
  Useful as the design-rule reference for a cleaning gripper that must stay closed
  against wiping and scraping reaction forces with the cobot unpowered. bio_scale_mm
  is not a biological measurement - there is no organism in the source - it is the
  palm-size device scale the abstract implies. print_scale_mm [50,90] chosen as one
  printed finger pair that can straddle a 30-60 mm pipe or edge and still be opened
  by host-jaw force. DATA LIMIT: abstract only, no text_file, so nothing here is verified
  against the paper''s figures; before promoting, get the ICRA text for the measured
  close/open forces and the printed material.'
provenance:
  query: bistable compliant mechanism gripper 3D printed
  seed: s030
  source: s2
  worker: s030
  batch: 1
---

# Impact-latched bistable arch gripper

Organism: none (engineered bistable compliant-arch gripper; zero-power perching analogue of the avian tendon lock).

Structure. Palm-size two-finger gripper printed as one compliant body, each finger a curved arch with two stable states, open and closed around a cylinder. The abstract is the only text available for this hit, so no dimensions, wall thickness, material or arch rise are reported.

Function. No organism: the device lets a quadcopter perch on walls, trees or power lines and can also grasp cylindrical objects aerially. It is easy to close, stable to hold and easy to adjust, holding the vehicle's weight with zero sustained power.

Mechanism. The arch pair snaps through an energy barrier, and the impact force of contact is enough to drive the open-to-closed transition, so no actuator work is needed to latch. The barrier is asymmetric: the force needed to snap back open is larger than the robot weight, so the closed state carries the payload indefinitely until someone pulls deliberately hard.

Scale: organism 80 to 120 mm; proposed brick 50 to 90 mm.

Other print evidence (not FDM):
- Monolithic 3D-printed compliant bistable gripper, printer process and material not stated in the abstract, Zhang 2019

References:
- Compliant Bistable Gripper for Aerial Perching and Grasping (2019), doi:10.1109/icra.2019.8793936

Notes. OVERLAP: the hold without power is the same job as blk_bird_tendon_lock / the ratchet brick, but achieved by snap-through curvature instead of a tendon pulley, so it needs no route brick and no tensioning; the fast-tip brick tip_bistable shares the bistable principle at fingertip scale while this one is a whole two-finger lock. Useful as the design-rule reference for a cleaning gripper that must stay closed against wiping and scraping reaction forces with the cobot unpowered. bio_scale_mm is not a biological measurement - there is no organism in the source - it is the palm-size device scale the abstract implies. print_scale_mm [50,90] chosen as one printed finger pair that can straddle a 30-60 mm pipe or edge and still be opened by host-jaw force. DATA LIMIT: abstract only, no text_file, so nothing here is verified against the paper's figures; before promoting, get the ICRA text for the measured close/open forces and the printed material.
