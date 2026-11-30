---
id: blk_orthogonal_leaf_spring_locking_wrist
name: Orthogonal leaf-spring locking wrist
organism: None reported in source (engineering leaf-spring wrist; directional stiffness
  is the analogue of the human wrist set by flexor-extensor co-contraction)
structure: Two orthogonal leaf springs in series with a rotary joint carrying a mechanical
  lock, built as a 330 g wrist stage with 6-degree-of-freedom deformation (about 40
  mm lateral and 20 mm vertical) at a stated cost of USD 550.
function: Gives way passively when the end-effector collides unexpectedly during contact-rich
  manipulation, then is selectable into stiffer, direction-dependent modes when force
  and precision are needed, so a learned policy survives bumps and still inserts a
  peg.
mechanism: A leaf spring is compliant in transverse bending and stiff in axial shear,
  so pairing two at 90 degrees makes stiffness anisotropic by direction; the rotary
  lock switches each axis between free and held, giving three distinct stiffness modes
  with no continuous power, pressure or complex actuation.
bio_scale_mm:
- 20.0
- 40.0
print_scale_mm:
- 60.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
parameters:
- name: lateral compliance
  min: 40
  max: 40
  unit: mm
  note: reported free deformation
- name: vertical compliance
  min: 20
  max: 20
  unit: mm
  note: reported free deformation; the anisotropy ratio is 2:1
- name: distinct stiffness modes
  min: 3
  max: 3
  unit: count
  note: selectable via the rotary joint locks
- name: stage mass
  min: 330
  max: 330
  unit: g
  note: reported for the built wrist
- name: effective degrees of freedom
  min: 6
  max: 6
  unit: dof
  note: reported deformation capability
- name: leaf-spring thickness
  min: null
  max: null
  unit: mm
  note: not in the abstract; must come from the paper before a template is made
- name: lock type and engagement torque
  min: null
  max: null
  unit: N
  note: abstract says only 'rotary joints with a locking mechanism'
references:
- doi: null
  arxiv: '2602.14434'
  title: A Soft Wrist with Anisotropic and Selectable Stiffness for Robust Robot Learning
    in Contact-rich Manipulation
  year: 2026
  resolved: true
tags:
- conform
- stiffen
- lock
- grasp
confidence: 0.55
status: verified
restricted: false
notes: 'ABSTRACT ONLY - no text_file in the hit, so mechanism and geometry are as
  summarised by the authors and both evidence lists are empty by rule; do not promote
  without reading the paper for materials and the actual lock. OVERLAP: same end goal
  as ''Buckling honeycomb bimodal-stiffness wrist'' (blk_buckling_honeycomb_bimodal_stiffness),
  blk_leaf_spring_passive_finger_base_mount, blk_spring_centred_wrist_with_unidirectional
  and blk_cross_axis_flexural_pivot_wrist_joint. WHAT IT ADDS: a two-axis anisotropic
  (not isotropic) selectable stiffness for a wrist, and a learning-relevant number
  - 76% peg-insertion success vs 43% Fin Ray and 36% rigid - which is the strongest
  argument in this seed that switchable directional stiffness beats a permanently
  compliant wrist for wiping into corners. print_scale_mm 60-110 mm is my estimate
  for a wrist stage between a RM49/dxl joint and the fingers; bio_scale_mm carries
  the two reported deflections. The reported USD 550 and 330 g are compatible with
  an FDM PETG/TPU leaf-spring version. No instructions in the fetched abstract.'
provenance:
  query: stiffness locking joint
  seed: j010
  source: arxiv
  worker: j010
  batch: 3
---

# Orthogonal leaf-spring locking wrist

Organism: None reported in source (engineering leaf-spring wrist; directional stiffness is the analogue of the human wrist set by flexor-extensor co-contraction).

Structure. Two orthogonal leaf springs in series with a rotary joint carrying a mechanical lock, built as a 330 g wrist stage with 6-degree-of-freedom deformation (about 40 mm lateral and 20 mm vertical) at a stated cost of USD 550.

Function. Gives way passively when the end-effector collides unexpectedly during contact-rich manipulation, then is selectable into stiffer, direction-dependent modes when force and precision are needed, so a learned policy survives bumps and still inserts a peg.

Mechanism. A leaf spring is compliant in transverse bending and stiff in axial shear, so pairing two at 90 degrees makes stiffness anisotropic by direction; the rotary lock switches each axis between free and held, giving three distinct stiffness modes with no continuous power, pressure or complex actuation.

Scale: organism 20 to 40 mm; proposed brick 60 to 110 mm.

References:
- A Soft Wrist with Anisotropic and Selectable Stiffness for Robust Robot Learning in Contact-rich Manipulation (2026), arXiv:2602.14434

Notes. ABSTRACT ONLY - no text_file in the hit, so mechanism and geometry are as summarised by the authors and both evidence lists are empty by rule; do not promote without reading the paper for materials and the actual lock. OVERLAP: same end goal as 'Buckling honeycomb bimodal-stiffness wrist' (blk_buckling_honeycomb_bimodal_stiffness), blk_leaf_spring_passive_finger_base_mount, blk_spring_centred_wrist_with_unidirectional and blk_cross_axis_flexural_pivot_wrist_joint. WHAT IT ADDS: a two-axis anisotropic (not isotropic) selectable stiffness for a wrist, and a learning-relevant number - 76% peg-insertion success vs 43% Fin Ray and 36% rigid - which is the strongest argument in this seed that switchable directional stiffness beats a permanently compliant wrist for wiping into corners. print_scale_mm 60-110 mm is my estimate for a wrist stage between a RM49/dxl joint and the fingers; bio_scale_mm carries the two reported deflections. The reported USD 550 and 330 g are compatible with an FDM PETG/TPU leaf-spring version. No instructions in the fetched abstract.
