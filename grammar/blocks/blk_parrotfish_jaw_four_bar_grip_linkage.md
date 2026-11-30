---
id: blk_parrotfish_jaw_four_bar_grip_linkage
name: Parrotfish jaw four-bar grip linkage
organism: Scaridae (parrotfishes) - jaw four-bar linkage, attributed by the robotic
  paper
structure: Four bars on revolute joints, one bar bolted to the host; the soft gripper
  pads ride on the middle bar and one outer bar. The fixed bar carries a mirror kink
  so the outer bar can fold back on either side, and each joint is a polymer sleeve
  bearing on a hollow brass axle.
function: In the fish, input to one link is transmitted into the wide powerful gape
  it uses to bite coral; in the gripper the same single-degree-of-freedom loop wraps
  two soft pads round a branch or rod and clamps without damaging either surface.
mechanism: 'Closing and opening forces go into different bars, so they are decoupled:
  pulling the pad-carrying outer bar scissors the two pads together, while pulling
  the other outer bar straightens the middle and outer bars to parallel and opens
  the grip. The pads themselves are Fin Ray structures, extruded triangles with hinged
  cross-struts, so a contact force bends the pad towards the surface and contact area
  stays high across a wide range of object sizes and irregular shapes. Friction comes
  from a thin sandpaper-like anti-slip tape lining the inner surface - no vacuum.'
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 70.0
- 140.0
fdm_evidence:
- Four-bar linkage bars printed in Tough PLA and the Fin Ray grippers printed in TPU,
  inner faces lined with anti-slip tape, whole system under 39 g on a 110 g flapping-wing
  robot, Broers & Armanini 2024 (paper says '3D printed', does not name FDM)
other_print_evidence: []
actuation:
- servo
- tendon
parameters:
- name: gripper_opening_angle
  min: 35
  max: 35
  unit: deg
  note: chosen to set the tip-to-tip opening
- name: tip_distance_open
  min: 66
  max: 66
  unit: mm
  note: gripper tip separation at 35 deg, which fixes the perch diameters it can take
- name: bars
  min: 4
  max: 4
  unit: count
  note: one bar fixed to the host palm or vehicle
- name: joints
  min: 4
  max: 4
  unit: count
  note: revolute; polymer sleeve bearing on a hollow brass axle for low friction
- name: pad_liner
  min: null
  max: null
  unit: null
  note: thin sandpaper-like anti-slip tape on the inner surface of the printed pads
- name: pad_swap
  min: null
  max: null
  unit: null
  note: slot attachment so grippers change without reprinting the linkage, and weight
    drops
- name: system_mass
  min: 39
  max: 39
  unit: g
  note: for a 110 g host; scale up for a cobot but keep the one-servo single-DoF budget
- name: folding_kink
  min: null
  max: null
  unit: null
  note: mirror kink in the fixed bar gives folding symmetry, so approach direction
    is free
references:
- doi: null
  arxiv: '2409.11921'
  title: Repeatable Energy-Efficient Perching for Flapping-Wing Robots Using Soft
    Grippers
  year: 2024
  resolved: true
tags:
- wrap
- grasp
- conform
- adhere
confidence: 0.85
status: parked
restricted: false
notes: 'Overlap: blk_teleost_jaw_four_bar_linkage, blk_single_dof_four_bar_finger_linkage,
  blk_four_bar_moment_arm_tendon_joint, blk_compliant_link_in_a_four_bar_loop, blk_fin_ray
  with blk_angled_fin_ray_strut_friction_lock and blk_fish_fin_ray_crossbeam_conforming_finger,
  and the taped friction face in blk_printed_foam_tpu_pad_with_taped_friction. Caveats
  to read before promoting: this is a fish mechanism, outside the insect/plant/reptile/mollusc
  class of this seed, and the biological attribution is a single clause - the paper
  gives no parrotfish anatomy, no measurement and no functional account, so structure
  and function here are my own summary of what a jaw four-bar does. What is genuinely
  new for the library is the force-decoupling assignment (close on one bar, open on
  a different bar, so a single actuator plus a lock can hold and a second cable pull
  release, see the companion ratchet card) and a printed one-DoF wrap finger with
  hard numbers (35 deg, 66 mm tip distance, Tough PLA bars, TPU pads). The extracted
  full text stops at about 20k characters, before the gripping and flight results,
  so no hold-force figures are available to me from this paper.'
provenance:
  query: insect gripper
  seed: b012
  source: arxiv
  worker: b012
  batch: 3
---

# Parrotfish jaw four-bar grip linkage

Organism: Scaridae (parrotfishes) - jaw four-bar linkage, attributed by the robotic paper.

Structure. Four bars on revolute joints, one bar bolted to the host; the soft gripper pads ride on the middle bar and one outer bar. The fixed bar carries a mirror kink so the outer bar can fold back on either side, and each joint is a polymer sleeve bearing on a hollow brass axle.

Function. In the fish, input to one link is transmitted into the wide powerful gape it uses to bite coral; in the gripper the same single-degree-of-freedom loop wraps two soft pads round a branch or rod and clamps without damaging either surface.

Mechanism. Closing and opening forces go into different bars, so they are decoupled: pulling the pad-carrying outer bar scissors the two pads together, while pulling the other outer bar straightens the middle and outer bars to parallel and opens the grip. The pads themselves are Fin Ray structures, extruded triangles with hinged cross-struts, so a contact force bends the pad towards the surface and contact area stays high across a wide range of object sizes and irregular shapes. Friction comes from a thin sandpaper-like anti-slip tape lining the inner surface - no vacuum.

Scale: organism 10 to 60 mm; proposed brick 70 to 140 mm.

FDM evidence:
- Four-bar linkage bars printed in Tough PLA and the Fin Ray grippers printed in TPU, inner faces lined with anti-slip tape, whole system under 39 g on a 110 g flapping-wing robot, Broers & Armanini 2024 (paper says '3D printed', does not name FDM)

References:
- Repeatable Energy-Efficient Perching for Flapping-Wing Robots Using Soft Grippers (2024), arXiv:2409.11921

Notes. Overlap: blk_teleost_jaw_four_bar_linkage, blk_single_dof_four_bar_finger_linkage, blk_four_bar_moment_arm_tendon_joint, blk_compliant_link_in_a_four_bar_loop, blk_fin_ray with blk_angled_fin_ray_strut_friction_lock and blk_fish_fin_ray_crossbeam_conforming_finger, and the taped friction face in blk_printed_foam_tpu_pad_with_taped_friction. Caveats to read before promoting: this is a fish mechanism, outside the insect/plant/reptile/mollusc class of this seed, and the biological attribution is a single clause - the paper gives no parrotfish anatomy, no measurement and no functional account, so structure and function here are my own summary of what a jaw four-bar does. What is genuinely new for the library is the force-decoupling assignment (close on one bar, open on a different bar, so a single actuator plus a lock can hold and a second cable pull release, see the companion ratchet card) and a printed one-DoF wrap finger with hard numbers (35 deg, 66 mm tip distance, Tough PLA bars, TPU pads). The extracted full text stops at about 20k characters, before the gripping and flight results, so no hold-force figures are available to me from this paper.
