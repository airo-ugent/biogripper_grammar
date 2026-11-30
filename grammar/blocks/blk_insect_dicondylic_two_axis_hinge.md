---
id: blk_insect_dicondylic_two_axis_hinge
name: Insect dicondylic two-axis hinge
organism: Insecta (dicondylic femur-tibia and trochanter leg joints)
structure: A single-DOF limb hinge whose head carries two separated condyles, anterior
  and posterior, that ride in matching sockets of the distal segment, bridged by a
  stiffened trochlear arch and joined by flexible membrane between them.
function: Constrains the leg segment to one reliable swing plane while carrying the
  push-pull and twisting loads of walking, so the joint does not pull apart or rotate
  about the limb's long axis.
mechanism: 'Two bearing points a fixed distance apart define one axis, so rotation
  about that axis is free but moment about the limb''s own long axis and axial pull-out
  are reacted as a couple between the condyles instead of by a single point. U-Arm
  reports the identical failure mode in printed leader arms and the identical fix:
  the small contact area of single-plate joint connections loosens or breaks under
  the high radial reciprocating loads on the first few joints, and a dual-axis fixation
  method applied to every joint mitigates it.'
bio_scale_mm:
- 1.0
- 15.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence:
- PLA joint connection plates with dual-axis fixation at every joint of the 6-DoF
  and 7-DoF leader arms, PLA, U-Arm (Zou et al.) 2025, arXiv 2509.02437
other_print_evidence:
- GELLO leader links and joint carriers, process unstated ('3D-printed parts'), Wu
  et al. 2023, arXiv 2309.13037
actuation:
- servo
- passive
parameters:
- name: fixation axes per joint
  min: 2
  max: 2
  unit: count
  note: U-Arm's dual-axis fixation applied to all joints
- name: condyle / bolt spacing
  min: 6
  max: 24
  unit: mm
  note: 'my proposal: wider spacing lowers the moment each bearing carries; no value
    in the sources'
- name: printed wall thickness
  min: 4
  max: 4
  unit: mm
  note: PLA minimum wall set for durability under repeated handling (arXiv 2509.02437)
- name: joints needing the two-axis form
  min: 1
  max: 3
  unit: count
  note: the proximal 'first few joints' carry the worst radial reciprocating load
- name: bearing contact area
  min: null
  max: null
  unit: mm^2
  note: the parameter U-Arm identifies as too small in single-plate joints; not quantified
    there
- name: cost per smart joint
  min: 24
  max: 24
  unit: USD
  note: Dynamixel unit price quoted by U-Arm for a GELLO-style jointed leader
references:
- doi: null
  arxiv: '2509.02437'
  title: 'U-ARM : Ultra low-cost general teleoperation interface for robot manipulation'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2309.13037'
  title: 'GELLO: A General, Low-Cost, and Intuitive Teleoperation Framework for Robot
    Manipulators'
  year: 2023
  resolved: true
tags:
- lock
- stiffen
confidence: 0.8
status: verified
restricted: false
notes: 'Overlaps dxl_joint (family segment) and flexure: this is a load-path rule
  for the printed joint plate, not a new part, and it is the only failure-and-fix
  pair in this seed that a drawing can encode directly (two separated bores instead
  of one plate). bio_scale_mm is my estimate for an insect leg joint; the sources
  report no insect anatomy at all, so the biology here is a named analog for an engineering
  pattern that U-Arm verified in PLA. print_scale_mm chosen from a tabletop 6/7-DoF
  printed leader joint plate. Confidence is high for the geometry, but note the biological
  mechanism (condyles and trochlear arch) is only weakly matched by bolted dual-axis
  plates.'
provenance:
  query: low-cost robot arm teleoperation
  seed: s169
  source: arxiv
  worker: s169
  batch: 1
---

# Insect dicondylic two-axis hinge

Organism: Insecta (dicondylic femur-tibia and trochanter leg joints).

Structure. A single-DOF limb hinge whose head carries two separated condyles, anterior and posterior, that ride in matching sockets of the distal segment, bridged by a stiffened trochlear arch and joined by flexible membrane between them.

Function. Constrains the leg segment to one reliable swing plane while carrying the push-pull and twisting loads of walking, so the joint does not pull apart or rotate about the limb's long axis.

Mechanism. Two bearing points a fixed distance apart define one axis, so rotation about that axis is free but moment about the limb's own long axis and axial pull-out are reacted as a couple between the condyles instead of by a single point. U-Arm reports the identical failure mode in printed leader arms and the identical fix: the small contact area of single-plate joint connections loosens or breaks under the high radial reciprocating loads on the first few joints, and a dual-axis fixation method applied to every joint mitigates it.

Scale: organism 1 to 15 mm; proposed brick 20 to 60 mm.

FDM evidence:
- PLA joint connection plates with dual-axis fixation at every joint of the 6-DoF and 7-DoF leader arms, PLA, U-Arm (Zou et al.) 2025, arXiv 2509.02437

Other print evidence (not FDM):
- GELLO leader links and joint carriers, process unstated ('3D-printed parts'), Wu et al. 2023, arXiv 2309.13037

References:
- U-ARM : Ultra low-cost general teleoperation interface for robot manipulation (2025), arXiv:2509.02437
- GELLO: A General, Low-Cost, and Intuitive Teleoperation Framework for Robot Manipulators (2023), arXiv:2309.13037

Notes. Overlaps dxl_joint (family segment) and flexure: this is a load-path rule for the printed joint plate, not a new part, and it is the only failure-and-fix pair in this seed that a drawing can encode directly (two separated bores instead of one plate). bio_scale_mm is my estimate for an insect leg joint; the sources report no insect anatomy at all, so the biology here is a named analog for an engineering pattern that U-Arm verified in PLA. print_scale_mm chosen from a tabletop 6/7-DoF printed leader joint plate. Confidence is high for the geometry, but note the biological mechanism (condyles and trochlear arch) is only weakly matched by bolted dual-axis plates.
