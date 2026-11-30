---
id: blk_auxetic_lattice_orientation_tuned_caging
name: Auxetic lattice orientation-tuned caging finger
organism: No organism in source (handled object is Solanum lycopersicum, cultivated
  tomato)
structure: A six-finger gripper with a rigid outer frame carrying a soft auxetic lattice
  inside each finger, the unit cells laid at 0, 30, 45 or 60 degrees to the finger
  axis. The fingers surround the object rather than pinching it (caging grasp).
function: It restrains a soft, irregular fruit at low contact force and minimal surface
  damage while a motor closes the frame, the standard requirement for handling deformable
  objects that must also be released cleanly.
mechanism: A negative-Poisson lattice dilates instead of necking under load, so the
  contact patch spreads over the curved surface and peak pressure stays low. Rotating
  the unit cell rotates the direction in which the structure is compliant, so one
  cell geometry gives four different combinations of conformability, grasping force
  and motor torque, measured with 2D digital image correlation and nonlinear finite-element
  models. The rigid frame carries the load path while the lattice only conforms.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- tendon
parameters:
- name: unit_cell_inclination
  min: 0
  max: 60
  unit: deg
  note: tested at 0, 30, 45 and 60 deg; reported as the dominant variable on compliance,
    contact force and energy efficiency
- name: finger_count
  min: 6
  max: 6
  unit: count
  note: six-finger caging layout, soft-rigid hybrid
- name: unit_cell_size
  min: null
  max: null
  unit: null
  note: not stated in the abstract; full text was not pre-fetched for this hit
- name: lattice_wall_thickness
  min: null
  max: null
  unit: null
  note: not stated in the abstract; contact-force and torque values are in the paper,
    not in the abstract
references:
- doi: null
  arxiv: '2510.10016'
  title: 'Meta-gripper for Tomato Harvesting: Analysis of Auxetic Structures with
    Lattice Orientation Variations'
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'No biological mechanism here - kept because the batch class explicitly asks
  for lattice and metamaterial fingers and because unit-cell inclination is a parameter
  none of the existing bricks spans (the nearest, `pad_plain` and `taper`, are not
  graded lattices, and this card would more likely merge with the gradient-lattice
  card than promote on its own). bio_scale_mm is [0, 0] as an honest placeholder:
  there is no organism and the abstract gives no dimension for the fruit or the fingers.
  print_scale_mm 40-120 mm is my proposal for a caging finger segment, not a source
  number. Both evidence lists are empty because the abstract never states fabrication
  (its ''3D'' refers to the caging grasp, and ''experimental validation'' is not identified
  as printed prototypes) - the curator will need the full text before criterion 1
  can be met. The reference title arrived in the hits file already missing its opening
  words; copied verbatim, do not expand it from memory. Confidence 0.5 reflects that
  re-entrant/honeycomb auxetic lattices are normally printable in TPU but nothing
  here proves it.'
provenance:
  query: lattice finger soft
  seed: s206
  source: arxiv
  worker: s206
  batch: 1
---

# Auxetic lattice orientation-tuned caging finger

Organism: No organism in source (handled object is Solanum lycopersicum, cultivated tomato).

Structure. A six-finger gripper with a rigid outer frame carrying a soft auxetic lattice inside each finger, the unit cells laid at 0, 30, 45 or 60 degrees to the finger axis. The fingers surround the object rather than pinching it (caging grasp).

Function. It restrains a soft, irregular fruit at low contact force and minimal surface damage while a motor closes the frame, the standard requirement for handling deformable objects that must also be released cleanly.

Mechanism. A negative-Poisson lattice dilates instead of necking under load, so the contact patch spreads over the curved surface and peak pressure stays low. Rotating the unit cell rotates the direction in which the structure is compliant, so one cell geometry gives four different combinations of conformability, grasping force and motor torque, measured with 2D digital image correlation and nonlinear finite-element models. The rigid frame carries the load path while the lattice only conforms.

Scale: organism 0 to 0 mm; proposed brick 40 to 120 mm.

References:
- Meta-gripper for Tomato Harvesting: Analysis of Auxetic Structures with Lattice Orientation Variations (2025), arXiv:2510.10016

Notes. No biological mechanism here - kept because the batch class explicitly asks for lattice and metamaterial fingers and because unit-cell inclination is a parameter none of the existing bricks spans (the nearest, `pad_plain` and `taper`, are not graded lattices, and this card would more likely merge with the gradient-lattice card than promote on its own). bio_scale_mm is [0, 0] as an honest placeholder: there is no organism and the abstract gives no dimension for the fruit or the fingers. print_scale_mm 40-120 mm is my proposal for a caging finger segment, not a source number. Both evidence lists are empty because the abstract never states fabrication (its '3D' refers to the caging grasp, and 'experimental validation' is not identified as printed prototypes) - the curator will need the full text before criterion 1 can be met. The reference title arrived in the hits file already missing its opening words; copied verbatim, do not expand it from memory. Confidence 0.5 reflects that re-entrant/honeycomb auxetic lattices are normally printable in TPU but nothing here proves it.
