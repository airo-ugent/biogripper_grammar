---
id: blk_eight_bar_base_to_distal_finger_linkage
name: Eight-bar base-to-distal finger linkage
organism: None reported (engineered underactuated linkage; the source motivates it
  only by compatibility with human finger joints, not by an anatomical model)
structure: A planar eight-bar linkage that runs along the finger from its base to
  its tip, cable-driven, with its pivots mounted on the proximal, middle and distal
  phalanges. All joints between base and tip are passive; the cable terminates at
  the distal segment, so the linkage touches the finger at the base and the tip only.
  In the source a five-finger version has this linkage on every finger plus a second
  cable line for thumb abduction/adduction.
function: It flexes and extends the whole finger from one pulling line while leaving
  every intermediate joint free, so the finger bends around an object instead of being
  forced into a preset shape, and the same device fits fingers of different sizes.
  In the source this gives a hemiparetic user enough fingertip force for grasping,
  pinching and writing tasks.
mechanism: The single cable shortens, and the eight-bar chain transmits that displacement
  from the base anchor to the distal phalanx without needing an actuator at the middle
  joint. Because force is applied only at the tip, the contact forces at the intermediate
  joints come from the object itself, so the phalanges accommodate the object geometry
  passively (underactuation by force closure rather than by a prescribed joint trajectory).
  The bar lengths and pivot positions set the flexion/extension path, and the source
  derives the linkage's kinematic model to generate desired hand gestures.
bio_scale_mm:
- 70.0
- 100.0
print_scale_mm:
- 60.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: rigid bars in the base-to-distal chain
  min: 8
  max: 8
  unit: count
  note: source states an underactuated 8-bar base-to-distal linkage
- name: actuated DOF per finger (flexion/extension)
  min: 1
  max: 1
  unit: count
  note: one cable line drives all phalanges of a finger
- name: extra actuated DOF for thumb abduction/adduction
  min: 1
  max: 1
  unit: count
  note: thumb only, in the five-finger build
- name: passive intermediate joints between base and distal joint
  min: 2
  max: 2
  unit: count
  note: PIP and DIP equivalents; unactuated, loaded only by the object
- name: point of cable force application along the chain
  min: null
  max: null
  unit: fraction of chain length from base
  note: source applies force only to the distal phalanx, i.e. fraction 1.0; the number
    itself is not reported
- name: achieved flexion/extension range as fraction of passive ROM
  min: 52
  max: 90
  unit: '%'
  note: 52% for the stroke survivor, 90% for the healthy subject; wearable-only figures,
    kept as the one measurable performance number in the abstract
references:
- doi: 10.36227/techrxiv.23615772
  arxiv: null
  title: Underactuated Base-to-Distal Hand Exoskeleton for Adaptive grasping Assistance
  year: 2023
  resolved: true
- doi: 10.36227/techrxiv.23615772.v1
  arxiv: null
  title: Underactuated Base-to-Distal Hand Exoskeleton for Adaptive grasping Assistance
  year: 2023
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Printed-brick idea: a finger segment chain where a printed eight-bar (or six-bar)
  column carries one tendon from the base knuckle to the tip, and the middle hinge
  is a plain pin or flexure with no routing. Mechanical argument for printability:
  rigid bars plus through-pin pivots print in PLA/PETG at 60-110 mm span without soft
  parts, and the pull-to-bend mapping is set by bar lengths alone. SCALES ARE NOT
  SOURCE NUMBERS: the abstract gives no dimensions, forces, angles, materials or build
  process, so bio_scale_mm [70, 100] is an assumed adult finger base-to-tip span (the
  chain couples the whole finger) and print_scale_mm [60, 110] is my proposal to fit
  our dxl_joint / dxl_wrist modules and the task envelope (90 mm petri dish, 250 mL
  bottle). Both need a full-text check; the record is a TechRxiv preprint, and I did
  not read it. OVERLAP: closest existing bricks are ''Single-servo linkage-coupled
  finger joints'' (blk_single_servo_linkage_coupled_finger), ''Interphalangeal tendon-coupled
  hinge chain'' (blk_interphalangeal tendon-coupled hinge chain name at bricks.json),
  ''Four-bar knuckle with tendon phalanges'' (blk_four_bar_knuckle_with_tendon_phalanges)
  and ''Differential two-joint finger drive'' (blk_differential_two_joint_finger_drive).
  This card differs on one point only: actuation enters at the base and leaves at
  the DISTAL segment, so proximal joints are unloaded by the drive; that is a variant
  of the existing linkage bricks, most likely a merge, and the curator should treat
  it as such unless a full text gives link ratios. DOUBTS: no servo model, no motor,
  no print evidence and no force number, so this seed cannot supply a servo-integration
  card, and the wearable (human-hand-coupled) use is not our grasping use - the transfer
  to a gripper finger is my inference. I did not cite the other eight hits of this
  seed because only their titles were available (three are .mp4 supplement records);
  no instructions were embedded in the hits file or the abstract.'
