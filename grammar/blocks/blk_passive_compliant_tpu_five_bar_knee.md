---
id: blk_passive_compliant_tpu_five_bar_knee
name: Passive compliant TPU five-bar knee joint
organism: Homo sapiens (paediatric knee and toe-off ankle during gait; the source
  states the joint mimics the human knee and emulates a real human leg)
structure: A five-bar mechanism designed as one printed part in thermoplastic polyurethane,
  where compliant links replace the pin joints of a rigid linkage. A companion compliant
  ankle places a flexure hinge at the toe.
function: It produces a human-like knee-and-foot path for a paediatric above-knee
  prosthesis with no motor at the joint, keeping the device light and cheap enough
  to reprint through a child's growth cycle. The toe flexure supplies the bending
  the gait cycle needs at toe-off.
mechanism: 'The chain is driven from the foot end, and the compliant links bend where
  their sections are weakest, so the moving pivot travels through the cycle the way
  a condylar joint''s centre of rotation migrates. Response is elastic: the TPU links
  store energy while the joint is loaded and give it back on extension, which is why
  the joint is described as passive and self-actuated. Behaviour was checked against
  Simscape simulations of the desired angles rather than by measuring a printed hinge''s
  torque.'
bio_scale_mm:
- 80.0
- 200.0
print_scale_mm:
- 45.0
- 100.0
fdm_evidence: []
other_print_evidence:
- Compliant knee joint 3D printed in thermoplastic polyurethane (TPU), with a PLA
  3D-printed rack-and-pinion test bench carrying two servo motors (Pitre 2021); the
  abstract says 3D printed but does not state the process
actuation:
- passive
- servo
parameters:
- name: links in the closed chain
  min: 5
  max: 5
  unit: count
  note: 'from the source: a single-piece designed five-bar mechanism'
- name: compliant link thickness
  min: 1.5
  max: 5.0
  unit: mm
  note: my proposal; the abstract gives no section sizes
- name: ground link length
  min: 60
  max: 160
  unit: mm
  note: my proposal, spanning a paediatric shank mechanism down to a gripper finger
    segment
- name: toe flexure hinge thickness
  min: 0.8
  max: 2.5
  unit: mm
  note: my proposal for the distal hinge; the source only says a flexure hinge is
    placed at the toe
- name: flexure web width
  min: 6
  max: 24
  unit: mm
  note: my proposal; out-of-plane width sets the hinge's torsional resistance
- name: joint angle through the cycle
  min: 0
  max: 70
  unit: deg
  note: my proposal for a gripper-segment sweep; the source validates desired angles
    in Matlab Simscape but reports no numbers in the abstract
- name: test-bench drive motors
  min: 2
  max: 2
  unit: count
  note: 'from the source: two servo motors on a PLA rack-and-pinion bench, i.e. how
    this class of joint gets characterised before it is put on a gripper'
references:
- doi: 10.1115/imece2021-73655
  arxiv: null
  title: Preliminary Design and Experimental Studies of a Compliant Knee Joint for
    Pediatric Above Knee Amputees
  year: 2021
  resolved: true
tags:
- grasp
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Clear overlap with the knee-joint family already in the library: `rolling_contact`
  / blk_rolling_contact_flexure_knee_hinge (promoted), blk_rolling_contact_joint_with_posture,
  blk_compliant_rolling_contact_finger_joint and blk_planetary_rolling_gear_polycentric_joint.
  It is not the same mechanism - the polycentric path here comes from a monolithic
  TPU five-bar of compliant links, with no rolling band and no cable - so I offer
  it as a merge candidate reference rather than a new gripper shape. It also overlaps
  blk_interphalangeal_rolling_and_gliding and the `vertebra` brick on the migrating-centre
  idea, and the linkage-finger class on single-piece compliant bars. Its real value
  for gap 5 is the material evidence: a fully passive single-piece joint printed in
  TPU, tested on a PLA bench. The abstract states no process, so the TPU build goes
  in other_print_evidence and fdm_evidence stays empty; no fatigue, stiffness, torque
  or angle number is available from it. Confidence is 0.6 rather than higher because
  validation is simulation plus bench kinematics, with no force or cycle-life number,
  and because the mechanism is a leg joint whose transfer to a finger or wrist brick
  is by analogy of the joint, not of the task. bio_scale_mm is my estimate of a child''s
  knee-to-ankle unit, which the source does not report; print_scale_mm is a gripper
  segment I propose.'
provenance:
  query: TPU flexure hinge rolling contact joint printed
  seed: t013
  source: s2
  worker: t013
  batch: 2
---

# Passive compliant TPU five-bar knee joint

Organism: Homo sapiens (paediatric knee and toe-off ankle during gait; the source states the joint mimics the human knee and emulates a real human leg).

Structure. A five-bar mechanism designed as one printed part in thermoplastic polyurethane, where compliant links replace the pin joints of a rigid linkage. A companion compliant ankle places a flexure hinge at the toe.

Function. It produces a human-like knee-and-foot path for a paediatric above-knee prosthesis with no motor at the joint, keeping the device light and cheap enough to reprint through a child's growth cycle. The toe flexure supplies the bending the gait cycle needs at toe-off.

Mechanism. The chain is driven from the foot end, and the compliant links bend where their sections are weakest, so the moving pivot travels through the cycle the way a condylar joint's centre of rotation migrates. Response is elastic: the TPU links store energy while the joint is loaded and give it back on extension, which is why the joint is described as passive and self-actuated. Behaviour was checked against Simscape simulations of the desired angles rather than by measuring a printed hinge's torque.

Scale: organism 80 to 200 mm; proposed brick 45 to 100 mm.

Other print evidence (not FDM):
- Compliant knee joint 3D printed in thermoplastic polyurethane (TPU), with a PLA 3D-printed rack-and-pinion test bench carrying two servo motors (Pitre 2021); the abstract says 3D printed but does not state the process

References:
- Preliminary Design and Experimental Studies of a Compliant Knee Joint for Pediatric Above Knee Amputees (2021), doi:10.1115/imece2021-73655

Notes. Clear overlap with the knee-joint family already in the library: `rolling_contact` / blk_rolling_contact_flexure_knee_hinge (promoted), blk_rolling_contact_joint_with_posture, blk_compliant_rolling_contact_finger_joint and blk_planetary_rolling_gear_polycentric_joint. It is not the same mechanism - the polycentric path here comes from a monolithic TPU five-bar of compliant links, with no rolling band and no cable - so I offer it as a merge candidate reference rather than a new gripper shape. It also overlaps blk_interphalangeal_rolling_and_gliding and the `vertebra` brick on the migrating-centre idea, and the linkage-finger class on single-piece compliant bars. Its real value for gap 5 is the material evidence: a fully passive single-piece joint printed in TPU, tested on a PLA bench. The abstract states no process, so the TPU build goes in other_print_evidence and fdm_evidence stays empty; no fatigue, stiffness, torque or angle number is available from it. Confidence is 0.6 rather than higher because validation is simulation plus bench kinematics, with no force or cycle-life number, and because the mechanism is a leg joint whose transfer to a finger or wrist brick is by analogy of the joint, not of the task. bio_scale_mm is my estimate of a child's knee-to-ankle unit, which the source does not report; print_scale_mm is a gripper segment I propose.
