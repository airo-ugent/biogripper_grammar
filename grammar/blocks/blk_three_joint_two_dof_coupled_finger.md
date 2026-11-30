---
id: blk_three_joint_two_dof_coupled_finger
name: Three-joint two-DOF coupled finger
organism: Homo sapiens (human finger as the anthropomorphic template only; the mechanism
  itself is an engineered linkage)
structure: An underactuated prosthetic finger with three joints driven through only
  two degrees of freedom by a single coupled-adaptive linkage mechanism, aiming at
  a simpler structure than prior anthropomorphic fingers. I saw only the abstract,
  so no link lengths, joint layout, material or build were available.
function: In free space the finger closes as one coupled unit, giving a repeatable
  anthropomorphic curl from a single input; when a phalanx is obstructed the coupling
  gives way and the joints adapt individually, so one actuator holds objects of differing
  shape and size that a fixed coupling would miss.
mechanism: The linkage splits one input into a coupled path that drives the joints
  in a fixed proportion while unloaded and an adaptive path that permits relative
  rotation once contact torque exceeds what the coupling holds, which is the same
  'rigid until stalled, then reconfigure' logic as the spring-and-stopper pair on
  the Hoecken card but spread over three joints. The evidence in the fetched abstract
  is simulation only, reporting effective and stable coupled movement plus adaptive
  grasp of differently shaped objects, with no force, dimension or build data.
bio_scale_mm:
- 70.0
- 110.0
print_scale_mm:
- 70.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- other
- passive
parameters:
- name: finger joints
  min: 3
  max: 3
  unit: count
  note: three-joint anthropomorphic chain
- name: degrees of freedom
  min: 2
  max: 2
  unit: count
  note: two DOF driven through one coupled-adaptive linkage
- name: actuator count
  min: null
  max: null
  unit: count
  note: abstract says underactuated but names no actuator or servo
- name: coupling link ratios
  min: null
  max: null
  unit: '-'
  note: not reported in the abstract
- name: printed material
  min: null
  max: null
  unit: '-'
  note: no build reported in the fetched text
references:
- doi: 10.1109/irce59430.2023.10255048
  arxiv: null
  title: Design and Motion Analysis of an Underactuated Finger Based on the Coupled
    and Self-Adaptive Linkage Mechanism
  year: 2023
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.4
status: verified
restricted: false
notes: 'WEAKEST CARD OF THE SEED - simulation only, no print, no dimensions; keep
  it as a pointer for a full-text follow-up rather than a promotable brick (it fails
  promotion criterion 1 on its own text). OVERLAP: essentially the same mechanism
  idea as the parked brick blk_single_servo_linkage_coupled_finger, and the coupling/adaptation
  split repeats blk_differential_two_joint_finger_drive and blk_four_bar_knuckle_with_tendon_phalanges;
  it adds only the 3-joint / 2-DOF count. The brief explicitly steers away from Homo
  sapiens hand mechanisms (batch 1 had 124 such cards), and the human finger here
  is only the anthropomorphic template the paper is imitating, so the organism field
  says so rather than dressing it up. SCALES: no organism measurement and no machine
  dimension reported, so bio_scale_mm mirrors a derived single-finger bracket of 70-110
  mm (a prosthetic three-joint finger), not a reported value.'
provenance:
  query: self-adaptive linkage finger parallel grasp servo
  seed: k009
  source: s2
  worker: k009
  batch: 2
---

# Three-joint two-DOF coupled finger

Organism: Homo sapiens (human finger as the anthropomorphic template only; the mechanism itself is an engineered linkage).

Structure. An underactuated prosthetic finger with three joints driven through only two degrees of freedom by a single coupled-adaptive linkage mechanism, aiming at a simpler structure than prior anthropomorphic fingers. I saw only the abstract, so no link lengths, joint layout, material or build were available.

Function. In free space the finger closes as one coupled unit, giving a repeatable anthropomorphic curl from a single input; when a phalanx is obstructed the coupling gives way and the joints adapt individually, so one actuator holds objects of differing shape and size that a fixed coupling would miss.

Mechanism. The linkage splits one input into a coupled path that drives the joints in a fixed proportion while unloaded and an adaptive path that permits relative rotation once contact torque exceeds what the coupling holds, which is the same 'rigid until stalled, then reconfigure' logic as the spring-and-stopper pair on the Hoecken card but spread over three joints. The evidence in the fetched abstract is simulation only, reporting effective and stable coupled movement plus adaptive grasp of differently shaped objects, with no force, dimension or build data.

Scale: organism 70 to 110 mm; proposed brick 70 to 110 mm.

References:
- Design and Motion Analysis of an Underactuated Finger Based on the Coupled and Self-Adaptive Linkage Mechanism (2023), doi:10.1109/irce59430.2023.10255048

Notes. WEAKEST CARD OF THE SEED - simulation only, no print, no dimensions; keep it as a pointer for a full-text follow-up rather than a promotable brick (it fails promotion criterion 1 on its own text). OVERLAP: essentially the same mechanism idea as the parked brick blk_single_servo_linkage_coupled_finger, and the coupling/adaptation split repeats blk_differential_two_joint_finger_drive and blk_four_bar_knuckle_with_tendon_phalanges; it adds only the 3-joint / 2-DOF count. The brief explicitly steers away from Homo sapiens hand mechanisms (batch 1 had 124 such cards), and the human finger here is only the anthropomorphic template the paper is imitating, so the organism field says so rather than dressing it up. SCALES: no organism measurement and no machine dimension reported, so bio_scale_mm mirrors a derived single-finger bracket of 70-110 mm (a prosthetic three-joint finger), not a reported value.
