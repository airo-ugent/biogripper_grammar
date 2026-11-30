---
id: blk_roughness_selected_wedge_and_spine
name: Roughness-selected wedge and spine switching
organism: Gekkonidae (gecko) plus Chamaeleonidae (chameleon); dual-adhesion soft gripper
  (C. Wang, Song and co-workers)
structure: A soft finger carrying backing-free microwedge dry-adhesive patches on
  its face, together with a set of microspines on printed links that an SMA actuator
  drives out of the face for rough ground and retracts clear of it for smooth ground.
function: One end effector that grips both smooth sheets and rough or porous cleaning
  surfaces by choosing the attachment mechanism from the surface, in the way a lizard
  switches between setal adhesion and clawing, so neither mode degrades the other.
mechanism: 'Microwedges adhere by conformal contact and switch off under shear or
  peel, which only works on a smooth face; spines instead penetrate asperities and
  carry by interlock, which only works where there are asperities to catch. Retracting
  the spines keeps the wedge face able to lie flat, so the two modes do not fight,
  and a link-dimension optimisation sets the reach and force of the spine throw. Measured
  effect on a soft body: payload 34.9 N at 260 mm grasp diameter in wedge mode, 209%
  force and 117% radius better than the same gripper without adhesives; 20.4 N at
  280 mm in spine mode; 6.2 N tip clamping on a 2 cm block.'
bio_scale_mm:
- 15.0
- 60.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- sma
- tendon
- passive
parameters:
- name: grasp diameter range, wedge mode
  min: 260
  max: 260
  unit: mm
  note: 'source: with adhesives, 117% better than the version without'
- name: grasp diameter range, spine mode
  min: 280
  max: 280
  unit: mm
  note: 'source: rough-surface mode'
- name: payload, wedge mode
  min: 34.9
  max: 34.9
  unit: N
  note: 'source: non-backed adhesives'
- name: payload, spine mode
  min: 20.4
  max: 20.4
  unit: N
  note: source
- name: tip-clamp block edge
  min: 20
  max: 20
  unit: mm
  note: 'source: 6.2 N in tip clamping mode'
- name: spine height above face
  min: 1.5
  max: 5
  unit: mm
  note: proposed for printed TPU hooks; source optimises link dimensions but gives
    no spine size
- name: spine engagement throw
  min: 1
  max: 4
  unit: mm
  note: proposed; set by the link optimisation in the source
references:
- doi: 10.1109/lra.2025.3588391
  arxiv: null
  title: A Dual-Adhesion-Enhanced Soft Gripper With Microwedge Adhesives and SMA-Driven
    Microspines
  year: 2025
  resolved: true
tags:
- adhere
- grasp
- lock
confidence: 0.45
status: verified
restricted: false
notes: 'Overlap: sits across blk_gecko_directional_micro_wedge_traction (wedge face),
  blk_pad_microspine family (blk_hinged_microspine_array_in_soft_pad, blk_independently_sprung_hook_cassette)
  and blk_actively_retractable_setae_friction_gate (retraction as a friction gate).
  The new contribution is making the switch explicit and quantified on one fingertip,
  with payload and radius gains per mode, plus the requirement that retracted spines
  must not lift the adhesive face off the surface - a real tolerance constraint for
  a printed hook cassette. bio_scale_mm is the lizard foot/claw level, not a reported
  measurement; print_scale_mm proposed for a full soft finger with its spine band.
  Confidence 0.45 because the abstract names no materials or print process for either
  the wedges or the spines (both are usually moulded), and SMA adds a wiring and heating
  burden; a printed TPU spine band driven by the same tendon is the likelier brick.'
provenance:
  query: gecko adhesive tendon-driven gripper load sharing
  seed: g032
  source: s2
  worker: g032
  batch: 3
---

# Roughness-selected wedge and spine switching

Organism: Gekkonidae (gecko) plus Chamaeleonidae (chameleon); dual-adhesion soft gripper (C. Wang, Song and co-workers).

Structure. A soft finger carrying backing-free microwedge dry-adhesive patches on its face, together with a set of microspines on printed links that an SMA actuator drives out of the face for rough ground and retracts clear of it for smooth ground.

Function. One end effector that grips both smooth sheets and rough or porous cleaning surfaces by choosing the attachment mechanism from the surface, in the way a lizard switches between setal adhesion and clawing, so neither mode degrades the other.

Mechanism. Microwedges adhere by conformal contact and switch off under shear or peel, which only works on a smooth face; spines instead penetrate asperities and carry by interlock, which only works where there are asperities to catch. Retracting the spines keeps the wedge face able to lie flat, so the two modes do not fight, and a link-dimension optimisation sets the reach and force of the spine throw. Measured effect on a soft body: payload 34.9 N at 260 mm grasp diameter in wedge mode, 209% force and 117% radius better than the same gripper without adhesives; 20.4 N at 280 mm in spine mode; 6.2 N tip clamping on a 2 cm block.

Scale: organism 15 to 60 mm; proposed brick 30 to 90 mm.

References:
- A Dual-Adhesion-Enhanced Soft Gripper With Microwedge Adhesives and SMA-Driven Microspines (2025), doi:10.1109/lra.2025.3588391

Notes. Overlap: sits across blk_gecko_directional_micro_wedge_traction (wedge face), blk_pad_microspine family (blk_hinged_microspine_array_in_soft_pad, blk_independently_sprung_hook_cassette) and blk_actively_retractable_setae_friction_gate (retraction as a friction gate). The new contribution is making the switch explicit and quantified on one fingertip, with payload and radius gains per mode, plus the requirement that retracted spines must not lift the adhesive face off the surface - a real tolerance constraint for a printed hook cassette. bio_scale_mm is the lizard foot/claw level, not a reported measurement; print_scale_mm proposed for a full soft finger with its spine band. Confidence 0.45 because the abstract names no materials or print process for either the wedges or the spines (both are usually moulded), and SMA adds a wiring and heating burden; a printed TPU spine band driven by the same tendon is the likelier brick.
