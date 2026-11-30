---
id: blk_human_fingertip_lateral_press_joint
name: Human fingertip lateral press joint
organism: Homo sapiens fingertip (index finger and thumb)
structure: The finger is two stiff links joined at the distal interphalangeal joint,
  with the distal link carrying the nail plate in front and a thick friction pad behind
  it. Collateral ligaments and tendon tension set how easily that joint bends sideways.
function: Presses sideways on a sheet larger than the palm, rolls the fingertip onto
  it and lifts it while both pads stay nearly flat on the material. The same joint
  is soft enough to conform yet stiff enough to hold once the load grows.
mechanism: Lateral bending of a short distal link deflects the sheet into a curved
  beam, and that curvature raises contact pressure and friction so closing the fingers
  lifts the sheet. Joint stiffness decides how much of the press becomes bend rather
  than a collapsed finger, which is why a tunable joint beats a rigid or a uniformly
  soft one. A curved pad face keeps the contact patch constant when the tip touches
  a flat surface.
bio_scale_mm:
- 15.0
- 30.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence:
- Hybrid gripper finger links (finger body, fingertip adapter, fingertip) printed
  in PETG on a Neptune 4 Pro FDM printer, Tran et al. 2024
other_print_evidence:
- Male and female molds printed on a 3D printer, then cast in white silicone rubber
  (Shore 25A) to make the two-stage soft pneumatic ring, Tran et al. 2024
- Gripper base plate printed on a 3D printer for the grasping test rig, Tran et al.
  2024
- Thin silicone pad bonded to the printed fingertip for friction, Tran et al. 2024
actuation:
- pneumatic
- servo
- passive
- host_jaw
parameters:
- name: distal_link_length
  min: 8
  max: 25
  unit: mm
  note: proposed; the short distal link is what forces the sheet into a bend rather
    than flattening it
- name: fingertip_face_curvature_radius
  min: 10
  max: 40
  unit: mm
  note: 'source intent: the tip contact surface is curved ''to ensure a constant contact
    area when the gripper touches a flat surface'' (Tran 2024); radius is mine'
- name: soft_joint_control_pressure
  min: 0
  max: 150
  unit: kPa
  note: 'source: pressure range applied to the soft pneumatic ring to tune joint stiffness'
- name: soft_joint_elastomer_hardness
  min: 25
  max: 25
  unit: Shore A
  note: 'source: hardness of the cast silicone ring after curing'
- name: ring_reinforcement_layer_thickness
  min: null
  max: null
  unit: mm
  note: source glues a fabric layer on the ring so it inflates inward instead of stretching
    outward; the numeric thickness was stripped from the extracted text, so no value
    is guessed. A printed inextensible band or TPU/PETG sandwich works the same way
- name: tip_bend_angle
  min: null
  max: null
  unit: deg
  note: source varies the bending angle and reports an up to eightfold reduction in
    gripping distance versus the rigid version, but the angle values came through
    blank in the extracted text
- name: pad_thickness
  min: 1.5
  max: 4.5
  unit: mm
  note: 'source range across the two fingers read for this seed: thin silicone pad
    on Tran''s tip, 4.5 mm gel at the base of the GET finger'
- name: joint_stiffness_range
  min: 0.5
  max: 83.5
  unit: N*m/rad
  note: 'source: DLR variable-stiffness actuator used in the Linear Scoop Gripper,
    a non-pneumatic way to tune the same joint'
references:
- doi: 10.1109/icra55743.2025.11127915
  arxiv: '2410.05789'
  title: Hybrid Gripper with Passive Pneumatic Soft Joints for Grasping Deformable
    Thin Objects
  year: 2024
  resolved: true
- doi: 10.1109/iros60139.2025.11247777
  arxiv: '2505.09771'
  title: 'Grasp EveryThing (GET): 1-DoF, 3-Fingered Gripper with Tactile Sensing for
    Robust Grasping'
  year: 2025
  resolved: true
- doi: 10.1109/iros58592.2024.10802532
  arxiv: '2403.12502'
  title: Under-actuated Robotic Gripper with Multiple Grasping Modes Inspired by Human
    Finger
  year: 2024
  resolved: true
