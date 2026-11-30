---
id: blk_press_rotate_pinch_shear_separation
name: Press-rotate-pinch shear separation fingertip
organism: Homo sapiens (thumb-index press-rotate-pinch on a stacked fabric)
structure: A two-finger soft pneumatic fingertip that closes with a set normal force
  while a mechanical torsion module twists the tips about a vertical axis; a cavity-based
  pneumatic module sets the opening distance and a cavity torsion module sets the
  rotation angle.
function: Isolates the top ply of a fabric stack the way a garment worker does - press,
  twist, then pinch and lift one layer without dragging the plies below it.
mechanism: Rotation superimposes in-plane shear on the normal press load, and the
  interlayer bond fails when the shear stress at the ply interface exceeds the friction
  holding the stack together, while the normal force stops the tips sliding off the
  surface. Three coupled variables - tip opening distance, normal force, rotation
  angle - set the shear deformation that triggers detachment, and the source derives
  a mechanical relation among them. On six garment fabrics the method separates layers
  nondestructively and continuously at over 96.7 percent success across stacking heights
  and grasp positions.
bio_scale_mm:
- 12.0
- 20.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- other
parameters:
- name: fingertip opening distance
  min: null
  max: null
  unit: mm
  note: One of the three coupled control variables named by the source; no numeric
    range in the abstract.
- name: normal force at contact
  min: null
  max: null
  unit: N
  note: Source variable; must sit between the ply buckling load and the interlayer
    pull-out load (see the ply-buckling card).
- name: rotation angle
  min: null
  max: null
  unit: deg
  note: Source variable; the twist is what converts a squeeze grasp into shear detachment.
- name: stacking layers at separation
  min: null
  max: null
  unit: plies
  note: Tested across different numbers of stacked layers and grasp positions with
    maintained success.
- name: separation success rate
  min: 96.7
  max: null
  unit: '%'
  note: Reported as exceeding 96.7 percent on most of six representative garment fabrics.
references:
- doi: 10.1088/1748-3190/ae6c7e
  arxiv: null
  title: Rotational-pinch-inspired method and soft gripper for layer-by-layer fabric
    separation
  year: 2026
  resolved: true
- doi: 10.1109/case48305.2020.9216964
  arxiv: null
  title: Towards the Design of a Human-Inspired Gripper for Textile Manipulation
  year: 2020
  resolved: true
tags:
- grasp
- capture
- conform
- wipe
confidence: 0.55
status: verified
restricted: false
notes: 'Open-access route for the primary source is https://doi.org/10.1088/1748-3190/ae6c7e
  (Bioinspiration & Biomimetics), but the hits supplied no text file, so only the
  abstract was read and every geometry number is left null. Overlap: same family as
  tip_bistable (blk_thumb_index_snap_pinch_for_limp_sheets) and the rubbing layer-count
  bricks; its distinct content is the coupled triple (opening, normal force, rotation
  angle) and a mechanical analysis of shear-triggered interlayer detachment. Hinwood
  2020 is cited as the hand-centric design argument, not as a mechanism source. Only
  a weak fit to the hooks class - engagement is shear and friction, not hooking. The
  pinch cavity is printable in TPU, but the torsion module is a mechanism, so confidence
  is moderate; no source prints it. bio_scale_mm is the human fingertip contact patch
  as I take it - the source reports no biological dimension.'
provenance:
  query: microspine gripper fabric textile grasping
  seed: o008
  source: s2
  worker: o008
  batch: 2
---

# Press-rotate-pinch shear separation fingertip

Organism: Homo sapiens (thumb-index press-rotate-pinch on a stacked fabric).

Structure. A two-finger soft pneumatic fingertip that closes with a set normal force while a mechanical torsion module twists the tips about a vertical axis; a cavity-based pneumatic module sets the opening distance and a cavity torsion module sets the rotation angle.

Function. Isolates the top ply of a fabric stack the way a garment worker does - press, twist, then pinch and lift one layer without dragging the plies below it.

Mechanism. Rotation superimposes in-plane shear on the normal press load, and the interlayer bond fails when the shear stress at the ply interface exceeds the friction holding the stack together, while the normal force stops the tips sliding off the surface. Three coupled variables - tip opening distance, normal force, rotation angle - set the shear deformation that triggers detachment, and the source derives a mechanical relation among them. On six garment fabrics the method separates layers nondestructively and continuously at over 96.7 percent success across stacking heights and grasp positions.

Scale: organism 12 to 20 mm; proposed brick 30 to 80 mm.

References:
- Rotational-pinch-inspired method and soft gripper for layer-by-layer fabric separation (2026), doi:10.1088/1748-3190/ae6c7e
- Towards the Design of a Human-Inspired Gripper for Textile Manipulation (2020), doi:10.1109/case48305.2020.9216964

Notes. Open-access route for the primary source is https://doi.org/10.1088/1748-3190/ae6c7e (Bioinspiration & Biomimetics), but the hits supplied no text file, so only the abstract was read and every geometry number is left null. Overlap: same family as tip_bistable (blk_thumb_index_snap_pinch_for_limp_sheets) and the rubbing layer-count bricks; its distinct content is the coupled triple (opening, normal force, rotation angle) and a mechanical analysis of shear-triggered interlayer detachment. Hinwood 2020 is cited as the hand-centric design argument, not as a mechanism source. Only a weak fit to the hooks class - engagement is shear and friction, not hooking. The pinch cavity is printable in TPU, but the torsion module is a mechanism, so confidence is moderate; no source prints it. bio_scale_mm is the human fingertip contact patch as I take it - the source reports no biological dimension.
