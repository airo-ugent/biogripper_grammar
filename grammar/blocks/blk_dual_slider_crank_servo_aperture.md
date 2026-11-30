---
id: blk_dual_slider_crank_servo_aperture
name: Dual slider-crank servo aperture adjustment
organism: none (purely engineered parallel-jaw gripper transmission)
structure: A two-finger parallel jaw whose each finger carries a slider-crank, both
  cranks driven from one hobby servo (MG996R) on the robot's wrist axis, so servo
  angle maps directly to finger spacing. The gripper is mounted on the moving platform
  of a delta arm whose motor-to-arm couplings and ball-joint end fittings were printed.
function: Sets the finger spacing to the size of the object measured by the camera
  before the arm moves there, so the jaw arrives pre-sized and closes on the object
  rather than searching for it.
mechanism: Servo rotation is converted into symmetric translation of the two jaws
  by the two cranks, giving a parallel approach over the crank's stroke; the aperture
  is a pure function of the commanded angle, so object size feeds forward into grip
  geometry. This is the underactuated alternative to the tactile force loop of the
  other cards in this seed.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 50.0
- 120.0
fdm_evidence:
- Motor couplings and ball-joint end fittings for the arm links, material and printer
  unstated (source says only 'a 3D printing machine'), Phuong, Cong & Hiep 2023
other_print_evidence:
- Gripper with dual slider-cranks on the delta end-effector, fabrication process not
  stated, Phuong, Cong & Hiep 2023
actuation:
- servo
- other
parameters:
- name: crank arms per jaw
  min: 1
  max: 2
  unit: count
  note: two slider-cranks used, one per finger, driven from a single servo
- name: jaw drive servo
  min: 1
  max: 1
  unit: count
  note: MG996R used only to set finger spacing
- name: aperture actuation motor option
  min: 1
  max: 1
  unit: count
  note: 'text is inconsistent: a fourth NEMA 23 stepper on the moving platform is
    also described as turning the gripper, flange 57 mm, 2.2 N-m holding torque at
    under 300 rpm'
- name: upper arm length (host delta link)
  min: 380
  max: 380
  unit: mm
  note: robot-scale, not gripper-scale; carried for context only
- name: lower arm length (host delta link)
  min: 150
  max: 150
  unit: mm
  note: robot-scale
- name: joint angle limit
  min: -40
  max: 80
  unit: deg
  note: delta arm joint limits, i.e. -2pi/9 to 4pi/9; the jaw crank limit is not given
- name: finger spacing range
  min: null
  max: null
  unit: mm
  note: the source sizes the aperture to the detected object but never gives the stroke
references:
- doi: 10.5937/fme2301099p
  arxiv: null
  title: Design a low-cost delta robot arm for pick and place applications based on
    computer vision
  year: 2023
  resolved: true
- doi: 10.1109/csitss67709.2025.11293987
  arxiv: null
  title: Design and Development of 5 DOF Robotic Arm with Parallel Jaw Gripper
  year: 2025
  resolved: true
tags:
- grasp
- capture
- reach
confidence: 0.62
status: rejected
restricted: false
notes: 'Overlap: strong with blk_single_dof_four_bar_finger_linkage, blk_single_servo_linkage_coupled_finger
  and blk_equal_displacement_tendon_coupling - a curator will most likely call this
  a merge, not a new brick. Its distinct content is the pre-sizing rule (open the
  jaw to the imaged object size before travel) and the symmetric dual-crank layout
  driven by a named servo. Print evidence is weak by design: the 2023 paper prints
  only arm couplings with no material named, so that entry is flagged as material-unstated
  rather than promoted into a PLA claim; the 2025 5-DOF arm is abstract-only and states
  PLA and Wi-Fi servo control but no joint, horn or force detail. bio_scale_mm [0,0]
  is a placeholder (no organism); print_scale_mm 50-120 mm is my proposal for a jaw
  module on a cobot wrist.'
provenance:
  query: Feetech STS3215 servo low-cost gripper arm
  seed: v025
  source: s2
  worker: v025
  batch: 2
---

# Dual slider-crank servo aperture adjustment

Organism: none (purely engineered parallel-jaw gripper transmission).

Structure. A two-finger parallel jaw whose each finger carries a slider-crank, both cranks driven from one hobby servo (MG996R) on the robot's wrist axis, so servo angle maps directly to finger spacing. The gripper is mounted on the moving platform of a delta arm whose motor-to-arm couplings and ball-joint end fittings were printed.

Function. Sets the finger spacing to the size of the object measured by the camera before the arm moves there, so the jaw arrives pre-sized and closes on the object rather than searching for it.

Mechanism. Servo rotation is converted into symmetric translation of the two jaws by the two cranks, giving a parallel approach over the crank's stroke; the aperture is a pure function of the commanded angle, so object size feeds forward into grip geometry. This is the underactuated alternative to the tactile force loop of the other cards in this seed.

Scale: organism 0 to 0 mm; proposed brick 50 to 120 mm.

FDM evidence:
- Motor couplings and ball-joint end fittings for the arm links, material and printer unstated (source says only 'a 3D printing machine'), Phuong, Cong & Hiep 2023

Other print evidence (not FDM):
- Gripper with dual slider-cranks on the delta end-effector, fabrication process not stated, Phuong, Cong & Hiep 2023

References:
- Design a low-cost delta robot arm for pick and place applications based on computer vision (2023), doi:10.5937/fme2301099p
- Design and Development of 5 DOF Robotic Arm with Parallel Jaw Gripper (2025), doi:10.1109/csitss67709.2025.11293987

Notes. Overlap: strong with blk_single_dof_four_bar_finger_linkage, blk_single_servo_linkage_coupled_finger and blk_equal_displacement_tendon_coupling - a curator will most likely call this a merge, not a new brick. Its distinct content is the pre-sizing rule (open the jaw to the imaged object size before travel) and the symmetric dual-crank layout driven by a named servo. Print evidence is weak by design: the 2023 paper prints only arm couplings with no material named, so that entry is flagged as material-unstated rather than promoted into a PLA claim; the 2025 5-DOF arm is abstract-only and states PLA and Wi-Fi servo control but no joint, horn or force detail. bio_scale_mm [0,0] is a placeholder (no organism); print_scale_mm 50-120 mm is my proposal for a jaw module on a cobot wrist.
