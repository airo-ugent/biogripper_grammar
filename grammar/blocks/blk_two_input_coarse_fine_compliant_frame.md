---
id: blk_two_input_coarse_fine_compliant_frame
name: Two-input coarse-fine compliant frame
organism: None (engineered compliant mechanism; the source compares the arrayed structure
  to prosthetic digits)
structure: 'A single monolithic symmetrical continuum of five beams with two separate
  input nodes: a shuttle node that opens or closes all fingertips together, and a
  wing node where an applied local displacement gives one fingertip its own small
  adjustment. Beam section (width, height, second moment) and node positions are the
  design variables, solved with a stiffness-matrix model built on Euler-Bernoulli
  and Timoshenko beams.'
function: One printed structure that can make a fast, large approach and then a small
  precise adjustment at the same fingertip, which is the motion a scraping or wiping
  end-effector needs when a pad must be brought onto a surface and its contact force
  then trimmed without a second actuator.
mechanism: 'Load-path selection through the stiffness matrix: driving the shuttle
  node excites the symmetric mode so every tip moves in unison, while driving the
  wing node excites a local bending mode that appears only at that tip. There are
  no joints, hinges, assembly or friction, and the split between coarse and fine travel
  is set by a geometrical ratio of the beam geometry, so the whole frame is scalable
  and reconfigurable.'
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Prototype fabricated on a Stratasys PolyJet printer, multi-material photopolymer
  jetted and UV-cured with removable support, Mayyas 2025
actuation:
- servo
- other
parameters:
- name: beams in the symmetric unit
  min: 5
  max: 5
  unit: count
  note: five-beam symmetrical continuum
- name: independent input nodes
  min: 2
  max: 2
  unit: count
  note: shuttle for synchronised coarse motion, wing for localised fine motion
- name: beam width
  min: null
  max: null
  unit: mm
  note: a stated design variable; numeric values sit past the 20k-character extract
- name: beam height
  min: null
  max: null
  unit: mm
  note: design variable feeding the second moment of area and hence local stiffness
- name: geometrical ratio (GR)
  min: null
  max: null
  unit: null
  note: the source's metric linking input load to output motion; the value table was
    not in the extract
- name: planar or spatial configuration
  min: null
  max: null
  unit: null
  note: same unit works folded into 3D; the gripper is 3D and the analysis is shown
    for a 2D pair
references:
- doi: 10.3390/act14040192
  arxiv: null
  title: Topological Design and Modeling of 3D-Printed Grippers for Combined Precision
    and Coarse Robotics Assembly
  year: 2025
  resolved: true
tags:
- grasp
- reach
- stiffen
- conform
confidence: 0.5
status: verified
restricted: false
notes: No organism, so bio_scale_mm is set to 0-0 to record that no biological functional
  unit exists in the source rather than inventing one. PolyJet evidence only - nothing
  FDM is reported - so this is a design and modelling template (stiffness-matrix,
  two input nodes, monolithic) rather than a validated brick, even though the geometry
  is thin-beam and would print in PLA or TPU. Overlaps the flexure family (blk_flexure
  bricks, blk_printed_tpu_monolithic_flexure_finger) and blk_dual_mode_graded_stiffness_pinch_tip
  on the coarse/fine split; the new angle is that switching between the two modes
  is done by choosing which node the servo pushes, not by switching structure. Actuator
  type is not stated in the source beyond applied force or displacement inputs, hence
  'other' beside 'servo'.
provenance:
  query: multistable 3D printed mechanism gripper tendon
  seed: j036
  source: s2
  worker: j036
  batch: 3
---

# Two-input coarse-fine compliant frame

Organism: None (engineered compliant mechanism; the source compares the arrayed structure to prosthetic digits).

Structure. A single monolithic symmetrical continuum of five beams with two separate input nodes: a shuttle node that opens or closes all fingertips together, and a wing node where an applied local displacement gives one fingertip its own small adjustment. Beam section (width, height, second moment) and node positions are the design variables, solved with a stiffness-matrix model built on Euler-Bernoulli and Timoshenko beams.

Function. One printed structure that can make a fast, large approach and then a small precise adjustment at the same fingertip, which is the motion a scraping or wiping end-effector needs when a pad must be brought onto a surface and its contact force then trimmed without a second actuator.

Mechanism. Load-path selection through the stiffness matrix: driving the shuttle node excites the symmetric mode so every tip moves in unison, while driving the wing node excites a local bending mode that appears only at that tip. There are no joints, hinges, assembly or friction, and the split between coarse and fine travel is set by a geometrical ratio of the beam geometry, so the whole frame is scalable and reconfigurable.

Scale: organism 0 to 0 mm; proposed brick 40 to 120 mm.

Other print evidence (not FDM):
- Prototype fabricated on a Stratasys PolyJet printer, multi-material photopolymer jetted and UV-cured with removable support, Mayyas 2025

References:
- Topological Design and Modeling of 3D-Printed Grippers for Combined Precision and Coarse Robotics Assembly (2025), doi:10.3390/act14040192

Notes. No organism, so bio_scale_mm is set to 0-0 to record that no biological functional unit exists in the source rather than inventing one. PolyJet evidence only - nothing FDM is reported - so this is a design and modelling template (stiffness-matrix, two input nodes, monolithic) rather than a validated brick, even though the geometry is thin-beam and would print in PLA or TPU. Overlaps the flexure family (blk_flexure bricks, blk_printed_tpu_monolithic_flexure_finger) and blk_dual_mode_graded_stiffness_pinch_tip on the coarse/fine split; the new angle is that switching between the two modes is done by choosing which node the servo pushes, not by switching structure. Actuator type is not stated in the source beyond applied force or displacement inputs, hence 'other' beside 'servo'.
