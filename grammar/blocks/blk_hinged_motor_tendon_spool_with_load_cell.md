---
id: blk_hinged_motor_tendon_spool_with_load_cell
name: Hinged-motor tendon spool with load cell
organism: None named by the source (base actuation and tension-sensing housing)
structure: A hollow cylindrical housing at the robot base carrying three motor-and-spool
  units on hinges, equally spaced around the inner circumference, each hinge pressing
  on the compression point of an FX29 load cell bolted to the frame. Tendons coil
  on the spools, run through the backbone disc holes and are anchored at the distal
  disc.
function: Drives and simultaneously measures every tendon from one printable base,
  so commanded motor torque maps directly to tendon tension for shape estimation,
  overload detection and teleoperated grasping.
mechanism: Tension on a tendon pulls its hinged motor sideways, perpendicular to the
  base; the hinge loads the cell in compression, so tension is read mechanically rather
  than inferred from motor current. Encoders on the same motors give cable displacement,
  pairing force and length per tendon. The distal anchor keeps each loop single-ended
  and the housing doubles as a flange mount for a rigid arm.
bio_scale_mm:
- 22.2
- 345.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence:
- Base housing and tapered backbone of the three-tendon continuum robot, which the
  paper states as manufactured on fused deposition modeling printers (filament named
  only for the TPU backbone, not the housing), Hansen 2026
other_print_evidence: []
actuation:
- servo
- tendon
parameters:
- name: tendon count
  min: 3
  max: 3
  unit: count
  note: one spool, one motor, one load cell each
- name: actuator spacing angle
  min: 120
  max: 120
  unit: deg
  note: equidistant about the housing circumference
- name: tendon tension
  min: 0
  max: 12
  unit: N
  note: reported operating sweep
- name: motor
  min: null
  max: null
  unit: null
  note: Dynamixel XH430-210T, three, mounted on hinges
- name: load cell
  min: null
  max: null
  unit: null
  note: FX29 compression cell pushed by the hinge
- name: tendon anchor end
  min: null
  max: null
  unit: null
  note: fastened at the distal disc; proximal-end actuation only
- name: spare instrument bore
  min: null
  max: null
  unit: mm
  note: a fixed-radius unused hole in each disc for an endoscopic tool and camera;
    value not reported
references:
- doi: 10.48550/arxiv.2603.19124
  arxiv: '2603.19124'
  title: 'Tendon-Actuated Robots with a Tapered, Flexible Polymer Backbone: Design,
    Fabrication, and Modeling'
  year: 2026
  resolved: true
tags:
- grasp
- stiffen
confidence: 0.8
status: parked
restricted: false
notes: 'Overlap: spool-family bricks (blk_constant_ratio_servo_winch_cable_drum, blk_printed_servo_horn_closed_loop_tendon,
  blk_spooled_cable_cinch_drive_mount, blk_two_motor_pretensioned_tpu_finger) and
  the force-reading bricks blk_golgi_tendon_organ_current_based_force_read / blk_golgi_tendon_organ_series_elastic_force_joint.
  The distinct idea is the hinged motor itself as the force transducer - the printed
  hinge geometry is the sensor, so a brick template can carry tension feedback without
  in-line load cells at the fingertip. No organism, so bio_scale_mm is the robot the
  housing drives (reported base diameter and length); the housing''s own diameter
  is not stated numerically, and print_scale_mm 40-80 mm is my proposal sized to three
  XH430-class motors around a palm, i.e. host geometry rather than source data. fdm_evidence
  is qualified: the abstract claims FDM manufacture for the robot as a whole, but
  only the backbone material is named.'
provenance:
  query: 3D printed interlocking scales variable stiffness tendon tension
  seed: j012
  source: s2
  worker: j012
  batch: 3
---

# Hinged-motor tendon spool with load cell

Organism: None named by the source (base actuation and tension-sensing housing).

Structure. A hollow cylindrical housing at the robot base carrying three motor-and-spool units on hinges, equally spaced around the inner circumference, each hinge pressing on the compression point of an FX29 load cell bolted to the frame. Tendons coil on the spools, run through the backbone disc holes and are anchored at the distal disc.

Function. Drives and simultaneously measures every tendon from one printable base, so commanded motor torque maps directly to tendon tension for shape estimation, overload detection and teleoperated grasping.

Mechanism. Tension on a tendon pulls its hinged motor sideways, perpendicular to the base; the hinge loads the cell in compression, so tension is read mechanically rather than inferred from motor current. Encoders on the same motors give cable displacement, pairing force and length per tendon. The distal anchor keeps each loop single-ended and the housing doubles as a flange mount for a rigid arm.

Scale: organism 22.2 to 345 mm; proposed brick 40 to 80 mm.

FDM evidence:
- Base housing and tapered backbone of the three-tendon continuum robot, which the paper states as manufactured on fused deposition modeling printers (filament named only for the TPU backbone, not the housing), Hansen 2026

References:
- Tendon-Actuated Robots with a Tapered, Flexible Polymer Backbone: Design, Fabrication, and Modeling (2026), doi:10.48550/arxiv.2603.19124

Notes. Overlap: spool-family bricks (blk_constant_ratio_servo_winch_cable_drum, blk_printed_servo_horn_closed_loop_tendon, blk_spooled_cable_cinch_drive_mount, blk_two_motor_pretensioned_tpu_finger) and the force-reading bricks blk_golgi_tendon_organ_current_based_force_read / blk_golgi_tendon_organ_series_elastic_force_joint. The distinct idea is the hinged motor itself as the force transducer - the printed hinge geometry is the sensor, so a brick template can carry tension feedback without in-line load cells at the fingertip. No organism, so bio_scale_mm is the robot the housing drives (reported base diameter and length); the housing's own diameter is not stated numerically, and print_scale_mm 40-80 mm is my proposal sized to three XH430-class motors around a palm, i.e. host geometry rather than source data. fdm_evidence is qualified: the abstract claims FDM manufacture for the robot as a whole, but only the backbone material is named.
