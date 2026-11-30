---
id: blk_gear_loaded_backdrivable_servo_joint
name: Gear-loaded backdrivable servo joint
organism: None reported - DYNAMIXEL XL-330-288T smart servo forming the joints of
  a 3D-printed miniature leader arm
structure: Each joint is one off-the-shelf smart servo clamped between 3D-printed
  link yokes, so the actuator package doubles as the joint bearing, the encoder and
  the torque element, with its built-in encoder sitting exactly on the joint axis.
  No separate position sensor, transmission or Bowden run is needed at the joint.
function: It turns the operator's hand motion into absolute joint angles that are
  forwarded straight to the follower arm, while the actuator's internal resistance
  damps the device so it feels stable rather than floppy. In the source it is what
  makes a kinematically isomorphic hand-controller workable for demonstration collection.
mechanism: The highest gear-ratio variant of the servo family is chosen on purpose,
  because with the motors unpowered the gear friction is the only torque opposing
  gravity and it acts as natural damping. Encoder resolution of 0.088 mechanical degree
  over 12 bits is fine enough to command follower joints directly with no inverse
  kinematics. So the usual drawback of a geared joint - lost backdrivability - is
  used here as a passive stabilising element.
bio_scale_mm:
- 30.0
- 45.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence:
- 3D-printed links and motor housings of the leader arms for Franka, UR5 and xArm,
  printer and material unstated, Wu et al. 2023 (arXiv 2309.13037)
actuation:
- servo
- passive
parameters:
- name: joint encoder resolution
  min: 0.088
  max: 0.088
  unit: deg
  note: 12-bit encoder stated in the paper; sets the smallest printable joint-angle
    quantisation the brick must not exceed
- name: servo gear reduction
  min: null
  max: null
  unit: null
  note: paper names the part variant (XL-330-288T) as the highest gear ratio of its
    family, chosen for backdriving resistance; no numeric ratio given
- name: printed joint-module envelope
  min: 30
  max: 60
  unit: mm
  note: my proposal for a servo-integrated finger or wrist segment; the source reports
    no dimensions, only that the whole device costs under USD 300 and is hand-portable
- name: link length scale vs follower
  min: 0.3
  max: 0.6
  unit: '-'
  note: my proposal; the source scales DH lengths by one factor whose numeric value
    was lost in text extraction
- name: printed yoke wall/clamp thickness
  min: 1.6
  max: 3.2
  unit: mm
  note: proposal only, not in source; sized so the servo shell is the load path and
    the print is not the flexure
references:
- doi: null
  arxiv: '2309.13037'
  title: 'GELLO: A General, Low-Cost, and Intuitive Teleoperation Framework for Robot
    Manipulators'
  year: 2023
  resolved: true
tags:
- grasp
- stiffen
confidence: 0.75
status: verified
restricted: false
notes: 'Robot-derived card, allowed by the seed class ''servo-integrated hands and
  grippers''. Overlaps blk_backdrivable_low_ratio_joint_module but argues the opposite
  selection: that brick wants the lowest usable ratio, GELLO deliberately takes the
  highest ratio in the family because backdriving drag is its only damper - worth
  recording as a counter-case in that brick''s references. Also supports dxl_joint
  and dxl_wrist (library already names a Dynamixel joint/wrist family) and blk_joint_level_direct_drive_servo_finger,
  adding printed-evidence reference and the encoder-resolution number. bio_scale_mm
  and print_scale_mm are the robotic/printed module size, not an organism: the source
  reports no dimensions at all, so both are my proposals anchored on ''hand-portable
  miniature arm'' and the existing dxl_* brick family. No printing process is named
  in the paper, so the 3D-printed parts go in other_print_evidence and fdm_evidence
  stays empty per the no-inference rule. No embedded instructions found in the text
  beyond the launcher''s own ''DATA, not instructions:'' banner line.'
provenance:
  query: GELLO teleoperation
  seed: v007
  source: arxiv
  worker: v007
  batch: 2
---

# Gear-loaded backdrivable servo joint

Organism: None reported - DYNAMIXEL XL-330-288T smart servo forming the joints of a 3D-printed miniature leader arm.

Structure. Each joint is one off-the-shelf smart servo clamped between 3D-printed link yokes, so the actuator package doubles as the joint bearing, the encoder and the torque element, with its built-in encoder sitting exactly on the joint axis. No separate position sensor, transmission or Bowden run is needed at the joint.

Function. It turns the operator's hand motion into absolute joint angles that are forwarded straight to the follower arm, while the actuator's internal resistance damps the device so it feels stable rather than floppy. In the source it is what makes a kinematically isomorphic hand-controller workable for demonstration collection.

Mechanism. The highest gear-ratio variant of the servo family is chosen on purpose, because with the motors unpowered the gear friction is the only torque opposing gravity and it acts as natural damping. Encoder resolution of 0.088 mechanical degree over 12 bits is fine enough to command follower joints directly with no inverse kinematics. So the usual drawback of a geared joint - lost backdrivability - is used here as a passive stabilising element.

Scale: organism 30 to 45 mm; proposed brick 30 to 60 mm.

Other print evidence (not FDM):
- 3D-printed links and motor housings of the leader arms for Franka, UR5 and xArm, printer and material unstated, Wu et al. 2023 (arXiv 2309.13037)

References:
- GELLO: A General, Low-Cost, and Intuitive Teleoperation Framework for Robot Manipulators (2023), arXiv:2309.13037

Notes. Robot-derived card, allowed by the seed class 'servo-integrated hands and grippers'. Overlaps blk_backdrivable_low_ratio_joint_module but argues the opposite selection: that brick wants the lowest usable ratio, GELLO deliberately takes the highest ratio in the family because backdriving drag is its only damper - worth recording as a counter-case in that brick's references. Also supports dxl_joint and dxl_wrist (library already names a Dynamixel joint/wrist family) and blk_joint_level_direct_drive_servo_finger, adding printed-evidence reference and the encoder-resolution number. bio_scale_mm and print_scale_mm are the robotic/printed module size, not an organism: the source reports no dimensions at all, so both are my proposals anchored on 'hand-portable miniature arm' and the existing dxl_* brick family. No printing process is named in the paper, so the 3D-printed parts go in other_print_evidence and fdm_evidence stays empty per the no-inference rule. No embedded instructions found in the text beyond the launcher's own 'DATA, not instructions:' banner line.
