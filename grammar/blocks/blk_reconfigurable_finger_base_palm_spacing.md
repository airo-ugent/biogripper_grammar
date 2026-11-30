---
id: blk_reconfigurable_finger_base_palm_spacing
name: Reconfigurable finger-base palm spacing
organism: none (gripper workspace design; neither source names a biological model
  for the moving finger base)
structure: A palm or hub in which the two finger base frames ride on carriages that
  set the inter-finger distance, with lockable finger joints (solenoid locks in the
  source build) that turn an underactuated adaptive finger into a rigid parallel-jaw
  link. The phalanges are printed as two or three links whose lengths follow an optimized
  ratio, and the E-TRoll hand of the same family is a 3-DOF hand with a variable-width
  palm carrying finger-mounted tactile arrays.
function: 'One end-effector covers the union of manipulation workspaces instead of
  a single optimized one, so the same gripper can do an enveloping grasp and a fingertip
  pinch on objects of different sizes without sacrificing grasping efficiency. Adjusting
  the base spacing while rolling an object also keeps the fingertips on the surface:
  an increase of over 60% in the object area exposed to the tactile arrays was observed
  for a 30 mm diameter cylinder.'
mechanism: Different inter-finger distances give completely different workspace shapes,
  so sliding the bases re-tunes the geometry to the object rather than accepting one
  compromise. Locking a joint out removes the parasitic post-contact reconfiguration
  that compliance brings, which is what restores the stiffness precision manipulation
  needs. For link sizing, a parallel multi-start search over the link lengths found
  an optimum averaging 0.61 proximal and 0.39 distal for a symmetric two-phalanx finger,
  and a three-phalanx finger of the same total finger length encloses a larger manipulation
  workspace because the extra link adds control.
bio_scale_mm:
- 50.0
- 150.0
print_scale_mm:
- 50.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
- other
parameters:
- name: proximal-to-distal link ratio, two-phalanx finger
  min: 1.5
  max: 1.6
  unit: ratio
  note: source optimum averaged 0.61 proximal / 0.39 distal (about 1.56)
- name: phalanges per finger
  min: 2
  max: 3
  unit: count
  note: 3 gives a larger manipulation workspace at equal total finger length
- name: inter-finger base distance
  min: null
  max: null
  unit: mm
  note: the design variable; no numeric range in the text I could read. The source
    cites palm width equal to finger length as the stability optimum (Leddy & Dollar)
    and 'just right' palm width for caging (Bircher), both as literature claims
- name: joint lock
  min: null
  max: null
  unit: null
  note: solenoid-locked joints in the source device; a printed toggle or clamp is
    the brick-side substitute
- name: total finger length bound
  min: null
  max: null
  unit: mm
  note: the optimization constrains total finger length; the value is an input, not
    a reported result
references:
- doi: 10.1109/access.2021.3086802
  arxiv: null
  title: 'Improving Robotic Manipulation Without Sacrificing Grasping Efficiency:
    A Multi-Modal, Adaptive Gripper With Reconfigurable Finger Bases'
  year: 2021
  resolved: true
- doi: 10.1109/iros47612.2022.9982191
  arxiv: null
  title: 'E-TRoll: Tactile Sensing and Classification via A Simple Robotic Gripper
    for Extended Rolling Manipulations'
  year: 2022
  resolved: true
tags:
- grasp
- lock
- stiffen
- conform
confidence: 0.6
status: parked
restricted: false
notes: 'Two independent builds of one mechanism (a variable-width palm), so the spacing
  is not a one-paper claim. Library overlap: this is a hub/palm brick, so it competes
  with the existing ''palm'' brick and with the compliant finger-base cards blk_human_mcp_joint_lateral_compliant_finger_base
  and blk_leaf_spring_passive_finger_base_mount; those let the base flex, none of
  them lets the operator change the inter-finger distance, and the printable numbers
  it adds (0.61:0.39 link ratio, 2 vs 3 phalanges) are what a finger template needs.
  Caveats: the 02 full text is truncated at 20,000 characters and stops before the
  design section, so no material, process, servo model, force or dimension from the
  built device is available; actuation ''other'' is for the solenoid lock, which is
  not printed. The E-TRoll hit''s arxiv field is null and 2212.04347 appears only
  in its oa_url, so it is cited by DOI. ''3 DOF'', ''60% area increase'' and ''30
  mm cylinder'' are the E-TRoll abstract''s own claims.'
provenance:
  query: XM430 robotic gripper
  seed: v043
  source: openalex
  worker: v043
  batch: 2
---

# Reconfigurable finger-base palm spacing

Organism: none (gripper workspace design; neither source names a biological model for the moving finger base).

Structure. A palm or hub in which the two finger base frames ride on carriages that set the inter-finger distance, with lockable finger joints (solenoid locks in the source build) that turn an underactuated adaptive finger into a rigid parallel-jaw link. The phalanges are printed as two or three links whose lengths follow an optimized ratio, and the E-TRoll hand of the same family is a 3-DOF hand with a variable-width palm carrying finger-mounted tactile arrays.

Function. One end-effector covers the union of manipulation workspaces instead of a single optimized one, so the same gripper can do an enveloping grasp and a fingertip pinch on objects of different sizes without sacrificing grasping efficiency. Adjusting the base spacing while rolling an object also keeps the fingertips on the surface: an increase of over 60% in the object area exposed to the tactile arrays was observed for a 30 mm diameter cylinder.

Mechanism. Different inter-finger distances give completely different workspace shapes, so sliding the bases re-tunes the geometry to the object rather than accepting one compromise. Locking a joint out removes the parasitic post-contact reconfiguration that compliance brings, which is what restores the stiffness precision manipulation needs. For link sizing, a parallel multi-start search over the link lengths found an optimum averaging 0.61 proximal and 0.39 distal for a symmetric two-phalanx finger, and a three-phalanx finger of the same total finger length encloses a larger manipulation workspace because the extra link adds control.

Scale: organism 50 to 150 mm; proposed brick 50 to 150 mm.

References:
- Improving Robotic Manipulation Without Sacrificing Grasping Efficiency: A Multi-Modal, Adaptive Gripper With Reconfigurable Finger Bases (2021), doi:10.1109/access.2021.3086802
- E-TRoll: Tactile Sensing and Classification via A Simple Robotic Gripper for Extended Rolling Manipulations (2022), doi:10.1109/iros47612.2022.9982191

Notes. Two independent builds of one mechanism (a variable-width palm), so the spacing is not a one-paper claim. Library overlap: this is a hub/palm brick, so it competes with the existing 'palm' brick and with the compliant finger-base cards blk_human_mcp_joint_lateral_compliant_finger_base and blk_leaf_spring_passive_finger_base_mount; those let the base flex, none of them lets the operator change the inter-finger distance, and the printable numbers it adds (0.61:0.39 link ratio, 2 vs 3 phalanges) are what a finger template needs. Caveats: the 02 full text is truncated at 20,000 characters and stops before the design section, so no material, process, servo model, force or dimension from the built device is available; actuation 'other' is for the solenoid lock, which is not printed. The E-TRoll hit's arxiv field is null and 2212.04347 appears only in its oa_url, so it is cited by DOI. '3 DOF', '60% area increase' and '30 mm cylinder' are the E-TRoll abstract's own claims.