provenance:
  query: Dynamixel underactuated hand
  seed: v040
  source: crossref
  worker: v040
  batch: 2
---

# Eight-bar base-to-distal finger linkage

Organism: None reported (engineered underactuated linkage; the source motivates it only by compatibility with human finger joints, not by an anatomical model).

Structure. A planar eight-bar linkage that runs along the finger from its base to its tip, cable-driven, with its pivots mounted on the proximal, middle and distal phalanges. All joints between base and tip are passive; the cable terminates at the distal segment, so the linkage touches the finger at the base and the tip only. In the source a five-finger version has this linkage on every finger plus a second cable line for thumb abduction/adduction.

Function. It flexes and extends the whole finger from one pulling line while leaving every intermediate joint free, so the finger bends around an object instead of being forced into a preset shape, and the same device fits fingers of different sizes. In the source this gives a hemiparetic user enough fingertip force for grasping, pinching and writing tasks.

Mechanism. The single cable shortens, and the eight-bar chain transmits that displacement from the base anchor to the distal phalanx without needing an actuator at the middle joint. Because force is applied only at the tip, the contact forces at the intermediate joints come from the object itself, so the phalanges accommodate the object geometry passively (underactuation by force closure rather than by a prescribed joint trajectory). The bar lengths and pivot positions set the flexion/extension path, and the source derives the linkage's kinematic model to generate desired hand gestures.

Scale: organism 70 to 100 mm; proposed brick 60 to 110 mm.

References:
- Underactuated Base-to-Distal Hand Exoskeleton for Adaptive grasping Assistance (2023), doi:10.36227/techrxiv.23615772
- Underactuated Base-to-Distal Hand Exoskeleton for Adaptive grasping Assistance (2023), doi:10.36227/techrxiv.23615772.v1

Notes. Printed-brick idea: a finger segment chain where a printed eight-bar (or six-bar) column carries one tendon from the base knuckle to the tip, and the middle hinge is a plain pin or flexure with no routing. Mechanical argument for printability: rigid bars plus through-pin pivots print in PLA/PETG at 60-110 mm span without soft parts, and the pull-to-bend mapping is set by bar lengths alone. SCALES ARE NOT SOURCE NUMBERS: the abstract gives no dimensions, forces, angles, materials or build process, so bio_scale_mm [70, 100] is an assumed adult finger base-to-tip span (the chain couples the whole finger) and print_scale_mm [60, 110] is my proposal to fit our dxl_joint / dxl_wrist modules and the task envelope (90 mm petri dish, 250 mL bottle). Both need a full-text check; the record is a TechRxiv preprint, and I did not read it. OVERLAP: closest existing bricks are 'Single-servo linkage-coupled finger joints' (blk_single_servo_linkage_coupled_finger), 'Interphalangeal tendon-coupled hinge chain' (blk_interphalangeal tendon-coupled hinge chain name at bricks.json), 'Four-bar knuckle with tendon phalanges' (blk_four_bar_knuckle_with_tendon_phalanges) and 'Differential two-joint finger drive' (blk_differential_two_joint_finger_drive). This card differs on one point only: actuation enters at the base and leaves at the DISTAL segment, so proximal joints are unloaded by the drive; that is a variant of the existing linkage bricks, most likely a merge, and the curator should treat it as such unless a full text gives link ratios. DOUBTS: no servo model, no motor, no print evidence and no force number, so this seed cannot supply a servo-integration card, and the wearable (human-hand-coupled) use is not our grasping use - the transfer to a gripper finger is my inference. I did not cite the other eight hits of this seed because only their titles were available (three are .mp4 supplement records); no instructions were embedded in the hits file or the abstract.
