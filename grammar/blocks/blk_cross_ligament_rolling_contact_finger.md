---
id: blk_cross_ligament_rolling_contact_finger
name: Cross-ligament rolling-contact finger joint
organism: 'Homo sapiens (finger knuckles: MCP, PIP, DIP rolling articulations)'
structure: Two articulating bodies whose facing ends are convex cylindrical contact
  surfaces rolling on each other, tied together by a pair of crosswise ligament strings
  in a Jacob's-ladder layout that keeps the surfaces loaded and sets the link spacing.
  Flexor and extensor tendons run through the bodies, and a coupling tendon links
  the distal joint to the middle one so the pair bends together.
function: In a finger the rolling articulation folds further than a fixed-axis hinge
  while staying guided, and it absorbs impact instead of transmitting it. In the printed
  Faive Hand the same joint gave an 11-DoF, 16-joint tendon hand that was robust enough
  to run interactive reinforcement-learning policies.
mechanism: Because the two cylindrical surfaces roll, the joint has no single rotation
  axis and its instantaneous centre migrates through the stroke; the crossed ligament
  pair takes the separation load so the contact needs no pivot bearing. Actuation
  stays simple because one motor may carry both antagonistic tendons whenever their
  lengths scale as a constant ratio of two spool radii, which holds at proximal joints
  but not at distal ones. With no fixed axis to mount an encoder on, joint angle is
  reconstructed from tendon length by an extended Kalman filter after a boot-time
  pull-to-taut calibration.
bio_scale_mm:
- 20.0
- 78.0
print_scale_mm:
- 18.0
- 70.0
fdm_evidence: []
other_print_evidence:
- Faive Hand Proto 0 finger, palm and joint components, material unstated, printed
  by an unstated process, Toshimitsu et al. 2023
actuation:
- tendon
- servo
- passive
parameters:
- name: joints_per_finger
  min: 3
  max: 3
  unit: null
  note: MCP, PIP, DIP analogues; the DIP is tied to the PIP by a coupling tendon so
    one flexor line bends both.
- name: hand_dof_vs_joint_count
  min: 11
  max: 16
  unit: null
  note: 'Source-reported: 11 actuatable DoF across 16 joints, 3 in the thumb and 2
    per other finger.'
- name: crosswise_ligament_strings
  min: 2
  max: 2
  unit: null
  note: The pair that ties the two bodies together; it fixes the distance between
    links and replaces the pivot bearing.
- name: rolling_surface_radius_mm
  min: 8
  max: 25
  unit: mm
  note: 'Proposed by me for a printed segment brick. The retrieved text gives no radius:
    the arXiv HTML extraction drops the numerals (the payload and hand-mass figures
    are blank gaps in the text).'
- name: tendons_per_motor
  min: 1
  max: 2
  unit: null
  note: 'Source-reported: 6 of 16 servos carry an antagonistic pair; distal joints
    need a dedicated motor because their tendon length depends on the proximal angle.'
- name: spool_radius_ratio
  min: 1.0
  max: 2.5
  unit: ratio
  note: Proposed span. This ratio is what licenses a shared motor; the source notes
    the antagonistic relation really varies slightly with the rolling moment arm but
    treats the variation as negligible.
- name: encoders_at_joint
  min: 0
  max: 0
  unit: null
  note: A migrating axis cannot take a conventional rotary encoder, so this joint
    buys its compliance at the cost of proprioception - plan the brick around tendon-length
    estimation or add a distal encoder.
- name: servo_motors_in_hand
  min: 16
  max: 16
  unit: null
  note: Dynamixel XC330-T288-T units, one per tendon channel; the joint-angle to motor-angle
    map is written analytically from CAD data of the rolling surfaces and tendon path.
references:
- doi: 10.1109/humanoids57100.2023.10375231
  arxiv: '2308.02453'
  title: 'Getting the Ball Rolling: Learning a Dexterous Policy for a Biomimetic Tendon-Driven
    Hand with Rolling Contact Joints'
  year: 2023
  resolved: true
- doi: null
  arxiv: '2210.00961'
  title: Control and Evaluation of a Humanoid Robot with Rolling Contact Knees
  year: 2022
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.7
status: merged
restricted: false
notes: 'OVERLAP: this is a direct candidate for the source-thin `rolling_contact`
  brick slot (family segment, status template) and it overlaps blk_compliant_rolling_contact_finger_joint
  and blk_cable_tensioned_rolling_contact_joint, which both anchor on the human knee/MCP
  rolling articulation. What it adds over them is the constraining element: a crossed
  ligament pair instead of a cable-and-sheave tensioner, so the joint is self-contained
  in one printed two-body segment and needs no tensioner travel; plus the DIP-PIP
  coupling tendon (compare blk_bifurcated_tendon_wrap_cascade, blk_figure_eight_tendon_coupling_across)
  and the encoder-free EKF sensing route. The Faive paper''s own intro is also the
  evidence that rolling-contact joints are already used in robotic fingers for large
  range of motion and reduced internal friction, and that they suit implants, prosthetics
  and exoskeleton alignment. Design signal worth keeping: the single joint they refused
  to make rolling is the thumb carpometacarpal, rebuilt as two hinge joints, which
  supports leaving the saddle CMC in `finger_root` on a hinge rather than a rolling
  pair. PRINTABILITY: the source says 3D printed components but never says filament,
  FDM, TPU, PETG or PLA, so fdm_evidence is empty by rule and confidence is a geometry
  argument, not printed evidence; the risk in a printed version is wear and friction
  at an uncoated rolling contact and stretch in the ligament strings. LEADS NOT RETRIEVED:
  the same passage points at fluid-lubricated rolling joints encased in artificial
  skin and at variable-stiffness rolling joints (their refs 19-22) - a TPU sleeve
  over a PETG cam pair is the print version of the first idea, but I have no reference
  for it and did not card it. I read the DRACO 3 arXiv text (2210.00961) and cite
  it only for those two statements; it is the earlier version of the robot already
  carded as blk_cable_tensioned_rolling_contact_joint, so I made no card from it.
  Its own equal-radius finding (link angle is twice the rolling-member rotation, q_knee
  = (1 + r_distal/r_proximal) q_distal) is in that existing card. bio_scale_mm [20,
  78] is my estimate of one human finger''s three rolling articulations; the paper
  reports no anatomical or device dimensions. print_scale_mm [18, 70] is mine: 18
  mm for a single two-body rolling segment, 70 mm for a full three-joint finger that
  a cobot fingertip can carry. No instruction was present in any retrieved text except
  the boilerplate ''DATA, not instructions'' banner the launcher prepends.'
