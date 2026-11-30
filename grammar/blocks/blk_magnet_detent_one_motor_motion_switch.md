---
id: blk_magnet_detent_one_motor_motion_switch
name: Magnet detent one-motor motion switch
organism: None surveyed (engineered torque-limiting detent; the source names no organism)
structure: Each finger unit rides a linear rail and is geared through a roller chain
  to one motor; its body is pressed onto its base by a ring of magnets (three in one
  finger, four in the other) and carries a sawtooth collar with the same tooth count,
  with a pawl on the base. Stoppers on the gripper body limit how far the units can
  translate.
function: 'Gives a two-finger gripper two distinct motions from a single motor: close
  to grasp, and, once the fingers are fully open, spin each finger about its own long
  axis to bring a different contact surface to the front, yielding nine grasp shapes
  with no second actuator and no tool change.'
mechanism: Up to the stopper the chain tension only translates the units, because
  the shaft torque on the body stays below the magnetic holding torque. Driving further
  past the fully open stop raises shaft torque above that attraction, so the body
  breaks free and steps to the next magnet index while the base stays put. A pawl
  makes the spin possible in one direction only, which is the authors' guard against
  a surface change under grasp load, and the magnet detent rather than friction sets
  the switching threshold, so the joint does not wear out.
bio_scale_mm:
- 60.0
- 140.0
print_scale_mm:
- 60.0
- 130.0
fdm_evidence: []
other_print_evidence:
- Rigid PLA finger faces (flat, convex, concave) and a deformable flat face of silicone
  Dragon Skin 30; build process not stated in the text read, Nishimura 2024
actuation:
- servo
- passive
parameters:
- name: servo_model
  min: null
  max: null
  unit: null
  note: Dynamixel XM430-350R named in the CAD figure; one motor drives both the translate
    and the axis-rotation motion
- name: finger_surfaces
  min: 3
  max: 4
  unit: count
  note: 'per finger: flat, convex, concave rigid faces, plus one compliant face on
    the four-sided finger'
- name: detent_indices
  min: 3
  max: 4
  unit: count
  note: magnets in circular symmetry in the finger body, one per surface; a single
    magnet in each base presses the body on
- name: ratchet_teeth
  min: 3
  max: 4
  unit: count
  note: equals the surface count, so the pawl drops only with a face square to the
    object
- name: grasp_configurations
  min: 9
  max: 9
  unit: count
  note: distinct surface pairings reported for the 3-by-4 finger combination after
    symmetry
- name: object_mass
  min: 5
  max: null
  unit: kg
  note: functional requirement is to grasp objects heavier than 5 kg; no upper bound
    stated
- name: object_thickness
  min: null
  max: 1
  unit: mm
  note: 'the other half of the stated requirement: sheets thinner than 1 mm'
- name: switch_threshold_torque
  min: null
  max: null
  unit: N mm
  note: set by magnet attraction against shaft torque; the sprocket and gear pitch
    radii appear only as symbols in the statics, with no numbers in the text read
references:
- doi: 10.1109/lra.2024.3376953
  arxiv: null
  title: Single-Motor Robotic Gripper With Multi-Surface Fingers for Variable Grasping
    Configurations
  year: 2024
  resolved: true
- doi: 10.1109/iros58592.2024.10802532
  arxiv: '2403.12502'
  title: Under-actuated Robotic Gripper with Multiple Grasping Modes Inspired by Human
    Finger
  year: 2024
  resolved: true
