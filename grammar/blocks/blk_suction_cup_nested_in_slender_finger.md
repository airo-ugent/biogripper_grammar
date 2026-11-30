---
id: blk_suction_cup_nested_in_slender_finger
name: Suction cup nested in slender finger
organism: none surveyed (engineered multi-mode pinch-and-suction finger for bin corners)
structure: A hybrid gripper in which the suction cup is built into the inner face
  of a slender pinch finger rather than mounted beside it, with a flipping module
  and underactuated linkages packed into the same compact envelope.
function: It handles packages lying against the bin walls or in the corners of a bin,
  where pinch alone fails on an oversize package and suction alone fails on an uneven
  surface.
mechanism: 'Integrating the cup into the finger collapses two gripping modes into
  one slender member, so the reaching part stays narrow enough to enter the confined
  space near a wall and both modes share the same contact point. The underactuated
  linkages let the finger conform to the package it meets, and the flipping module
  re-presents a package that is edge-on or trapped so a second attempt is possible.
  Suction and pinch cover each other''s failure mode: suction on uneven or oversized
  goods, pinch where no seal can form.'
bio_scale_mm:
- 60.0
- 120.0
print_scale_mm:
- 50.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- vacuum
- host_jaw
- tendon
- passive
parameters:
- name: suction_cup_diameter_mm
  min: 10
  max: 25
  unit: mm
  note: proposed; must be small enough to sit inside a slender finger, no dimension
    in the abstract
- name: finger_thickness_mm
  min: 8
  max: 15
  unit: mm
  note: proposed; the cup channel plus wall thickness sets the floor
- name: finger_length_mm
  min: 60
  max: 100
  unit: mm
  note: proposed; reach from bin rim to a corner package
- name: finger_slenderness_ratio
  min: 5
  max: 9
  unit: length/thickness
  note: proposed; the whole point of nesting the cup is that the member stays slender
    while carrying it
- name: flip_module_sweep_deg
  min: 90
  max: 180
  unit: deg
  note: proposed; the abstract names a flipping module for packages near walls and
    gives no angle
references:
- doi: 10.1109/lra.2025.3585393
  arxiv: null
  title: 'Construction of Bin-Picking System for Logistic Application: A Hybrid Robotic
    Gripper and Vision-Based Grasp Planning'
  year: 2025
  resolved: true
tags:
- reach
- grasp
- adhere
confidence: 0.4
status: verified
restricted: false
notes: 'The brick here is the geometry, a printed finger with a recessed cup seat
  and a printed TPU lip; the sealing mode is vacuum, which promotion criterion 2 excludes,
  so the curator will likely reject it as-is. Recorded truthfully per the brief. Useful
  even so: the simulator comparison in the source is the best corner-reach evidence
  in this seed (71.4% for the hybrid gripper against 53.9% suction-only and 39.3%
  Hand-E), i.e. it quantifies what integrating the two modes into a slender finger
  buys. Overlap: blk_octopus_sucker_passive_suction_pad and blk_remora_adaptive_suction_disc
  cover the pad, nothing in the library covers a cup nested inside a pinch finger.
  No print evidence, abstract only. print_scale_mm is my proposal for a printed suction-integrated
  finger; bio_scale_mm repeats it, no organism.'
provenance:
  query: bin picking gripper narrow gap slender fingers
  seed: c023
  source: s2
  worker: c023
  batch: 2
---

# Suction cup nested in slender finger

Organism: none surveyed (engineered multi-mode pinch-and-suction finger for bin corners).

Structure. A hybrid gripper in which the suction cup is built into the inner face of a slender pinch finger rather than mounted beside it, with a flipping module and underactuated linkages packed into the same compact envelope.

Function. It handles packages lying against the bin walls or in the corners of a bin, where pinch alone fails on an oversize package and suction alone fails on an uneven surface.

Mechanism. Integrating the cup into the finger collapses two gripping modes into one slender member, so the reaching part stays narrow enough to enter the confined space near a wall and both modes share the same contact point. The underactuated linkages let the finger conform to the package it meets, and the flipping module re-presents a package that is edge-on or trapped so a second attempt is possible. Suction and pinch cover each other's failure mode: suction on uneven or oversized goods, pinch where no seal can form.

Scale: organism 60 to 120 mm; proposed brick 50 to 100 mm.

References:
- Construction of Bin-Picking System for Logistic Application: A Hybrid Robotic Gripper and Vision-Based Grasp Planning (2025), doi:10.1109/lra.2025.3585393

Notes. The brick here is the geometry, a printed finger with a recessed cup seat and a printed TPU lip; the sealing mode is vacuum, which promotion criterion 2 excludes, so the curator will likely reject it as-is. Recorded truthfully per the brief. Useful even so: the simulator comparison in the source is the best corner-reach evidence in this seed (71.4% for the hybrid gripper against 53.9% suction-only and 39.3% Hand-E), i.e. it quantifies what integrating the two modes into a slender finger buys. Overlap: blk_octopus_sucker_passive_suction_pad and blk_remora_adaptive_suction_disc cover the pad, nothing in the library covers a cup nested inside a pinch finger. No print evidence, abstract only. print_scale_mm is my proposal for a printed suction-integrated finger; bio_scale_mm repeats it, no organism.
