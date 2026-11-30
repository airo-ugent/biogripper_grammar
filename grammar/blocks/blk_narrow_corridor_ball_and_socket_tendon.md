---
id: blk_narrow_corridor_ball_and_socket_tendon
name: Narrow-corridor ball-and-socket tendon wrist
organism: none reported (engineering spherical joint; the ball-and-socket limb joint
  it imitates is Vertebrata)
structure: A ball-and-socket joint built into the tip of a slender shaft only 3.6
  mm in diameter, with three degrees of freedom steered by tendons running along the
  shaft and the working face at the distal pole of the ball.
function: Points the tool face in most directions while the shaft still passes a narrow
  natural opening, so a surface beyond the entry can be worked without pivoting the
  shaft outside the corridor.
mechanism: 'The rotation centre sits at the distal end of the shaft instead of at
  a fulcrum outside the entry point, so all three rotations happen inside the tool
  body and the corridor stays clear. Tendons pulled on either side of the ball rotate
  it about the sphere. The small diameter is what is paid for: 0.42 mm positional
  repeatability, and the joint deflected a long way under an approximately 6 N load,
  which the authors leave to future work.'
bio_scale_mm:
- 3.6
- 10.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- other
parameters:
- name: access shaft diameter
  min: 3.6
  max: 60
  unit: mm
  note: the reported 3.6 mm is surgical; the brick band is what a gripper wrist can
    use, and both set the same diameter-versus-reach trade
- name: joint degrees of freedom
  min: 3
  max: 3
  unit: count
  note: three tendon-controlled rotations about one point
- name: tip repeatability
  min: 0.42
  max: 0.42
  unit: mm
  note: measured on the test bench; sets how precisely a printed ball can re-find
    a wipe path
- name: supported load
  min: 6
  max: 6
  unit: N
  note: carried, but with a large deflection angle the authors did not limit
- name: ball-centre offset from tip
  min: null
  max: null
  unit: mm
  note: not stated; this parameter decides whether the aim point stays inside a narrow
    passage
references:
- doi: 10.1142/s2424905x21500021
  arxiv: null
  title: A Spherical Joint Robotic End-Effector for the Expanded Endoscopic Endonasal
    Approach
  year: 2020
  resolved: true
tags:
- reach
- grasp
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: the geometry is the engineering twin of blk_decoupled_parallel_ball_pivot_wrist
  and blk_roller_drive_ball_socket_tube_base, and it competes with the tendon-wrist
  line (blk_spring_return_single_tendon_wrist, blk_four_line_antagonist_wrist_gimbal)
  for the wrist brick slot. New content for the corner-and-gap use case: articulation
  placed distal to a constriction, explicitly unlike instruments that work about an
  external fulcrum, plus the numerical cost of that choice in one sentence, a 6 N
  load producing an unbounded deflection angle. That makes it a caution card as much
  as a mechanism card, because a printed ball socket in PLA or PETG will be worse
  on compliance than this device, so a template probably needs a short ball plus a
  locking or jamming element (intervertebral, ratchet or jamming_string bricks) rather
  than a bare sphere. No print evidence at all: the abstract never mentions manufacturing,
  so both evidence lists stay empty and confidence is 0.55. bio_scale_mm carries the
  reported 3.6 mm shaft as its lower bound with no anatomical figure above it, so
  the range is device scale, not organism scale, and the organism field flags the
  card as engineering-only. Abstract only, no full text supplied for this hit. No
  embedded instructions.'
provenance:
  query: Dynamixel wrist joint 3D printed end effector
  seed: v047
  source: openalex
  worker: v047
  batch: 2
---

# Narrow-corridor ball-and-socket tendon wrist

Organism: none reported (engineering spherical joint; the ball-and-socket limb joint it imitates is Vertebrata).

Structure. A ball-and-socket joint built into the tip of a slender shaft only 3.6 mm in diameter, with three degrees of freedom steered by tendons running along the shaft and the working face at the distal pole of the ball.

Function. Points the tool face in most directions while the shaft still passes a narrow natural opening, so a surface beyond the entry can be worked without pivoting the shaft outside the corridor.

Mechanism. The rotation centre sits at the distal end of the shaft instead of at a fulcrum outside the entry point, so all three rotations happen inside the tool body and the corridor stays clear. Tendons pulled on either side of the ball rotate it about the sphere. The small diameter is what is paid for: 0.42 mm positional repeatability, and the joint deflected a long way under an approximately 6 N load, which the authors leave to future work.

Scale: organism 3.6 to 10 mm; proposed brick 20 to 60 mm.

References:
- A Spherical Joint Robotic End-Effector for the Expanded Endoscopic Endonasal Approach (2020), doi:10.1142/s2424905x21500021

Notes. Overlap: the geometry is the engineering twin of blk_decoupled_parallel_ball_pivot_wrist and blk_roller_drive_ball_socket_tube_base, and it competes with the tendon-wrist line (blk_spring_return_single_tendon_wrist, blk_four_line_antagonist_wrist_gimbal) for the wrist brick slot. New content for the corner-and-gap use case: articulation placed distal to a constriction, explicitly unlike instruments that work about an external fulcrum, plus the numerical cost of that choice in one sentence, a 6 N load producing an unbounded deflection angle. That makes it a caution card as much as a mechanism card, because a printed ball socket in PLA or PETG will be worse on compliance than this device, so a template probably needs a short ball plus a locking or jamming element (intervertebral, ratchet or jamming_string bricks) rather than a bare sphere. No print evidence at all: the abstract never mentions manufacturing, so both evidence lists stay empty and confidence is 0.55. bio_scale_mm carries the reported 3.6 mm shaft as its lower bound with no anatomical figure above it, so the range is device scale, not organism scale, and the organism field flags the card as engineering-only. Abstract only, no full text supplied for this hit. No embedded instructions.
