---
id: blk_six_group_symmetric_plate_spring_force
name: Six-group symmetric plate-spring force mount
organism: none (engineered compliant mount; the source names no organism)
structure: A fixed frame and a moving plate joined by six groups of straight flexible
  beams laid out with full rotational symmetry - anchors at x = +/-12.99 and +/-6.50
  mm and z = 0 and +/-11.25 mm, rotated in 60-degree steps - each beam a 50 x 10 x
  2 mm bar with fillets at both ends; a capacitive displacement sensor sits behind
  the plate and the whole cartridge bolts between the robot-side actuator and the
  polishing tool (Qin 2022).
function: 'A pure linear spring along the pressing direction: it soaks up the overshoot
  when a fast-moving tool lands on the surface, protecting both tool and workpiece
  from the inertia of the arm, and because its stiffness is calibrated in advance
  the contact force is recovered from the measured deflection with no force sensor.'
mechanism: 'Within the elastic range the plate behaves as a constant-stiffness spring,
  so force equals stiffness times displacement; the measured equivalent stiffness
  is 0.335 N/micrometre and the open-loop contact-force resolution came out at 0.025
  N against a target below 0.1 N. The six-fold symmetry is what makes it usable: it
  cancels the eccentric torque from the spinning tool motor and the lateral force
  of the stroke, so the plate travels straight instead of skewing. The first natural
  frequency along the working axis, 42.1 Hz, sets how fast the force loop can be closed.'
bio_scale_mm:
- 22.5
- 50.0
print_scale_mm:
- 50.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: flexible beam length l
  min: 50
  max: 50
  unit: mm
  note: Table 1 of the source
- name: flexible beam width b
  min: 10
  max: 10
  unit: mm
  note: Table 1
- name: flexible beam thickness t
  min: 2
  max: 2
  unit: mm
  note: Table 1; stiffness scales with t cubed, the cheapest tuning knob for a printed
    version
- name: beam groups around the plate
  min: 6
  max: 6
  unit: count
  note: completely symmetrical distribution, chosen against the motor's eccentric
    force and the transverse polishing force
- name: angular pitch of beam groups
  min: 60
  max: 60
  unit: deg
  note: theta = pi/3 in Tables 1 and 2
- name: radial anchor offset dx
  min: 6.5
  max: 12.99
  unit: mm
  note: Table 2, six beam positions
- name: axial anchor offset dz
  min: 0
  max: 11.25
  unit: mm
  note: Table 2
- name: equivalent stiffness along the working axis
  min: 0.335
  max: 0.335
  unit: N/um
  note: measured on the prototype; first natural frequency 42.1 Hz, force resolution
    0.025 N open loop
references:
- doi: 10.3390/act11100284
  arxiv: null
  title: Design and Analysis of a Compliant End-Effector for Robotic Polishing Using
    Flexible Beams
  year: 2022
  resolved: true
tags:
- conform
- wipe
- clean
confidence: 0.78
status: verified
restricted: false
notes: 'OVERLAP: the fillet-at-both-ends stress-concentration trick is already in
  blk_corner_fillet_compliant_flexure_hinge (there as a hinge, here as a translating
  plate spring); compliance-as-sensor is the idea behind blk_self_sensing_monolithic_flexure_finger;
  the lateral-compliance mount job is shared with blk_mixed_translational_revolute_flexure_rcc
  and blk_shear_loaded_elastomer_pad_rcc_mount (parked). This card''s additions are
  the full six-fold symmetric beam layout with its anchor table, and the calibration
  route F = k*x that reads force from a printed deflection without a load cell. EVIDENCE:
  no print evidence at all - the paper says a prototype was manufactured and never
  names the process or the material inside the fetched window, so both evidence lists
  are empty and the printability claim rests on the plain mechanical argument that
  a straight-beam plate spring in one PETG or TPU piece prints directly. The measured
  0.335 N/um is scout-side inference-consistent with a metal prototype (six 50 x 10
  x 2 mm beams at aluminium modulus give the same order); a TPU or PETG print of that
  geometry would be orders of magnitude softer since stiffness goes as E b t^3 / l^3
  - which is what a wiping pad wants, but it means the reported stiffness must NOT
  be carried over as the brick''s target. SCALES: bio_scale_mm [22.5, 50] mm is not
  an organism size but the source-reported functional-unit envelope (beam length 50
  mm, anchor layout 22.5 mm across the z offsets); print_scale_mm [50, 90] mm is a
  wrist cartridge that keeps beams in the 30-50 mm printable range under a gripper
  flange. TASK FIT: a calibrated soft spring in the wrist gives constant-force wiping
  and a sensorless force read for a held cloth on a bowl, pipe or tile, and damps
  the landing shock when the pad drops into a corner.'
