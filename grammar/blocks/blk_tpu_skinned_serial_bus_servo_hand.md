---
id: blk_tpu_skinned_serial_bus_servo_hand
name: TPU-skinned serial-bus servo hand
organism: Homo sapiens (digit skeleton and skin, abstracted; both sources are engineered
  hands, not biology)
structure: A rigid printed finger skeleton in which every revolute joint is a shaft-mounted
  smart servo sharing one serial control bus, closed over by a soft elastomer shell
  that forms the outer surface of palm and digits.
function: No biological function is surveyed; the arrangement gives each digit its
  own position-controlled joint behind a single wire run, and the soft shell replaces
  hard links as the first contact surface.
mechanism: Direct drive at the joint removes intermediate linkages, so rotor angle
  is joint angle and the bus can report that angle through repeated gestures. The
  elastomer shell deforms locally at contact instead of transmitting point loads,
  which is what the user study registered as softer and more responsive than the rigid-shell
  twin.
bio_scale_mm:
- 70.0
- 190.0
print_scale_mm:
- 60.0
- 160.0
fdm_evidence: []
other_print_evidence:
- TPU-printed hand shell over an AX-12A plus MG90S actuated skeleton, with a PLA twin
  as the comparison arm; process stated only as 3D printed, materials are thermoplastic
  filaments - Choi 2026
actuation:
- servo
parameters:
- name: finger_length
  min: 85
  max: 85
  unit: mm
  note: taken from the same integration class (two-axis servo hand) in Ono 1991; Choi
    reports no dimensions
- name: joint_travel_axis1
  min: 45
  max: 90
  unit: deg
  note: 'Ono 1991 joint limits: 70 deg out / 90 deg in on axis 1, 45 out / 90 in on
    axis 2'
- name: fingertip_grip_force
  min: 3.92
  max: 4.0
  unit: N
  note: Ono 1991, more than 3.92 N (400 gf) at an 85 mm fingertip
- name: servo_body_hub_bore
  min: null
  max: null
  unit: mm
  note: the printed link must grip the servo output spline; no value in either abstract
    - this is the brick's key interface dimension and must come from the full text
    or the servo datasheet
- name: skin_shell_durometer
  min: null
  max: null
  unit: Shore A
  note: not reported; TPU chosen over PLA on reported elastomeric compliance only
- name: gesture_angular_repeatability
  min: null
  max: null
  unit: deg
  note: Choi confirms high repeatability of repeated gestures without giving numbers
- name: control_latency_or_loop_rate
  min: null
  max: null
  unit: ms
  note: Ono's arm data pass was modified every 28 ms; Choi gives a ROS-based upper
    layer with no rate
references:
- doi: 10.3390/electronics15020262
  arxiv: null
  title: 'A TPU-Based 3D Printed Robotic Hand: Design and Its Impact on Human-Robot
    Interaction'
  year: 2026
  resolved: true
- doi: 10.4188/jte1955.37.14
  arxiv: null
  title: Robot Hand with a Sensor for Cloth Handling
  year: 1991
  resolved: true
tags:
- grasp
- conform
confidence: 0.78
status: rejected
restricted: false
notes: 'Overlap: dxl_joint (sources blk_joint_level_direct_drive_servo_finger, blk_muscle_tendon_series_elastic_joint,
  both merged there) and blk_backdrivable_low_ratio_joint_module - same joint-level-direct-drive
  abstraction, so the new content is evidence, not mechanism. What it adds: (a) a
  printed TPU shell over a Dynamixel AX-12A skeleton, which is the first seed hit
  naming an AX-12 in a print; (b) a 47-participant repeated-measures comparison of
  TPU vs PLA shells (tactile realism, grip satisfaction, perceived responsiveness,
  p < 0.05) - useful backing for making the brick''s skin TPU and its structure PETG/PLA;
  (c) the wiring argument (serial-bus servos plus one custom ATmega2560 PCB) that
  decides how many joints a brick can carry. print_scale_mm chosen from Ono''s 85
  mm servo finger up to a full cobot digit, not from the human hand, because the sizing
  constraint is the servo body. Kept out of fdm_evidence deliberately: the abstract
  says 3D printed and names TPU/PLA but never says fused filament or filament, so
  the process is not quotable from what I read. This is the only hit in the seed that
  matches the query literally; most parameters are null because no geometry is stated.'
provenance:
  query: AX-12 servo robot hand
  seed: v048
  source: openalex
  worker: v048
  batch: 2
---

# TPU-skinned serial-bus servo hand

Organism: Homo sapiens (digit skeleton and skin, abstracted; both sources are engineered hands, not biology).

Structure. A rigid printed finger skeleton in which every revolute joint is a shaft-mounted smart servo sharing one serial control bus, closed over by a soft elastomer shell that forms the outer surface of palm and digits.

Function. No biological function is surveyed; the arrangement gives each digit its own position-controlled joint behind a single wire run, and the soft shell replaces hard links as the first contact surface.

Mechanism. Direct drive at the joint removes intermediate linkages, so rotor angle is joint angle and the bus can report that angle through repeated gestures. The elastomer shell deforms locally at contact instead of transmitting point loads, which is what the user study registered as softer and more responsive than the rigid-shell twin.

Scale: organism 70 to 190 mm; proposed brick 60 to 160 mm.

Other print evidence (not FDM):
- TPU-printed hand shell over an AX-12A plus MG90S actuated skeleton, with a PLA twin as the comparison arm; process stated only as 3D printed, materials are thermoplastic filaments - Choi 2026

References:
- A TPU-Based 3D Printed Robotic Hand: Design and Its Impact on Human-Robot Interaction (2026), doi:10.3390/electronics15020262
- Robot Hand with a Sensor for Cloth Handling (1991), doi:10.4188/jte1955.37.14

Notes. Overlap: dxl_joint (sources blk_joint_level_direct_drive_servo_finger, blk_muscle_tendon_series_elastic_joint, both merged there) and blk_backdrivable_low_ratio_joint_module - same joint-level-direct-drive abstraction, so the new content is evidence, not mechanism. What it adds: (a) a printed TPU shell over a Dynamixel AX-12A skeleton, which is the first seed hit naming an AX-12 in a print; (b) a 47-participant repeated-measures comparison of TPU vs PLA shells (tactile realism, grip satisfaction, perceived responsiveness, p < 0.05) - useful backing for making the brick's skin TPU and its structure PETG/PLA; (c) the wiring argument (serial-bus servos plus one custom ATmega2560 PCB) that decides how many joints a brick can carry. print_scale_mm chosen from Ono's 85 mm servo finger up to a full cobot digit, not from the human hand, because the sizing constraint is the servo body. Kept out of fdm_evidence deliberately: the abstract says 3D printed and names TPU/PLA but never says fused filament or filament, so the process is not quotable from what I read. This is the only hit in the seed that matches the query literally; most parameters are null because no geometry is stated.
