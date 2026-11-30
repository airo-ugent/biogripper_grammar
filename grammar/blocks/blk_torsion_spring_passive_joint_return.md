---
id: blk_torsion_spring_passive_joint_return
name: Torsion-spring passive joint return
organism: Homo sapiens (finger extensor apparatus and joint-capsule elasticity, abstracted
  as per-joint torsion springs)
structure: Every digit joint carries its own pair of torsion springs on the hinge
  axle, preloaded so the unloaded finger rests slightly open (about 15 degrees from
  full extension), while a single tendon line does all of the flexion and passes over
  routing bushings at the joints.
function: It reopens the finger after release, gives a repeatable rest pose, and keeps
  the flexor tendon taut at all times so the line never goes slack and cannot buckle
  or jump its routing. This is what makes a one-motor finger work at all.
mechanism: 'Spring torque pushes each joint back toward its preload angle, so flexion
  is a force contest: part of every tendon pull is spent loading the springs instead
  of pressing on the object. Per-joint stiffness around 0.86 N-m/rad with a 15-degree
  preload fixes both the force lost to return and the shape the unloaded finger takes,
  and the joint ranges of motion (90 degrees MCP, 100 degrees PIP) are limited by
  the same springs'' working ends. Two read sources use it (arXiv 2509.12969, two
  springs per joint; arXiv 1811.02301, springs to keep the tendon taut); a third measured
  against it.'
bio_scale_mm:
- 20.0
- 50.0
print_scale_mm:
- 15.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: springs per joint
  min: 1
  max: 2
  unit: count
  note: two per joint in arXiv 2509.12969
- name: preload (initial) joint angle
  min: 5
  max: 15
  unit: deg
  note: 15 deg finger joint initial angle; thumb IP initial angle 10 deg, arXiv 2509.12969
    Table I
- name: joint range of motion
  min: 77
  max: 100
  unit: deg
  note: MCP 90 / PIP 100 / thumb IP 77, arXiv 2509.12969
- name: joint return stiffness
  min: 0.3
  max: 0.9
  unit: N-m/rad
  note: 0.86 in Table I; unit bracket empty in the extracted text, N-m/rad inferred
    from the label 'Finger Joint Stiffness'
- name: proximal phalanx length
  min: 49
  max: 60
  unit: mm
  note: 60 mm in arXiv 1811.02301 simulation; 3rd finger is 98.5 mm over two joints
    in arXiv 2509.12969
- name: distal phalanx length
  min: 40
  max: 50
  unit: mm
  note: 40 mm in arXiv 1811.02301
- name: finger closing time
  min: 1.3
  max: 1.5
  unit: s
  note: 1.3 s finger closing time (Table I) and 1.5 s to settle a 60 deg step (arXiv
    1811.02301); both are return-spring-loaded fingers
- name: phalanx mass
  min: 40
  max: 50
  unit: g
  note: m1 50 g, m2 40 g in arXiv 1811.02301; 28.6 g printed-scale finger in arXiv
    2509.12969
references:
- doi: null
  arxiv: '2509.12969'
  title: Underactuated Robotic Hand with Grasp State Estimation Using Tendon-Based
    Proprioception
  year: 2025
  resolved: true
- doi: null
  arxiv: '1811.02301'
  title: A Backstepping control strategy for constrained tendon driven robotic finger
  year: 2018
  resolved: true
- doi: null
  arxiv: '2406.12731'
  title: 'Tactile SoftHand-A: 3D-Printed, Tactile, Highly-underactuated, Anthropomorphic
    Robot Hand with an Antagonistic Tendon Mechanism'
  year: 2024
  resolved: true
- doi: null
  arxiv: '2006.03537'
  title: A Soft Humanoid Hand with In-Finger Visual Perception
  year: 2020
  resolved: true
tags:
- grasp
- wrap
confidence: 0.65
status: verified
restricted: false
notes: 'Intended as the missing source card for return_strip (biology ''extensor ligaments'',
  currently no source card); it repeats that brick''s mechanism but adds references
  and the numbers above. Read the counter-evidence before promoting: arXiv 2406.12731
  argues an ever-present passive restoring force ''reduces the reactivity, dexterity,
  and load bearing'' and removes the elastic elements in favour of an antagonistic
  motor, so return_strip should be justified for one-motor builds and force-loss budget,
  not as the default. No printed spring evidence: torsion springs in every read source
  are commercial components, and the printed substitute (a TPU or PETG hinge leaf
  at the axle) is untested here, which is the reason confidence is below the other
  cards; the durability number that a printed hinge would have to match is the 15
  000 closing cycles in arXiv 2006.03537. bio_scale_mm is a joint-plus-phalanx scale
  inferred from the two-joint 98.5 mm finger, not from an anatomy source.'
provenance:
  query: underactuated tendon finger
  seed: s006
  source: arxiv
  worker: s006
  batch: 1
---

# Torsion-spring passive joint return

Organism: Homo sapiens (finger extensor apparatus and joint-capsule elasticity, abstracted as per-joint torsion springs).

Structure. Every digit joint carries its own pair of torsion springs on the hinge axle, preloaded so the unloaded finger rests slightly open (about 15 degrees from full extension), while a single tendon line does all of the flexion and passes over routing bushings at the joints.

Function. It reopens the finger after release, gives a repeatable rest pose, and keeps the flexor tendon taut at all times so the line never goes slack and cannot buckle or jump its routing. This is what makes a one-motor finger work at all.

Mechanism. Spring torque pushes each joint back toward its preload angle, so flexion is a force contest: part of every tendon pull is spent loading the springs instead of pressing on the object. Per-joint stiffness around 0.86 N-m/rad with a 15-degree preload fixes both the force lost to return and the shape the unloaded finger takes, and the joint ranges of motion (90 degrees MCP, 100 degrees PIP) are limited by the same springs' working ends. Two read sources use it (arXiv 2509.12969, two springs per joint; arXiv 1811.02301, springs to keep the tendon taut); a third measured against it.

Scale: organism 20 to 50 mm; proposed brick 15 to 30 mm.

References:
- Underactuated Robotic Hand with Grasp State Estimation Using Tendon-Based Proprioception (2025), arXiv:2509.12969
- A Backstepping control strategy for constrained tendon driven robotic finger (2018), arXiv:1811.02301
- Tactile SoftHand-A: 3D-Printed, Tactile, Highly-underactuated, Anthropomorphic Robot Hand with an Antagonistic Tendon Mechanism (2024), arXiv:2406.12731
- A Soft Humanoid Hand with In-Finger Visual Perception (2020), arXiv:2006.03537

Notes. Intended as the missing source card for return_strip (biology 'extensor ligaments', currently no source card); it repeats that brick's mechanism but adds references and the numbers above. Read the counter-evidence before promoting: arXiv 2406.12731 argues an ever-present passive restoring force 'reduces the reactivity, dexterity, and load bearing' and removes the elastic elements in favour of an antagonistic motor, so return_strip should be justified for one-motor builds and force-loss budget, not as the default. No printed spring evidence: torsion springs in every read source are commercial components, and the printed substitute (a TPU or PETG hinge leaf at the axle) is untested here, which is the reason confidence is below the other cards; the durability number that a printed hinge would have to match is the 15 000 closing cycles in arXiv 2006.03537. bio_scale_mm is a joint-plus-phalanx scale inferred from the two-joint 98.5 mm finger, not from an anatomy source.
