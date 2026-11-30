---
id: blk_gecko_toe_angled_micro_wedge_facing
name: Gecko toe angled micro-wedge facing
organism: Gekkonidae (gecko), toe pad lamellae bearing setae with spatular tips
structure: Toe pads carry layered lamellae covered by hundreds of thousands of angled
  microscopic hairs, each splitting into hundreds of wide flat spatular tips. The
  synthetic copies here are sheets of angled wedge teeth 100 um tall with a 25.5 deg
  sharp tip, moulded in silicone on a stiff backing tile.
function: Lets a gecko stick to smooth vertical and inverted surfaces on demand and
  release almost free by changing load direction. The robot versions perch and grasp
  flat or curved objects with no vacuum, tape or force closure, and leave no residue.
mechanism: Preload plus shear in the preferred direction collapses the wedges flat,
  spreading load over many small contacts so true contact area rises and van der Waals
  attraction carries a normal load. Reverse shear or an edge peel breaks contact locally
  first, so release costs far less than attachment. Adhesion is switched by load path,
  not by power.
bio_scale_mm:
- 10.0
- 30.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence:
- 'wedge adhesive tiles: adhesives cast onto 3D-printed AlSi10Mg tile faces (metal
  print, process unstated), Cauligi 2020'
- gripper body printed in ULTEM (process unstated) and an identical trial unit in
  cheaper unstated material, Cauligi 2020
- microwedge adhesive skin moulded in Sylgard 184 silicone from a laser-machined master,
  Pang 2021
- fingertip-to-gripper frames 3D printed (material and process unstated), Pang 2021
actuation:
- passive
- host_jaw
- tendon
- servo
parameters:
- name: wedge_tooth_height
  min: 0.1
  max: 0.1
  unit: mm
  note: source prints '100' with the unit glyph dropped by extraction; um scale implied
    by SEM imaging and 'microstructures'
- name: wedge_tip_angle
  min: 25.5
  max: 25.5
  unit: deg
  note: Pang 2021 and Pang 2022
- name: adhesive_pad_side
  min: 30
  max: 30
  unit: mm
  note: 30 x 30 mm pad per fingertip, Pang 2021
- name: facing_hardness
  min: 16
  max: 40
  unit: Shore A
  note: Mold Star 16 and 30 and Sorta Clear 40 tested
- name: preload
  min: 3
  max: 5
  unit: N
  note: 3 N Pang 2022 contact-area test; 5 N Pang 2021 shear calibration (unit dropped)
- name: grasp_payload
  min: 8
  max: 8
  unit: N
  note: Pang 2021, at 30 deg fingertip pitch
- name: reuse_cycles
  min: 30000
  max: 30000
  unit: cycles
  note: wedge adhesives, Cauligi 2020
- name: printable_tooth_height
  min: 0.4
  max: 1.2
  unit: mm
  note: my proposal, not a source value
references:
- doi: null
  arxiv: '2204.10082'
  title: 'Viko 2.0: A Hierarchical Gecko-inspired Adhesive Gripper with Visuotactile
    Sensor'
  year: 2022
  resolved: true
- doi: null
  arxiv: '2105.00680'
  title: 'Viko: An Adaptive Gecko Gripper with Vision-based Tactile Sensor'
  year: 2021
  resolved: true
- doi: null
  arxiv: '2009.09151'
  title: Design and Development of a Gecko-Adhesive Gripper for the Astrobee Free-Flying
    Robot
  year: 2020
  resolved: true
