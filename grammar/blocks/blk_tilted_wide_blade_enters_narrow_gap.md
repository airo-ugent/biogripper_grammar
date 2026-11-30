---
id: blk_tilted_wide_blade_enters_narrow_gap
name: Tilted wide blade enters narrow gap
organism: None reported (a 7-DoF manipulator path-following study; the object squeezed
  through the confined space is a box, not an organism)
structure: A flat tool whose Cartesian footprint is wider than the clearance it must
  pass, carried on a mount that can roll it about the tool's long axis, together with
  a planner that encodes the free space and the task as asymmetric error bounds on
  position and orientation around a reference path.
function: It gets a wide thin object past a restriction it cannot meet square on,
  and in the same formulation keeps a wiping end-effector inside task-specific bounds
  while opening a drawer, transferring an open container or wiping a table, and keeping
  the whole kinematic chain collision-free.
mechanism: 'A section of width W and thickness t passes a gap of height h below W
  once it is rolled by more than acos(h/W) about its long axis, so the reach of a
  wide wiping face is bought with a few degrees of roll rather than with a narrower
  face. The planner part matters mechanically because exact path tracking forbids
  the tilt: the method purposefully deviates from the Cartesian reference in position
  and orientation inside the bounds, which is what leaves room to rotate a wide plate
  through a slot. For a brick this means keeping the face stiff in the stroke direction
  while giving it a defined roll envelope at the mount, and accepting out-of-band
  position error as the price of clearance.'
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
parameters:
- name: blade width (the dimension that must be tilted)
  min: 40
  max: 150
  unit: mm
  note: proposed; the wider the wiping face, the more roll it needs to reach a corner
    or gap
- name: blade thickness
  min: 1.5
  max: 4
  unit: mm
  note: proposed; this is the clearance the blade can enter flat, and below about
    1.5 mm a printed PETG edge chips or flexes
- name: roll needed to pass a gap, acos(gap/width)
  min: 0
  max: 45
  unit: deg
  note: my own geometry, not a source number; the source states only that a larger
    object must be tilted to go through a confined space
- name: roll freedom at the tool mount
  min: 3
  max: 20
  unit: deg
  note: proposed; pair with a wrist brick that free-rolls about the stroke axis
- name: allowed orientation bound during the pass
  min: 2
  max: 15
  unit: deg
  note: the bounds are asymmetric per axis and are the mechanism that permits the
    tilt; numeric values appear only in the paper's figures, which I could not read
- name: allowed orthogonal position bound
  min: 2
  max: 20
  unit: mm
  note: proposed, in the spirit of deviating from the reference path inside the bounds;
    the source's own values were not legible to me
- name: width to thickness aspect ratio
  min: 20
  max: 100
  unit: ratio
  note: proposed; sets how much clearance a given roll angle buys, and the limit is
    the face's own bending stiffness in the stroke
references:
- doi: 10.1177/02783649241309354
  arxiv: '2401.05057'
  title: 'BoundMPC: Cartesian path following with error bounds based on model predictive
    control in the joint space'
  year: 2024
  resolved: true
- doi: null
  arxiv: '2210.10865'
  title: Robotic Table Wiping via Reinforcement Learning and Whole-body Trajectory
    Optimization
  year: 2022
  resolved: true
tags:
- reach
- wipe
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'No organism, hence bio_scale_mm 0. I read only the BoundMPC abstract (the
  hits file gave no text_file for it), so the confined-space tilt, the asymmetric
  position and orientation bounds, the deliberate deviation from the reference path
  and the wiping scenario are abstract claims; the acos(gap/width) relation and every
  numeric bound are mine, not the paper''s, and are labelled as such. OVERLAP: sits
  between the tip family and the wrist family. blk_crevice_wedging_tapered_probe_tip
  converts axial push into radial splitting force, this card instead uses the tool''s
  own thinness as an orientation-dependent width, which is a different trick and needs
  no compliant fluke. blk_follow_the_leader_telescoping_gap_entry and blk_t_slot_extender_with_keyed_lock
  both reach gaps with a slender member; this is the case where the member is wide
  and flat and must be rolled. The roll degree of freedom is a real dependency - the
  library''s wrist, wrist_cross_flexure and wrist_waterbomb bricks would have to supply
  it, so this card is as much a requirement on the wrist family as a tip candidate.
  DOUBT: a printed 150 mm wide, 2 mm thick plate will oil-can and flutter, so the
  wide-blade end of the range is optimistic.'
provenance:
  query: wiping table
  seed: c006
  source: arxiv
  worker: c006
  batch: 2
---

# Tilted wide blade enters narrow gap

Organism: None reported (a 7-DoF manipulator path-following study; the object squeezed through the confined space is a box, not an organism).

Structure. A flat tool whose Cartesian footprint is wider than the clearance it must pass, carried on a mount that can roll it about the tool's long axis, together with a planner that encodes the free space and the task as asymmetric error bounds on position and orientation around a reference path.

Function. It gets a wide thin object past a restriction it cannot meet square on, and in the same formulation keeps a wiping end-effector inside task-specific bounds while opening a drawer, transferring an open container or wiping a table, and keeping the whole kinematic chain collision-free.

Mechanism. A section of width W and thickness t passes a gap of height h below W once it is rolled by more than acos(h/W) about its long axis, so the reach of a wide wiping face is bought with a few degrees of roll rather than with a narrower face. The planner part matters mechanically because exact path tracking forbids the tilt: the method purposefully deviates from the Cartesian reference in position and orientation inside the bounds, which is what leaves room to rotate a wide plate through a slot. For a brick this means keeping the face stiff in the stroke direction while giving it a defined roll envelope at the mount, and accepting out-of-band position error as the price of clearance.

Scale: organism 0 to 0 mm; proposed brick 60 to 150 mm.

References:
- BoundMPC: Cartesian path following with error bounds based on model predictive control in the joint space (2024), doi:10.1177/02783649241309354
- Robotic Table Wiping via Reinforcement Learning and Whole-body Trajectory Optimization (2022), arXiv:2210.10865

Notes. No organism, hence bio_scale_mm 0. I read only the BoundMPC abstract (the hits file gave no text_file for it), so the confined-space tilt, the asymmetric position and orientation bounds, the deliberate deviation from the reference path and the wiping scenario are abstract claims; the acos(gap/width) relation and every numeric bound are mine, not the paper's, and are labelled as such. OVERLAP: sits between the tip family and the wrist family. blk_crevice_wedging_tapered_probe_tip converts axial push into radial splitting force, this card instead uses the tool's own thinness as an orientation-dependent width, which is a different trick and needs no compliant fluke. blk_follow_the_leader_telescoping_gap_entry and blk_t_slot_extender_with_keyed_lock both reach gaps with a slender member; this is the case where the member is wide and flat and must be rolled. The roll degree of freedom is a real dependency - the library's wrist, wrist_cross_flexure and wrist_waterbomb bricks would have to supply it, so this card is as much a requirement on the wrist family as a tip candidate. DOUBT: a printed 150 mm wide, 2 mm thick plate will oil-can and flutter, so the wide-blade end of the range is optimistic.
