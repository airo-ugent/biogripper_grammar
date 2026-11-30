---
id: blk_mantis_shrimp_spring_latch_bistable_claw
name: Mantis shrimp spring-latch bistable claw
organism: 'zebra mantis shrimp (Stomatopoda; the source names only ''zebra mantis
  shrimp''), raptorial appendage - robot version: BMA bistable multimode adaptive
  gripper'
structure: A bistable multimode actuator whose elastic element is held pre-deflected
  by a latch and drives underactuated fingers carrying modular swap-in fingertips.
  No anatomical detail of the appendage is given.
function: In the animal an elastic element is loaded slowly and released abruptly
  to power a very fast strike. In the gripper it yields three selectable modes, fully
  active, active bistable and passive bistable, so one hand can meter motion or dump
  stored energy into a fast adaptive grasp and hold it without power.
mechanism: The latch holds the bistable element near the top of its energy barrier;
  when the trigger passes the limit point the element snaps through and the fingers
  close, so speed follows the release rather than motor bandwidth. Transition needs
  as little as 0.412 mJ and open-to-close takes as short as 0.116 s, with a maximum
  gripping force of 68.4 N at a 120 mm gripping distance. Underactuation plus a latched
  closed state makes the grip conform and then hold passively while the trigger force
  stays adjustable.
bio_scale_mm:
- 120.0
- 120.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: switch_time_ms
  min: 116
  max: 116
  unit: ms
  note: fastest reported open-to-close transition
- name: transition_energy_mJ
  min: 0.412
  max: 0.412
  unit: mJ
  note: minimum energy of the bistable state transition
- name: gripping_force_N
  min: 10
  max: 68.4
  unit: N
  note: 68.4 N is the reported maximum at 120 mm; lower bound proposed for a smaller
    brick
- name: gripping_distance_mm
  min: 20
  max: 120
  unit: mm
  note: only the 120 mm case is reported
- name: grasping_modes
  min: 3
  max: 3
  unit: modes
  note: fully active, active bistable, passive bistable
- name: fingertip_module_length_mm
  min: 15
  max: 40
  unit: mm
  note: modular fingertips stated but not dimensioned; range proposed to match library
    tip bricks
- name: trigger_force_N
  min: null
  max: null
  unit: N
  note: abstract says triggering force is actively adjustable but gives no value -
    the number to measure on a print
references:
- doi: 10.1109/tmech.2025.3612897
  arxiv: null
  title: 'BMA Gripper: Bistable Multimode Adaptive Gripper Enabled by a Spring-Latch
    Mechanism'
  year: 2026
  resolved: true
tags:
- grasp
- lock
- capture
- wrap
confidence: 0.5
status: verified
restricted: false
notes: 'All values come from the abstract, the only text available: 0.412 mJ minimum
  transition energy, 0.116 s open-to-close, 68.4 N maximum gripping force at 120 mm,
  three grasping modes. Fabrication is never stated, so both evidence lists are empty
  and nothing here may be cited as FDM evidence. BIOLOGY FLAG: the source says only
  that it is inspired by the zebra mantis shrimp and names no body part; the latch-held
  elastic element of stomatopod raptorial appendages is my inference from the spring-latch
  wording, and a species mapping (possibly Lysiosquillina maculata, a spearer) is
  unverified, so only the order is asserted. bio_scale_mm [120,120] carries the robot''s
  gripping distance because no organism measurement exists; print_scale_mm [60,150]
  keeps a latched two-finger module within the 5-150 mm rule while covering the reported
  120 mm span. Risk: 68.4 N is almost certainly metal-spring energy, so a PETG/PLA
  snap element must reach a comparable barrier through thickness and pre-deflection,
  with knuckle delamination the failure mode. Overlap: restates no new version of
  the four excluded snap mechanisms; overlaps tip_bistable (flytrap snap) as a bistable
  snap gripper and is carded because it adds measured transition energy, time and
  gripping force that tip_bistable lacks; modular swap-in fingertips overlap finger_root,
  the underactuated chain overlaps flexure.'
provenance:
  query: tape spring bistable gripper
  seed: s008
  source: s2
  worker: s008
  batch: 4
---

# Mantis shrimp spring-latch bistable claw

Organism: zebra mantis shrimp (Stomatopoda; the source names only 'zebra mantis shrimp'), raptorial appendage - robot version: BMA bistable multimode adaptive gripper.

Structure. A bistable multimode actuator whose elastic element is held pre-deflected by a latch and drives underactuated fingers carrying modular swap-in fingertips. No anatomical detail of the appendage is given.

Function. In the animal an elastic element is loaded slowly and released abruptly to power a very fast strike. In the gripper it yields three selectable modes, fully active, active bistable and passive bistable, so one hand can meter motion or dump stored energy into a fast adaptive grasp and hold it without power.

Mechanism. The latch holds the bistable element near the top of its energy barrier; when the trigger passes the limit point the element snaps through and the fingers close, so speed follows the release rather than motor bandwidth. Transition needs as little as 0.412 mJ and open-to-close takes as short as 0.116 s, with a maximum gripping force of 68.4 N at a 120 mm gripping distance. Underactuation plus a latched closed state makes the grip conform and then hold passively while the trigger force stays adjustable.

Scale: organism 120 to 120 mm; proposed brick 60 to 150 mm.

References:
- BMA Gripper: Bistable Multimode Adaptive Gripper Enabled by a Spring-Latch Mechanism (2026), doi:10.1109/tmech.2025.3612897

Notes. All values come from the abstract, the only text available: 0.412 mJ minimum transition energy, 0.116 s open-to-close, 68.4 N maximum gripping force at 120 mm, three grasping modes. Fabrication is never stated, so both evidence lists are empty and nothing here may be cited as FDM evidence. BIOLOGY FLAG: the source says only that it is inspired by the zebra mantis shrimp and names no body part; the latch-held elastic element of stomatopod raptorial appendages is my inference from the spring-latch wording, and a species mapping (possibly Lysiosquillina maculata, a spearer) is unverified, so only the order is asserted. bio_scale_mm [120,120] carries the robot's gripping distance because no organism measurement exists; print_scale_mm [60,150] keeps a latched two-finger module within the 5-150 mm rule while covering the reported 120 mm span. Risk: 68.4 N is almost certainly metal-spring energy, so a PETG/PLA snap element must reach a comparable barrier through thickness and pre-deflection, with knuckle delamination the failure mode. Overlap: restates no new version of the four excluded snap mechanisms; overlaps tip_bistable (flytrap snap) as a bistable snap gripper and is carded because it adds measured transition energy, time and gripping force that tip_bistable lacks; modular swap-in fingertips overlap finger_root, the underactuated chain overlaps flexure.
