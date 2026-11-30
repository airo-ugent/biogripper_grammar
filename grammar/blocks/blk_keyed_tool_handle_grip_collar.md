---
id: blk_keyed_tool_handle_grip_collar
name: Keyed tool-handle grip collar
organism: none (two-finger end-effector of a single-arm mobile robot, grip on a handled
  floor mop)
structure: The robot grips a domestic handled mop by its handle and draws it from
  a stand; between handle and mop head there is one free rotational degree of freedom,
  and a printed boss on the stand carries the AR marker the robot aims at.
function: 'Lets a gripper use human-sized cleaning tools: pick the tool from its stand,
  wipe with it, and return it repeatably.'
mechanism: Two opposed fingers on a cylindrical handle supply the grip, which works
  (mop grip 10/10, paper-tube cylinder grasp 10/10 by fitting a cylinder model to
  the point cloud and grasping its side). The free rotation between handle and head
  leaves the head pose unobserved, so the wiping stroke direction wanders and the
  return-to-stand step fails at 6/10, the lowest score in the paper. A printed collar
  that keys onto the handle and bridges the head joint converts grip into a defined
  tool pose.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence:
- AR-marker attachment for the mop stand, made on a 3D printer, material, filament
  and process not stated, Suzuki 2020
actuation:
- host_jaw
- passive
parameters:
- name: handle_diameter_mm
  min: 20
  max: 32
  unit: mm
  note: proposed domestic mop handle range; the source names an off-the-shelf floor
    mop but gives no size
- name: collar_wall_mm
  min: 1.5
  max: 3.0
  unit: mm
  note: proposed PETG or TPU wall
- name: key_flat_width_mm
  min: 4
  max: 10
  unit: mm
  note: proposed anti-rotation flat or key that removes the head's free turn
- name: marker_boss_size_mm
  min: 15
  max: 40
  unit: mm
  note: proposed plate for an AR marker; the printed attachment exists in the source
    but its size is not given
- name: head_torsion_dof
  min: 0
  max: 1
  unit: dof
  note: the one rotation between handle and head that the collar must take out
- name: tube_grasp_diameter_mm
  min: null
  max: null
  unit: mm
  note: the paper tube is grasped on its cylindrical side after a RANSAC cylinder
    fit; no dimensions reported
references:
- doi: 10.1299/jsmermd.2020.2a1-g07
  arxiv: null
  title: Toilet Cleaning Service by Mobile Robot Equipped With RGB-D Camera and Single
    Arm
  year: 2020
  resolved: true
- doi: 10.1109/ieeeconf49454.2021.9382714
  arxiv: null
  title: Toilet Cleaning Service by Mobile Robot Equipped With RGB-D Camera and Single
    Arm
  year: 2021
  resolved: true
tags:
- grasp
- lock
- reach
- clean
confidence: 0.55
status: verified
restricted: false
notes: 'Off the seed''s scraper class but the gripper-side lesson of the full text,
  and the only print in this seed: a 3D-printed marker attachment, process unstated,
  so it sits in other_print_evidence, not fdm_evidence. Overlaps the mount family
  (dg2f_tip, rm49, iso50) rather than any pad; the library has no keyed tool collar.
  The paper''s remedy is software (look at the head pose before stowing); the printed
  remedy proposed here is a collar, which is my inference and is flagged as such in
  the parameter notes. Reported success rates: 10/10 tube recognition, grip, bin recognition
  and disposal; 10/10 stand recognition and mop grip; 8/10 bowl recognition and bowl
  soil removal; 7/10 floor soil removal; 6/10 mop return; 10/10 voice start, stop
  and resume.'
provenance:
  query: toilet cleaning robot
  seed: k014
  source: openalex
  worker: k014
  batch: 4
---

# Keyed tool-handle grip collar

Organism: none (two-finger end-effector of a single-arm mobile robot, grip on a handled floor mop).

Structure. The robot grips a domestic handled mop by its handle and draws it from a stand; between handle and mop head there is one free rotational degree of freedom, and a printed boss on the stand carries the AR marker the robot aims at.

Function. Lets a gripper use human-sized cleaning tools: pick the tool from its stand, wipe with it, and return it repeatably.

Mechanism. Two opposed fingers on a cylindrical handle supply the grip, which works (mop grip 10/10, paper-tube cylinder grasp 10/10 by fitting a cylinder model to the point cloud and grasping its side). The free rotation between handle and head leaves the head pose unobserved, so the wiping stroke direction wanders and the return-to-stand step fails at 6/10, the lowest score in the paper. A printed collar that keys onto the handle and bridges the head joint converts grip into a defined tool pose.

Scale: organism 0 to 0 mm; proposed brick 25 to 60 mm.

Other print evidence (not FDM):
- AR-marker attachment for the mop stand, made on a 3D printer, material, filament and process not stated, Suzuki 2020

References:
- Toilet Cleaning Service by Mobile Robot Equipped With RGB-D Camera and Single Arm (2020), doi:10.1299/jsmermd.2020.2a1-g07
- Toilet Cleaning Service by Mobile Robot Equipped With RGB-D Camera and Single Arm (2021), doi:10.1109/ieeeconf49454.2021.9382714

Notes. Off the seed's scraper class but the gripper-side lesson of the full text, and the only print in this seed: a 3D-printed marker attachment, process unstated, so it sits in other_print_evidence, not fdm_evidence. Overlaps the mount family (dg2f_tip, rm49, iso50) rather than any pad; the library has no keyed tool collar. The paper's remedy is software (look at the head pose before stowing); the printed remedy proposed here is a collar, which is my inference and is flagged as such in the parameter notes. Reported success rates: 10/10 tube recognition, grip, bin recognition and disposal; 10/10 stand recognition and mop grip; 8/10 bowl recognition and bowl soil removal; 7/10 floor soil removal; 6/10 mop return; 10/10 voice start, stop and resume.