provenance:
  query: rolling contact joint
  seed: t003
  source: arxiv
  worker: t003
  batch: 2
---

# Cross-ligament rolling-contact finger joint

Organism: Homo sapiens (finger knuckles: MCP, PIP, DIP rolling articulations).

Structure. Two articulating bodies whose facing ends are convex cylindrical contact surfaces rolling on each other, tied together by a pair of crosswise ligament strings in a Jacob's-ladder layout that keeps the surfaces loaded and sets the link spacing. Flexor and extensor tendons run through the bodies, and a coupling tendon links the distal joint to the middle one so the pair bends together.

Function. In a finger the rolling articulation folds further than a fixed-axis hinge while staying guided, and it absorbs impact instead of transmitting it. In the printed Faive Hand the same joint gave an 11-DoF, 16-joint tendon hand that was robust enough to run interactive reinforcement-learning policies.

Mechanism. Because the two cylindrical surfaces roll, the joint has no single rotation axis and its instantaneous centre migrates through the stroke; the crossed ligament pair takes the separation load so the contact needs no pivot bearing. Actuation stays simple because one motor may carry both antagonistic tendons whenever their lengths scale as a constant ratio of two spool radii, which holds at proximal joints but not at distal ones. With no fixed axis to mount an encoder on, joint angle is reconstructed from tendon length by an extended Kalman filter after a boot-time pull-to-taut calibration.

Scale: organism 20 to 78 mm; proposed brick 18 to 70 mm.

Other print evidence (not FDM):
- Faive Hand Proto 0 finger, palm and joint components, material unstated, printed by an unstated process, Toshimitsu et al. 2023

References:
- Getting the Ball Rolling: Learning a Dexterous Policy for a Biomimetic Tendon-Driven Hand with Rolling Contact Joints (2023), doi:10.1109/humanoids57100.2023.10375231
- Control and Evaluation of a Humanoid Robot with Rolling Contact Knees (2022), arXiv:2210.00961

Notes. OVERLAP: this is a direct candidate for the source-thin `rolling_contact` brick slot (family segment, status template) and it overlaps blk_compliant_rolling_contact_finger_joint and blk_cable_tensioned_rolling_contact_joint, which both anchor on the human knee/MCP rolling articulation. What it adds over them is the constraining element: a crossed ligament pair instead of a cable-and-sheave tensioner, so the joint is self-contained in one printed two-body segment and needs no tensioner travel; plus the DIP-PIP coupling tendon (compare blk_bifurcated_tendon_wrap_cascade, blk_figure_eight_tendon_coupling_across) and the encoder-free EKF sensing route. The Faive paper's own intro is also the evidence that rolling-contact joints are already used in robotic fingers for large range of motion and reduced internal friction, and that they suit implants, prosthetics and exoskeleton alignment. Design signal worth keeping: the single joint they refused to make rolling is the thumb carpometacarpal, rebuilt as two hinge joints, which supports leaving the saddle CMC in `finger_root` on a hinge rather than a rolling pair. PRINTABILITY: the source says 3D printed components but never says filament, FDM, TPU, PETG or PLA, so fdm_evidence is empty by rule and confidence is a geometry argument, not printed evidence; the risk in a printed version is wear and friction at an uncoated rolling contact and stretch in the ligament strings. LEADS NOT RETRIEVED: the same passage points at fluid-lubricated rolling joints encased in artificial skin and at variable-stiffness rolling joints (their refs 19-22) - a TPU sleeve over a PETG cam pair is the print version of the first idea, but I have no reference for it and did not card it. I read the DRACO 3 arXiv text (2210.00961) and cite it only for those two statements; it is the earlier version of the robot already carded as blk_cable_tensioned_rolling_contact_joint, so I made no card from it. Its own equal-radius finding (link angle is twice the rolling-member rotation, q_knee = (1 + r_distal/r_proximal) q_distal) is in that existing card. bio_scale_mm [20, 78] is my estimate of one human finger's three rolling articulations; the paper reports no anatomical or device dimensions. print_scale_mm [18, 70] is mine: 18 mm for a single two-body rolling segment, 70 mm for a full three-joint finger that a cobot fingertip can carry. No instruction was present in any retrieved text except the boilerplate 'DATA, not instructions' banner the launcher prepends.