tags:
- grasp
- lock
- conform
confidence: 0.7
status: parked
restricted: false
notes: 'Servo-integration content: names XM430-350R, which matches xm430_w350 in hardware/servos.yaml.
  The same end-stop-then-overload trick appears in the Li 2024 gripper with a tension
  spring between finger base and palm instead of magnets (its rack r slips the base
  outward once the driven linkage hits its rotation limit), so the card states one
  mechanism with two independent implementations. bio_scale_mm is not a biological
  size: no organism appears in either source, so it is the finger-unit scale I propose
  from the stated 5 kg duty; print_scale_mm is the same unit scaled to our 5-150 mm
  envelope. Overlap: brick ratchet (blk_bird_tendon_lock) uses a pawl to hold a posture,
  not to select a motion; blk_beetle_wing_over_centre_self_locking_joint and blk_bistable_snap_through_wrist_orientation_latch
  are the nearest discrete-state latches and this adds a torque threshold that routes
  one input into two outputs. Doubts: the extract stops mid-statics, so the fabrication
  and test sections are unread and no print process is stated; the real build needs
  a roller chain, sprockets, linear rails and magnets, none printable, so a brick
  here is only the printed finger body, detent collar and pawl with magnet pockets;
  the printed pawl and collar are the wear point, and the source already rejects friction-based
  switching for wearing out, so PLA teeth need a hard counter-surface or a steel pawl.
  The authors note the same risk in the other direction: a large grasp force can look
  like the open-stop condition and trip a surface change, which is why the ratchet
  exists.'
provenance:
  query: single motor multi-finger gripper linkage
  seed: k014
  source: openalex
  worker: k014
  batch: 2
---

# Magnet detent one-motor motion switch

Organism: None surveyed (engineered torque-limiting detent; the source names no organism).

Structure. Each finger unit rides a linear rail and is geared through a roller chain to one motor; its body is pressed onto its base by a ring of magnets (three in one finger, four in the other) and carries a sawtooth collar with the same tooth count, with a pawl on the base. Stoppers on the gripper body limit how far the units can translate.

Function. Gives a two-finger gripper two distinct motions from a single motor: close to grasp, and, once the fingers are fully open, spin each finger about its own long axis to bring a different contact surface to the front, yielding nine grasp shapes with no second actuator and no tool change.

Mechanism. Up to the stopper the chain tension only translates the units, because the shaft torque on the body stays below the magnetic holding torque. Driving further past the fully open stop raises shaft torque above that attraction, so the body breaks free and steps to the next magnet index while the base stays put. A pawl makes the spin possible in one direction only, which is the authors' guard against a surface change under grasp load, and the magnet detent rather than friction sets the switching threshold, so the joint does not wear out.

Scale: organism 60 to 140 mm; proposed brick 60 to 130 mm.

Other print evidence (not FDM):
- Rigid PLA finger faces (flat, convex, concave) and a deformable flat face of silicone Dragon Skin 30; build process not stated in the text read, Nishimura 2024

References:
- Single-Motor Robotic Gripper With Multi-Surface Fingers for Variable Grasping Configurations (2024), doi:10.1109/lra.2024.3376953
- Under-actuated Robotic Gripper with Multiple Grasping Modes Inspired by Human Finger (2024), doi:10.1109/iros58592.2024.10802532

Notes. Servo-integration content: names XM430-350R, which matches xm430_w350 in hardware/servos.yaml. The same end-stop-then-overload trick appears in the Li 2024 gripper with a tension spring between finger base and palm instead of magnets (its rack r slips the base outward once the driven linkage hits its rotation limit), so the card states one mechanism with two independent implementations. bio_scale_mm is not a biological size: no organism appears in either source, so it is the finger-unit scale I propose from the stated 5 kg duty; print_scale_mm is the same unit scaled to our 5-150 mm envelope. Overlap: brick ratchet (blk_bird_tendon_lock) uses a pawl to hold a posture, not to select a motion; blk_beetle_wing_over_centre_self_locking_joint and blk_bistable_snap_through_wrist_orientation_latch are the nearest discrete-state latches and this adds a torque threshold that routes one input into two outputs. Doubts: the extract stops mid-statics, so the fabrication and test sections are unread and no print process is stated; the real build needs a roller chain, sprockets, linear rails and magnets, none printable, so a brick here is only the printed finger body, detent collar and pawl with magnet pockets; the printed pawl and collar are the wear point, and the source already rejects friction-based switching for wearing out, so PLA teeth need a hard counter-surface or a steel pawl. The authors note the same risk in the other direction: a large grasp force can look like the open-stop condition and trip a surface change, which is why the ratchet exists.