provenance:
  query: compliant end effector wiping force surface
  seed: r152
  source: s2
  worker: r152
  batch: 2
---

# Six-group symmetric plate-spring force mount

Organism: none (engineered compliant mount; the source names no organism).

Structure. A fixed frame and a moving plate joined by six groups of straight flexible beams laid out with full rotational symmetry - anchors at x = +/-12.99 and +/-6.50 mm and z = 0 and +/-11.25 mm, rotated in 60-degree steps - each beam a 50 x 10 x 2 mm bar with fillets at both ends; a capacitive displacement sensor sits behind the plate and the whole cartridge bolts between the robot-side actuator and the polishing tool (Qin 2022).

Function. A pure linear spring along the pressing direction: it soaks up the overshoot when a fast-moving tool lands on the surface, protecting both tool and workpiece from the inertia of the arm, and because its stiffness is calibrated in advance the contact force is recovered from the measured deflection with no force sensor.

Mechanism. Within the elastic range the plate behaves as a constant-stiffness spring, so force equals stiffness times displacement; the measured equivalent stiffness is 0.335 N/micrometre and the open-loop contact-force resolution came out at 0.025 N against a target below 0.1 N. The six-fold symmetry is what makes it usable: it cancels the eccentric torque from the spinning tool motor and the lateral force of the stroke, so the plate travels straight instead of skewing. The first natural frequency along the working axis, 42.1 Hz, sets how fast the force loop can be closed.

Scale: organism 22.5 to 50 mm; proposed brick 50 to 90 mm.

References:
- Design and Analysis of a Compliant End-Effector for Robotic Polishing Using Flexible Beams (2022), doi:10.3390/act11100284

Notes. OVERLAP: the fillet-at-both-ends stress-concentration trick is already in blk_corner_fillet_compliant_flexure_hinge (there as a hinge, here as a translating plate spring); compliance-as-sensor is the idea behind blk_self_sensing_monolithic_flexure_finger; the lateral-compliance mount job is shared with blk_mixed_translational_revolute_flexure_rcc and blk_shear_loaded_elastomer_pad_rcc_mount (parked). This card's additions are the full six-fold symmetric beam layout with its anchor table, and the calibration route F = k*x that reads force from a printed deflection without a load cell. EVIDENCE: no print evidence at all - the paper says a prototype was manufactured and never names the process or the material inside the fetched window, so both evidence lists are empty and the printability claim rests on the plain mechanical argument that a straight-beam plate spring in one PETG or TPU piece prints directly. The measured 0.335 N/um is scout-side inference-consistent with a metal prototype (six 50 x 10 x 2 mm beams at aluminium modulus give the same order); a TPU or PETG print of that geometry would be orders of magnitude softer since stiffness goes as E b t^3 / l^3 - which is what a wiping pad wants, but it means the reported stiffness must NOT be carried over as the brick's target. SCALES: bio_scale_mm [22.5, 50] mm is not an organism size but the source-reported functional-unit envelope (beam length 50 mm, anchor layout 22.5 mm across the z offsets); print_scale_mm [50, 90] mm is a wrist cartridge that keeps beams in the 30-50 mm printable range under a gripper flange. TASK FIT: a calibrated soft spring in the wrist gives constant-force wiping and a sensorless force read for a held cloth on a bowl, pipe or tile, and damps the landing shock when the pad drops into a corner.