tags:
- adhere
- grasp
- conform
- capture
confidence: 0.25
status: verified
restricted: false
notes: 'Zero FDM evidence in this seed: the 100 um / 25.5 deg wedge geometry is moulded
  in silicone from laser-machined masters and no source says FDM, FFF, fused filament
  or a filament printer, so fdm_evidence is empty on all five cards. ULTEM (Cauligi
  2020) is normally an FFF material but the process is never named, so it stays in
  other_print_evidence per the brief. Measured values reported, with units: 8 N payload
  at 30 deg pitch; preloads 3 N and 5 N; 30,000 loading cycles; hierarchy gains 1.5x
  normal adhesion and 2x contact area; no adhesion pressure in kPa, no friction coefficient,
  no peel force per area, no snap force or time. bio_scale_mm [10,30] is my estimate
  for a gecko toe pad - none of the sources gives a toe dimension, only seta and spatula
  counts. print_scale_mm [20,45] follows Pang 2021''s 30 mm pad so the brick swaps
  onto an existing fingertip mount. Overlap: pad_tread (blk_layer_ridge_directional_friction_face,
  blk_print_ridge_directional_friction_tread, blk_tree_frog_hexagon_channel_fdm_tread)
  is the same directional-ridge facing but for friction only; pad body overlaps pad_plain.
  Doubt: at any printable feature size van der Waals adhesion vanishes and the brick
  gives directional friction plus mechanical interlock.'
provenance:
  query: gecko adhesive gripper
  seed: g001
  source: arxiv
  worker: g001
  batch: 4
---

# Gecko toe angled micro-wedge facing

Organism: Gekkonidae (gecko), toe pad lamellae bearing setae with spatular tips.

Structure. Toe pads carry layered lamellae covered by hundreds of thousands of angled microscopic hairs, each splitting into hundreds of wide flat spatular tips. The synthetic copies here are sheets of angled wedge teeth 100 um tall with a 25.5 deg sharp tip, moulded in silicone on a stiff backing tile.

Function. Lets a gecko stick to smooth vertical and inverted surfaces on demand and release almost free by changing load direction. The robot versions perch and grasp flat or curved objects with no vacuum, tape or force closure, and leave no residue.

Mechanism. Preload plus shear in the preferred direction collapses the wedges flat, spreading load over many small contacts so true contact area rises and van der Waals attraction carries a normal load. Reverse shear or an edge peel breaks contact locally first, so release costs far less than attachment. Adhesion is switched by load path, not by power.

Scale: organism 10 to 30 mm; proposed brick 20 to 45 mm.

Other print evidence (not FDM):
- wedge adhesive tiles: adhesives cast onto 3D-printed AlSi10Mg tile faces (metal print, process unstated), Cauligi 2020
- gripper body printed in ULTEM (process unstated) and an identical trial unit in cheaper unstated material, Cauligi 2020
- microwedge adhesive skin moulded in Sylgard 184 silicone from a laser-machined master, Pang 2021
- fingertip-to-gripper frames 3D printed (material and process unstated), Pang 2021

References:
- Viko 2.0: A Hierarchical Gecko-inspired Adhesive Gripper with Visuotactile Sensor (2022), arXiv:2204.10082
- Viko: An Adaptive Gecko Gripper with Vision-based Tactile Sensor (2021), arXiv:2105.00680
- Design and Development of a Gecko-Adhesive Gripper for the Astrobee Free-Flying Robot (2020), arXiv:2009.09151

Notes. Zero FDM evidence in this seed: the 100 um / 25.5 deg wedge geometry is moulded in silicone from laser-machined masters and no source says FDM, FFF, fused filament or a filament printer, so fdm_evidence is empty on all five cards. ULTEM (Cauligi 2020) is normally an FFF material but the process is never named, so it stays in other_print_evidence per the brief. Measured values reported, with units: 8 N payload at 30 deg pitch; preloads 3 N and 5 N; 30,000 loading cycles; hierarchy gains 1.5x normal adhesion and 2x contact area; no adhesion pressure in kPa, no friction coefficient, no peel force per area, no snap force or time. bio_scale_mm [10,30] is my estimate for a gecko toe pad - none of the sources gives a toe dimension, only seta and spatula counts. print_scale_mm [20,45] follows Pang 2021's 30 mm pad so the brick swaps onto an existing fingertip mount. Overlap: pad_tread (blk_layer_ridge_directional_friction_face, blk_print_ridge_directional_friction_tread, blk_tree_frog_hexagon_channel_fdm_tread) is the same directional-ridge facing but for friction only; pad body overlaps pad_plain. Doubt: at any printable feature size van der Waals adhesion vanishes and the brick gives directional friction plus mechanical interlock.
