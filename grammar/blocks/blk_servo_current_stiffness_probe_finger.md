---
id: blk_servo_current_stiffness_probe_finger
name: Servo-current stiffness probe finger
organism: none surveyed (engineered parallel-jaw gripper on Robotis Dynamixel XM540-W150-R
  smart servos; vertebrate proprioceptive force sense is my analogy only, not the
  source's claim)
structure: A pair of FDM-printed PLA fingers on a custom parallel-jaw gripper, each
  jaw driven by its own smart servo that reports rotor current and encoder position
  over the serial bus. The head rides on a Staubli TX40 arm and squeezes in a controlled
  current ramp while both signals are logged.
function: Sorts household objects into soft-to-rigid stiffness classes with no external
  force/torque or tactile sensor, separating a kitchen sponge at 1.33 N/mm from an
  apple at 53.68 N/mm across six objects with five repeats each.
mechanism: Servo current becomes motor torque through an experimentally identified
  friction compensation, then becomes linear contact force through the jaw mechanism's
  Jacobian, so the reading is physical rather than raw current. Encoder counts become
  jaw travel through a calibrated encoder-to-distance kinematic model, which gives
  object compression. A compliance correction subtracts the elastic deflection of
  the printed PLA fingers under load, because finger bending otherwise reads as object
  softness; rigid objects then sit at near-zero compression at the measurement floor.
bio_scale_mm:
- 50.0
- 120.0
print_scale_mm:
- 50.0
- 120.0
fdm_evidence:
- parallel-jaw gripper fingers, PLA, Muratkanov 2026 (the source states 3D-printed
  PLA fingers; no filament brand, nozzle or infill reported)
other_print_evidence: []
actuation:
- servo
parameters:
- name: discriminable object stiffness span
  min: 1.33
  max: 53.68
  unit: N/mm
  note: reported endpoints, kitchen sponge to apple; rigid objects fall to the near-zero-compression
    measurement floor
- name: servos per gripper
  min: 2
  max: 2
  unit: count
  note: one Dynamixel XM540-W150-R per jaw, giving two independent current/encoder
    channels
- name: repeated trials per object
  min: 5
  max: 5
  unit: count
  note: validation protocol size stated in the source
- name: printed finger length
  min: 50
  max: 120
  unit: mm
  note: NOT in the source - my proposed template span for a cobot cleaning finger
- name: finger deflection to subtract
  min: null
  max: null
  unit: N/mm
  note: the source applies a compliance correction but publishes no value; a template
    should report finger deflection per newton so it can be subtracted or designed
    out
- name: wall thickness and infill of the load path
  min: null
  max: null
  unit: mm
  note: not reported; the sweep that matters most, since the phantom-compliance bias
    is printed-geometry dependent
references:
- doi: 10.1109/icca69928.2026.11617996
  arxiv: null
  title: Design and Experimental Evaluation of a Robotic Gripper for Object Stiffness
    Estimation Via Motor Torque Analysis
  year: 2026
  resolved: true
tags:
- grasp
- stiffen
confidence: 0.75
status: merged
restricted: false
notes: 'Overlaps existing card blk_golgi_tendon_organ_current_based_force_read (bricks.json:1984)
  in concept - force inferred from motor current instead of from a tendon organ -
  but adds printed evidence: PLA fingers, a named smart servo, and an explicit correction
  for printed-finger deflection. It is also the measured constraint for bricks dxl_joint
  and dxl_wrist, because a printed joint shell that bends injects a phantom-compliance
  error into any current-based force read, so joint-shell stiffness and not only bore
  fit is a template parameter. Seed v018 returned no organism, so organism is stated
  honestly as none surveyed and the analogy is flagged as mine. print_scale_mm is
  my proposal, not a source dimension; the abstract reports no sizes, no infill and
  no friction-compensation values, and that abstract is all I read for this paper.'
provenance:
  query: 3D printed gripper Dynamixel XM430 servo mount
  seed: v018
  source: s2
  worker: v018
  batch: 2
---

# Servo-current stiffness probe finger

Organism: none surveyed (engineered parallel-jaw gripper on Robotis Dynamixel XM540-W150-R smart servos; vertebrate proprioceptive force sense is my analogy only, not the source's claim).

Structure. A pair of FDM-printed PLA fingers on a custom parallel-jaw gripper, each jaw driven by its own smart servo that reports rotor current and encoder position over the serial bus. The head rides on a Staubli TX40 arm and squeezes in a controlled current ramp while both signals are logged.

Function. Sorts household objects into soft-to-rigid stiffness classes with no external force/torque or tactile sensor, separating a kitchen sponge at 1.33 N/mm from an apple at 53.68 N/mm across six objects with five repeats each.

Mechanism. Servo current becomes motor torque through an experimentally identified friction compensation, then becomes linear contact force through the jaw mechanism's Jacobian, so the reading is physical rather than raw current. Encoder counts become jaw travel through a calibrated encoder-to-distance kinematic model, which gives object compression. A compliance correction subtracts the elastic deflection of the printed PLA fingers under load, because finger bending otherwise reads as object softness; rigid objects then sit at near-zero compression at the measurement floor.

Scale: organism 50 to 120 mm; proposed brick 50 to 120 mm.

FDM evidence:
- parallel-jaw gripper fingers, PLA, Muratkanov 2026 (the source states 3D-printed PLA fingers; no filament brand, nozzle or infill reported)

References:
- Design and Experimental Evaluation of a Robotic Gripper for Object Stiffness Estimation Via Motor Torque Analysis (2026), doi:10.1109/icca69928.2026.11617996

Notes. Overlaps existing card blk_golgi_tendon_organ_current_based_force_read (bricks.json:1984) in concept - force inferred from motor current instead of from a tendon organ - but adds printed evidence: PLA fingers, a named smart servo, and an explicit correction for printed-finger deflection. It is also the measured constraint for bricks dxl_joint and dxl_wrist, because a printed joint shell that bends injects a phantom-compliance error into any current-based force read, so joint-shell stiffness and not only bore fit is a template parameter. Seed v018 returned no organism, so organism is stated honestly as none surveyed and the analogy is flagged as mine. print_scale_mm is my proposal, not a source dimension; the abstract reports no sizes, no infill and no friction-compensation values, and that abstract is all I read for this paper.
