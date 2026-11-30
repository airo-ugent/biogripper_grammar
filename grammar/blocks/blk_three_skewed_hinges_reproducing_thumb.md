---
id: blk_three_skewed_hinges_reproducing_thumb
name: Three skewed hinges reproducing thumb opposition
organism: Homo sapiens (thumb carpometacarpal saddle joint and its three-joint chain)
structure: 'A human thumb gets five degrees of freedom from three joints, the saddle-shaped
  carpometacarpal joint supplying opposition. Ruka prints three plain revolute joints
  instead: the first handles opposition, the second is set at ninety degrees to it
  and takes abduction and adduction, and the third is rotated forty-five degrees toward
  the palm and flexes the tip.'
function: It positions the tip of the thumb against the fingertips across a large
  opposable volume, which is what makes precision pinches and tool holding possible.
mechanism: 'Skewing the axes of otherwise simple hinges synthesises a curved rotation
  space: the fixed offsets make a planar flexion chain sweep through an arc that reaches
  the palm side, so the thumb tip touches every fingertip without a saddle surface
  or a universal joint. Ball joints are replaced by rigid pin hinges for repeatability,
  and the simplification also cuts the control problem to three motors, one per joint.
  The range of motion of the first axis exceeds the human value, bought with print
  geometry rather than with joint complexity.'
bio_scale_mm:
- 50.0
- 70.0
print_scale_mm:
- 55.0
- 95.0
fdm_evidence:
- Thumb and finger joints, palm, wrist and motor base of the Ruka hand, PLA on a Bambu
  Lab X1C filament printer, Zorin and Guzey 2025
other_print_evidence:
- Thumb CMC and MCP linkages of Ruka-v2 3D printed, process and filament unstated,
  Liu and Hu 2026
actuation:
- tendon
- servo
- passive
parameters:
- name: cmc_opposition_ROM
  min: 170
  max: 190
  unit: deg
  note: 190 deg listed for the Ruka thumb in Table II of the 2025 paper; the 2026
    table gives 170 deg as the human CMC requirement
- name: thumb_mcp_ROM
  min: 56
  max: 90
  unit: deg
  note: Human 56 deg vs 90 deg printed
- name: thumb_ip_ROM
  min: 80
  max: 120
  unit: deg
  note: Human 80 deg vs 120 deg printed
- name: mcp_axis_offset_from_cmc
  min: 90
  max: 90
  unit: deg
  note: Second hinge fixed perpendicular to the opposition axis
- name: ip_axis_rotation_toward_palm
  min: 45
  max: 45
  unit: deg
  note: Third hinge rotated toward the palm relative to the second, giving the natural
    resting orientation
- name: thumb_actuators
  min: 3
  max: 3
  unit: count
  note: One per joint, higher-torque motors than the fingers
- name: opposable_tip_workspace
  min: null
  max: null
  unit: '% of fingertip contacts'
  note: 2025 paper samples 250,000 joint configurations to map thumb-to-fingertip
    contact regions but reports no length
references:
- doi: null
  arxiv: '2504.13165'
  title: 'RUKA: Rethinking the Design of Humanoid Hands with Learning'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2603.26660'
  title: 'Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction
    for Robot Learning'
  year: 2026
  resolved: true
tags:
- grasp
- conform
- capture
confidence: 0.8
status: verified
restricted: false
notes: 'Overlap: the biological saddle joint is already in blk_thumb_saddle_cmc_opposition_joint,
  blk_saddle_thumb_with_cable_crossed_abduction and blk_coaxial_direct_driven_thumb_cmc;
  this card adds a printable substitute (three skewed pin hinges) with the two skew
  angles and the ROM table, which none of them carries. Useful for a thumb post on
  a two-jaw cobot gripper that must oppose a flat pad. bio_scale_mm estimated for
  an adult human thumb; print_scale_mm for a three-segment printed thumb, kept inside
  the 5-150 mm FDM window.'
provenance:
  query: RUKA tendon hand
  seed: v010
  source: arxiv
  worker: v010
  batch: 2
---

# Three skewed hinges reproducing thumb opposition

Organism: Homo sapiens (thumb carpometacarpal saddle joint and its three-joint chain).

Structure. A human thumb gets five degrees of freedom from three joints, the saddle-shaped carpometacarpal joint supplying opposition. Ruka prints three plain revolute joints instead: the first handles opposition, the second is set at ninety degrees to it and takes abduction and adduction, and the third is rotated forty-five degrees toward the palm and flexes the tip.

Function. It positions the tip of the thumb against the fingertips across a large opposable volume, which is what makes precision pinches and tool holding possible.

Mechanism. Skewing the axes of otherwise simple hinges synthesises a curved rotation space: the fixed offsets make a planar flexion chain sweep through an arc that reaches the palm side, so the thumb tip touches every fingertip without a saddle surface or a universal joint. Ball joints are replaced by rigid pin hinges for repeatability, and the simplification also cuts the control problem to three motors, one per joint. The range of motion of the first axis exceeds the human value, bought with print geometry rather than with joint complexity.

Scale: organism 50 to 70 mm; proposed brick 55 to 95 mm.

FDM evidence:
- Thumb and finger joints, palm, wrist and motor base of the Ruka hand, PLA on a Bambu Lab X1C filament printer, Zorin and Guzey 2025

Other print evidence (not FDM):
- Thumb CMC and MCP linkages of Ruka-v2 3D printed, process and filament unstated, Liu and Hu 2026

References:
- RUKA: Rethinking the Design of Humanoid Hands with Learning (2025), arXiv:2504.13165
- Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction for Robot Learning (2026), arXiv:2603.26660

Notes. Overlap: the biological saddle joint is already in blk_thumb_saddle_cmc_opposition_joint, blk_saddle_thumb_with_cable_crossed_abduction and blk_coaxial_direct_driven_thumb_cmc; this card adds a printable substitute (three skewed pin hinges) with the two skew angles and the ROM table, which none of them carries. Useful for a thumb post on a two-jaw cobot gripper that must oppose a flat pad. bio_scale_mm estimated for an adult human thumb; print_scale_mm for a three-segment printed thumb, kept inside the 5-150 mm FDM window.
