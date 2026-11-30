---
id: blk_co_designed_direct_drive_finger_geometry
name: Co-designed direct-drive finger geometry
organism: None reported - 17-servo robot hand whose finger geometry is fitted to human
  grasp postures (DexYCB) rather than to a template bone
structure: One actuator per driven joint, with the servo bodies sized into the links
  so neighbouring actuators do not interfere; the abstract lists link lengths, joint
  offsets, mounting angles and base placements as the mechanical parameters, and servo
  interference, assembly clearances and flat-hand protrusion as the constraints that
  keep the design assemblable. Each digit is driven at MCP, PIP, DIP and tip.
function: It makes the hardware reproduce an operator's whole-finger posture instead
  of only a fingertip position, which is what the paper argues decides the fidelity
  of teleoperated demonstrations used for imitation learning; the built hand reaches
  86% grasping success on YCB daily objects and lifts a 2 kg payload. Holding a paper
  cup at close to a human hand's deformation is the relevant behaviour for compliant
  cleaning media.
mechanism: 'The mechanical parameters and the retargeting law are optimised together
  against full-finger human correspondences, so posture fidelity is carried by geometry
  rather than patched in software afterwards. The clearance and protrusion constraints
  are what turn that into a printable, assemblable finger: they bound how fat a link
  may be and how far a digit may stand off the palm. Under matched per-joint torque
  limits the resulting hand lifts twice the LEAP baseline payload and deforms a held
  paper cup seven times less, which reads as better force distribution over the finger
  rather than more torque.'
bio_scale_mm:
- 60.0
- 100.0
print_scale_mm:
- 70.0
- 130.0
fdm_evidence: []
other_print_evidence:
- PACT Hand fabricated and validated in teleoperation and imitation-learning experiments,
  'we fabricate the PACT Hand', process unstated in the abstract - Sasazaki 2026
actuation:
- servo
parameters:
- name: servos_per_hand
  min: 17
  max: 17
  unit: count
  note: abstract states a 17-servo hand; no servo model named, so this card does not
    meet the batch-2 servo-naming target
- name: fingertip_kinematic_rmse
  min: 3.9
  max: 12.8
  unit: mm
  note: PACT vs the LEAP Hand baseline on human hand keypoints
- name: per_fingertip_posture_error
  min: 0
  max: 10
  unit: mm
  note: 'target: all fingertips within 10 mm on every grasping posture; the baseline
    meets it on 21.6% of poses'
- name: payload_at_matched_torque_limit
  min: 1
  max: 2
  unit: kg
  note: baseline to PACT, same per-joint torque limits
- name: object_deformation_of_held_cup
  min: null
  max: null
  unit: mm
  note: reported only as a 7x reduction versus the baseline, comparable to a human
    hand; absolute value not in the abstract
- name: driven_joint_correspondences_per_finger
  min: 4
  max: 4
  unit: count
  note: MCP, PIP, DIP and tip of each finger are all matched to human poses
- name: servo_interference_clearance
  min: null
  max: null
  unit: mm
  note: named constraint, no value in the abstract; this is the parameter a printed
    link template must resolve against the servo datasheet
- name: grasp_success_on_ycb
  min: 64
  max: 86
  unit: '%'
  note: baseline to PACT
references:
- doi: null
  arxiv: '2610.18443'
  title: 'PACT: Posture-Aligned Co-Design Technique for Hand Configuration and Retargeting
    in Multi-Finger Imitation Learning'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2309.06440'
  title: 'LEAP Hand: Low-Cost, Efficient, and Anthropomorphic Hand for Robot Learning'
  year: 2023
  resolved: true
tags:
- grasp
- conform
- reach
confidence: 0.65
status: verified
restricted: false
notes: 'OVERLAP: the closest existing cards are blk_joint_level_direct_drive_servo_finger
  and blk_backdrivable_low_ratio_joint_module, and the mechanism it adds is the clearance
  envelope (servo interference, assembly clearance, flat-hand protrusion) stated as
  geometry rather than as a wish list, so this is a likely merge into a joint-cartridge
  variant, possibly blk_joint_cartridge_with_band_and_encoder. IMPORTANT LIMIT: no
  text_file was supplied for this hit, so the card is built from the abstract alone
  and carries performance numbers (mm, kg, %) instead of the section dimensions a
  template needs; the optimised link lengths and mounting angles are not published
  in the abstract. Scales are mine: bio_scale_mm is an estimate for an adult finger,
  print_scale_mm a proposed cobot finger length in the 5-150 mm brick window. The
  2026 arXiv id 2610.18443 is copied verbatim from the hit record and looks unusual
  - worth a curator check before promotion.'
provenance:
  query: LEAP Hand
  seed: v003
  source: arxiv
  worker: v003
  batch: 2
---

# Co-designed direct-drive finger geometry

Organism: None reported - 17-servo robot hand whose finger geometry is fitted to human grasp postures (DexYCB) rather than to a template bone.

Structure. One actuator per driven joint, with the servo bodies sized into the links so neighbouring actuators do not interfere; the abstract lists link lengths, joint offsets, mounting angles and base placements as the mechanical parameters, and servo interference, assembly clearances and flat-hand protrusion as the constraints that keep the design assemblable. Each digit is driven at MCP, PIP, DIP and tip.

Function. It makes the hardware reproduce an operator's whole-finger posture instead of only a fingertip position, which is what the paper argues decides the fidelity of teleoperated demonstrations used for imitation learning; the built hand reaches 86% grasping success on YCB daily objects and lifts a 2 kg payload. Holding a paper cup at close to a human hand's deformation is the relevant behaviour for compliant cleaning media.

Mechanism. The mechanical parameters and the retargeting law are optimised together against full-finger human correspondences, so posture fidelity is carried by geometry rather than patched in software afterwards. The clearance and protrusion constraints are what turn that into a printable, assemblable finger: they bound how fat a link may be and how far a digit may stand off the palm. Under matched per-joint torque limits the resulting hand lifts twice the LEAP baseline payload and deforms a held paper cup seven times less, which reads as better force distribution over the finger rather than more torque.

Scale: organism 60 to 100 mm; proposed brick 70 to 130 mm.

Other print evidence (not FDM):
- PACT Hand fabricated and validated in teleoperation and imitation-learning experiments, 'we fabricate the PACT Hand', process unstated in the abstract - Sasazaki 2026

References:
- PACT: Posture-Aligned Co-Design Technique for Hand Configuration and Retargeting in Multi-Finger Imitation Learning (2026), arXiv:2610.18443
- LEAP Hand: Low-Cost, Efficient, and Anthropomorphic Hand for Robot Learning (2023), arXiv:2309.06440

Notes. OVERLAP: the closest existing cards are blk_joint_level_direct_drive_servo_finger and blk_backdrivable_low_ratio_joint_module, and the mechanism it adds is the clearance envelope (servo interference, assembly clearance, flat-hand protrusion) stated as geometry rather than as a wish list, so this is a likely merge into a joint-cartridge variant, possibly blk_joint_cartridge_with_band_and_encoder. IMPORTANT LIMIT: no text_file was supplied for this hit, so the card is built from the abstract alone and carries performance numbers (mm, kg, %) instead of the section dimensions a template needs; the optimised link lengths and mounting angles are not published in the abstract. Scales are mine: bio_scale_mm is an estimate for an adult finger, print_scale_mm a proposed cobot finger length in the 5-150 mm brick window. The 2026 arXiv id 2610.18443 is copied verbatim from the hit record and looks unusual - worth a curator check before promotion.
