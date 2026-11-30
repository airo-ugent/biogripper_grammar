---
id: blk_parallel_wire_teaching_press_stage
name: Parallel-wire teaching press stage
organism: None - engineered wire-driven parallel teaching stage stacked with a passive
  compliance device; the only 'teacher' is a human hand (no organism named in the
  source)
structure: A carriage held by a set of parallel wires running to a fixed frame, with
  a remote-center compliance device in series below it, carried on the robot flange
  behind the end effector.
function: It lets an operator hand-guide the tool along a workpiece edge to record
  the path, then presses with a chosen constant force during playback, for deburring,
  polishing and by extension wiping a curved panel.
mechanism: The parallel-wire stage is low-friction and backdrivable, so during teaching
  the operator feels only wire pretension and the path is recorded cleanly. The passive
  compliance below supplies the normal-direction give that keeps contact force bounded.
  Because the stage stiffness is known, the desired press force converts into a fixed
  press depth that is edited into the trajectory, so constant force is achieved by
  position alone.
bio_scale_mm:
- 80.0
- 160.0
print_scale_mm:
- 60.0
- 140.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
- other
parameters:
- name: Stage normal stiffness
  min: null
  max: null
  unit: N/mm
  note: must be calibrated; the source computes press depth from this stiffness and
    the target force but reports no value
- name: Commanded press depth
  min: null
  max: null
  unit: mm
  note: = target force / calibrated stiffness; the arithmetic of the method, value
    not reported
- name: Number of parallel wires
  min: 3
  max: 6
  unit: count
  note: '''parallel-wire-type'' with no count given in the abstract; the range is
    my proposal for a printable carriage'
- name: Carriage travel
  min: 2
  max: 20
  unit: mm
  note: my proposal, sized to the ~2 mm working deflection of an RCC (Kim 2021) plus
    approach margin
references:
- doi: 10.23919/iccas59377.2023.10316858
  arxiv: null
  title: Direct Teaching/Playback Method for the Contact Task of a Six-DOF Manipulator
    Using a Parallel-Wire-Type Teaching Device with a Remote Center Compliance Device
  year: 2023
  resolved: true
- doi: 10.1109/access.2021.3066280
  arxiv: null
  title: Displacement Sensor Integrated Into a Remote Center Compliance Device for
    a Robotic Assembly
  year: 2021
  resolved: true
tags:
- wipe
- clean
- conform
- reach
confidence: 0.5
status: verified
restricted: false
notes: 'No close existing brick; blk_balanced_two_tendon_stiffness_control and the
  antagonistic-cable cards stiffen with cables, whereas here a cable stage is a teach
  handle and a force-to-position converter. The transferable idea for this gripper
  is teach the wiping path by hand, then offset it by a press depth derived from the
  calibrated stiffness of a passive element, which gives constant pressure on a concave
  surface without a force controller or an impedance loop. Evidence is thin: abstract
  only, no dimensions, no material, no print, and the compliance device is unnamed,
  so every number in parameters is flagged as my inference and two are null; Kim 2021
  is cited because it supplies the deflection-times-stiffness arithmetic and the ~2
  mm deflection scale I used. Printed carriages with filament wires are routine in
  this library, which is why confidence is moderate rather than low, but FDM stiffness
  scatter means the calibration step is the real work. bio_scale_mm is an inferred
  human-hand-guidable stage size, not a source measurement.'
provenance:
  query: remote center compliance device
  seed: rt023
  source: s2
  worker: rt023
  batch: 3
---

# Parallel-wire teaching press stage

Organism: None - engineered wire-driven parallel teaching stage stacked with a passive compliance device; the only 'teacher' is a human hand (no organism named in the source).

Structure. A carriage held by a set of parallel wires running to a fixed frame, with a remote-center compliance device in series below it, carried on the robot flange behind the end effector.

Function. It lets an operator hand-guide the tool along a workpiece edge to record the path, then presses with a chosen constant force during playback, for deburring, polishing and by extension wiping a curved panel.

Mechanism. The parallel-wire stage is low-friction and backdrivable, so during teaching the operator feels only wire pretension and the path is recorded cleanly. The passive compliance below supplies the normal-direction give that keeps contact force bounded. Because the stage stiffness is known, the desired press force converts into a fixed press depth that is edited into the trajectory, so constant force is achieved by position alone.

Scale: organism 80 to 160 mm; proposed brick 60 to 140 mm.

References:
- Direct Teaching/Playback Method for the Contact Task of a Six-DOF Manipulator Using a Parallel-Wire-Type Teaching Device with a Remote Center Compliance Device (2023), doi:10.23919/iccas59377.2023.10316858
- Displacement Sensor Integrated Into a Remote Center Compliance Device for a Robotic Assembly (2021), doi:10.1109/access.2021.3066280

Notes. No close existing brick; blk_balanced_two_tendon_stiffness_control and the antagonistic-cable cards stiffen with cables, whereas here a cable stage is a teach handle and a force-to-position converter. The transferable idea for this gripper is teach the wiping path by hand, then offset it by a press depth derived from the calibrated stiffness of a passive element, which gives constant pressure on a concave surface without a force controller or an impedance loop. Evidence is thin: abstract only, no dimensions, no material, no print, and the compliance device is unnamed, so every number in parameters is flagged as my inference and two are null; Kim 2021 is cited because it supplies the deflection-times-stiffness arithmetic and the ~2 mm deflection scale I used. Printed carriages with filament wires are routine in this library, which is why confidence is moderate rather than low, but FDM stiffness scatter means the calibration step is the real work. bio_scale_mm is an inferred human-hand-guidable stage size, not a source measurement.
