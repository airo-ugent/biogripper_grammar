---
id: blk_membrane_enclosed_flexure_monolithic
name: Membrane-enclosed flexure monolithic finger
organism: None claimed by source (an engineering monolithic hinge; a vertebrate joint
  capsule enclosing a hinge, or an arthropod arthrodial membrane between sclerites,
  are the analogues, my analogy)
structure: An entire prosthetic hand is FDM-printed monolithically in TPU90 (Shore
  90A) on a large-volume printer, with membrane-enclosed flexure joints in each finger
  instead of bearings or pins, and enclosed hollow internal spaces whose size is set
  by slicer infill percentage.
function: The hand performs power, pinch and tripod grasps for activities of daily
  living, achieving a 21.5 N power-grip force and 1.3 s finger flexion at 253 g total
  weight, and kept its original function for at least 45,000 grasping cycles.
mechanism: Joint rotation is produced by selective bending of thin membrane ligaments
  between printed rigid-enough segments, so the hinge axis comes from geometry rather
  than a pin; the enclosing membrane seals the joint and the infill-tuned voids keep
  mass down. Cable-driven actuation with motors embedded in the hand (intrinsic actuation)
  pulls the fingers, and a synergy-based thumb motion gives the powered thumb its
  multi-posture opposition.
bio_scale_mm:
- 187.0
- 205.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence:
- Monolithic soft prosthetic hand fingers with membrane-enclosed flexure joints, TPU90
  Shore 90A printed by FDM on a FlashForge Guider II, Mohammadi 2020
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: design length cap (human male hand)
  min: 187
  max: 205
  unit: mm
  note: 'source target: smaller than 196 plus or minus 9 mm hand length'
- name: design breadth cap (human male hand)
  min: 97
  max: 115
  unit: mm
  note: 'source target: smaller than 106 plus or minus 9 mm hand breadth'
- name: whole-hand mass
  min: 253
  max: 253
  unit: g
  note: including embedded actuation and control, versus about 400 g average biological
    hand
- name: power-grip force
  min: 21.5
  max: 21.5
  unit: N
  note: below the 45-68 N ADL estimates the source cites
- name: finger flexion time
  min: 1.3
  max: 1.3
  unit: s
  note: within the 0.8-1.5 s closing-speed window the source targets
- name: durability
  min: 45000
  max: 45000
  unit: grasping cycles
  note: minimum demonstrated while keeping original function
- name: TPU shore hardness
  min: 90
  max: 90
  unit: Shore A
  note: TPU90 feedstock for the monolithic print
- name: enclosed void size
  min: null
  max: null
  unit: mm
  note: tuned by infill percentage in the slicer; no numeric range given in the text
    I read
references:
- doi: 10.1371/journal.pone.0232766
  arxiv: null
  title: A practical 3D-printed soft robotic prosthetic hand with multi-articulating
    capabilities
  year: 2020
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.85
status: verified
restricted: false
notes: Overlaps the flexure brick (blk_mammalian_digit_condylar_hinge_joint), blk_joint_capsule_ligament_yield_mount
  and blk_arthropod_arthrodial_membrane_hinge, and its thumb part overlaps blk_thumb_saddle_cmc_opposition_joint;
  it adds the rare combination of explicit FDM process plus material plus cycle-life
  numbers for a membrane-enclosed flexure finger, and the infill-as-void trick a template
  could parameterise. Only the first 20,000 characters were available, so joint membrane
  thickness and the thumb synergy detail are not captured and are not claimed. bio_scale_mm
  uses the human hand length the source cites as its size cap; print_scale_mm is the
  finger-brick span (60-150 mm) I propose inside that hand, since the whole hand prints
  as one part.
provenance:
  query: Dynamixel 3D printed gripper
  seed: v041
  source: openalex
  worker: v041
  batch: 2
---

# Membrane-enclosed flexure monolithic finger

Organism: None claimed by source (an engineering monolithic hinge; a vertebrate joint capsule enclosing a hinge, or an arthropod arthrodial membrane between sclerites, are the analogues, my analogy).

Structure. An entire prosthetic hand is FDM-printed monolithically in TPU90 (Shore 90A) on a large-volume printer, with membrane-enclosed flexure joints in each finger instead of bearings or pins, and enclosed hollow internal spaces whose size is set by slicer infill percentage.

Function. The hand performs power, pinch and tripod grasps for activities of daily living, achieving a 21.5 N power-grip force and 1.3 s finger flexion at 253 g total weight, and kept its original function for at least 45,000 grasping cycles.

Mechanism. Joint rotation is produced by selective bending of thin membrane ligaments between printed rigid-enough segments, so the hinge axis comes from geometry rather than a pin; the enclosing membrane seals the joint and the infill-tuned voids keep mass down. Cable-driven actuation with motors embedded in the hand (intrinsic actuation) pulls the fingers, and a synergy-based thumb motion gives the powered thumb its multi-posture opposition.

Scale: organism 187 to 205 mm; proposed brick 60 to 150 mm.

FDM evidence:
- Monolithic soft prosthetic hand fingers with membrane-enclosed flexure joints, TPU90 Shore 90A printed by FDM on a FlashForge Guider II, Mohammadi 2020

References:
- A practical 3D-printed soft robotic prosthetic hand with multi-articulating capabilities (2020), doi:10.1371/journal.pone.0232766

Notes. Overlaps the flexure brick (blk_mammalian_digit_condylar_hinge_joint), blk_joint_capsule_ligament_yield_mount and blk_arthropod_arthrodial_membrane_hinge, and its thumb part overlaps blk_thumb_saddle_cmc_opposition_joint; it adds the rare combination of explicit FDM process plus material plus cycle-life numbers for a membrane-enclosed flexure finger, and the infill-as-void trick a template could parameterise. Only the first 20,000 characters were available, so joint membrane thickness and the thumb synergy detail are not captured and are not claimed. bio_scale_mm uses the human hand length the source cites as its size cap; print_scale_mm is the finger-brick span (60-150 mm) I propose inside that hand, since the whole hand prints as one part.
