---
id: blk_spiral_spring_monolithic_compliant
name: Spiral-spring monolithic compliant gripper
organism: none named in source (bioinspired spiral spring; same logarithmic-spiral
  appendage archetype as octopus arm and elephant trunk)
structure: A one-piece, monolithic soft gripper whose compliance is printed into spiral-spring
  convolutions in the fingers rather than built up from separate hinges, springs and
  links, fabricated from a thermoplastic filament and installed on a robot arm.
function: 'No organism: it picks and places delicate, irregular objects - fruit and
  human biological material - without damaging them and without any force sensing,
  driven by a single linear actuator.'
mechanism: Elastic deformation of the printed spiral provides all the finger travel,
  converting one linear input into a closing, wrapping motion and returning the gripper
  open on release. Because the required force is set by the spring geometry rather
  than by control, contact force stays limited even against fragile objects.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 40.0
- 100.0
fdm_evidence:
- Monolithic bioinspired spiral-spring compliant soft gripper printed from a thermoplastic
  filament (grade not stated in the abstract), Zolfagharian 2021
other_print_evidence: []
actuation:
- other
- passive
parameters:
- name: spiral_turn_count
  min: null
  max: null
  unit: count
  note: not in the abstract; geometry must come from the Soft Robotics paper (open
    access copy on figshare)
- name: spring_web_thickness_mm
  min: null
  max: null
  unit: mm
  note: not in the abstract
- name: gripper_module_size_mm
  min: null
  max: null
  unit: mm
  note: not in the abstract
references:
- doi: 10.1089/soro.2020.0194
  arxiv: null
  title: A Bioinspired Compliant 3D-Printed Soft Gripper
  year: 2021
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.75
status: parked
restricted: false
notes: 'OVERLAP: same spiral archetype as blk_log_spiral / log_spiral and the taper
  brick, but those cite SpiRobs, a hydraulically actuated continuum arm; this card
  contributes a directly filament-printed monolithic gripper, which is the evidence
  our library is missing for that family. It also overlaps flexure and return_strip
  (both store and return elastic energy) and pad_plain-class passive conformity. Class
  fit is imperfect: it is a grasp-and-wrap mechanism, included because it adds printed
  evidence and because its sensorless limited-force hold is the compliant alternative
  to an active lock. bio_scale_mm [0,0] is a not-reported sentinel - the abstract
  names no organism and no size, and this hit had no text_file, so the spiral geometry
  is unverified. actuation: ''other'' because the source says only ''a single linear
  actuator'' without naming the principle; ''passive'' for the spring return. print_scale_mm
  [40,100] is my proposal for a printed finger module on a cobot gripper.'
provenance:
  query: bistable compliant mechanism gripper 3D printed
  seed: s030
  source: s2
  worker: s030
  batch: 1
---

# Spiral-spring monolithic compliant gripper

Organism: none named in source (bioinspired spiral spring; same logarithmic-spiral appendage archetype as octopus arm and elephant trunk).

Structure. A one-piece, monolithic soft gripper whose compliance is printed into spiral-spring convolutions in the fingers rather than built up from separate hinges, springs and links, fabricated from a thermoplastic filament and installed on a robot arm.

Function. No organism: it picks and places delicate, irregular objects - fruit and human biological material - without damaging them and without any force sensing, driven by a single linear actuator.

Mechanism. Elastic deformation of the printed spiral provides all the finger travel, converting one linear input into a closing, wrapping motion and returning the gripper open on release. Because the required force is set by the spring geometry rather than by control, contact force stays limited even against fragile objects.

Scale: organism 0 to 0 mm; proposed brick 40 to 100 mm.

FDM evidence:
- Monolithic bioinspired spiral-spring compliant soft gripper printed from a thermoplastic filament (grade not stated in the abstract), Zolfagharian 2021

References:
- A Bioinspired Compliant 3D-Printed Soft Gripper (2021), doi:10.1089/soro.2020.0194

Notes. OVERLAP: same spiral archetype as blk_log_spiral / log_spiral and the taper brick, but those cite SpiRobs, a hydraulically actuated continuum arm; this card contributes a directly filament-printed monolithic gripper, which is the evidence our library is missing for that family. It also overlaps flexure and return_strip (both store and return elastic energy) and pad_plain-class passive conformity. Class fit is imperfect: it is a grasp-and-wrap mechanism, included because it adds printed evidence and because its sensorless limited-force hold is the compliant alternative to an active lock. bio_scale_mm [0,0] is a not-reported sentinel - the abstract names no organism and no size, and this hit had no text_file, so the spiral geometry is unverified. actuation: 'other' because the source says only 'a single linear actuator' without naming the principle; 'passive' for the spring return. print_scale_mm [40,100] is my proposal for a printed finger module on a cobot gripper.
