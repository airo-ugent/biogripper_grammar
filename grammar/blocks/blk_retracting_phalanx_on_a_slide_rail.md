---
id: blk_retracting_phalanx_on_a_slide_rail
name: Retracting phalanx on a slide rail
organism: Homo sapiens (finger whose contact surface shifts as it moves)
structure: A three-finger gripper in which each phalanx is a slider riding a linear
  slide rail rather than a fixed pivot, so the segment can withdraw along the finger
  axis; the finger geometry is reconfigurable by moving its pivot anchors.
function: A real finger flattens and moves its contact patch as it curls, which is
  what lets it go from pinching a thin object to wrapping around a bulky one without
  changing tool.
mechanism: One motor drives the base linkage; because the phalanx is mounted on a
  slide rail, closing the finger also retracts that segment, which shifts where the
  finger contacts the object and lets it envelope large volumes. Adjusting each finger's
  configuration and gesture selects among five grasp modes, and the paper states the
  gripper can reconfigure while grasping with the same single motor. Contact from
  the object supplies the force that moves the slide, so the mode change is a property
  of the linkage rather than of extra actuators.
bio_scale_mm:
- 40.0
- 100.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: fingers
  min: 3
  max: 3
  unit: count
  note: from the abstract
- name: actuators
  min: 1
  max: 1
  unit: count
  note: grasping and reconfiguring simultaneously
- name: grasp modes
  min: 5
  max: 5
  unit: count
  note: selected by finger configuration and gesture
- name: phalanx retraction travel
  min: null
  max: null
  unit: mm
  note: not reported in the abstract; needs full text
- name: slide-rail length
  min: null
  max: null
  unit: mm
  note: not reported
- name: object classes exercised
  min: 3
  max: 3
  unit: count
  note: slender, thin and large-volume objects
references:
- doi: null
  arxiv: '2403.12502'
  title: Under-actuated Robotic Gripper with Multiple Grasping Modes Inspired by Human
    Finger
  year: 2024
  resolved: true
tags:
- grasp
- wrap
- conform
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'No overlap with an existing brick at this scale: blk_actively_retractable_setae_friction_gate
  retracts setae, and blk_follow_the_leader_telescoping_gap_entry and blk_kresling_contract_twist_telescoping
  telescope a probe, not a finger segment. The value here is a variable-length phalanx
  from one motor, useful for reaching into a gap and then wrapping. This hit has no
  text_file, so the card rests on the abstract alone: no dimensions, no print method,
  no joint counts, hence the null parameters. I propose the prismatic slide as a printed
  PETG rail-and-block brick with TPU wipers, and flag that printed slides jam with
  debris, which matters for a cleaning gripper. Doubt to resolve in a full-text follow-up:
  whether the five modes are truly reachable without sensing, and what the slider
  preloads against.'
provenance:
  query: linkage-driven finger
  seed: k001
  source: arxiv
  worker: k001
  batch: 2
---

# Retracting phalanx on a slide rail

Organism: Homo sapiens (finger whose contact surface shifts as it moves).

Structure. A three-finger gripper in which each phalanx is a slider riding a linear slide rail rather than a fixed pivot, so the segment can withdraw along the finger axis; the finger geometry is reconfigurable by moving its pivot anchors.

Function. A real finger flattens and moves its contact patch as it curls, which is what lets it go from pinching a thin object to wrapping around a bulky one without changing tool.

Mechanism. One motor drives the base linkage; because the phalanx is mounted on a slide rail, closing the finger also retracts that segment, which shifts where the finger contacts the object and lets it envelope large volumes. Adjusting each finger's configuration and gesture selects among five grasp modes, and the paper states the gripper can reconfigure while grasping with the same single motor. Contact from the object supplies the force that moves the slide, so the mode change is a property of the linkage rather than of extra actuators.

Scale: organism 40 to 100 mm; proposed brick 40 to 90 mm.

References:
- Under-actuated Robotic Gripper with Multiple Grasping Modes Inspired by Human Finger (2024), arXiv:2403.12502

Notes. No overlap with an existing brick at this scale: blk_actively_retractable_setae_friction_gate retracts setae, and blk_follow_the_leader_telescoping_gap_entry and blk_kresling_contract_twist_telescoping telescope a probe, not a finger segment. The value here is a variable-length phalanx from one motor, useful for reaching into a gap and then wrapping. This hit has no text_file, so the card rests on the abstract alone: no dimensions, no print method, no joint counts, hence the null parameters. I propose the prismatic slide as a printed PETG rail-and-block brick with TPU wipers, and flag that printed slides jam with debris, which matters for a cleaning gripper. Doubt to resolve in a full-text follow-up: whether the five modes are truly reachable without sensing, and what the slider preloads against.
