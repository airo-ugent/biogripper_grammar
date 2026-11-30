---
id: blk_decoupled_parallel_two_axis_wrist
name: Decoupled parallel two-axis wrist
organism: Homo sapiens radiocarpal and midcarpal joint (flexion-extension plus deviation,
  abstracted)
structure: A compact two-DOF wrist capsule pairing quasi-direct-drive actuators with
  a decoupled parallel kinematic chain, in a 0.97 kg package with plus or minus 40
  degrees of travel on each axis and a diagonal velocity-constraint Jacobian, i.e.
  one-to-one mapping from motor to degree of freedom.
function: Bends and deviates a mounted pad or finger so it stays flush on a curved,
  concave or cornered surface, and does it inside clutter where a bulky stiff wrist
  cannot reach. In the source's tasks it raised policy success 50-76 percent relative
  and cut completion time 3-5x on two arms, and ran 1.4x faster than a strong joint-impedance
  baseline on a torque-controlled arm.
mechanism: 'The parallel chain decouples the axes, so coupled inertia does not fight
  the controller and each motor owns one degree of freedom. Low-ratio backdrivable
  actuation keeps contact torque readable, which stabilises pressing against a surface
  without finely tuned admittance control: 3.75 Nm rated, 0.33 Nm backdrive, 10.15
  Hz torque bandwidth.'
bio_scale_mm:
- 40.0
- 90.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: axis_count
  min: 2
  max: 2
  unit: null
  note: flexion/extension and deviation, matching dxl_wrist axis enum flex and roll
- name: range_per_axis_deg
  min: 40
  max: 80
  unit: deg
  note: plus or minus 40 deg reported; dxl_wrist allows range_deg 30-180
- name: rated_torque_nm
  min: 3.75
  max: 3.75
  unit: N*m
  note: above our XL330 0.52 Nm and XC330 0.93 Nm, near XM430 4.1 Nm at 12 V
- name: backdrive_torque_nm
  min: 0.33
  max: 0.33
  unit: N*m
  note: about 9 percent of rated torque; a target for printed joint housings
- name: torque_bandwidth_hz
  min: 10.15
  max: 10.15
  unit: Hz
  note: plus or minus 1.34 Hz reported
- name: package_mass_g
  min: 970
  max: 970
  unit: g
  note: full robot wrist; our D7 budget is under 400 g printed and under 1 kg with
    servos
references:
- doi: null
  arxiv: '2507.01008'
  title: 'DexWrist: A Robotic Wrist for Constrained and Dynamic Manipulation'
  year: 2025
  resolved: true
tags:
- conform
- wipe
- grasp
confidence: 0.5
status: verified
restricted: false
notes: 'Candidate source card for dxl_wrist (registry gap, no source card); this adds
  a two-axis reference with hard torque, backdrive, ROM and bandwidth numbers. Only
  the abstract was available for this hit (no text_file), so no geometry detail, no
  printing claim and no linear dimension: both evidence lists are empty, and bio_scale_mm
  and print_scale_mm carry the brick size we propose for an XM430-class two-axis wrist
  rather than any measured value. The curator should fetch the full text for the parallel-chain
  layout before promotion. Same Dynamixel caveat as the joint cards: 288-353:1 gearheads
  are not backdrivable, so the printed version must supply compliance in the material
  or the servo gains.'
provenance:
  query: quasi-direct drive gripper
  seed: s172
  source: arxiv
  worker: s172
  batch: 1
---

# Decoupled parallel two-axis wrist

Organism: Homo sapiens radiocarpal and midcarpal joint (flexion-extension plus deviation, abstracted).

Structure. A compact two-DOF wrist capsule pairing quasi-direct-drive actuators with a decoupled parallel kinematic chain, in a 0.97 kg package with plus or minus 40 degrees of travel on each axis and a diagonal velocity-constraint Jacobian, i.e. one-to-one mapping from motor to degree of freedom.

Function. Bends and deviates a mounted pad or finger so it stays flush on a curved, concave or cornered surface, and does it inside clutter where a bulky stiff wrist cannot reach. In the source's tasks it raised policy success 50-76 percent relative and cut completion time 3-5x on two arms, and ran 1.4x faster than a strong joint-impedance baseline on a torque-controlled arm.

Mechanism. The parallel chain decouples the axes, so coupled inertia does not fight the controller and each motor owns one degree of freedom. Low-ratio backdrivable actuation keeps contact torque readable, which stabilises pressing against a surface without finely tuned admittance control: 3.75 Nm rated, 0.33 Nm backdrive, 10.15 Hz torque bandwidth.

Scale: organism 40 to 90 mm; proposed brick 40 to 90 mm.

References:
- DexWrist: A Robotic Wrist for Constrained and Dynamic Manipulation (2025), arXiv:2507.01008

Notes. Candidate source card for dxl_wrist (registry gap, no source card); this adds a two-axis reference with hard torque, backdrive, ROM and bandwidth numbers. Only the abstract was available for this hit (no text_file), so no geometry detail, no printing claim and no linear dimension: both evidence lists are empty, and bio_scale_mm and print_scale_mm carry the brick size we propose for an XM430-class two-axis wrist rather than any measured value. The curator should fetch the full text for the parallel-chain layout before promotion. Same Dynamixel caveat as the joint cards: 288-353:1 gearheads are not backdrivable, so the printed version must supply compliance in the material or the servo gains.
