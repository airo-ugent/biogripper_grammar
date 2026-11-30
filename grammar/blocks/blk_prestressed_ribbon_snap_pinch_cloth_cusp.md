---
id: blk_prestressed_ribbon_snap_pinch_cloth_cusp
name: Prestressed ribbon snap-pinch cloth cusp
organism: none (two hair-clip ribbon fingers on a printed panel; the pinch trajectory
  imitates a thumb-index pinch but the source measures the robot, not a hand)
structure: Two flat semi-rigid thermoplastic ribbons, each buckled into a hair-clip
  dome and pin-locked at a set prestress distance, mounted toe-to-toe across a fixed
  base gap and tilted inward; the working faces are coated with a thin high-friction
  silicone sheet.
function: Closes a wide span very fast to pinch up a wrinkle or cusp of limp cloth,
  and also grips rigid blocks, spheres and soft fruit; it then holds the grasp with
  no power at all, which is what lets it carry a cloth through a wiping stroke.
mechanism: The prestress stores elastic energy in the domed ribbons; a small point
  displacement at the ribbon centre snaps them through lateral-torsional buckling
  to the mirror state, so span and speed decouple - 86 mm of span covered in 46 ms,
  against 32 mm in 0.5 s for the conventional finger, with roughly 11 times the bending
  rigidity of the flat state. To lift a limp sheet the pinch force and the coating
  friction must both exceed the fabric's own Euler critical load pi^2 E I / (0.65
  W)^2, so a wider span needs less force to raise a cusp and grabs more cloth; holding
  force for fabrics was 0.5-1.3 N (t-shirt 1.65 N, single layer 1.32 N) against 2.0-4.5
  N for rigid bodies. Failure mode is corner cracking of thick ribbons at high prestress,
  and thin edge-on objects (coin, disc) at 40-50 percent success.
bio_scale_mm:
- 15.0
- 93.7
print_scale_mm:
- 50.0
- 90.0
fdm_evidence:
- Clamping panel that pin-locks the two ribbon fingers and carries them on the robot
  arm, PLA printed on an Ultimaker S3 fused-filament printer, Xiong 2023
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: ribbon thickness
  min: 0.381
  max: 1.524
  unit: mm
  note: tested at 0.015-0.06 inch; 0.762 mm in the working gripper; E = 1730 MPa for
    PETG
- name: ribbon width
  min: 15
  max: 15
  unit: mm
  note: sets torsional rigidity G h t^3/3 and therefore the snap force
- name: effective half length
  min: 93.7
  max: 93.7
  unit: mm
  note: enters the snap timescale t* = (2l)^2 / sqrt(E t / rho_s)
- name: base installation gap
  min: 48
  max: 48
  unit: mm
  note: spacing between the two finger roots
- name: prestress distance
  min: 20
  max: 40
  unit: mm
  note: the main span and force knob; D = 40 mm may crack thick ribbons during prestressing,
    D = 20 mm used for the fatigue series
- name: inward tilt of fingers
  min: 0
  max: 10
  unit: deg
  note: raises holding force, costs span
- name: open span
  min: 32
  max: 86
  unit: mm
  note: 86 mm at 10 deg tilt and 40 mm prestress; must exceed the fabric buckling
    length
- name: snap time
  min: 45.8
  max: 53
  unit: ms
  note: measured 45.8 +/- 6.7 ms against 53 ms theory; cycle rate is limited by motor
    speed, 59 rev/min
references:
- doi: null
  arxiv: '2301.09688'
  title: Rapid grasping of fabric using bionic soft grippers with elastic instability
  year: 2023
  resolved: true
tags:
- grasp
- capture
- lock
- wipe
- conform
confidence: 0.75
status: merged
restricted: false
notes: 'MERGE candidate: same mechanism as blk_thumb_index_snap_pinch_fabric_cusp_grasp
  (verified) and blk_thumb_index_snap_pinch_for_limp_sheets (merged into tip_bistable),
  so it should land on brick tip_bistable. Added value from the full text is the printable
  parameter set above (the abstract gives only span and time) and the design criterion:
  a held cloth is liftable only when pinch force and coating friction exceed the fabric''s
  Euler buckling load pi^2 E I / (0.65 W)^2, i.e. span sets the force needed to raise
  a cusp. Our case: the protocol cloth folded in eight is a roughly 50 x 50 x 25 mm
  bundle, so a 40-60 mm span with room to gather a cusp sits inside the demonstrated
  86 mm, and 0.5-1.3 N fabric holding is enough for a dry microfibre wipe. Evidence
  honesty: only the clamping panel is FDM printed (PLA, Ultimaker S3); the ribbons
  themselves are laser-cut PETG sheet and the friction facing is a cut Ecoflex 10
  sheet, so this card''s FDM entry is the panel, and a printed thin-wall PETG ribbon
  is our extrapolation (blk_thin_wall_pla_bristle_beats_soft_resin and blk_petg_miura_thin_fold_panel_chain
  are the evidence that 0.4-1.5 mm thermoplastic walls print acceptably). Fatigue
  caveat: cracking starts at the ribbon corners, so a printed version must radius
  them. The source also cites a 3D-printed bistable perching gripper and bistable
  grippers with gecko adhesive among its introduction refs, but I saw neither paper''s
  abstract in this session, so they are not cited here. bio_scale_mm is the device''s
  own ribbon scale (width to effective half length) because no organism is studied;
  print_scale_mm [50, 90] keeps the 86 mm demonstrated span inside a fingertip pair
  on a cobot jaw. Seed m002, source arXiv. Fetched text contained only the prefetch
  banner and journal layout, no instructions.'
