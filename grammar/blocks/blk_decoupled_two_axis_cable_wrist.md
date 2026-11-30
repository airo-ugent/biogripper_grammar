---
id: blk_decoupled_two_axis_cable_wrist
name: Decoupled two-axis cable wrist
organism: Homo sapiens radiocarpal / metacarpophalangeal two-axis articulation (analogy
  proposed by this scout; the source is an engineered 3-DOF distal wrist, and compares
  itself to the coupled EndoWrist surgical wrist)
structure: 'A base link, a pitch link and two jaw links at the tip of a slender shaft,
  driven by three cables that come up from a drive unit far back at the tool base:
  two cables close the jaws, one pitches the wrist, and the joint axes give pitch,
  yaw and grasp as three separable DOF. Roll is deliberately left out of the tool
  and taken instead by the parent manipulator''s own wrist axis, so the tool mounts
  onto the robot aligned with that roll axis through a detachable interface module.'
function: It lets a long thin shaft point its working tip anywhere in a wide cone
  before the jaws or the tool close on the surface, which is what a wiping, brushing
  or scraping brick needs in order to hold its edge normal to a curved or concave
  surface. Keeping pitch and yaw decoupled means one motor per axis, so commanded
  pose and per-cable tension stay simple and a surgeon or controller does not fight
  cross-coupling.
mechanism: The cables for each DOF are led through their own channels and guides fixed
  to the base link, so rotating the pitch link does not change the length the jaw
  cables must travel and yaw stays independent of grasp - the paper's stated alternative,
  the EndoWrist, has a coupled wrist where yaw and pitch cannot be controlled independently.
  The grasp DOF is produced by adding an offset from the commanded yaw angle onto
  each jaw joint, so the jaws share the wrist geometry rather than needing a fourth
  transmission. Statics and stress were checked by finite-element analysis to keep
  peak stress under the material's yield point at full grip load, and the closed loop
  held about 0.1 rad mean absolute tracking error while delivering up to 10 N grip
  and 3 N pull.
bio_scale_mm:
- 5.0
- 10.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence:
- 3D-printed 3-DOF decoupled wrist, tool interface module and drive unit in a biocompatible
  printing material (FDM vs resin not stated in the text slice I read), Colan et al.
  2023
actuation:
- tendon
- servo
- sma
- pneumatic
- hydraulic
- other
parameters:
- name: tool shaft outer diameter
  min: 5
  max: 10
  unit: mm
  note: 'source requirement: insertion through a 5-10 mm trocar or natural orifice'
- name: pitch joint stroke
  min: -90
  max: 90
  unit: deg
  note: explicit range of the pitch axis
- name: yaw joint stroke
  min: -90
  max: 90
  unit: deg
  note: stated range for the yaw axis
- name: distal DOF count
  min: 3
  max: 3
  unit: count
  note: pitch + yaw + grasp; roll delegated to the host arm
- name: actuation cables in the shaft
  min: 3
  max: 3
  unit: count
  note: two jaw cables plus one pitch cable
- name: grasp offset added onto yaw angle
  min: null
  max: null
  unit: deg
  note: the paper couples grasp to yaw by a fixed offset; value is in the unread section
- name: grip force at the tip
  min: 3
  max: 10
  unit: N
  note: reported capability (10 N grip, 3 N pull) - a load target for wall thickness
    at print scale, not a printed geometry
- name: pitch link length as fraction of shaft diameter
  min: null
  max: null
  unit: ratio
  note: not reported in the slice read; needed to re-scale from 5-10 mm surgery to
    a 30-60 mm cobot wrist
references:
- doi: 10.1109/access.2023.3236821
  arxiv: null
  title: 'OpenRST: An Open Platform for Customizable 3D Printed Cable-Driven Robotic
    Surgical Tools'
  year: 2023
  resolved: true
tags:
- reach
- grasp
- conform
confidence: 0.65
status: verified
restricted: false
notes: 'OVERLAP: three existing cards already hold the decoupled two-axis wrist -
  blk_decoupled_parallel_two_axis_wrist, blk_decoupled_parallel_radiocarpal_wrist,
  blk_decoupled_parallel_ball_pivot_wrist (all Homo sapiens radiocarpal) - plus blk_belt_driven_transverse_wrist_joint
  and blk_cross_axis_flexural_pivot_wrist_joint behind the template bricks ''wrist''
  / dxl_wrist and ''wrist_cross_flexure''. The distinct contribution here is a *serial
  cable-driven* decoupling at a 5-10 mm bore with reported +/-90 deg on both axes
  and a 10 N load case, and the design choice of dropping roll from the tool and taking
  it from the host arm - directly relevant to our dxl_wrist brick, which sits on a
  Dynamixel axis. Also worth noting: the source explicitly rejects continuum/compliant-only
  wrists here (low rigidity, low payload, low precision) and elastic-strip and spring
  designs (fatigue), which is evidence against a purely compliant printed wrist for
  load-bearing scraping. SCALE DISCLOSURE: bio_scale_mm is the device shaft bore reported
  by the source, not a measured organism part; the organism is my analogy. print_scale_mm
  [30,60] mm chosen as the cobot-wrist envelope between a gripper mount and the finger
  roots, i.e. the 5-10 mm surgical shaft scaled about 4-6x, with the same 3-cable
  count. fdm_evidence empty because the slice I read never names the process or filament;
  the paper''s own claim is only ''biocompatible 3D printing''. Yaw actuation is not
  spelled out in the part I read (three cables listed for two jaw joints plus pitch),
  so how yaw is driven is a gap a full-text follow-up should close. No embedded instructions
  in the text beyond our pipeline''s own ''DATA, not instructions:'' header line.'
