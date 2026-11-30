---
id: blk_planetary_rolling_gear_polycentric_joint
name: Planetary rolling-gear polycentric joint
organism: Homo sapiens (tibiofemoral condyle rolling-sliding, J-shaped instantaneous-centre
  path)
structure: One joint housing containing a single-stage planetary set (sun, planet,
  ring, carrier) with three coupled interface gears mounted coaxially on the carrier;
  the ring gear is held fixed and the sun is the direct motor input, so the two gear
  branches read out the rolling and the sliding part of the joint motion separately.
function: For the wearer it removes the geometric mismatch of a single-axis hinge
  line, which otherwise causes skin shear and abnormal torque peaks through the step,
  while transmitting torque efficiently enough for rehabilitation. For a gripper it
  is a joint whose rotation axis can be placed where the contact needs it and driven
  by one integrated servo.
mechanism: 'The carrier integrates the rolling angle alpha and the external gears
  on the carrier integrate the sliding angle beta, and their superposition at the
  output walks the joint centre along an approximately physiological J-shaped path;
  the rolling-to-sliding ratio is fixed by tooth counts as n = Zs*Z1/((Zr+Zs)*Z3)
  and the stage ratio by (Zs/(Zr+Zs) + Z1/Z3)^-1, so the kinematics live in the gearing
  rather than in a cam profile or a cable schedule. Because the motor drives the sun
  with no belt or cable in between, the ratio stays constant and loss is low: average
  efficiency of 95.4% across operating speeds, ICR deviation kept within 5 mm, and
  a 73.4% reduction in contact-point sliding misalignment after optimisation. Equivalent
  joints keep the pure-rolling idea with involute tooth flanks optimised by genetic
  algorithm, or with opposite-hand symmetric helical gears that add the axial constraint
  a plain rolling joint lacks.'
bio_scale_mm:
- 60.0
- 120.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
parameters:
- name: rolling_to_sliding_ratio_n
  min: null
  max: null
  unit: null
  note: n = Zs*Z1/((Zr+Zs)*Z3); the optimised tooth counts are in a table beyond the
    retrieved text
- name: icr_path_deviation_mm
  min: 0
  max: 5
  unit: mm
  note: design target against the physiological J-shaped instantaneous-centre path
- name: transmission_efficiency_pct
  min: 95.4
  max: 95.4
  unit: '%'
  note: average across operating speeds, metal gears
- name: contact_misalignment_reduction_pct
  min: 73.4
  max: 73.4
  unit: '%'
  note: improvement of the optimised joint over its baseline
- name: interface_gear_count
  min: 3
  max: 3
  unit: null
  note: three coupled interface gears sharing one planetary stage, which keeps the
    joint compact
- name: planetary_stage_count
  min: 1
  max: 1
  unit: null
  note: single stage plus a three-gear external train
- name: equivalent_condyle_curvature_radius_mm
  min: null
  max: null
  unit: mm
  note: Req = Rf*Rt/(Rf+Rt) with beta = st/Req maps the anatomy onto the mechanism;
    no radii were retrieved
- name: helical_gear_pair_hands
  min: 2
  max: 2
  unit: null
  note: opposite-hand symmetric helical gears supply axial constraint and, with the
    higher contact ratio of helical teeth, a more stable drive (Ge 2025, abstract
    only)
references:
- doi: 10.3390/machines13110997
  arxiv: null
  title: Biomimetic Design and Optimization of a Rolling-Gear Knee Exoskeleton for
    High Kinematic Fidelity and Efficiency
  year: 2025
  resolved: true
- doi: 10.1109/itaic58329.2023.10409060
  arxiv: null
  title: Genetic Algorithm-Based Optimization of the Rolling-Contact Involute Robot
    Joints
  year: 2023
  resolved: true
- doi: 10.1109/robio66223.2025.11378134
  arxiv: null
  title: Design and Analysis of a Helical Gear-Based Rolling Joint for Continuous
    Robot
  year: 2025
  resolved: true
