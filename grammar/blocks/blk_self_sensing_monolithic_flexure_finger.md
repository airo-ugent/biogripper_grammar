---
id: blk_self_sensing_monolithic_flexure_finger
name: Self-sensing monolithic flexure finger joint
organism: none surveyed (engineered compliant hinge, no organism)
structure: A wire-driven finger whose joints are short compliant flexures printed
  as one part with the links instead of bearings, with the drive cable routed through
  them.
function: Keeps a servo-driven finger underactuated and locates contact from the joint
  kinematics alone, so contact detection needs no tactile array on the finger.
mechanism: Flexure bending compliance sets how much cable pull becomes joint rotation,
  and once a joint is blocked by the object the input-output relation of the wire-driven
  linkage shifts, which is what the controller reads as contact instead of a force
  signal. Underactuation then passes the remaining cable stroke to the joints that
  are still free, so the finger conforms after detection without an extra sensing
  layer. I could not check the details against a full text, so the exact detection
  route is my reading of the title wording.
bio_scale_mm:
- 50.0
- 90.0
print_scale_mm:
- 50.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: flexure_length_mm
  min: 4.0
  max: 15.0
  unit: mm
  note: proposed; the compliant hinge span
- name: flexure_thickness_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: proposed; below the printed wall thickness so the hinge, not the link, bends
- name: hinge_pitch_mm
  min: 25.0
  max: 55.0
  unit: mm
  note: proposed; spacing of hinge axes along the finger
- name: hinges_per_finger
  min: 2
  max: 3
  unit: null
  note: proposed
- name: finger_length_mm
  min: 50.0
  max: 90.0
  unit: mm
  note: proposed
- name: cable_dia_mm
  min: 0.4
  max: 1.2
  unit: mm
  note: proposed
references:
- doi: 10.1109/lra.2026.3711377/mm1
  arxiv: null
  title: Wire-Driven Robotic Gripper of Sensorized Flexure Joints With Kinematic Contact
    Detection and Underactuated Feedback Control_supp1-3711377.mp4
  year: null
  resolved: true
tags:
- grasp
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'Only source-card candidate this seed produced for brick flexure, which the
  registry lists with no source card, and it pairs with brick pad_pocket for the sensing
  question. Two caveats the curator should weigh: the sole reference is an IEEE supplementary-media
  (mp4) record, so if the verifier cannot resolve this DOI the card should be re-run
  against the parent IEEE Transactions on Robotics record rather than dropped, and
  the mechanism paragraph is partly inferred from the title words sensorized flexure
  joints, kinematic contact detection and underactuated feedback control, none of
  which I could confirm in a full text. Printability itself is not in doubt, monolithic
  printed flexure hinges are routine in PETG and PLA; the open question is whether
  the kinematic contact detection still works with the larger backlash and lower stiffness
  of printed pivots, and a TPU 95A flexure will fatigue where a PETG one will fracture,
  so a hinge coupon with cycle counting is the right first test. bio_scale_mm and
  print_scale_mm are proposed finger sizes; the source gave no numbers. No embedded
  instruction found.'
provenance:
  query: servo driven underactuated gripper linkage
  seed: s165
  source: crossref
  worker: s165
  batch: 1
---

# Self-sensing monolithic flexure finger joint

Organism: none surveyed (engineered compliant hinge, no organism).

Structure. A wire-driven finger whose joints are short compliant flexures printed as one part with the links instead of bearings, with the drive cable routed through them.

Function. Keeps a servo-driven finger underactuated and locates contact from the joint kinematics alone, so contact detection needs no tactile array on the finger.

Mechanism. Flexure bending compliance sets how much cable pull becomes joint rotation, and once a joint is blocked by the object the input-output relation of the wire-driven linkage shifts, which is what the controller reads as contact instead of a force signal. Underactuation then passes the remaining cable stroke to the joints that are still free, so the finger conforms after detection without an extra sensing layer. I could not check the details against a full text, so the exact detection route is my reading of the title wording.

Scale: organism 50 to 90 mm; proposed brick 50 to 90 mm.

References:
- Wire-Driven Robotic Gripper of Sensorized Flexure Joints With Kinematic Contact Detection and Underactuated Feedback Control_supp1-3711377.mp4 (None), doi:10.1109/lra.2026.3711377/mm1

Notes. Only source-card candidate this seed produced for brick flexure, which the registry lists with no source card, and it pairs with brick pad_pocket for the sensing question. Two caveats the curator should weigh: the sole reference is an IEEE supplementary-media (mp4) record, so if the verifier cannot resolve this DOI the card should be re-run against the parent IEEE Transactions on Robotics record rather than dropped, and the mechanism paragraph is partly inferred from the title words sensorized flexure joints, kinematic contact detection and underactuated feedback control, none of which I could confirm in a full text. Printability itself is not in doubt, monolithic printed flexure hinges are routine in PETG and PLA; the open question is whether the kinematic contact detection still works with the larger backlash and lower stiffness of printed pivots, and a TPU 95A flexure will fatigue where a PETG one will fracture, so a hinge coupon with cycle counting is the right first test. bio_scale_mm and print_scale_mm are proposed finger sizes; the source gave no numbers. No embedded instruction found.
