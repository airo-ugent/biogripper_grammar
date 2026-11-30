---
id: blk_gallium_core_flexure_locked_by
name: Gallium-core flexure locked by solidification
organism: None reported (engineered flexure; demonstrated on a wearable glove that
  holds finger postures)
structure: A bending flexure whose hinge core carries gallium, wrapped in a cover
  - silicone loaded with Al2O3 to conduct heat better - so the metal can be melted
  in place and re-solidified against the surfaces around it.
function: One part gives both a soft state for safe interaction and a rigid state
  for load bearing, with roughly a 200-fold stiffness swing (0.10 N/mm liquid to 20
  N/mm solid) and demonstrated posture holding under external load. Stiffness in the
  two states can be tuned independently, down to 0.04 N/mm and up to 21.4 N/mm.
mechanism: Liquid gallium lets the flexure bend freely; on solidification the metal
  adheres to the surrounding walls through its oxide, constraining internal motion
  so the hinge stops articulating and the whole beam carries the load. Geometry sets
  the soft-state and rigid-state stiffnesses separately, and the alumina-filled cover
  shortens the phase-transition time.
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 20.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: liquid-state stiffness
  min: 0.04
  max: 0.1
  unit: N/mm
  note: 'source: 0.10 N/mm nominal, parametric study reaches 0.04'
- name: solid-state stiffness
  min: 20.0
  max: 21.4
  unit: N/mm
  note: 'source: 20 N/mm nominal, parametric maximum 21.4'
- name: stiffness gain
  min: 200
  max: 200
  unit: x
  note: 'source: liquid to solid'
- name: flexure web thickness
  min: 1.5
  max: 5.0
  unit: mm
  note: proposed; sets the soft-state stiffness and prints in 2-4 perimeter walls
- name: core channel diameter
  min: 2
  max: 8
  unit: mm
  note: proposed; must be fillable and re-sealable, and wide enough to matter to the
    rigid state
- name: cover wall thickness
  min: 1
  max: 4
  unit: mm
  note: proposed; thin for heat, thick enough not to burst at the metal's volume change
- name: Al2O3 filler loading
  min: null
  max: null
  unit: wt%
  note: not in the abstract; the source's cover is filled silicone, which does not
    transfer to an all-printed part
- name: phase transition time
  min: null
  max: null
  unit: s
  note: abstract says the filler helps reduce it, without a number
references:
- doi: 10.1002/adem.202502415
  arxiv: null
  title: Variable Stiffness Flexure Structures Enabled by Phase‐Change Gallium and
    Adhesive Interfacial Locking for Soft Robotic Applications
  year: 2026
  resolved: true
tags:
- stiffen
- lock
- conform
- reach
confidence: 0.45
status: verified
restricted: false
notes: 'OVERLAP: joins the thermal stiffness-switch family with blk_joule_heated_pla_stiffness_switching
  but its 200x swing is far beyond a polymer glass-transition route, and the rigid
  state comes from interfacial adhesion of a solidified core, not from the structural
  material itself - that is the new mechanism class for the library, alongside blk_helical_electrostatic_layer_jamming
  and blk_overlapping_laminate_layer_jamming as the non-thermal alternatives. The
  compliant-cover-over-rigid-core layout echoes blk_vertebrate_joint_cartilage_layering
  and blk_human_finger_tri_layer_stiffness. For mechanical locks see blk_lockable_orthogonal_leaf_spring_wrist,
  blk_inflation_locked_two_axis_finger_knuckle, blk_beetle_wing_over_centre_self_locking.
  DOUBT: gallium wetting and oxide bonding to a printed TPU/PETG/PLA wall is not demonstrated
  here - the source''s cover is alumina-filled silicone - so the transferable content
  is the design rule (lock a hinge by solidifying a core that sticks to its channel
  walls) and the independent soft/rigid tuning, not a drop-in print. EVIDENCE: the
  abstract names no printing process, so both evidence lists are empty and confidence
  0.45 refers only to printing the flexure geometry. TITLE NOTE: the hyphen in ''Phase-Change''
  is a U+2010 as it came from the search result. Abstract only; [10,60] mm assigned,
  no source dimensions.'
provenance:
  query: variable stiffness joint locking pin soft robotic finger
  seed: j017
  source: s2
  worker: j017
  batch: 3
---

# Gallium-core flexure locked by solidification

Organism: None reported (engineered flexure; demonstrated on a wearable glove that holds finger postures).

Structure. A bending flexure whose hinge core carries gallium, wrapped in a cover - silicone loaded with Al2O3 to conduct heat better - so the metal can be melted in place and re-solidified against the surfaces around it.

Function. One part gives both a soft state for safe interaction and a rigid state for load bearing, with roughly a 200-fold stiffness swing (0.10 N/mm liquid to 20 N/mm solid) and demonstrated posture holding under external load. Stiffness in the two states can be tuned independently, down to 0.04 N/mm and up to 21.4 N/mm.

Mechanism. Liquid gallium lets the flexure bend freely; on solidification the metal adheres to the surrounding walls through its oxide, constraining internal motion so the hinge stops articulating and the whole beam carries the load. Geometry sets the soft-state and rigid-state stiffnesses separately, and the alumina-filled cover shortens the phase-transition time.

Scale: organism 10 to 60 mm; proposed brick 20 to 90 mm.

References:
- Variable Stiffness Flexure Structures Enabled by Phase‐Change Gallium and Adhesive Interfacial Locking for Soft Robotic Applications (2026), doi:10.1002/adem.202502415

Notes. OVERLAP: joins the thermal stiffness-switch family with blk_joule_heated_pla_stiffness_switching but its 200x swing is far beyond a polymer glass-transition route, and the rigid state comes from interfacial adhesion of a solidified core, not from the structural material itself - that is the new mechanism class for the library, alongside blk_helical_electrostatic_layer_jamming and blk_overlapping_laminate_layer_jamming as the non-thermal alternatives. The compliant-cover-over-rigid-core layout echoes blk_vertebrate_joint_cartilage_layering and blk_human_finger_tri_layer_stiffness. For mechanical locks see blk_lockable_orthogonal_leaf_spring_wrist, blk_inflation_locked_two_axis_finger_knuckle, blk_beetle_wing_over_centre_self_locking. DOUBT: gallium wetting and oxide bonding to a printed TPU/PETG/PLA wall is not demonstrated here - the source's cover is alumina-filled silicone - so the transferable content is the design rule (lock a hinge by solidifying a core that sticks to its channel walls) and the independent soft/rigid tuning, not a drop-in print. EVIDENCE: the abstract names no printing process, so both evidence lists are empty and confidence 0.45 refers only to printing the flexure geometry. TITLE NOTE: the hyphen in 'Phase-Change' is a U+2010 as it came from the search result. Abstract only; [10,60] mm assigned, no source dimensions.
