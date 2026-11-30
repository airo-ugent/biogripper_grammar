---
id: blk_monolithic_printed_pneumatic_fin_ray
name: Monolithic printed pneumatic Fin Ray finger
organism: Actinopterygii (ray-finned fishes) fin ray, paired with a soft pneumatic
  chamber
structure: One finger whose back is a soft pneumatic bending chamber and whose contact
  face is a Fin Ray crossbeam layer, printed as a single part in a single FDM run
  in TPU.
function: The chamber supplies the bend and the fin-ray skin moulds itself to the
  object, giving high conformability; the gripper lifted a heavy load and grasped
  objects differing in weight, shape, texture and stiffness.
mechanism: Pressurising the chamber curves the finger, while the crossbeam layer on
  the contact side deforms toward the object instead of pushing away from it, which
  keeps contact area and pressure even. FEM of the chamber predicted deformation and
  blocked force that the bench tests matched.
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence:
- Fully printed monolithic soft pneumatic Fin Ray gripper fingers, TPU, single print
  step on a low-cost open-source FDM printer, Tawk 2019
other_print_evidence: []
actuation:
- pneumatic
- passive
parameters:
- name: finger length
  min: 40
  max: 80
  unit: mm
  note: no dimension in the abstract; kept below the 100 mm all-TPU finger because
    the chamber wall sets a minimum printable thickness
- name: chamber wall thickness
  min: null
  max: null
  unit: mm
  note: the airtight-versus-bendable trade-off; value is in the paper body, not the
    abstract
- name: pneumatic chambers per finger
  min: null
  max: null
  unit: count
  note: a novel chamber design is claimed; count unstated
- name: crossbeam count on the contact face
  min: 1
  max: 16
  unit: count
  note: from the Antunes 2025 study of the same finger family
- name: print orientation and layer height
  min: null
  max: null
  unit: mm
  note: critical for a monolithic airtight print; not in the abstract
references:
- doi: 10.1109/aim.2019.8868668
  arxiv: null
  title: Fully 3D Printed Monolithic Soft Gripper with High Conformal Grasping Capability
  year: 2019
  resolved: true
- doi: 10.5220/0013944900003982
  arxiv: null
  title: Automated Computational Workflow for the Parametric Design and Optimization
    of a 3D-Printed Fin Ray Effect Soft Robotic Finger
  year: 2025
  resolved: true
tags:
- conform
- wrap
- grasp
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: blk_fish_fin_ray_crossbeam_conforming_finger plus blk_monolithic_compliant_jointed_soft_finger.
  This is the one hit in the seed that names the process explicitly (fused deposition
  modeling, TPU, single print step), so it is the strongest printed evidence that
  a fin-ray contact layer and an actuator can be co-printed monolithically. Outside
  the servo-integrated class by actuation, kept because the query surfaced it and
  because the monolithic print route is the alternative to our bolt-on servo fingers.
  Residual risk: airtight TPU in one print, and the tethered air supply a wiping task
  on a cobot may not tolerate. Abstract only, no open-access url, so chamber geometry
  is placeholder.'
provenance:
  query: fin ray gripper servo actuated 3D printed TPU
  seed: v027
  source: s2
  worker: v027
  batch: 2
---

# Monolithic printed pneumatic Fin Ray finger

Organism: Actinopterygii (ray-finned fishes) fin ray, paired with a soft pneumatic chamber.

Structure. One finger whose back is a soft pneumatic bending chamber and whose contact face is a Fin Ray crossbeam layer, printed as a single part in a single FDM run in TPU.

Function. The chamber supplies the bend and the fin-ray skin moulds itself to the object, giving high conformability; the gripper lifted a heavy load and grasped objects differing in weight, shape, texture and stiffness.

Mechanism. Pressurising the chamber curves the finger, while the crossbeam layer on the contact side deforms toward the object instead of pushing away from it, which keeps contact area and pressure even. FEM of the chamber predicted deformation and blocked force that the bench tests matched.

Scale: organism 10 to 60 mm; proposed brick 40 to 80 mm.

FDM evidence:
- Fully printed monolithic soft pneumatic Fin Ray gripper fingers, TPU, single print step on a low-cost open-source FDM printer, Tawk 2019

References:
- Fully 3D Printed Monolithic Soft Gripper with High Conformal Grasping Capability (2019), doi:10.1109/aim.2019.8868668
- Automated Computational Workflow for the Parametric Design and Optimization of a 3D-Printed Fin Ray Effect Soft Robotic Finger (2025), doi:10.5220/0013944900003982

Notes. Overlap: blk_fish_fin_ray_crossbeam_conforming_finger plus blk_monolithic_compliant_jointed_soft_finger. This is the one hit in the seed that names the process explicitly (fused deposition modeling, TPU, single print step), so it is the strongest printed evidence that a fin-ray contact layer and an actuator can be co-printed monolithically. Outside the servo-integrated class by actuation, kept because the query surfaced it and because the monolithic print route is the alternative to our bolt-on servo fingers. Residual risk: airtight TPU in one print, and the tethered air supply a wiping task on a cobot may not tolerate. Abstract only, no open-access url, so chamber geometry is placeholder.
