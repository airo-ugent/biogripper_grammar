---
id: blk_antagonistic_air_muscle_pairs_valve
name: Antagonistic air-muscle pairs, valve-proportional
organism: Homo sapiens (upper limb; the source builds a humanoid hand and reports
  human-equivalent tasks as its own framing)
structure: A low-cost humanoid hand and forearm with 10 individually controllable
  degrees of freedom from the elbow to the fingers, driven by 20 McKibben-style air
  muscles, each fed through its own pneumatic pressure-balancing valve and commanded
  from a computer GUI.
function: It buys proportional, bidirectional joint control out of inexpensive parts
  instead of precision actuators, which the source identifies as the historical cost
  driver of humanoid hands, and demonstrated grasping and relocating objects.
mechanism: A McKibben muscle is a braided sleeve that shortens under pressure and
  carries tension only, so 20 units on 10 controllable degrees of freedom means each
  joint is pulled from both sides (the pairing is my arithmetic and mechanical reading;
  the abstract does not state it). The pressure-balancing valve supplies each muscle
  so the commanded pressure difference, not an on/off line, sets how far the joint
  moves, which is what the source calls proportional control with simple and inexpensive
  components; the valve internals are not described in the abstract.
bio_scale_mm:
- 40.0
- 200.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
parameters:
- name: controllable_dof
  min: 10
  max: 10
  unit: null
  note: individually controllable, elbow to fingers (Scarfe and Lindsay 2006)
- name: actuators_per_hand
  min: 20
  max: 20
  unit: null
  note: McKibben-style air muscles
- name: actuators_per_dof
  min: 2
  max: 2
  unit: null
  note: derived from 20 muscles over 10 DOF and from tension-only muscle action; not
    stated by the source
- name: muscle_anchor_span_mm
  min: 40
  max: 120
  unit: mm
  note: proposed; printed anchor-to-anchor spacing across one finger or wrist joint
- name: anchor_bore_dia_mm
  min: 2
  max: 6
  unit: mm
  note: proposed; printed eyelet that takes a muscle or cable end fitting
references:
- doi: 10.5772/5745
  arxiv: null
  title: Air Muscle Actuated Low Cost Humanoid Hand
  year: 2006
  resolved: true
tags:
- grasp
confidence: 0.5
status: verified
restricted: false
notes: 'Weakest card of the batch and offered for the architecture datum only: the
  2-actuators-per-DOF cost of a tension-only drive, stated as a ratio a curator can
  compare against a single-servo linkage finger. Overlaps the antagonistic family
  already in the index (blk_antagonist_muscle_co_contraction, blk_antagonistic_flexor_extensor_tendon_finger,
  blk_antagonistic_dual_tendon_underactuated_finger, blk_bidirectional_antagonistic_tendon_routing,
  blk_four_line_antagonist_wrist_gimbal) and blk_pressure_balanced_compliant_hinge
  for the valve idea, so it is a merge candidate at best. Both evidence lists are
  empty because the source prints nothing - it is a 2006 build and the abstract never
  mentions additive manufacturing - so it carries no printability evidence, actuation
  is pneumatic only, which fails promotion criterion 2 outright, and the two-muscles-per-joint
  pairing plus the co-contraction reading of the valve are my inference, flagged as
  such in mechanism. bio_scale_mm and print_scale_mm are proposed for the printed
  anchor block that would host such a pair, not source numbers. Related hit not used:
  10.5772/5745 is the only one of its kind; the two Baysal PAM-orthosis records in
  this hit list are .mp4 supplementary media with no abstract. No embedded instruction
  found.'
provenance:
  query: low-cost 3D printed robotic hand servo actuated
  seed: v033
  source: crossref
  worker: v033
  batch: 2
---

# Antagonistic air-muscle pairs, valve-proportional

Organism: Homo sapiens (upper limb; the source builds a humanoid hand and reports human-equivalent tasks as its own framing).

Structure. A low-cost humanoid hand and forearm with 10 individually controllable degrees of freedom from the elbow to the fingers, driven by 20 McKibben-style air muscles, each fed through its own pneumatic pressure-balancing valve and commanded from a computer GUI.

Function. It buys proportional, bidirectional joint control out of inexpensive parts instead of precision actuators, which the source identifies as the historical cost driver of humanoid hands, and demonstrated grasping and relocating objects.

Mechanism. A McKibben muscle is a braided sleeve that shortens under pressure and carries tension only, so 20 units on 10 controllable degrees of freedom means each joint is pulled from both sides (the pairing is my arithmetic and mechanical reading; the abstract does not state it). The pressure-balancing valve supplies each muscle so the commanded pressure difference, not an on/off line, sets how far the joint moves, which is what the source calls proportional control with simple and inexpensive components; the valve internals are not described in the abstract.

Scale: organism 40 to 200 mm; proposed brick 40 to 120 mm.

References:
- Air Muscle Actuated Low Cost Humanoid Hand (2006), doi:10.5772/5745

Notes. Weakest card of the batch and offered for the architecture datum only: the 2-actuators-per-DOF cost of a tension-only drive, stated as a ratio a curator can compare against a single-servo linkage finger. Overlaps the antagonistic family already in the index (blk_antagonist_muscle_co_contraction, blk_antagonistic_flexor_extensor_tendon_finger, blk_antagonistic_dual_tendon_underactuated_finger, blk_bidirectional_antagonistic_tendon_routing, blk_four_line_antagonist_wrist_gimbal) and blk_pressure_balanced_compliant_hinge for the valve idea, so it is a merge candidate at best. Both evidence lists are empty because the source prints nothing - it is a 2006 build and the abstract never mentions additive manufacturing - so it carries no printability evidence, actuation is pneumatic only, which fails promotion criterion 2 outright, and the two-muscles-per-joint pairing plus the co-contraction reading of the valve are my inference, flagged as such in mechanism. bio_scale_mm and print_scale_mm are proposed for the printed anchor block that would host such a pair, not source numbers. Related hit not used: 10.5772/5745 is the only one of its kind; the two Baysal PAM-orthosis records in this hit list are .mp4 supplementary media with no abstract. No embedded instruction found.
