---
id: blk_stacked_interchangeable_fin_ray_modules
name: Stacked interchangeable Fin Ray modules
organism: Actinopterygii (ray-finned fishes) fin rays, abstracted as stacked plates
structure: Several thin Fin Ray plates stacked along the finger axis, each an independent
  replaceable module, with a compact coaxial solenoid in the body pulling on the whole
  stack; the fins come in silicone or TPU.
function: Gives conformity in three dimensions instead of one bending plane, and lets
  the operator change stiffness or fin geometry per task without rebuilding the gripper.
  The stack was benchmarked by catching falling objects.
mechanism: Each layer bends toward its own local contact, so the stack matches a lumpy
  surface while the solenoid delivers a short-stroke, high-speed closing impulse.
  Deformation is read optically from outside by a light-diffusion fin scheme, so nothing
  stiffening is embedded in the compliant part. Cosserat-rod modelling and bond-graph
  analysis characterise the deformation mechanics and the force response.
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 60.0
- 100.0
fdm_evidence: []
other_print_evidence:
- Interchangeable TPU and silicone fin modules, fabrication process not stated in
  the text available to me (it stops in Section 2 of a 29-page paper), Chancharoen
  2026
actuation:
- other
- passive
parameters:
- name: stacked Fin Ray segments per finger
  min: null
  max: null
  unit: count
  note: described as multiple vertically stacked segments; the count is in Section
    3, outside the captured text
- name: segment height
  min: 15
  max: 30
  unit: mm
  note: my proposal so three or four layers make a 60 to 100 mm finger; not a source
    value
- name: fin module material and stiffness
  min: null
  max: null
  unit: null
  note: silicone or TPU fins, swapped for task-specific stiffness and geometry
- name: solenoid stroke
  min: null
  max: null
  unit: mm
  note: compact coaxial solenoid; value not in the captured text
- name: module joining feature
  min: null
  max: null
  unit: null
  note: modular substitutable fins; the coupling geometry is not stated here, though
    magnetic coupling is named as a trend in their related work
references:
- doi: 10.3390/act15010052
  arxiv: null
  title: Electro-Actuated Customizable Stacked Fin Ray Gripper for Adaptive Object
    Handling
  year: 2026
  resolved: true
tags:
- conform
- wrap
- grasp
- capture
confidence: 0.62
status: verified
restricted: false
notes: 'Overlap: blk_repeatable_stacked_continuum_module covers stacking of repeatable
  modules and blk_fish_fin_ray_crossbeam_conforming_finger the single-layer finger;
  the new brick idea is stacking fin-ray layers through the thickness so one segment
  conforms out of plane, plus swap-in stiffness. Solenoid actuation is filed under
  other because no enum value fits an electromagnetic actuator. Main weakness: I only
  had Sections 1 and 2 of this paper, since the captured open-access text ends at
  Section 2.5, so nothing about their own build process or dimensions could be verified;
  a Section 3 pull is what would make this templateable. This work also extends a
  conference paper that is not in my hits.'
provenance:
  query: fin ray gripper servo actuated 3D printed TPU
  seed: v027
  source: s2
  worker: v027
  batch: 2
---

# Stacked interchangeable Fin Ray modules

Organism: Actinopterygii (ray-finned fishes) fin rays, abstracted as stacked plates.

Structure. Several thin Fin Ray plates stacked along the finger axis, each an independent replaceable module, with a compact coaxial solenoid in the body pulling on the whole stack; the fins come in silicone or TPU.

Function. Gives conformity in three dimensions instead of one bending plane, and lets the operator change stiffness or fin geometry per task without rebuilding the gripper. The stack was benchmarked by catching falling objects.

Mechanism. Each layer bends toward its own local contact, so the stack matches a lumpy surface while the solenoid delivers a short-stroke, high-speed closing impulse. Deformation is read optically from outside by a light-diffusion fin scheme, so nothing stiffening is embedded in the compliant part. Cosserat-rod modelling and bond-graph analysis characterise the deformation mechanics and the force response.

Scale: organism 10 to 60 mm; proposed brick 60 to 100 mm.

Other print evidence (not FDM):
- Interchangeable TPU and silicone fin modules, fabrication process not stated in the text available to me (it stops in Section 2 of a 29-page paper), Chancharoen 2026

References:
- Electro-Actuated Customizable Stacked Fin Ray Gripper for Adaptive Object Handling (2026), doi:10.3390/act15010052

Notes. Overlap: blk_repeatable_stacked_continuum_module covers stacking of repeatable modules and blk_fish_fin_ray_crossbeam_conforming_finger the single-layer finger; the new brick idea is stacking fin-ray layers through the thickness so one segment conforms out of plane, plus swap-in stiffness. Solenoid actuation is filed under other because no enum value fits an electromagnetic actuator. Main weakness: I only had Sections 1 and 2 of this paper, since the captured open-access text ends at Section 2.5, so nothing about their own build process or dimensions could be verified; a Section 3 pull is what would make this templateable. This work also extends a conference paper that is not in my hits.
