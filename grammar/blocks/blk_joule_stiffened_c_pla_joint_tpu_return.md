---
id: blk_joule_stiffened_c_pla_joint_tpu_return
name: Joule-stiffened c-PLA joint, TPU return
organism: None reported (engineered functionally layered FFF gripper; the source cites
  no biological model)
structure: 'A finger printed as functionally layered materials: TPU forms the grasping
  interface, the compliant springs that restore the finger, and the housing for embedded
  sensors, while conductive PLA (c-PLA) forms the rigid backbone and the variable-stiffness
  joints. Nichrome wire is embedded in each joint with thermistors alongside it, and
  a separate detachable printed part ducts forced air over the hot joints.'
function: One cable-tendon drives the finger through several gripping configurations
  while each joint can be released soft or locked rigid, so the gripper adapts to
  objects of different size, shape and rigidity yet still carries load. Because the
  joints self-monitor temperature, stiffness is regulated in closed loop rather than
  left open-loop.
mechanism: Current through the nichrome Joule-heats the c-PLA joint until it softens
  and the tendon can re-bend it; power off plus forced convection through the printed
  cooling channel drops the joint back below its glass transition, where it again
  resists load. TPU springs pull the finger open passively when tendon tension relaxes.
  Stiffness is therefore a function of local joint temperature, sensed by the embedded
  thermistors.
bio_scale_mm:
- 50.0
- 120.0
print_scale_mm:
- 50.0
- 120.0
fdm_evidence:
- 'Functionally layered gripper: TPU soft interfaces, TPU passive-restoration springs,
  TPU sensor housing and conductive-PLA backbone plus variable-stiffness joints, fabricated
  primarily by fused filament fabrication, Goh 2025'
- Detachable additively manufactured cooling channel directing forced convection across
  the heated joints (material not itemised in the abstract), Goh 2025
other_print_evidence: []
actuation:
- tendon
- passive
- other
parameters:
- name: joint wall thickness
  min: 1.6
  max: 4.0
  unit: mm
  note: not reported; proposed so the c-PLA joint keeps at least three perimeter walls
    through repeated soft/rigid cycling
- name: heated joint length
  min: 8
  max: 30
  unit: mm
  note: not reported; proposed as the zone long enough to bury one nichrome loop and
    a thermistor bead
- name: nichrome heating-wire diameter
  min: 0.1
  max: 0.3
  unit: mm
  note: source says embedded nichrome wires; gauge not reported
- name: thermistors per joint
  min: 1
  max: 2
  unit: count
  note: 'source: integrated thermistors self-monitor joint temperature; layout not
    reported'
- name: cooling-channel stand-off gap
  min: 2
  max: 10
  unit: mm
  note: proposed for a detachable printed duct under a forced-air nozzle
- name: TPU durometer
  min: null
  max: null
  unit: Shore A
  note: source names TPU without a grade; library default is 95A for structure and
    85A for contact pads
- name: tendon lines per gripper
  min: 1
  max: 1
  unit: count
  note: 'source: multiple gripping configurations from a single cable-tendon system'
- name: passive-return spring span
  min: 10
  max: 40
  unit: mm
  note: not reported; proposed free length of the TPU restoration spring behind one
    joint
references:
- doi: 10.1002/adrr.202500054
  arxiv: null
  title: Design Optimization of a Variable Stiffness Robotic Gripper with Passive
    Restoration Fabricated by Multimaterial 3D Printing
  year: 2025
  resolved: true