tags:
- grasp
- conform
- reach
confidence: 0.5
status: verified
restricted: false
notes: 'Overlaps `dxl_joint` head-on (servo as direct-drive joint, no intermediate
  cable) and is the variant of it with a programmable, non-fixed axis; it is a merge
  candidate rather than a new brick. bio_scale_mm is my estimate; print_scale_mm is
  my proposal (a planetary plus three interface gears has to fit around a servo horn,
  hence the 40-90 mm segment). No print evidence: nothing in the retrieved text says
  printed, and the 95.4% efficiency belongs to metal gears, so do not carry that number
  over to FDM teeth - a printed version should be expected to need backlash take-up,
  which is the same job the cable tensioner does in the rolling-contact card. The
  involute and helical variants were read from abstracts only, so their flank geometry
  and load numbers are placeholders. Weakest fit of the four cards to the cleaning
  task set: the polycentric axis matters for a limb aligned to a human wearer, less
  so for a gripper pad kept flush on a curved surface, unless it is used as an adjustable
  rotation-centre wrist.'
provenance:
  query: rolling contact knee joint robot servo
  seed: s170
  source: s2
  worker: s170
  batch: 1
---

# Planetary rolling-gear polycentric joint

Organism: Homo sapiens (tibiofemoral condyle rolling-sliding, J-shaped instantaneous-centre path).

Structure. One joint housing containing a single-stage planetary set (sun, planet, ring, carrier) with three coupled interface gears mounted coaxially on the carrier; the ring gear is held fixed and the sun is the direct motor input, so the two gear branches read out the rolling and the sliding part of the joint motion separately.

Function. For the wearer it removes the geometric mismatch of a single-axis hinge line, which otherwise causes skin shear and abnormal torque peaks through the step, while transmitting torque efficiently enough for rehabilitation. For a gripper it is a joint whose rotation axis can be placed where the contact needs it and driven by one integrated servo.

Mechanism. The carrier integrates the rolling angle alpha and the external gears on the carrier integrate the sliding angle beta, and their superposition at the output walks the joint centre along an approximately physiological J-shaped path; the rolling-to-sliding ratio is fixed by tooth counts as n = Zs*Z1/((Zr+Zs)*Z3) and the stage ratio by (Zs/(Zr+Zs) + Z1/Z3)^-1, so the kinematics live in the gearing rather than in a cam profile or a cable schedule. Because the motor drives the sun with no belt or cable in between, the ratio stays constant and loss is low: average efficiency of 95.4% across operating speeds, ICR deviation kept within 5 mm, and a 73.4% reduction in contact-point sliding misalignment after optimisation. Equivalent joints keep the pure-rolling idea with involute tooth flanks optimised by genetic algorithm, or with opposite-hand symmetric helical gears that add the axial constraint a plain rolling joint lacks.

Scale: organism 60 to 120 mm; proposed brick 40 to 90 mm.

References:
- Biomimetic Design and Optimization of a Rolling-Gear Knee Exoskeleton for High Kinematic Fidelity and Efficiency (2025), doi:10.3390/machines13110997
- Genetic Algorithm-Based Optimization of the Rolling-Contact Involute Robot Joints (2023), doi:10.1109/itaic58329.2023.10409060
- Design and Analysis of a Helical Gear-Based Rolling Joint for Continuous Robot (2025), doi:10.1109/robio66223.2025.11378134

Notes. Overlaps `dxl_joint` head-on (servo as direct-drive joint, no intermediate cable) and is the variant of it with a programmable, non-fixed axis; it is a merge candidate rather than a new brick. bio_scale_mm is my estimate; print_scale_mm is my proposal (a planetary plus three interface gears has to fit around a servo horn, hence the 40-90 mm segment). No print evidence: nothing in the retrieved text says printed, and the 95.4% efficiency belongs to metal gears, so do not carry that number over to FDM teeth - a printed version should be expected to need backlash take-up, which is the same job the cable tensioner does in the rolling-contact card. The involute and helical variants were read from abstracts only, so their flank geometry and load numbers are placeholders. Weakest fit of the four cards to the cleaning task set: the polycentric axis matters for a limb aligned to a human wearer, less so for a gripper pad kept flush on a curved surface, unless it is used as an adjustable rotation-centre wrist.
