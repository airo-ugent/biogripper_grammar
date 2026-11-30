---
id: blk_form_enclosing_finger_boundary_profile
name: Form-enclosing finger boundary profile
organism: none (design rule for a bending finger; the biological analogue is a wrapping
  cephalopod arm)
structure: The outline of a bending finger, specified as a curve rather than a straight
  beam, chosen so that once the finger is loaded and settles into its natural bent
  shape its outline closes around the object silhouette. Hu et al. optimise this boundary
  for a kirigami gripper, representing the finger as an FEM body and iterating its
  edge.
function: It buys form closure - the object is caged by surface contact instead of
  being held by friction alone - out of a single underactuated bend. For this project
  that is what keeps a held cloth seated against a concave bowl or a convex pipe instead
  of skating off when the arm reverses.
mechanism: 'The deformed shape is solved by a minimum-energy rule, and the boundary
  is iterated until the bent outline matches the target envelope under explicit geometric
  constraints, so the optimiser is universal for any finger whose bent shape can be
  simulated or measured. The paper derives objective functions and constraints to
  rank candidate outlines quantitatively instead of by eye, validated in ANSYS and
  by experiment. For a brick this becomes a template input: hand it an object envelope,
  it returns the outline, wall thickness and stop geometry.'
bio_scale_mm:
- 20.0
- 100.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence:
- Kirigami gripper with an optimised finger boundary built and tested alongside ANSYS
  simulation (Hu 2023, DOI 10.1109/robio58561.2023.10354699); process, material and
  actuator not stated in the abstract
actuation:
- tendon
- host_jaw
parameters:
- name: finger_length
  min: 40
  max: 150
  unit: mm
  note: proposed for a cobot finger
- name: unbent_boundary_radius
  min: 20
  max: 500
  unit: mm
  note: control arc of the outline; 500 mm is effectively straight, the optimiser
    moves it
- name: target_object_diameter
  min: 10
  max: 90
  unit: mm
  note: the envelope to cage; covers the pipe, bowl and bottle targets of the task
    set
- name: wrap_angle_after_bend
  min: 180
  max: 330
  unit: deg
  note: proposed; past about 180 degrees the contact becomes form rather than friction
    closure
- name: wall_thickness
  min: 1
  max: 5
  unit: mm
  note: proposed; sets the bend the boundary will actually achieve
- name: actuation_bending_angle
  min: 0
  max: 180
  unit: deg
  note: the input the optimiser solves the deformed shape for
- name: tip_stop_offset
  min: 0
  max: 20
  unit: mm
  note: proposed geometric constraint for the over-travel limit
references:
- doi: 10.1109/robio58561.2023.10354699
  arxiv: null
  title: Geometric design of a kirigami gripper with form-enclosing grasping mode
  year: 2023
  resolved: true
tags:
- grasp
- wrap
- conform
- lock
confidence: 0.68
status: verified
restricted: false
notes: 'OVERLAP: `taper` and `log_spiral` both encode ''a bending profile that wraps'',
  and this card should probably be read as a design method attached to those bricks
  rather than a new geometry - it is the only source in this seed that gives a rule
  for choosing the outline from the object. New content versus batch 0: nothing in
  the library computes a boundary from a target envelope, and form closure is precisely
  the ''hold under contact disturbance'' requirement. DOUBT: single ROBIO conference
  abstract, no OA text, so I have no material, actuator, process or any number at
  all from the source; every parameter here is my proposal and the abstract does not
  name the actuator (tendon and host-jaw are my guess for a printed version). bio_scale_mm
  is not an animal size - it is the object envelope a finger must cage. Confidence
  is limited by that: the geometry is trivially printable, but a printed TPU finger
  will not reach the FEM''s bent shape without calibration.'
provenance:
  query: kirigami gripper grasp
  seed: s194
  source: s2
  worker: s194
  batch: 1
---

# Form-enclosing finger boundary profile

Organism: none (design rule for a bending finger; the biological analogue is a wrapping cephalopod arm).

Structure. The outline of a bending finger, specified as a curve rather than a straight beam, chosen so that once the finger is loaded and settles into its natural bent shape its outline closes around the object silhouette. Hu et al. optimise this boundary for a kirigami gripper, representing the finger as an FEM body and iterating its edge.

Function. It buys form closure - the object is caged by surface contact instead of being held by friction alone - out of a single underactuated bend. For this project that is what keeps a held cloth seated against a concave bowl or a convex pipe instead of skating off when the arm reverses.

Mechanism. The deformed shape is solved by a minimum-energy rule, and the boundary is iterated until the bent outline matches the target envelope under explicit geometric constraints, so the optimiser is universal for any finger whose bent shape can be simulated or measured. The paper derives objective functions and constraints to rank candidate outlines quantitatively instead of by eye, validated in ANSYS and by experiment. For a brick this becomes a template input: hand it an object envelope, it returns the outline, wall thickness and stop geometry.

Scale: organism 20 to 100 mm; proposed brick 60 to 150 mm.

Other print evidence (not FDM):
- Kirigami gripper with an optimised finger boundary built and tested alongside ANSYS simulation (Hu 2023, DOI 10.1109/robio58561.2023.10354699); process, material and actuator not stated in the abstract

References:
- Geometric design of a kirigami gripper with form-enclosing grasping mode (2023), doi:10.1109/robio58561.2023.10354699

Notes. OVERLAP: `taper` and `log_spiral` both encode 'a bending profile that wraps', and this card should probably be read as a design method attached to those bricks rather than a new geometry - it is the only source in this seed that gives a rule for choosing the outline from the object. New content versus batch 0: nothing in the library computes a boundary from a target envelope, and form closure is precisely the 'hold under contact disturbance' requirement. DOUBT: single ROBIO conference abstract, no OA text, so I have no material, actuator, process or any number at all from the source; every parameter here is my proposal and the abstract does not name the actuator (tendon and host-jaw are my guess for a printed version). bio_scale_mm is not an animal size - it is the object envelope a finger must cage. Confidence is limited by that: the geometry is trivially printable, but a printed TPU finger will not reach the FEM's bent shape without calibration.