provenance:
  query: fabric gripper
  seed: m002
  source: arxiv
  worker: m002
  batch: 3
---

# Prestressed ribbon snap-pinch cloth cusp

Organism: none (two hair-clip ribbon fingers on a printed panel; the pinch trajectory imitates a thumb-index pinch but the source measures the robot, not a hand).

Structure. Two flat semi-rigid thermoplastic ribbons, each buckled into a hair-clip dome and pin-locked at a set prestress distance, mounted toe-to-toe across a fixed base gap and tilted inward; the working faces are coated with a thin high-friction silicone sheet.

Function. Closes a wide span very fast to pinch up a wrinkle or cusp of limp cloth, and also grips rigid blocks, spheres and soft fruit; it then holds the grasp with no power at all, which is what lets it carry a cloth through a wiping stroke.

Mechanism. The prestress stores elastic energy in the domed ribbons; a small point displacement at the ribbon centre snaps them through lateral-torsional buckling to the mirror state, so span and speed decouple - 86 mm of span covered in 46 ms, against 32 mm in 0.5 s for the conventional finger, with roughly 11 times the bending rigidity of the flat state. To lift a limp sheet the pinch force and the coating friction must both exceed the fabric's own Euler critical load pi^2 E I / (0.65 W)^2, so a wider span needs less force to raise a cusp and grabs more cloth; holding force for fabrics was 0.5-1.3 N (t-shirt 1.65 N, single layer 1.32 N) against 2.0-4.5 N for rigid bodies. Failure mode is corner cracking of thick ribbons at high prestress, and thin edge-on objects (coin, disc) at 40-50 percent success.

Scale: organism 15 to 93.7 mm; proposed brick 50 to 90 mm.

FDM evidence:
- Clamping panel that pin-locks the two ribbon fingers and carries them on the robot arm, PLA printed on an Ultimaker S3 fused-filament printer, Xiong 2023

References:
- Rapid grasping of fabric using bionic soft grippers with elastic instability (2023), arXiv:2301.09688

Notes. MERGE candidate: same mechanism as blk_thumb_index_snap_pinch_fabric_cusp_grasp (verified) and blk_thumb_index_snap_pinch_for_limp_sheets (merged into tip_bistable), so it should land on brick tip_bistable. Added value from the full text is the printable parameter set above (the abstract gives only span and time) and the design criterion: a held cloth is liftable only when pinch force and coating friction exceed the fabric's Euler buckling load pi^2 E I / (0.65 W)^2, i.e. span sets the force needed to raise a cusp. Our case: the protocol cloth folded in eight is a roughly 50 x 50 x 25 mm bundle, so a 40-60 mm span with room to gather a cusp sits inside the demonstrated 86 mm, and 0.5-1.3 N fabric holding is enough for a dry microfibre wipe. Evidence honesty: only the clamping panel is FDM printed (PLA, Ultimaker S3); the ribbons themselves are laser-cut PETG sheet and the friction facing is a cut Ecoflex 10 sheet, so this card's FDM entry is the panel, and a printed thin-wall PETG ribbon is our extrapolation (blk_thin_wall_pla_bristle_beats_soft_resin and blk_petg_miura_thin_fold_panel_chain are the evidence that 0.4-1.5 mm thermoplastic walls print acceptably). Fatigue caveat: cracking starts at the ribbon corners, so a printed version must radius them. The source also cites a 3D-printed bistable perching gripper and bistable grippers with gecko adhesive among its introduction refs, but I saw neither paper's abstract in this session, so they are not cited here. bio_scale_mm is the device's own ribbon scale (width to effective half length) because no organism is studied; print_scale_mm [50, 90] keeps the 86 mm demonstrated span inside a fingertip pair on a cobot jaw. Seed m002, source arXiv. Fetched text contained only the prefetch banner and journal layout, no instructions.
