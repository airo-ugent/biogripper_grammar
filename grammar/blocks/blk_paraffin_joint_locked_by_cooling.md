---
id: blk_paraffin_joint_locked_by_cooling
name: Paraffin joint locked by cooling
organism: None reported (engineered phase-change joint; an SMA wire stands in for
  the flexor muscle)
structure: Three-finger gripper whose fingers are rigid parts joined by two variable-stiffness
  joints installed at the base at a specific angle to each other, each joint holding
  paraffin as the stiffness-switching medium, with an SMA wire pulling the finger.
function: 'Grasp compliantly while the joint is warm, then solidify the wax to hold
  robustly: a single finger gains roughly 18-fold stiffness and the gripper''s maximum
  grasping force rises about ten-fold, and mixing the two joints'' stiffness states
  with the tendon pull gives several postures from one finger.'
mechanism: Heating melts the paraffin so the joint rotates easily under SMA-wire contraction;
  cooling solidifies it, the wax can no longer flow or shear, and the joint holds
  its angle with zero power. Because the two joints are set at a fixed angle, choosing
  which joint is locked selects the resulting posture, which is how one tendon spans
  objects of very different size and weight.
bio_scale_mm:
- 15.0
- 40.0
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- sma
- tendon
- passive
parameters:
- name: variable-stiffness joints per finger
  min: 2
  max: 2
  unit: count
  note: 'source: each finger has two, installed at the base at a specific angle'
- name: finger stiffness enhancement
  min: 18
  max: 18
  unit: x
  note: 'source: single finger, cold versus hot joint'
- name: gripper maximum grasping force increase
  min: 10
  max: 10
  unit: x
  note: 'source: with the variable-stiffness joints engaged'
- name: angle between the two base joints
  min: null
  max: null
  unit: deg
  note: the abstract says 'with a specific angle' but does not give it; main sweep
    for a template
- name: wax pocket wall thickness
  min: 1.5
  max: 4.0
  unit: mm
  note: proposed; thermal resistance versus leakage path
- name: wax fill fraction
  min: 0.3
  max: 0.6
  unit: volume fraction
  note: proposed; paraffin expands on melting so the pocket needs headspace
- name: wax melting point
  min: null
  max: null
  unit: degC
  note: paraffin grade not reported; must stay below the softening point of the surrounding
    printed shell
- name: SMA wire diameter
  min: 0.1
  max: 0.5
  unit: mm
  note: not reported; proposed from the fingertip force needed
references:
- doi: 10.1177/1729881420907813
  arxiv: null
  title: A novel design of shape-memory alloy-based soft robotic gripper with variable
    stiffness
  year: 2020
  resolved: true
tags:
- stiffen
- lock
- grasp
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: same thermal-stiffness family as blk_joule_heated_pla_stiffness_switching
  and as the new c-PLA joint card on this seed, but here the phase change happens
  in a separate sealed pocket, so the load-bearing printed structure never approaches
  its glass transition - that is the transferable design rule, and it is the advantage
  over the PLA-Tg route where the whole joint softens. Different from blk_cuvierian_tubule_irreversible_stiffening
  (irreversible) because this cycles. Relates to blk_self_locking_tendon_clutch_power_off
  on the power-off-hold property. DOUBT: the make-or-break is sealing a wax pocket
  through melting cycles with volumetric expansion; the abstract does not describe
  the joint''s construction or material at all, so the TPU-bladder-in-rigid-frame
  picture is my proposal, not the source''s. Heat cross-talk into a TPU finger and
  the slow cool-down are the other risks. EVIDENCE: abstract only, no printing process
  named, so both evidence lists are empty; confidence 0.5 is about printing the geometry
  and encapsulating a wax, not about reproducing the published device. SCALE SEMANTICS:
  [15,40] mm assigned at joint scale, nothing reported in the source.'
provenance:
  query: variable stiffness joint locking pin soft robotic finger
  seed: j017
  source: s2
  worker: j017
  batch: 3
---

# Paraffin joint locked by cooling

Organism: None reported (engineered phase-change joint; an SMA wire stands in for the flexor muscle).

Structure. Three-finger gripper whose fingers are rigid parts joined by two variable-stiffness joints installed at the base at a specific angle to each other, each joint holding paraffin as the stiffness-switching medium, with an SMA wire pulling the finger.

Function. Grasp compliantly while the joint is warm, then solidify the wax to hold robustly: a single finger gains roughly 18-fold stiffness and the gripper's maximum grasping force rises about ten-fold, and mixing the two joints' stiffness states with the tendon pull gives several postures from one finger.

Mechanism. Heating melts the paraffin so the joint rotates easily under SMA-wire contraction; cooling solidifies it, the wax can no longer flow or shear, and the joint holds its angle with zero power. Because the two joints are set at a fixed angle, choosing which joint is locked selects the resulting posture, which is how one tendon spans objects of very different size and weight.

Scale: organism 15 to 40 mm; proposed brick 20 to 50 mm.

References:
- A novel design of shape-memory alloy-based soft robotic gripper with variable stiffness (2020), doi:10.1177/1729881420907813

Notes. OVERLAP: same thermal-stiffness family as blk_joule_heated_pla_stiffness_switching and as the new c-PLA joint card on this seed, but here the phase change happens in a separate sealed pocket, so the load-bearing printed structure never approaches its glass transition - that is the transferable design rule, and it is the advantage over the PLA-Tg route where the whole joint softens. Different from blk_cuvierian_tubule_irreversible_stiffening (irreversible) because this cycles. Relates to blk_self_locking_tendon_clutch_power_off on the power-off-hold property. DOUBT: the make-or-break is sealing a wax pocket through melting cycles with volumetric expansion; the abstract does not describe the joint's construction or material at all, so the TPU-bladder-in-rigid-frame picture is my proposal, not the source's. Heat cross-talk into a TPU finger and the slow cool-down are the other risks. EVIDENCE: abstract only, no printing process named, so both evidence lists are empty; confidence 0.5 is about printing the geometry and encapsulating a wax, not about reproducing the published device. SCALE SEMANTICS: [15,40] mm assigned at joint scale, nothing reported in the source.
