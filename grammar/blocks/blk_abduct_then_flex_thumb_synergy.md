---
id: blk_abduct_then_flex_thumb_synergy
name: Abduct-then-flex thumb synergy
organism: Homo sapiens (thumb carpometacarpal saddle joint and its opposing muscle
  synergy)
structure: A powered thumb on a monolithic printed hand, hinged by the same membrane-enclosed
  flexures as the fingers, whose base can swing out of the palm plane in abduction
  or opposition before its own hinge flexes, driven from the shared cable system rather
  than one actuator per motion.
function: Sets the thumb to the right pose for each grasp primitive so one hand covers
  pinch, tripod and power grasps, with the fingers still individually articulable
  so the thumb can be placed independently of the wrap.
mechanism: 'The source sequences the grasp by pose: in pinch the thumb moves to abduction
  first and the index then meets it, in tripod the thumb is opposed first and index
  plus middle close onto it. The thumb is described as synergy-based and powered,
  so the two phases come out of the cable routing and coupling rather than a dedicated
  axis each, and the enclosing membrane gives the thumb its own elastic return. The
  coupling geometry sits beyond the available extract, so a template has to re-derive
  it from the observed phase order.'
bio_scale_mm:
- 97.0
- 115.0
print_scale_mm:
- 60.0
- 100.0
fdm_evidence:
- Monolithic TPU90 Shore 90A printed hand including the powered-thumb flexure joints,
  FDM on a FlashForge Guider II, Mohammadi 2020
other_print_evidence:
- ABS printed hand modules actuated by shape-memory-alloy artificial muscles, process
  stated only as rapid prototyping, Wu 2016
actuation:
- tendon
- passive
- other
parameters:
- name: thumb-reachable object width
  min: 55
  max: 81
  unit: mm
  note: widths a printed monolithic TPU hand actually grasped (Deng and Tadesse 2020);
    bounds how far the thumb must abduct to meet the fingers
- name: palm plus thumb span
  min: 97
  max: 115
  unit: mm
  note: from the reported average male hand breadth 106 plus or minus 9 mm used as
    the design ceiling
- name: grasp types served by the thumb
  min: 3
  max: 3
  unit: count
  note: pinch, tripod and power, the three primitives that span the daily-living benchmark
- name: motion phase order
  min: null
  max: null
  unit: sequence
  note: abduction or opposition first, flexion second; the routing that produces it
    is beyond the extract
- name: power grip force
  min: 21.5
  max: 21.5
  unit: N
  note: measured with the thumb in the wrap; requirement targets quoted in the same
    paper are 45 N and 68 N
- name: whole-hand flexion time
  min: 1.3
  max: 1.3
  unit: s
  note: achieved; the requirement band cited by the same paper is 0.8 to 1.5 s
references:
- doi: 10.1371/journal.pone.0232766
  arxiv: null
  title: A practical 3D-printed soft robotic prosthetic hand with multi-articulating
    capabilities
  year: 2020
  resolved: true
- doi: 10.3390/robotics5010001
  arxiv: null
  title: 'HBS-1: A Modular Child-Size 3D Printed Humanoid'
  year: 2016
  resolved: true
- doi: 10.3390/act10010006
  arxiv: null
  title: A Soft 3D-Printed Robotic Hand Actuated by Coiled SMA
  year: 2020
  resolved: true
tags:
- grasp
- capture
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: the anatomy duplicates blk_thumb_saddle_cmc_opposition_joint and
  blk_saddle_thumb_with_cable_crossed, and the single-drive multi-motion thumb duplicates
  blk_coaxial_direct_driven_thumb_cmc, which is already the sole source of the dxl_wrist
  brick, plus the finger_root brick. New content: printed evidence of a powered thumb
  that comes off the FDM machine in the same TPU90 part as its own flexure joints,
  and a hard-coded two-phase order, abduct or oppose then close, read off the paper
  own grasp table, which is the sequencing a single-servo thumb linkage must reproduce.
  The aperture number is borrowed from Deng and Tadesse 2020 rather than measured
  on this hand and is offered only as the object envelope the pinch has to cover.
  Weakness: the synergy coupling itself is not in the 20000-character extract, so
  confidence stays at 0.7 and a builder should go back to the open STL library before
  copying geometry. Wu 2016 contributes only the ABS-and-SMA printed-hand evidence
  line, since the part I could read covers its design philosophy, not hand dimensions.
  No embedded instructions in the fetched text.'
provenance:
  query: Dynamixel wrist joint 3D printed end effector
  seed: v047
  source: openalex
  worker: v047
  batch: 2
---

# Abduct-then-flex thumb synergy

Organism: Homo sapiens (thumb carpometacarpal saddle joint and its opposing muscle synergy).

Structure. A powered thumb on a monolithic printed hand, hinged by the same membrane-enclosed flexures as the fingers, whose base can swing out of the palm plane in abduction or opposition before its own hinge flexes, driven from the shared cable system rather than one actuator per motion.

Function. Sets the thumb to the right pose for each grasp primitive so one hand covers pinch, tripod and power grasps, with the fingers still individually articulable so the thumb can be placed independently of the wrap.

Mechanism. The source sequences the grasp by pose: in pinch the thumb moves to abduction first and the index then meets it, in tripod the thumb is opposed first and index plus middle close onto it. The thumb is described as synergy-based and powered, so the two phases come out of the cable routing and coupling rather than a dedicated axis each, and the enclosing membrane gives the thumb its own elastic return. The coupling geometry sits beyond the available extract, so a template has to re-derive it from the observed phase order.

Scale: organism 97 to 115 mm; proposed brick 60 to 100 mm.

FDM evidence:
- Monolithic TPU90 Shore 90A printed hand including the powered-thumb flexure joints, FDM on a FlashForge Guider II, Mohammadi 2020

Other print evidence (not FDM):
- ABS printed hand modules actuated by shape-memory-alloy artificial muscles, process stated only as rapid prototyping, Wu 2016

References:
- A practical 3D-printed soft robotic prosthetic hand with multi-articulating capabilities (2020), doi:10.1371/journal.pone.0232766
- HBS-1: A Modular Child-Size 3D Printed Humanoid (2016), doi:10.3390/robotics5010001
- A Soft 3D-Printed Robotic Hand Actuated by Coiled SMA (2020), doi:10.3390/act10010006

Notes. Overlap: the anatomy duplicates blk_thumb_saddle_cmc_opposition_joint and blk_saddle_thumb_with_cable_crossed, and the single-drive multi-motion thumb duplicates blk_coaxial_direct_driven_thumb_cmc, which is already the sole source of the dxl_wrist brick, plus the finger_root brick. New content: printed evidence of a powered thumb that comes off the FDM machine in the same TPU90 part as its own flexure joints, and a hard-coded two-phase order, abduct or oppose then close, read off the paper own grasp table, which is the sequencing a single-servo thumb linkage must reproduce. The aperture number is borrowed from Deng and Tadesse 2020 rather than measured on this hand and is offered only as the object envelope the pinch has to cover. Weakness: the synergy coupling itself is not in the 20000-character extract, so confidence stays at 0.7 and a builder should go back to the open STL library before copying geometry. Wu 2016 contributes only the ABS-and-SMA printed-hand evidence line, since the part I could read covers its design philosophy, not hand dimensions. No embedded instructions in the fetched text.
