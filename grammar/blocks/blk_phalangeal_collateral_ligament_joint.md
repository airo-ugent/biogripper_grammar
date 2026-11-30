---
id: blk_phalangeal_collateral_ligament_joint
name: Phalangeal collateral ligament joint stiffness
organism: Homo sapiens (human finger MCP and interphalangeal joints)
structure: A bicondylar hinge inside a joint capsule with paired collateral ligaments
  and a volar plate, whose insertions sit on cam-shaped prominences of the phalangeal
  head. The ligaments are slack near extension and tighten progressively as the joint
  flexes.
function: It gives free low-drag flexion and extension while blocking side-to-side
  and rotational play, and it stiffens the joint in deep flexion so pressing and pinching
  are stable. It also shares load with the dorsal tendon web, protecting the joint
  surfaces.
mechanism: Because ligament length changes with the cam radius of the head, the joint
  stiffness is posture-dependent and direction-dependent, which Zhu and co-workers
  derived, presented and experimentally verified on a bioinspired robotic finger as
  anisotropic variable joint stiffness that improves adaptivity, dexterity and stability.
  Working with the extensor web, this arrangement cuts the intrinsic muscle forces
  needed for a maximal fingertip press by 22-61% and the MCP bone-to-bone contact
  force by 10-41%, the greatest reductions in flexed postures. Printed as TPU bands
  across a Dynamixel hinge plus a volar strap, it gives a joint that is soft while
  reaching and rigid while loaded.
bio_scale_mm:
- 15.0
- 30.0
print_scale_mm:
- 25.0
- 55.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: ligament bands per side
  min: 1
  max: 3
  unit: count
  note: collateral plus accessory bands and volar strap
- name: band width
  min: 2
  max: 8
  unit: mm
  note: design value for printed TPU bands
- name: band thickness
  min: 1
  max: 3
  unit: mm
  note: design value
- name: slack at full extension
  min: 0
  max: 1.5
  unit: mm
  note: sets low extension-range stiffness before take-up
- name: cam wrap radius at the head
  min: 6
  max: 14
  unit: mm
  note: phalangeal head scale, printed joint knuckle scale
- name: stiffness rise extension to full flexion
  min: 2
  max: 10
  unit: x
  note: qualitative anisotropy reported; range is a design target
- name: intrinsic muscle force reduction from the web
  min: 22
  max: 61
  unit: '%'
  note: Hu 2014, largest in flexed postures
- name: MCP contact force reduction
  min: 10
  max: 41
  unit: '%'
  note: Hu 2014
references:
- doi: 10.1109/tro.2022.3200006
  arxiv: null
  title: 'An Anthropomorphic Robotic Finger With Innate Human-Finger-Like Biomechanical
    Advantages Part I: Design, Ligamentous Joint, and Extensor Mechanism'
  year: 2022
  resolved: true
- doi: 10.1371/journal.pone.0094533
  arxiv: null
  title: Biomechanical Analysis of the Human Finger Extensor Mechanism during Isometric
    Pressing
  year: 2014
  resolved: true
tags:
- stiffen
- grasp
- conform
confidence: 0.8
status: verified
restricted: false
notes: Closest existing bricks are dxl_joint (currently abstracted intersegmental
  muscle, decision D7) and flexure; also related to jamming_string, but here the stiffness
  is anisotropic and posture-coupled instead of globally tunable, which is the property
  wanted for wiping a curved surface under side load while keeping the drive axis
  free. Recommended as the biology line for a Dynamixel joint cap. No source reports
  a print of this joint, so both evidence lists are empty. bio_scale_mm from adult
  knuckle width; print_scale chosen as a cap that bolts over an XL/XC-class Dynamixel
  and its horn, keeping the printed envelope inside 55 mm.
provenance:
  query: human finger extensor mechanism tendon
  seed: s173
  source: openalex
  worker: s173
  batch: 1
---

# Phalangeal collateral ligament joint stiffness

Organism: Homo sapiens (human finger MCP and interphalangeal joints).

Structure. A bicondylar hinge inside a joint capsule with paired collateral ligaments and a volar plate, whose insertions sit on cam-shaped prominences of the phalangeal head. The ligaments are slack near extension and tighten progressively as the joint flexes.

Function. It gives free low-drag flexion and extension while blocking side-to-side and rotational play, and it stiffens the joint in deep flexion so pressing and pinching are stable. It also shares load with the dorsal tendon web, protecting the joint surfaces.

Mechanism. Because ligament length changes with the cam radius of the head, the joint stiffness is posture-dependent and direction-dependent, which Zhu and co-workers derived, presented and experimentally verified on a bioinspired robotic finger as anisotropic variable joint stiffness that improves adaptivity, dexterity and stability. Working with the extensor web, this arrangement cuts the intrinsic muscle forces needed for a maximal fingertip press by 22-61% and the MCP bone-to-bone contact force by 10-41%, the greatest reductions in flexed postures. Printed as TPU bands across a Dynamixel hinge plus a volar strap, it gives a joint that is soft while reaching and rigid while loaded.

Scale: organism 15 to 30 mm; proposed brick 25 to 55 mm.

References:
- An Anthropomorphic Robotic Finger With Innate Human-Finger-Like Biomechanical Advantages Part I: Design, Ligamentous Joint, and Extensor Mechanism (2022), doi:10.1109/tro.2022.3200006
- Biomechanical Analysis of the Human Finger Extensor Mechanism during Isometric Pressing (2014), doi:10.1371/journal.pone.0094533

Notes. Closest existing bricks are dxl_joint (currently abstracted intersegmental muscle, decision D7) and flexure; also related to jamming_string, but here the stiffness is anisotropic and posture-coupled instead of globally tunable, which is the property wanted for wiping a curved surface under side load while keeping the drive axis free. Recommended as the biology line for a Dynamixel joint cap. No source reports a print of this joint, so both evidence lists are empty. bio_scale_mm from adult knuckle width; print_scale chosen as a cap that bolts over an XL/XC-class Dynamixel and its horn, keeping the printed envelope inside 55 mm.
