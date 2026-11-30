---
id: blk_gear_pair_phalanx_with_geometric
name: Gear-pair phalanx with geometric restraint
organism: Homo sapiens (human hand), via the Pisa/IIT SoftHand adaptive-synergy lineage
structure: A set of novel phalanges in which the joints between printed segments are
  realised by linkages, gear pairs and geometric restraint mechanisms (built-in hard
  stops), with tendon routing designed for a single-actuator hand, in a low-cost hand
  intended to be open-sourced and built on a home 3D-printer.
function: One actuator drives the whole tendon-driven hand, and the phalanges give
  it both soft compliance and a fixed adaptive synergy, so it grasps and lifts various
  target objects and adapts to hold complex geometric shapes; the authors state the
  phalanx design is transferable to most tendon-driven robotic hands.
mechanism: Tendon pull is transmitted to each interphalangeal joint through the gear
  pairs and linkages, while the geometric restraints act as hard joint limits that
  force a repeatable curling path, which is where the adaptive synergy comes from.
  Soft elements add the passive compliance that the rigid restraint chain does not,
  so durability and adaptivity are balanced by geometry instead of by control. Being
  mechanical, the joint limits and the synergy are set once, at print time.
bio_scale_mm:
- 40.0
- 90.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence:
- BPI/Pisa/IIT SoftHand whole hand and novel phalanges, 3D-printed and described as
  cheaply buildable on a home 3D-printer (material and process not named in the abstract),
  Li 2022
actuation:
- tendon
- servo
- passive
parameters:
- name: actuators for the whole hand
  min: 1
  max: 1
  unit: count
  note: single-actuator driven, per the abstract; not geometric but it is the design
    constraint the phalanx exists to serve
- name: phalange length
  min: 30
  max: 60
  unit: mm
  note: my brick range for a human-scale finger; the abstract reports no dimensions
- name: gear-pair ratio across an interphalangeal joint
  min: null
  max: null
  unit: ratio
  note: not in the abstract
- name: geometric restraint joint limit angle
  min: null
  max: null
  unit: deg
  note: the printed hard stop that fixes the synergy; not reported
references:
- doi: 10.1109/lra.2022.3187876
  arxiv: '2206.12655'
  title: 'BRL/Pisa/IIT SoftHand: A Low-cost, 3D-Printed, Underactuated, Tendon-Driven
    Hand with Soft and Adaptive Synergies'
  year: 2022
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: directly adjacent to blk_antagonistic_dual_tendon_underactuated (same
  Pisa/IIT SoftHand lineage and organism wording) and to blk_planetary_rolling_gear_polycentric_joint
  for gear-pair joints, and to blk_single_dof_four_bar_finger_linkage for the linkage
  joint; the genuinely new element is the printed geometric restraint as a way to
  encode a synergy at print time rather than in control. Kept because the class explicitly
  wants printed linkage phalanges, but it is an abstract-only card (no text_file was
  supplied for 2206.12655), so every number except the segment range is missing and
  the curator may prefer a full-text follow-up seed before promoting. ''3D-printed''
  and ''home 3D-printer'' are in the title/abstract but no filament, FDM, PLA or TPU
  claim appears, so the entry sits in other_print_evidence under the no-inference
  rule. bio_scale_mm [40,90] is a stand-in for a human finger, not a source measurement;
  print_scale_mm takes the same phalange-chain range.'
provenance:
  query: linkage underactuated hand
  seed: k003
  source: arxiv
  worker: k003
  batch: 2
---

# Gear-pair phalanx with geometric restraint

Organism: Homo sapiens (human hand), via the Pisa/IIT SoftHand adaptive-synergy lineage.

Structure. A set of novel phalanges in which the joints between printed segments are realised by linkages, gear pairs and geometric restraint mechanisms (built-in hard stops), with tendon routing designed for a single-actuator hand, in a low-cost hand intended to be open-sourced and built on a home 3D-printer.

Function. One actuator drives the whole tendon-driven hand, and the phalanges give it both soft compliance and a fixed adaptive synergy, so it grasps and lifts various target objects and adapts to hold complex geometric shapes; the authors state the phalanx design is transferable to most tendon-driven robotic hands.

Mechanism. Tendon pull is transmitted to each interphalangeal joint through the gear pairs and linkages, while the geometric restraints act as hard joint limits that force a repeatable curling path, which is where the adaptive synergy comes from. Soft elements add the passive compliance that the rigid restraint chain does not, so durability and adaptivity are balanced by geometry instead of by control. Being mechanical, the joint limits and the synergy are set once, at print time.

Scale: organism 40 to 90 mm; proposed brick 40 to 90 mm.

Other print evidence (not FDM):
- BPI/Pisa/IIT SoftHand whole hand and novel phalanges, 3D-printed and described as cheaply buildable on a home 3D-printer (material and process not named in the abstract), Li 2022

References:
- BRL/Pisa/IIT SoftHand: A Low-cost, 3D-Printed, Underactuated, Tendon-Driven Hand with Soft and Adaptive Synergies (2022), doi:10.1109/lra.2022.3187876

Notes. Overlap: directly adjacent to blk_antagonistic_dual_tendon_underactuated (same Pisa/IIT SoftHand lineage and organism wording) and to blk_planetary_rolling_gear_polycentric_joint for gear-pair joints, and to blk_single_dof_four_bar_finger_linkage for the linkage joint; the genuinely new element is the printed geometric restraint as a way to encode a synergy at print time rather than in control. Kept because the class explicitly wants printed linkage phalanges, but it is an abstract-only card (no text_file was supplied for 2206.12655), so every number except the segment range is missing and the curator may prefer a full-text follow-up seed before promoting. '3D-printed' and 'home 3D-printer' are in the title/abstract but no filament, FDM, PLA or TPU claim appears, so the entry sits in other_print_evidence under the no-inference rule. bio_scale_mm [40,90] is a stand-in for a human finger, not a source measurement; print_scale_mm takes the same phalange-chain range.