- doi: 10.1109/aim65483.2026.11658272
  arxiv: null
  title: A Human-Inspired Linear Scoop Gripper and Grasping Framework for Manipulation
    of Thin Deformable Food Products
  year: 2026
  resolved: true
tags:
- grasp
- conform
- capture
- stiffen
confidence: 0.8
status: rejected
restricted: false
notes: Overlaps dxl_joint and jamming_string (both are stiffness-tunable joint bricks)
  and tip_bistable (a passive buckling tip); what this card adds is printed FDM evidence
  (PETG links, molded Shore 25A ring, Tran 2024) plus a gripper analogue of the retracting
  distal phalanx from the slider-rail human-finger gripper in its abstract. Realising
  the tunable joint by layer-graded or variable-infill TPU instead of a pneumatic
  ring is my proposal and would keep the brick vacuum-free. The rigid version of this
  mechanism failed at thin sheets, so the joint, not the tip shape, carries the function.
  arXiv ids 2410.05789 and 2505.09771 accompany the DOIs.
provenance:
  query: fingernail inspired gripper thin object
  seed: s187
  source: s2
  worker: s187
  batch: 1
---

# Human fingertip lateral press joint

Organism: Homo sapiens fingertip (index finger and thumb).

Structure. The finger is two stiff links joined at the distal interphalangeal joint, with the distal link carrying the nail plate in front and a thick friction pad behind it. Collateral ligaments and tendon tension set how easily that joint bends sideways.

Function. Presses sideways on a sheet larger than the palm, rolls the fingertip onto it and lifts it while both pads stay nearly flat on the material. The same joint is soft enough to conform yet stiff enough to hold once the load grows.

Mechanism. Lateral bending of a short distal link deflects the sheet into a curved beam, and that curvature raises contact pressure and friction so closing the fingers lifts the sheet. Joint stiffness decides how much of the press becomes bend rather than a collapsed finger, which is why a tunable joint beats a rigid or a uniformly soft one. A curved pad face keeps the contact patch constant when the tip touches a flat surface.

Scale: organism 15 to 30 mm; proposed brick 40 to 90 mm.

FDM evidence:
- Hybrid gripper finger links (finger body, fingertip adapter, fingertip) printed in PETG on a Neptune 4 Pro FDM printer, Tran et al. 2024

Other print evidence (not FDM):
- Male and female molds printed on a 3D printer, then cast in white silicone rubber (Shore 25A) to make the two-stage soft pneumatic ring, Tran et al. 2024
- Gripper base plate printed on a 3D printer for the grasping test rig, Tran et al. 2024
- Thin silicone pad bonded to the printed fingertip for friction, Tran et al. 2024

References:
- Hybrid Gripper with Passive Pneumatic Soft Joints for Grasping Deformable Thin Objects (2024), doi:10.1109/icra55743.2025.11127915
- Grasp EveryThing (GET): 1-DoF, 3-Fingered Gripper with Tactile Sensing for Robust Grasping (2025), doi:10.1109/iros60139.2025.11247777
- Under-actuated Robotic Gripper with Multiple Grasping Modes Inspired by Human Finger (2024), doi:10.1109/iros58592.2024.10802532
- A Human-Inspired Linear Scoop Gripper and Grasping Framework for Manipulation of Thin Deformable Food Products (2026), doi:10.1109/aim65483.2026.11658272

Notes. Overlaps dxl_joint and jamming_string (both are stiffness-tunable joint bricks) and tip_bistable (a passive buckling tip); what this card adds is printed FDM evidence (PETG links, molded Shore 25A ring, Tran 2024) plus a gripper analogue of the retracting distal phalanx from the slider-rail human-finger gripper in its abstract. Realising the tunable joint by layer-graded or variable-infill TPU instead of a pneumatic ring is my proposal and would keep the brick vacuum-free. The rigid version of this mechanism failed at thin sheets, so the joint, not the tip shape, carries the function. arXiv ids 2410.05789 and 2505.09771 accompany the DOIs.
