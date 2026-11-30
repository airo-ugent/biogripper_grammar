---
id: blk_tensegrity_spine_selectable_ball_joint
name: Tensegrity spine selectable ball-joint modes
organism: Vertebrata (amphibians, reptiles, birds and mammals; spinal stiffness set
  by the source's own framing of natural spines)
structure: A chain of rigid vertebral elements held in compression against a continuous
  tension network. Between selected pairs of elements sits a ball-and-socket constraint
  that an active mechanism can insert into or withdraw from the joint.
function: Lets the animal raise spinal stiffness to carry load or brace, or drop it
  to bend freely, in a graded and task-appropriate way. In the robot it gives a continuous
  manipulator three selectable states instead of one fixed compliance.
mechanism: Engaging the ball joint removes a rotational degree of freedom at that
  segment, so bending is redistributed along the whole tension chain and the spine
  reads as globally stiff. Withdrawing the constraint leaves only the tensegrity integrity
  constraints and the segment bends freely. Because the constraint can be placed and
  oriented differently along the chain, the stiff state can be made to resist bending
  in one plane only (directional stiff mode) rather than in all planes (global stiff
  mode).
bio_scale_mm:
- 20.0
- 200.0
print_scale_mm:
- 50.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: stiffness modes
  min: 3
  max: 3
  unit: modes
  note: soft, globally stiff, directionally stiff, all reported in the abstract
- name: constraint states per joint
  min: 2
  max: 2
  unit: states
  note: ball-joint constraint engaged / disengaged
- name: vertebral elements in chain
  min: null
  max: null
  unit: elements
  note: not given in the abstract
- name: ball-joint diameter
  min: null
  max: null
  unit: mm
  note: not given; my print scale assumes a 5-15 mm socket on a 15-30 mm element
- name: bending stiffness ratio soft to stiff
  min: null
  max: null
  unit: x
  note: abstract promises mode transition but reports no ratio
references:
- doi: 10.1088/1361-665x/ab87e0
  arxiv: null
  title: Variable-stiffness tensegrity spine
  year: 2020
  resolved: true
tags:
- stiffen
- conform
- reach
confidence: 0.5
status: verified
restricted: false
notes: 'OUTSIDE THIS SEED''S CLASS (printed TPU bristles/hooks/scrapers): this is
  the batch class ''stiffness switching by tendon or servo''. Overlaps existing blk_beaded_string
  (jamming), blk_directional_stiffness_flexure_module, blk_suspended_tubercle_tensegrity_wrist,
  blk_three_row_carpal_tensegrity_wrist, blk_pretensioned_tension_only_spine_chain,
  blk_gear_shifted_stepped_stiffness_spring and the intervertebral/vertebra lock family.
  What is new is a DISCRETE constraint that is inserted and withdrawn, which changes
  the DIRECTION of the stiff state, not merely its magnitude - a soft/global-stiff/directional-stiff
  mode switch rather than a continuous tension dial. Doubts: abstract only (no full
  text in this batch); it states nothing about manufacturing, material or dimensions,
  so both scale ranges are my own estimates (bio = one to a few vertebral motion segments,
  engineering scale; print = a 2-3 element TPU segment with a 10 mm selectable socket)
  and neither fdm nor other print evidence can be claimed. Confidence is low for that
  reason; a follow-up on the full text is needed before promotion.'
provenance:
  query: spine gripper 3D printed
  seed: p018
  source: openalex
  worker: p018
  batch: 3
---

# Tensegrity spine selectable ball-joint modes

Organism: Vertebrata (amphibians, reptiles, birds and mammals; spinal stiffness set by the source's own framing of natural spines).

Structure. A chain of rigid vertebral elements held in compression against a continuous tension network. Between selected pairs of elements sits a ball-and-socket constraint that an active mechanism can insert into or withdraw from the joint.

Function. Lets the animal raise spinal stiffness to carry load or brace, or drop it to bend freely, in a graded and task-appropriate way. In the robot it gives a continuous manipulator three selectable states instead of one fixed compliance.

Mechanism. Engaging the ball joint removes a rotational degree of freedom at that segment, so bending is redistributed along the whole tension chain and the spine reads as globally stiff. Withdrawing the constraint leaves only the tensegrity integrity constraints and the segment bends freely. Because the constraint can be placed and oriented differently along the chain, the stiff state can be made to resist bending in one plane only (directional stiff mode) rather than in all planes (global stiff mode).

Scale: organism 20 to 200 mm; proposed brick 50 to 150 mm.

References:
- Variable-stiffness tensegrity spine (2020), doi:10.1088/1361-665x/ab87e0

Notes. OUTSIDE THIS SEED'S CLASS (printed TPU bristles/hooks/scrapers): this is the batch class 'stiffness switching by tendon or servo'. Overlaps existing blk_beaded_string (jamming), blk_directional_stiffness_flexure_module, blk_suspended_tubercle_tensegrity_wrist, blk_three_row_carpal_tensegrity_wrist, blk_pretensioned_tension_only_spine_chain, blk_gear_shifted_stepped_stiffness_spring and the intervertebral/vertebra lock family. What is new is a DISCRETE constraint that is inserted and withdrawn, which changes the DIRECTION of the stiff state, not merely its magnitude - a soft/global-stiff/directional-stiff mode switch rather than a continuous tension dial. Doubts: abstract only (no full text in this batch); it states nothing about manufacturing, material or dimensions, so both scale ranges are my own estimates (bio = one to a few vertebral motion segments, engineering scale; print = a 2-3 element TPU segment with a 10 mm selectable socket) and neither fdm nor other print evidence can be claimed. Confidence is low for that reason; a follow-up on the full text is needed before promotion.
