---
id: blk_concentric_rigid_transmission_two_axis
name: Concentric rigid-transmission two-axis wrist
organism: 'Homo sapiens (radiocarpal and midcarpal motion: flexion-extension plus
  radial-ulnar deviation)'
structure: A short wrist sleeve that bolts between the arm flange and an unmodified
  tendon-driven hand, with the two rotation axes nested concentrically and each driven
  through its own short rigid transmission rather than by the hand's tendon runs.
function: Gives the end-effector local orientation without asking the arm to move
  several joints, so a wiping or scraping stroke can keep its normal on a curved surface
  while the hand geometry stays fixed. Both axes were demonstrated under load.
mechanism: 'Two bus servos each turn one axis directly through a rigid coupler, so
  no elastic tendon lies inside the orientation loop and commanded angle is not eaten
  by cable stretch. Demonstrated workspace is +/-20 deg of radial-ulnar deviation
  and +80 deg flexion / -18 deg extension. The cost is cross-coupling: the finger
  tendons must pass the wrist, so wrist posture changes the load the finger motors
  see, which the authors measured across postures.'
bio_scale_mm:
- 82.2
- 82.2
print_scale_mm:
- 50.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
parameters:
- name: radial-ulnar deviation workspace
  min: -20
  max: 20
  unit: deg
  note: demonstrated on the initial hardware prototype under load
- name: wrist flexion-extension workspace
  min: -18
  max: 80
  unit: deg
  note: flexion positive, extension negative
- name: wrist axes
  min: 2
  max: 2
  unit: '-'
  note: concentric, decoupled, inside the hand's own footprint
- name: servos per axis
  min: 1
  max: 1
  unit: '-'
  note: XC430-T240BB-T, rigid short transmission, no tendon in the orientation loop
- name: hand modification required
  min: 0
  max: 0
  unit: '-'
  note: mounts between arm and hand without modifying the hand; a brick template must
    therefore carry its own mating flanges
- name: finger-motor load versus wrist posture
  min: null
  max: null
  unit: N mm
  note: characterized in the paper but the values are not in the abstract, and this
    batch has no full text for it
references:
- doi: null
  arxiv: '2609.22681'
  title: A Direct Rigid Transmission 2-DoF Wrist Extension for Tendon-Driven Hand
  year: 2026
  resolved: true
- doi: null
  arxiv: '2608.16712'
  title: 'H-PAC Hand: Control-Oriented Modeling and Tendon-Elasticity Compensation
    for an Underactuated Robotic Hand'
  year: 2026
  resolved: true
tags:
- grasp
- wipe
- reach
confidence: 0.7
status: merged
restricted: false
notes: Overlaps blk_decoupled_parallel_two_axis_wrist, blk_decoupled_parallel_radiocarpal_wrist,
  blk_belt_driven_transverse_wrist_joint, blk_cross_axis_flexural_pivot_wrist_joint
  and the dxl_wrist / wrist bricks; the new content is a rigid short transmission
  in place of tendons or flexures, its measured workspace, and the explicit finding
  that wrist posture loads the finger motors - the coupling a wrist brick must plan
  for. Confidence is capped because a nested two-axis load-bearing mount printed in
  TPU or PETG will deflect at the bearing seats, and PLA is the sensible choice. Abstract-only
  source (no text_file in this batch), so mass, torque and all dimensions are unknown
  and the print-evidence lists are empty. H-PAC's coaxial servo-on-CMC direct drive
  (servo-6) is cited as the same principle at digit scale. The blackboard-wiping demonstration
  is the closest task match to this project's wiping use case anywhere in the seed.
provenance:
  query: servo tendon hand
  seed: v011
  source: arxiv
  worker: v011
  batch: 2
---

# Concentric rigid-transmission two-axis wrist

Organism: Homo sapiens (radiocarpal and midcarpal motion: flexion-extension plus radial-ulnar deviation).

Structure. A short wrist sleeve that bolts between the arm flange and an unmodified tendon-driven hand, with the two rotation axes nested concentrically and each driven through its own short rigid transmission rather than by the hand's tendon runs.

Function. Gives the end-effector local orientation without asking the arm to move several joints, so a wiping or scraping stroke can keep its normal on a curved surface while the hand geometry stays fixed. Both axes were demonstrated under load.

Mechanism. Two bus servos each turn one axis directly through a rigid coupler, so no elastic tendon lies inside the orientation loop and commanded angle is not eaten by cable stretch. Demonstrated workspace is +/-20 deg of radial-ulnar deviation and +80 deg flexion / -18 deg extension. The cost is cross-coupling: the finger tendons must pass the wrist, so wrist posture changes the load the finger motors see, which the authors measured across postures.

Scale: organism 82.2 to 82.2 mm; proposed brick 50 to 90 mm.

References:
- A Direct Rigid Transmission 2-DoF Wrist Extension for Tendon-Driven Hand (2026), arXiv:2609.22681
- H-PAC Hand: Control-Oriented Modeling and Tendon-Elasticity Compensation for an Underactuated Robotic Hand (2026), arXiv:2608.16712

Notes. Overlaps blk_decoupled_parallel_two_axis_wrist, blk_decoupled_parallel_radiocarpal_wrist, blk_belt_driven_transverse_wrist_joint, blk_cross_axis_flexural_pivot_wrist_joint and the dxl_wrist / wrist bricks; the new content is a rigid short transmission in place of tendons or flexures, its measured workspace, and the explicit finding that wrist posture loads the finger motors - the coupling a wrist brick must plan for. Confidence is capped because a nested two-axis load-bearing mount printed in TPU or PETG will deflect at the bearing seats, and PLA is the sensible choice. Abstract-only source (no text_file in this batch), so mass, torque and all dimensions are unknown and the print-evidence lists are empty. H-PAC's coaxial servo-on-CMC direct drive (servo-6) is cited as the same principle at digit scale. The blackboard-wiping demonstration is the closest task match to this project's wiping use case anywhere in the seed.