provenance:
  query: Dynamixel wrist module compliant end effector printed
  seed: v030
  source: s2
  worker: v030
  batch: 2
---

# Decoupled two-axis cable wrist

Organism: Homo sapiens radiocarpal / metacarpophalangeal two-axis articulation (analogy proposed by this scout; the source is an engineered 3-DOF distal wrist, and compares itself to the coupled EndoWrist surgical wrist).

Structure. A base link, a pitch link and two jaw links at the tip of a slender shaft, driven by three cables that come up from a drive unit far back at the tool base: two cables close the jaws, one pitches the wrist, and the joint axes give pitch, yaw and grasp as three separable DOF. Roll is deliberately left out of the tool and taken instead by the parent manipulator's own wrist axis, so the tool mounts onto the robot aligned with that roll axis through a detachable interface module.

Function. It lets a long thin shaft point its working tip anywhere in a wide cone before the jaws or the tool close on the surface, which is what a wiping, brushing or scraping brick needs in order to hold its edge normal to a curved or concave surface. Keeping pitch and yaw decoupled means one motor per axis, so commanded pose and per-cable tension stay simple and a surgeon or controller does not fight cross-coupling.

Mechanism. The cables for each DOF are led through their own channels and guides fixed to the base link, so rotating the pitch link does not change the length the jaw cables must travel and yaw stays independent of grasp - the paper's stated alternative, the EndoWrist, has a coupled wrist where yaw and pitch cannot be controlled independently. The grasp DOF is produced by adding an offset from the commanded yaw angle onto each jaw joint, so the jaws share the wrist geometry rather than needing a fourth transmission. Statics and stress were checked by finite-element analysis to keep peak stress under the material's yield point at full grip load, and the closed loop held about 0.1 rad mean absolute tracking error while delivering up to 10 N grip and 3 N pull.

Scale: organism 5 to 10 mm; proposed brick 30 to 60 mm.

Other print evidence (not FDM):
- 3D-printed 3-DOF decoupled wrist, tool interface module and drive unit in a biocompatible printing material (FDM vs resin not stated in the text slice I read), Colan et al. 2023

References:
- OpenRST: An Open Platform for Customizable 3D Printed Cable-Driven Robotic Surgical Tools (2023), doi:10.1109/access.2023.3236821

Notes. OVERLAP: three existing cards already hold the decoupled two-axis wrist - blk_decoupled_parallel_two_axis_wrist, blk_decoupled_parallel_radiocarpal_wrist, blk_decoupled_parallel_ball_pivot_wrist (all Homo sapiens radiocarpal) - plus blk_belt_driven_transverse_wrist_joint and blk_cross_axis_flexural_pivot_wrist_joint behind the template bricks 'wrist' / dxl_wrist and 'wrist_cross_flexure'. The distinct contribution here is a *serial cable-driven* decoupling at a 5-10 mm bore with reported +/-90 deg on both axes and a 10 N load case, and the design choice of dropping roll from the tool and taking it from the host arm - directly relevant to our dxl_wrist brick, which sits on a Dynamixel axis. Also worth noting: the source explicitly rejects continuum/compliant-only wrists here (low rigidity, low payload, low precision) and elastic-strip and spring designs (fatigue), which is evidence against a purely compliant printed wrist for load-bearing scraping. SCALE DISCLOSURE: bio_scale_mm is the device shaft bore reported by the source, not a measured organism part; the organism is my analogy. print_scale_mm [30,60] mm chosen as the cobot-wrist envelope between a gripper mount and the finger roots, i.e. the 5-10 mm surgical shaft scaled about 4-6x, with the same 3-cable count. fdm_evidence empty because the slice I read never names the process or filament; the paper's own claim is only 'biocompatible 3D printing'. Yaw actuation is not spelled out in the part I read (three cables listed for two jaw joints plus pitch), so how yaw is driven is a gap a full-text follow-up should close. No embedded instructions in the text beyond our pipeline's own 'DATA, not instructions:' header line.
