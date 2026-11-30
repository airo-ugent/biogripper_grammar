---
id: blk_thick_panel_offset_crease_waterbomb
name: Thick-panel offset-crease waterbomb finger
organism: none; four-unit thick-panel origami gripper whose creases are offset onto
  one face of a finite-thickness panel
structure: Four identical units, each a six-crease waterbomb pattern formed in panels
  of finite thickness, with every crease placed on the top or the bottom face of the
  sheet instead of through its mid-surface. Kinematically each unit is a plane-symmetric
  Bricard linkage and the gripper is an assembly of them.
function: 'For the device: the whole four-finger gripper closes on one input, so a
  single motor and a set of tendons drive it, and the offsetting is what allows thick
  load-bearing panels to fold at all. The authors also report it grasping non-symmetrical
  objects.'
mechanism: Zero-thickness origami folds through spherical linkages at each vertex;
  giving the panels thickness turns those into spatial linkages, which cuts degrees
  of freedom - a flat waterbomb has multiple DOFs while its thick-panel twin has exactly
  one. That single mobility is the stiffness the finger pushes with, and it is set
  purely by where the printed hinges sit relative to the panel faces, so a template
  can vary offset side, panel thickness and crease count to trade stroke against blocking
  force.
bio_scale_mm:
- 50.0
- 130.0
print_scale_mm:
- 50.0
- 110.0
fdm_evidence: []
other_print_evidence:
- Four-unit gripper prototype made using 3D printing technology, process and material
  unstated in the abstract (Liu 2021)
actuation:
- tendon
parameters:
- name: units
  min: 4
  max: 4
  unit: '-'
  note: four waterbomb units complete the gripper
- name: creases_per_unit
  min: 6
  max: 6
  unit: '-'
  note: six-crease waterbomb base
- name: panel_t_mm
  min: 2
  max: 8
  unit: mm
  note: finite panel thickness that makes crease offsetting necessary; proposed printed
    range
- name: crease_offset_side
  min: null
  max: null
  unit: '-'
  note: top or bottom face, alternating at shared vertices; the key print variable
- name: dof
  min: 1
  max: 1
  unit: '-'
  note: reduced from the multiple DOFs of the zero-thickness pattern
- name: motors
  min: 1
  max: 1
  unit: '-'
  note: one motor driving a set of tendons
- name: hinge_t_mm
  min: 0.4
  max: 1.2
  unit: mm
  note: matching the library flexure brick, proposed
references:
- doi: 10.3389/frobt.2021.730227
  arxiv: null
  title: A 3D-Printable Robotic Gripper Based on Thick Panel Origami
  year: 2021
  resolved: true
tags:
- wrap
- grasp
- conform
- stiffen
confidence: 0.7
status: verified
restricted: false
notes: 'Not a bistable snap; carded because it is this seed''s answer to how a printed
  finger of real thickness gets working hinges (creases offset onto one face, converting
  spherical to spatial linkages and collapsing many DOFs to one), which every snap-ribbon
  brick here eventually has to solve. Abstract only, no text_file, so no numbers are
  available: the tip positions, tendon actuation forces and grasping forces that the
  abstract says were measured are not quoted, and every parameter is marked proposed
  or taken from the pattern itself. Disclosure: the abstract says only ''3D printing
  technology'' without naming a process or filament, so it sits in other_print_evidence,
  not fdm_evidence. Overlap: shares ground with library wrist_waterbomb (constant-force
  tapered waterbomb panel) on crease geometry and with flexure (hinge_mm 0.4-1.2)
  on printed living hinges; unlike both, it constrains motion by crease placement
  rather than hinge thickness alone.'
provenance:
  query: bistable origami gripper printed
  seed: s018
  source: openalex
  worker: s018
  batch: 4
---

# Thick-panel offset-crease waterbomb finger

Organism: none; four-unit thick-panel origami gripper whose creases are offset onto one face of a finite-thickness panel.

Structure. Four identical units, each a six-crease waterbomb pattern formed in panels of finite thickness, with every crease placed on the top or the bottom face of the sheet instead of through its mid-surface. Kinematically each unit is a plane-symmetric Bricard linkage and the gripper is an assembly of them.

Function. For the device: the whole four-finger gripper closes on one input, so a single motor and a set of tendons drive it, and the offsetting is what allows thick load-bearing panels to fold at all. The authors also report it grasping non-symmetrical objects.

Mechanism. Zero-thickness origami folds through spherical linkages at each vertex; giving the panels thickness turns those into spatial linkages, which cuts degrees of freedom - a flat waterbomb has multiple DOFs while its thick-panel twin has exactly one. That single mobility is the stiffness the finger pushes with, and it is set purely by where the printed hinges sit relative to the panel faces, so a template can vary offset side, panel thickness and crease count to trade stroke against blocking force.

Scale: organism 50 to 130 mm; proposed brick 50 to 110 mm.

Other print evidence (not FDM):
- Four-unit gripper prototype made using 3D printing technology, process and material unstated in the abstract (Liu 2021)

References:
- A 3D-Printable Robotic Gripper Based on Thick Panel Origami (2021), doi:10.3389/frobt.2021.730227

Notes. Not a bistable snap; carded because it is this seed's answer to how a printed finger of real thickness gets working hinges (creases offset onto one face, converting spherical to spatial linkages and collapsing many DOFs to one), which every snap-ribbon brick here eventually has to solve. Abstract only, no text_file, so no numbers are available: the tip positions, tendon actuation forces and grasping forces that the abstract says were measured are not quoted, and every parameter is marked proposed or taken from the pattern itself. Disclosure: the abstract says only '3D printing technology' without naming a process or filament, so it sits in other_print_evidence, not fdm_evidence. Overlap: shares ground with library wrist_waterbomb (constant-force tapered waterbomb panel) on crease geometry and with flexure (hinge_mm 0.4-1.2) on printed living hinges; unlike both, it constrains motion by crease placement rather than hinge thickness alone.
