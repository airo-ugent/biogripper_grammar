---
id: blk_stopper_limited_compliant_push_pull
name: Stopper-limited compliant push-pull finger
organism: None reported by the source (engineered compliant linkage with a mechanical
  stopper; the handled objects are dishes)
structure: A three-finger parallel gripper whose fingers are compliant linkage mechanisms
  that fold adaptively while an object is enclosed, with a mechanical stopper that
  the linkage runs into, plus a mode-changing mechanism that decides whether the stopper
  sits in the load path.
function: It grasps dishes of many sizes, shapes and weights and then, in the non-grasp
  mode, pushes and pulls them across a table to clear space, with one tool and no
  re-gripping. Read for wiping, the same switch lets a held cloth or sponge pad be
  pressed and dragged over a curved surface instead of springing off it.
mechanism: 'Compliance does the adapting: the linkage deflects so the contact conforms
  to whatever it meets. Once deflection reaches the stopper further travel is blocked,
  the finger becomes effectively rigid, and shear load from a push or drag stroke
  goes through hard linkage rather than into elastic bending that stores and releases
  the tool. The mode change selects which of those two load paths is live, giving
  adaptive grasp and rigid pressing from one mechanism without a second actuator per
  finger.'
bio_scale_mm:
- 80.0
- 260.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence:
- A gripper prototype was designed and verified on a 1-DOF jig and a 6-DOF manipulator;
  fabrication process and materials are not stated in the abstract, so nothing is
  claimed as a print (Shin 2024)
actuation:
- host_jaw
- passive
- other
parameters:
- name: free travel before stopper
  min: 1
  max: 6
  unit: mm
  note: proposed; the stopper gap that separates conforming from rigid behaviour
- name: compliant link length
  min: 25
  max: 70
  unit: mm
  note: proposed for a printed finger link
- name: flexure thickness in the link
  min: 1.5
  max: 4
  unit: mm
  note: proposed; sets how far the finger yields before the stopper lands
- name: rigid-mode tilt of the finger face
  min: 0
  max: 20
  unit: deg
  note: proposed; the flat-press angle for a dragging wipe stroke
- name: grasp span in adaptive mode
  min: 30
  max: 90
  unit: mm
  note: proposed for dishes and sponge blocks
- name: finger count
  min: 3
  max: 3
  unit: count
  note: 'stated: three-fingered parallel gripper'
references:
- doi: 10.1109/tmech.2024.3363187
  arxiv: null
  title: 'BTS Gripper: Compliant Linkage-Based Gripper Design for a Busing-Table Service
    Application'
  year: 2024
  resolved: true
tags:
- grasp
- stiffen
- conform
- wipe
- clean
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: this is the fourth stopper/mode-change idea in the library alongside
  blk_idle_stroke_stopper_four_bar_scoop, blk_spring_stopper_differential_wrap_switch
  and blk_spring_stopper_differential_link_pair, and it is close to the bimodal-stiffness
  idea in the wrist_buckle_ring brick; its distinct piece is that the rigid mode is
  used for a push-pull drag over a surface, which is the wiping stroke itself. No
  organism, so bio_scale_mm is the handled object (dishes, 80 to 260 mm, my range
  from the task not the paper) and print_scale_mm is the printed finger link plus
  stopper block. Abstract only, no text_file for this hit, so neither the materials
  nor the mode-change actuation method are known - actuation includes other for that
  reason. Lower confidence because I cannot say from the source whether it was printed
  at all.'
provenance:
  query: sponge grasp gripper compliant object
  seed: m010
  source: s2
  worker: m010
  batch: 3
---

# Stopper-limited compliant push-pull finger

Organism: None reported by the source (engineered compliant linkage with a mechanical stopper; the handled objects are dishes).

Structure. A three-finger parallel gripper whose fingers are compliant linkage mechanisms that fold adaptively while an object is enclosed, with a mechanical stopper that the linkage runs into, plus a mode-changing mechanism that decides whether the stopper sits in the load path.

Function. It grasps dishes of many sizes, shapes and weights and then, in the non-grasp mode, pushes and pulls them across a table to clear space, with one tool and no re-gripping. Read for wiping, the same switch lets a held cloth or sponge pad be pressed and dragged over a curved surface instead of springing off it.

Mechanism. Compliance does the adapting: the linkage deflects so the contact conforms to whatever it meets. Once deflection reaches the stopper further travel is blocked, the finger becomes effectively rigid, and shear load from a push or drag stroke goes through hard linkage rather than into elastic bending that stores and releases the tool. The mode change selects which of those two load paths is live, giving adaptive grasp and rigid pressing from one mechanism without a second actuator per finger.

Scale: organism 80 to 260 mm; proposed brick 40 to 80 mm.

Other print evidence (not FDM):
- A gripper prototype was designed and verified on a 1-DOF jig and a 6-DOF manipulator; fabrication process and materials are not stated in the abstract, so nothing is claimed as a print (Shin 2024)

References:
- BTS Gripper: Compliant Linkage-Based Gripper Design for a Busing-Table Service Application (2024), doi:10.1109/tmech.2024.3363187

Notes. Overlap: this is the fourth stopper/mode-change idea in the library alongside blk_idle_stroke_stopper_four_bar_scoop, blk_spring_stopper_differential_wrap_switch and blk_spring_stopper_differential_link_pair, and it is close to the bimodal-stiffness idea in the wrist_buckle_ring brick; its distinct piece is that the rigid mode is used for a push-pull drag over a surface, which is the wiping stroke itself. No organism, so bio_scale_mm is the handled object (dishes, 80 to 260 mm, my range from the task not the paper) and print_scale_mm is the printed finger link plus stopper block. Abstract only, no text_file for this hit, so neither the materials nor the mode-change actuation method are known - actuation includes other for that reason. Lower confidence because I cannot say from the source whether it was printed at all.
