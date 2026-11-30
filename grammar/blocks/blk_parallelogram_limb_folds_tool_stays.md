---
id: blk_parallelogram_limb_folds_tool_stays
name: Parallelogram limb folds, tool stays level
organism: None named by the sources - morphing airframe limb (engineering mechanism);
  the paper traces its own lineage to origami, not to an animal
structure: Four limbs, each a parallelogram of two equal-length links, join a central
  body to end bases, and one central servomotor drives all of them at once through
  a gear and four two-sided racks. The end bases overlap the limbs when stretched,
  and those overlapping faces are themselves the grasping surfaces.
function: The machine collapses its own footprint to pass a narrow gap and, folded,
  its structure becomes the gripper, so no separate hand has to be carried. Because
  the end bases never tilt, thrust and the tool's working attitude survive the shape
  change.
mechanism: Equal opposite sides constrain each end base to keep its attitude while
  the limb tilts through a continuous 70-degree fold, so the tool face stays horizontal
  as the span shrinks from 270 mm to 180 mm - 67% of stretched. One motor, four racks,
  all limbs moving together, and the horizontal faces close on an object between them
  without any linkage dedicated to grasping. Dropping 12 links cut mass 10% versus
  the authors' earlier frame; the closer rotors now interfere aerodynamically, absorbed
  in software by a disturbance observer rather than in hardware.
bio_scale_mm:
- 180.0
- 270.0
print_scale_mm:
- 60.0
- 160.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: stretched tip-to-tip length
  min: 270
  max: 270
  unit: mm
  note: 27 cm, measured between adjacent motor bases
- name: contracted tip-to-tip length
  min: 180
  max: 180
  unit: mm
  note: 18 cm at maximum fold
- name: contraction ratio
  min: 0.67
  max: 0.67
  unit: fraction
  note: improved from 0.80 in the authors' previous design
- name: folding range with fixed tool attitude
  min: 70
  max: 70
  unit: deg
  note: continuous range over which the end base stays level
- name: links per limb
  min: 2
  max: 2
  unit: count
  note: equal-length pair forming the parallelogram
- name: limbs on one motor
  min: 4
  max: 4
  unit: count
  note: central gear with four two-sided racks
- name: mass saving versus previous design
  min: 10
  max: 10
  unit: '%'
  note: achieved by removing 12 links
references:
- doi: null
  arxiv: '2508.02022'
  title: Design and Control of an Actively Morphing Quadrotor with Vertically Foldable
    Arms
  year: 2025
  resolved: true
tags:
- reach
- grasp
- capture
confidence: 0.78
status: verified
restricted: false
notes: 'OVERLAP: the parallelogram itself is close to blk_single_dof_four_bar_finger_linkage,
  blk_four_bar_moment_arm_tendon_joint and blk_teleost_jaw_four_bar_linkage, and the
  concealed grasp surfaces echo blk_zero_gap_overlapping_mortise_fingertips (here
  too the mating face of parts that already exist does the gripping). New to the library:
  an attitude-preserving collapse that shrinks the end-effector footprint by a third
  so a wide tool can enter a gap, with the tool staying square to its task throughout.
  EVIDENCE: the fetched text describes the prototype''s geometry and mass but never
  a printing or machining route, so both evidence lists are empty. ACTUATION: ''passive''
  is listed only because the paper reviews elastic frames that fold automatically
  under reduced thrust; its own prototype is purely motor-driven. SCALE CHOICE: bio_scale_mm
  is the source''s robot limb span (180-270 mm), no organism reported; print_scale_mm
  maps the same parallelogram to finger-scale links of 60-160 mm, which a printed
  gripper can fold inside a palm without going below the nozzle limit. DOUBT: most
  of the paper is flight control - sliding-mode law, disturbance observer, inertia
  bookkeeping - none of which transfers to a brick; keep only the linkage geometry
  and the fold angle. RESTRICTED=false: third-party arXiv preprint, no DOIs written
  from memory (doi null; arXiv id copied from the hit list).'
provenance:
  query: narrow space gripper
  seed: c001
  source: arxiv
  worker: c001
  batch: 2
---

# Parallelogram limb folds, tool stays level

Organism: None named by the sources - morphing airframe limb (engineering mechanism); the paper traces its own lineage to origami, not to an animal.

Structure. Four limbs, each a parallelogram of two equal-length links, join a central body to end bases, and one central servomotor drives all of them at once through a gear and four two-sided racks. The end bases overlap the limbs when stretched, and those overlapping faces are themselves the grasping surfaces.

Function. The machine collapses its own footprint to pass a narrow gap and, folded, its structure becomes the gripper, so no separate hand has to be carried. Because the end bases never tilt, thrust and the tool's working attitude survive the shape change.

Mechanism. Equal opposite sides constrain each end base to keep its attitude while the limb tilts through a continuous 70-degree fold, so the tool face stays horizontal as the span shrinks from 270 mm to 180 mm - 67% of stretched. One motor, four racks, all limbs moving together, and the horizontal faces close on an object between them without any linkage dedicated to grasping. Dropping 12 links cut mass 10% versus the authors' earlier frame; the closer rotors now interfere aerodynamically, absorbed in software by a disturbance observer rather than in hardware.

Scale: organism 180 to 270 mm; proposed brick 60 to 160 mm.

References:
- Design and Control of an Actively Morphing Quadrotor with Vertically Foldable Arms (2025), arXiv:2508.02022

Notes. OVERLAP: the parallelogram itself is close to blk_single_dof_four_bar_finger_linkage, blk_four_bar_moment_arm_tendon_joint and blk_teleost_jaw_four_bar_linkage, and the concealed grasp surfaces echo blk_zero_gap_overlapping_mortise_fingertips (here too the mating face of parts that already exist does the gripping). New to the library: an attitude-preserving collapse that shrinks the end-effector footprint by a third so a wide tool can enter a gap, with the tool staying square to its task throughout. EVIDENCE: the fetched text describes the prototype's geometry and mass but never a printing or machining route, so both evidence lists are empty. ACTUATION: 'passive' is listed only because the paper reviews elastic frames that fold automatically under reduced thrust; its own prototype is purely motor-driven. SCALE CHOICE: bio_scale_mm is the source's robot limb span (180-270 mm), no organism reported; print_scale_mm maps the same parallelogram to finger-scale links of 60-160 mm, which a printed gripper can fold inside a palm without going below the nozzle limit. DOUBT: most of the paper is flight control - sliding-mode law, disturbance observer, inertia bookkeeping - none of which transfers to a brick; keep only the linkage geometry and the fold angle. RESTRICTED=false: third-party arXiv preprint, no DOIs written from memory (doi null; arXiv id copied from the hit list).
