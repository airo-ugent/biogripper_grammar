---
id: blk_metacarpophalangeal_two_axis_knuckle
name: Metacarpophalangeal two-axis knuckle root
organism: Homo sapiens (finger metacarpophalangeal joint)
structure: 'A condylar knuckle: the metacarpal head sits in a shallow phalangeal socket
  with collateral ligaments and a lax capsule, so the finger root swings in flexion-extension
  and abducts or adducts. Several muscle bands, not one tendon, cross the joint from
  different sides.'
function: It gives each finger a two-axis reach and lets the hand re-aim a loaded
  fingertip without opening the grip. In the robotic version this is what let two
  hybrid grippers pass a soft towel from one to the other by in-hand manipulation.
mechanism: Two rotational degrees of freedom at the root are pulled by independent
  antagonistic bands (eight soft bellows muscles in the prototype), so co-contraction
  of a pair stiffens the joint while relaxing them leaves passive lateral compliance.
  That compliance lets the fingertip follow the shape of a soft held object instead
  of prying it out of the pinch, which is what keeps hold of a cloth edge that has
  no bending stiffness of its own; the prototype grasped objects over 25 times its
  own weight with that lateral compliance.
bio_scale_mm:
- 15.0
- 30.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- tendon
- passive
parameters:
- name: actuator bands crossing the root
  min: 8
  max: 8
  unit: count
  note: the prototype's eight independent muscles; a tendon-printed analogue could
    group them into four antagonistic pairs
- name: root rotational degrees of freedom
  min: 2
  max: 3
  unit: DoF
  note: flexion-extension plus abduction-adduction; the human joint adds a little
    roll
- name: payload to gripper self-weight
  min: 25
  max: 25
  unit: x
  note: source reports objects over 25 times the gripper's own weight held with lateral
    compliance
- name: lateral passive deflection
  min: null
  max: null
  unit: deg
  note: not quantified in the abstract; the template should sweep it against pinch-face
    contact loss
- name: antagonistic pretension
  min: null
  max: null
  unit: ratio
  note: co-contraction sets joint stiffness; no number available
references:
- doi: null
  arxiv: '2110.10035'
  title: A Soft-Rigid Hybrid Gripper with Lateral Compliance and Dexterous In-hand
    Manipulation
  year: 2021
  resolved: true
tags:
- grasp
- conform
- reach
- stiffen
confidence: 0.45
status: verified
restricted: false
notes: 'OVERLAP: repeats the mechanism of blk_human_metacarpophalangeal_knuckle_joint
  (status merged, dxl_joint family), blk_metacarpal_condyle_tensioning_cam and blk_abducting_finger_root_hinge;
  what it adds is the cloth case and the numbers - the same gripper passes a soft
  towel between two grippers in-hand and reports >25x self-weight under lateral compliance,
  which is the payload claim a wiping finger needs. LIMITS: this hit has no text_file,
  so only the abstract was read - no joint dimensions, no bellows geometry, no fabrication
  route. The prototype is pneumatically driven and nothing in the source says anything
  was printed or moulded, so both evidence lists are empty by the no-inference rule.
  bio_scale_mm is the anatomical scale of a human knuckle, not a figure from the paper;
  print_scale_mm is a fingertip-root module sized to the library''s existing finger
  links.'
provenance:
  query: towel manipulation
  seed: m003
  source: arxiv
  worker: m003
  batch: 3
---

# Metacarpophalangeal two-axis knuckle root

Organism: Homo sapiens (finger metacarpophalangeal joint).

Structure. A condylar knuckle: the metacarpal head sits in a shallow phalangeal socket with collateral ligaments and a lax capsule, so the finger root swings in flexion-extension and abducts or adducts. Several muscle bands, not one tendon, cross the joint from different sides.

Function. It gives each finger a two-axis reach and lets the hand re-aim a loaded fingertip without opening the grip. In the robotic version this is what let two hybrid grippers pass a soft towel from one to the other by in-hand manipulation.

Mechanism. Two rotational degrees of freedom at the root are pulled by independent antagonistic bands (eight soft bellows muscles in the prototype), so co-contraction of a pair stiffens the joint while relaxing them leaves passive lateral compliance. That compliance lets the fingertip follow the shape of a soft held object instead of prying it out of the pinch, which is what keeps hold of a cloth edge that has no bending stiffness of its own; the prototype grasped objects over 25 times its own weight with that lateral compliance.

Scale: organism 15 to 30 mm; proposed brick 30 to 70 mm.

References:
- A Soft-Rigid Hybrid Gripper with Lateral Compliance and Dexterous In-hand Manipulation (2021), arXiv:2110.10035

Notes. OVERLAP: repeats the mechanism of blk_human_metacarpophalangeal_knuckle_joint (status merged, dxl_joint family), blk_metacarpal_condyle_tensioning_cam and blk_abducting_finger_root_hinge; what it adds is the cloth case and the numbers - the same gripper passes a soft towel between two grippers in-hand and reports >25x self-weight under lateral compliance, which is the payload claim a wiping finger needs. LIMITS: this hit has no text_file, so only the abstract was read - no joint dimensions, no bellows geometry, no fabrication route. The prototype is pneumatically driven and nothing in the source says anything was printed or moulded, so both evidence lists are empty by the no-inference rule. bio_scale_mm is the anatomical scale of a human knuckle, not a figure from the paper; print_scale_mm is a fingertip-root module sized to the library's existing finger links.
