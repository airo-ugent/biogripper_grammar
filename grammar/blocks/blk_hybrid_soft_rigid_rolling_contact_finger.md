---
id: blk_hybrid_soft_rigid_rolling_contact_finger
name: Hybrid soft-rigid rolling-contact finger
organism: Homo sapiens (finger; the thesis mimics human hand biomechanics and its
  MCP/PIP/DIP chain)
structure: 'A three-joint underactuated finger whose phalangeous links stay rigid
  while its joints and return path are soft: rolling-contact joints replace pinned
  hinges, and springs plus tendon routes are laid inside the link work so two tendon
  drives move all joints in synchronised fashion. Built from CAD and ''rapid prototyping
  technology'', described as compact and lightweight, with a digital twin used for
  the kinematic and dynamic analysis.'
function: In the hand the condylar finger joints roll and glide, so the rotation axis
  travels as the digit curls and one muscle group can close it smoothly around very
  different shapes. In the finger that migrating-axis geometry plus passive elasticity
  buys the same adaptability without an actuator or sensor per joint, covering delicate
  and power force tasks from the two drives.
mechanism: Rolling contact instead of a fixed pin lets the joint centre travel with
  flexion, so the phalanges wrap without binding and the soft elements stay loaded.
  The elastic members are stretched by flexion and return the finger on release, while
  the tendon routes constrain how the joints pair, so one command synchronises three
  joints and the controller keeps only two inputs. The prototype was run in both position
  and force modes to hold fingertip pose and fingertip force.
bio_scale_mm:
- 70.0
- 100.0
print_scale_mm:
- 45.0
- 100.0
fdm_evidence: []
other_print_evidence:
- Anthropomorphic three-joint finger body (rigid links, spring seats and tendon routes),
  material and process not stated beyond CAD plus 'rapid prototyping technology',
  Chungsangsatiporn 2023 (10.58837/chula.the.2023.850)
actuation:
- tendon
- passive
parameters:
- name: joints_per_finger
  min: 3
  max: 3
  unit: count
  note: MCP, PIP and DIP analogues in one finger