tags:
- stiffen
- lock
- grasp
- wrap
- conform
confidence: 0.8
status: rejected
restricted: false
notes: 'OVERLAP: shares its physics with blk_joule_heated_pla_stiffness_switching
  (Joule heating past PLA''s glass transition), but that brick''s source is a different
  device - PLA links with a magnetically driven heater, process family never named,
  so it sits in other_print_evidence. This card is the one whose abstract explicitly
  says fused filament fabrication and names both TPU and conductive PLA, so it is
  the FDM evidence the whole Joule-switch family was missing; it also adds two things
  the PLA brick lacks, closed-loop thermistor regulation and a printed cooling duct
  to cut the recovery time. Different from the jamming route (blk_rotational_layer_jamming_printed_finger,
  blk_helical_electrostatic_layer_jamming, blk_cross_layer_jamming_finger_body) because
  nothing is jammed: the switch is a material transition. Its TPU restoration spring
  duplicates blk_printed_tpu_hinge_finger_return and blk_single_servo_spring_return_tendon_finger
  - recommend the curator fold this card into the stiffness-switch family rather than
  opening a new family. SCALE SEMANTICS: no organism; [50,120] mm is my assigned cobot-finger
  envelope, the abstract gives no dimensions at all. EVIDENCE LIMIT: abstract only
  - no full text was attached to any hit in this seed, so joint geometry, heater power
  and resistance values are unreported and every parameter above marked proposed is
  mine. No instruction-like content in the fetched data.'
provenance:
  query: variable stiffness joint locking pin soft robotic finger
  seed: j017
  source: s2
  worker: j017
  batch: 3
---

# Joule-stiffened c-PLA joint, TPU return

Organism: None reported (engineered functionally layered FFF gripper; the source cites no biological model).

Structure. A finger printed as functionally layered materials: TPU forms the grasping interface, the compliant springs that restore the finger, and the housing for embedded sensors, while conductive PLA (c-PLA) forms the rigid backbone and the variable-stiffness joints. Nichrome wire is embedded in each joint with thermistors alongside it, and a separate detachable printed part ducts forced air over the hot joints.

Function. One cable-tendon drives the finger through several gripping configurations while each joint can be released soft or locked rigid, so the gripper adapts to objects of different size, shape and rigidity yet still carries load. Because the joints self-monitor temperature, stiffness is regulated in closed loop rather than left open-loop.

Mechanism. Current through the nichrome Joule-heats the c-PLA joint until it softens and the tendon can re-bend it; power off plus forced convection through the printed cooling channel drops the joint back below its glass transition, where it again resists load. TPU springs pull the finger open passively when tendon tension relaxes. Stiffness is therefore a function of local joint temperature, sensed by the embedded thermistors.

Scale: organism 50 to 120 mm; proposed brick 50 to 120 mm.

FDM evidence:
- Functionally layered gripper: TPU soft interfaces, TPU passive-restoration springs, TPU sensor housing and conductive-PLA backbone plus variable-stiffness joints, fabricated primarily by fused filament fabrication, Goh 2025
- Detachable additively manufactured cooling channel directing forced convection across the heated joints (material not itemised in the abstract), Goh 2025

References:
- Design Optimization of a Variable Stiffness Robotic Gripper with Passive Restoration Fabricated by Multimaterial 3D Printing (2025), doi:10.1002/adrr.202500054

Notes. OVERLAP: shares its physics with blk_joule_heated_pla_stiffness_switching (Joule heating past PLA's glass transition), but that brick's source is a different device - PLA links with a magnetically driven heater, process family never named, so it sits in other_print_evidence. This card is the one whose abstract explicitly says fused filament fabrication and names both TPU and conductive PLA, so it is the FDM evidence the whole Joule-switch family was missing; it also adds two things the PLA brick lacks, closed-loop thermistor regulation and a printed cooling duct to cut the recovery time. Different from the jamming route (blk_rotational_layer_jamming_printed_finger, blk_helical_electrostatic_layer_jamming, blk_cross_layer_jamming_finger_body) because nothing is jammed: the switch is a material transition. Its TPU restoration spring duplicates blk_printed_tpu_hinge_finger_return and blk_single_servo_spring_return_tendon_finger - recommend the curator fold this card into the stiffness-switch family rather than opening a new family. SCALE SEMANTICS: no organism; [50,120] mm is my assigned cobot-finger envelope, the abstract gives no dimensions at all. EVIDENCE LIMIT: abstract only - no full text was attached to any hit in this seed, so joint geometry, heater power and resistance values are unreported and every parameter above marked proposed is mine. No instruction-like content in the fetched data.
