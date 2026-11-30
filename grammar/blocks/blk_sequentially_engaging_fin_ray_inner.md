---
id: blk_sequentially_engaging_fin_ray_inner
name: Sequentially engaging Fin Ray inner stops
organism: Actinopterygii (ray-finned fishes) fin, abstracted into staged load paths
structure: A hollow TPU Fin Ray finger with extra inner structures set clear of the
  crossbeams, so they only touch and start carrying load after the finger has deformed
  a fixed amount.
function: 'Widens the load range of one soft finger: light loads are gripped gently,
  heavier loads run into a second and third stiffness, so the same printed part serves
  both fragile and heavy items.'
mechanism: The Fin Ray shell conforms first; as deflection grows an inner element
  is brought into contact and shares the load, stepping stiffness up in discrete stages
  instead of ramping it. Combining experiments and simulation, the authors show the
  sequential engagement carries multi-stage grasping loads and extends the application
  range.
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 50.0
- 100.0
fdm_evidence: []
other_print_evidence:
- TPU Fin Ray fingers with multi-stage sequentially engageable inner structures, print
  process not named in the abstract, Barrio Lopez 2025
actuation:
- passive
- servo
- host_jaw
parameters:
- name: number of engageable stages
  min: null
  max: null
  unit: count
  note: described as multi-stage; the abstract does not say how many inner structures
- name: engagement gap to first contact
  min: null
  max: null
  unit: mm
  note: this clearance is the tunable that fixes the load at which each stage engages;
    no value in the abstract
- name: stage position along finger
  min: 50
  max: 67
  unit: percent of finger length
  note: my proposal, placing the stops where the contact zone deforms most (Hoang
    2026, same finger family)
- name: inner structure wall thickness
  min: null
  max: null
  unit: mm
  note: not given
- name: TPU shore grade
  min: null
  max: null
  unit: null
  note: TPU only; grade not stated in the abstract
references:
- doi: 10.1109/robosoft63089.2025.11020966
  arxiv: null
  title: Functionally Multistage Engageable Structures for Fin Ray Soft Robotics Fingers
    *
  year: 2025
  resolved: true
- doi: 10.37636/recit.v9n3e502
  arxiv: null
  title: Design, fabrication, and experimental evaluation of a three-finger Fin Ray
    soft gripper
  year: 2026
  resolved: true
tags:
- stiffen
- lock
- grasp
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: sits with blk_gear_shifted_stepped_stiffness_spring (stepped stiffness),
  blk_rotational_layer_jamming_printed_finger and blk_cross_layer_jamming_finger_body
  (friction stiffening), and blk_fish_fin_ray_crossbeam_conforming_finger. Its distinct
  brick idea is a purely geometric, monolithically printed stiffness switch, clearance-defined
  stages inside the finger with no vacuum and no granular fill, which is the cheapest
  stiffness switching this seed surfaced; the angled-strut friction effect in Velasquez
  2026 is the continuous version of the same trick. Abstract only and no open-access
  url, so all geometry is placeholder and the print evidence is process unstated.
  Flagged for a full-text follow-up.'
provenance:
  query: fin ray gripper servo actuated 3D printed TPU
  seed: v027
  source: s2
  worker: v027
  batch: 2
---

# Sequentially engaging Fin Ray inner stops

Organism: Actinopterygii (ray-finned fishes) fin, abstracted into staged load paths.

Structure. A hollow TPU Fin Ray finger with extra inner structures set clear of the crossbeams, so they only touch and start carrying load after the finger has deformed a fixed amount.

Function. Widens the load range of one soft finger: light loads are gripped gently, heavier loads run into a second and third stiffness, so the same printed part serves both fragile and heavy items.

Mechanism. The Fin Ray shell conforms first; as deflection grows an inner element is brought into contact and shares the load, stepping stiffness up in discrete stages instead of ramping it. Combining experiments and simulation, the authors show the sequential engagement carries multi-stage grasping loads and extends the application range.

Scale: organism 10 to 60 mm; proposed brick 50 to 100 mm.

Other print evidence (not FDM):
- TPU Fin Ray fingers with multi-stage sequentially engageable inner structures, print process not named in the abstract, Barrio Lopez 2025

References:
- Functionally Multistage Engageable Structures for Fin Ray Soft Robotics Fingers * (2025), doi:10.1109/robosoft63089.2025.11020966
- Design, fabrication, and experimental evaluation of a three-finger Fin Ray soft gripper (2026), doi:10.37636/recit.v9n3e502

Notes. Overlap: sits with blk_gear_shifted_stepped_stiffness_spring (stepped stiffness), blk_rotational_layer_jamming_printed_finger and blk_cross_layer_jamming_finger_body (friction stiffening), and blk_fish_fin_ray_crossbeam_conforming_finger. Its distinct brick idea is a purely geometric, monolithically printed stiffness switch, clearance-defined stages inside the finger with no vacuum and no granular fill, which is the cheapest stiffness switching this seed surfaced; the angled-strut friction effect in Velasquez 2026 is the continuous version of the same trick. Abstract only and no open-access url, so all geometry is placeholder and the print evidence is process unstated. Flagged for a full-text follow-up.