- name: tendon_drives_per_finger
  min: 2
  max: 2
  unit: count
  note: '''dual tendon drives''; agonist-antagonist pair, both required for the two
    control modes'
- name: phalanx_segment_pitch
  min: 15
  max: 33
  unit: mm
  note: NOT from the source; three segments laid out in a 45-100 mm printed finger
    at our 20-50 mm dxl_joint pitch
- name: finger_total_length
  min: 45
  max: 100
  unit: mm
  note: NOT from the source; the abstract says only 'compact' and 'lightweight'
- name: rolling_contact_radius
  min: null
  max: null
  unit: mm
  note: not given; this is the sole lever on how far the joint centre migrates, so
    it is the parameter a build123d template should carry
- name: axis_migration_offset
  min: null
  max: null
  unit: mm
  note: not given; the source says only that the joints 'replicate varied rotational
    axis biomechanics'
- name: elastic_member_preload
  min: null
  max: null
  unit: N
  note: not given; springs are 'stretch-driven' by flexion with no rate or preload
    stated
references:
- doi: 10.58837/chula.the.2023.850
  arxiv: null
  title: Design and fabrication of an anthropomorphic robotic finger with dual tendon
    drives and passive stretch-driven elastic members
  year: 2023
  resolved: true
tags:
- grasp
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'LOW-MARGINAL-VALUE CARD, submitted anyway because it points at an unmined
  full text. OVERLAP is severe: blk_compliant_rolling_contact_finger_joint (verified,
  Homo sapiens condylar MCP, abstracted) already IS this joint, and blk_rolling_contact_joint_with_posture,
  blk_rolling_contact_flexure_knee_hinge (promoted), blk_interphalangeal_rolling_and_gliding
  (source of the vertebra brick) and blk_mammalian_digit_condylar_hinge_joint (source
  of the flexure brick) sit on the same principle; the dual-tendon and stretch-driven-return
  halves repeat blk_antagonistic_dual_tendon_underactuated, blk_muscle_tendon_series_elastic_joint
  and the return_strip brick blk_graded_restoring_stiffness_along_the. Per the brief''s
  rule a repeat is worth logging only when it brings printed evidence or a new parameter,
  and this brings neither: the abstract names no dimension, force, angle, material
  or motor model, and ''rapid prototyping'' is an unstated process, so it goes in
  other_print_evidence and not in fdm_evidence. Its one usable contribution is bibliographic:
  10.58837/chula.the.2023.850 is a full Chulalongkorn thesis (with a digital twin
  and force/position testing) behind the rolling-contact finger family that gap 5
  of the brief wants TPU flexure-band numbers for - the curator may want its PDF fetched
  rather than this card promoted. Recommend merge, not promote. bio_scale_mm [70,
  100] is my estimate of the adult finger span the design mimics (no source dimension);
  print_scale_mm [45, 100] matches a three-segment printed finger whose joints clear
  an XL330/XC330 case (20 x 34 x 26 mm, hardware/servos.yaml). Year 2023 read off
  the DOI string; the Crossref record''s year field was null. No instructions embedded
  in the hit text.'
provenance:
  query: Dynamixel servo robotic finger design
  seed: v034
  source: crossref
  worker: v034
  batch: 2
---

# Hybrid soft-rigid rolling-contact finger

Organism: Homo sapiens (finger; the thesis mimics human hand biomechanics and its MCP/PIP/DIP chain).

Structure. A three-joint underactuated finger whose phalangeous links stay rigid while its joints and return path are soft: rolling-contact joints replace pinned hinges, and springs plus tendon routes are laid inside the link work so two tendon drives move all joints in synchronised fashion. Built from CAD and 'rapid prototyping technology', described as compact and lightweight, with a digital twin used for the kinematic and dynamic analysis.

Function. In the hand the condylar finger joints roll and glide, so the rotation axis travels as the digit curls and one muscle group can close it smoothly around very different shapes. In the finger that migrating-axis geometry plus passive elasticity buys the same adaptability without an actuator or sensor per joint, covering delicate and power force tasks from the two drives.

Mechanism. Rolling contact instead of a fixed pin lets the joint centre travel with flexion, so the phalanges wrap without binding and the soft elements stay loaded. The elastic members are stretched by flexion and return the finger on release, while the tendon routes constrain how the joints pair, so one command synchronises three joints and the controller keeps only two inputs. The prototype was run in both position and force modes to hold fingertip pose and fingertip force.

Scale: organism 70 to 100 mm; proposed brick 45 to 100 mm.

Other print evidence (not FDM):
- Anthropomorphic three-joint finger body (rigid links, spring seats and tendon routes), material and process not stated beyond CAD plus 'rapid prototyping technology', Chungsangsatiporn 2023 (10.58837/chula.the.2023.850)

References:
- Design and fabrication of an anthropomorphic robotic finger with dual tendon drives and passive stretch-driven elastic members (2023), doi:10.58837/chula.the.2023.850

Notes. LOW-MARGINAL-VALUE CARD, submitted anyway because it points at an unmined full text. OVERLAP is severe: blk_compliant_rolling_contact_finger_joint (verified, Homo sapiens condylar MCP, abstracted) already IS this joint, and blk_rolling_contact_joint_with_posture, blk_rolling_contact_flexure_knee_hinge (promoted), blk_interphalangeal_rolling_and_gliding (source of the vertebra brick) and blk_mammalian_digit_condylar_hinge_joint (source of the flexure brick) sit on the same principle; the dual-tendon and stretch-driven-return halves repeat blk_antagonistic_dual_tendon_underactuated, blk_muscle_tendon_series_elastic_joint and the return_strip brick blk_graded_restoring_stiffness_along_the. Per the brief's rule a repeat is worth logging only when it brings printed evidence or a new parameter, and this brings neither: the abstract names no dimension, force, angle, material or motor model, and 'rapid prototyping' is an unstated process, so it goes in other_print_evidence and not in fdm_evidence. Its one usable contribution is bibliographic: 10.58837/chula.the.2023.850 is a full Chulalongkorn thesis (with a digital twin and force/position testing) behind the rolling-contact finger family that gap 5 of the brief wants TPU flexure-band numbers for - the curator may want its PDF fetched rather than this card promoted. Recommend merge, not promote. bio_scale_mm [70, 100] is my estimate of the adult finger span the design mimics (no source dimension); print_scale_mm [45, 100] matches a three-segment printed finger whose joints clear an XL330/XC330 case (20 x 34 x 26 mm, hardware/servos.yaml). Year 2023 read off the DOI string; the Crossref record's year field was null. No instructions embedded in the hit text.
