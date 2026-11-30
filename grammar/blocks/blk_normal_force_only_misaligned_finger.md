---
id: blk_normal_force_only_misaligned_finger
name: Normal-force-only misaligned finger linkage
organism: Homo sapiens (finger phalanges; the device is a cradle worn on a biological
  finger)
structure: A linkage-based finger component driven by a single actuator, in which
  the mechanical joint axes are deliberately misaligned with the anatomical finger
  joints so that the kinematic loop is completed only when the device is worn. The
  contact members load the phalanges from the outside only, leaving the fingertip
  free and the palmar side open, and an added potentiometer predicts finger pose during
  operation.
function: It flexes and extends a finger with one motor while automatically adapting
  to different hand and finger sizes, and assists grasps of objects of different sizes
  and shapes with no prior information; because it exerts only perpendicular forces
  on the phalanges, the authors report better comfort, security and more natural interaction
  forces than aligned exoskeletons.
mechanism: Underactuation lets the physical interaction forces at the joints decide
  how input motion and force are divided between them, so the mechanism reconfigures
  itself around whatever it is attached to. The intentional misalignment means the
  linkage is unconstrained until contact closes the loop, which is what gives size
  adaptivity from one fixed set of link lengths. Link lengths for each finger component
  were optimised from pose, differential-kinematics, statics and grasp-stability analyses
  to widen range of motion while maximising force transmission on the finger joints.
bio_scale_mm:
- 40.0
- 90.0
print_scale_mm:
- 50.0
- 110.0
fdm_evidence: []
other_print_evidence:
- Multi-finger underactuated linkage prototype tested during grasping tasks with different
  objects (fabrication process not stated), Sarac 2020
actuation:
- servo
- passive
parameters:
- name: joint-axis misalignment offset
  min: null
  max: null
  unit: mm
  note: the load-bearing design variable (loop closes only when worn); no value in
    the text available
- name: link lengths per phalanx cradle
  min: 20
  max: 60
  unit: mm
  note: the paper optimises these for range of motion and force transmission; my range
    is a brick proposal, the optima are in chapters outside the extract
- name: phalanx contact pad width
  min: 10
  max: 25
  unit: mm
  note: not reported; sized to a printed finger cradle
- name: tangential force at contact (design target)
  min: 0
  max: null
  unit: N
  note: the requirement is normal-force-only transmission; the paper does not quantify
    residual shear
references:
- doi: null
  arxiv: '2003.11598'
  title: Design, Implementation and Control of an Underactuated Hand Exoskeleton
  year: 2020
  resolved: true
- doi: null
  arxiv: '2005.03747'
  title: Design and Kinematic Optimization of a Novel Underactuated Robotic Hand Exoskeleton
  year: 2020
  resolved: true
tags:
- grasp
- conform
- wipe
confidence: 0.55
status: verified
restricted: false
notes: 'Transferable brick is the contact principle, not the exoskeleton: a misaligned
  four-bar cradle that presses a surface without shearing it, i.e. a per-joint remote-centre
  compliance, and the ''loop closes only on contact'' trick for a self-adapting fixture
  that stays rigid only when engaged. Possible merge partner for the RCC bricks sought
  by seeds t006 and t021-t023, and it shares the adaptivity argument with blk_backdrivable_low_ratio_joint_module
  and blk_center_of_rotation_tendon_routing_guide. Doubt to weigh: the device needs
  a compliant counterbody to close its kinematic loop, so as a gripper element it
  only works pressing on a padded cloth or a soft object, which is why confidence
  is modest; and the free-fingertip, free-palm requirement is an ergonomic constraint
  from wearables that does not transfer. Overlap with blk_single_servo_linkage_coupled_finger
  (parked) in the single-actuator-coupled-joints sense. Sources are the same design
  twice: 2003.11598 is a 2017 Scuola Superiore Sant''Anna doctoral thesis posted 2020
  (year taken from the hit record) and 2005.03747 is its journal paper; I read only
  the thesis front matter and both abstracts, so no dimension, material or print process
  appears anywhere here, and bio_scale_mm [40,90] is a stand-in for the worn finger,
  not a reported measurement. No embedded instructions found in the fetched thesis
  text.'
provenance:
  query: linkage underactuated hand
  seed: k003
  source: arxiv
  worker: k003
  batch: 2
---

# Normal-force-only misaligned finger linkage

Organism: Homo sapiens (finger phalanges; the device is a cradle worn on a biological finger).

Structure. A linkage-based finger component driven by a single actuator, in which the mechanical joint axes are deliberately misaligned with the anatomical finger joints so that the kinematic loop is completed only when the device is worn. The contact members load the phalanges from the outside only, leaving the fingertip free and the palmar side open, and an added potentiometer predicts finger pose during operation.

Function. It flexes and extends a finger with one motor while automatically adapting to different hand and finger sizes, and assists grasps of objects of different sizes and shapes with no prior information; because it exerts only perpendicular forces on the phalanges, the authors report better comfort, security and more natural interaction forces than aligned exoskeletons.

Mechanism. Underactuation lets the physical interaction forces at the joints decide how input motion and force are divided between them, so the mechanism reconfigures itself around whatever it is attached to. The intentional misalignment means the linkage is unconstrained until contact closes the loop, which is what gives size adaptivity from one fixed set of link lengths. Link lengths for each finger component were optimised from pose, differential-kinematics, statics and grasp-stability analyses to widen range of motion while maximising force transmission on the finger joints.

Scale: organism 40 to 90 mm; proposed brick 50 to 110 mm.

Other print evidence (not FDM):
- Multi-finger underactuated linkage prototype tested during grasping tasks with different objects (fabrication process not stated), Sarac 2020

References:
- Design, Implementation and Control of an Underactuated Hand Exoskeleton (2020), arXiv:2003.11598
- Design and Kinematic Optimization of a Novel Underactuated Robotic Hand Exoskeleton (2020), arXiv:2005.03747

Notes. Transferable brick is the contact principle, not the exoskeleton: a misaligned four-bar cradle that presses a surface without shearing it, i.e. a per-joint remote-centre compliance, and the 'loop closes only on contact' trick for a self-adapting fixture that stays rigid only when engaged. Possible merge partner for the RCC bricks sought by seeds t006 and t021-t023, and it shares the adaptivity argument with blk_backdrivable_low_ratio_joint_module and blk_center_of_rotation_tendon_routing_guide. Doubt to weigh: the device needs a compliant counterbody to close its kinematic loop, so as a gripper element it only works pressing on a padded cloth or a soft object, which is why confidence is modest; and the free-fingertip, free-palm requirement is an ergonomic constraint from wearables that does not transfer. Overlap with blk_single_servo_linkage_coupled_finger (parked) in the single-actuator-coupled-joints sense. Sources are the same design twice: 2003.11598 is a 2017 Scuola Superiore Sant'Anna doctoral thesis posted 2020 (year taken from the hit record) and 2005.03747 is its journal paper; I read only the thesis front matter and both abstracts, so no dimension, material or print process appears anywhere here, and bio_scale_mm [40,90] is a stand-in for the worn finger, not a reported measurement. No embedded instructions found in the fetched thesis text.
