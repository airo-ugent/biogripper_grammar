---
id: blk_pivoting_stud_grid_with_controlled_cloth
name: Pivoting-stud grid with controlled cloth slack
organism: none (cloth-carrier face; the device part is an array of ball-jointed gripper
  studs that hold a fabric ply)
structure: A grid of individually pivoting gripper studs, one per node, each free
  to rotate on a ball joint so its gripping face becomes tangent to whatever surface
  the cloth is being laid on; the cloth is clamped at the nodes only and hangs unsupported
  between them.
function: Picks up a woven ply and drapes it onto a doubly curved tool without misplacing
  it, bridging it out of contact or locking wrinkles into it, which is exactly the
  requirement for pressing a cloth onto a concave bowl or a convex pipe.
mechanism: 'Between any two studs the cloth forms a catenary with bending stiffness,
  so the drape is set by how much length the cell is given relative to its pitch:
  at 98 mm spacing with a 100 mm cell the ply carries slack and sags, at exactly matched
  length it pulls taut. Studs rotate up to 40 deg and the weave shears up to 30 deg
  by rotating tows about their cross-over points, which is what lets a flat ply cover
  double curvature; the diagonal of each cell goes straight when it is the shearing
  direction. Wrinkling is a slack-versus-friction race: once a sagging segment touches
  the surface under high friction it freezes there, so remaining slack buckles into
  a permanent wrinkle - hence a draping path that keeps every segment just short of
  contact.'
bio_scale_mm:
- 98.0
- 100.0
print_scale_mm:
- 20.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- other
parameters:
- name: stud pitch
  min: 98
  max: 98
  unit: mm
  note: rectangular grid spacing in the source's draping cell; our cloth is 200 mm
    so a finer pitch is needed
- name: unit-cell cloth length
  min: 100
  max: 100
  unit: mm
  note: about 2 percent longer than the pitch, which is the built-in slack
- name: slack ratio
  min: 1.02
  max: 1.02
  unit: dimensionless
  note: cell length over pitch; the knob that trades bridging against wrinkling
- name: stud rotation limit
  min: 0
  max: 40
  unit: deg
  note: ball-joint rotation in the source's grippers; also the slope bound in the
    optimisation
- name: allowable in-plane shear
  min: 0
  max: 30
  unit: deg
  note: weave shear angle common in fabric draping; one diagonal per cell shears
- name: small-sag validity
  min: 0.125
  max: 0.25
  unit: ratio
  note: sag over span; theory quoted as good to 1/8 and still accurate to 1/4
- name: cloth weave unit cell
  min: 5
  max: 5
  unit: mm^2
  note: size of one tow cross-over cell in the prepreg weave; sets how coarse the
    pin grid may be before the cloth tears between pins
references:
- doi: 10.1007/978-3-319-97773-7_96
  arxiv: '1810.07619'
  title: Development of a Computationally Efficient Fabric Model for Optimization
    of Gripper Trajectories in Automated Composite Draping
  year: 2018
  resolved: true
tags:
- grasp
- wipe
- conform
- clean
confidence: 0.8
status: verified
restricted: false
notes: 'MERGE candidate: same gripper array as blk_pivoting_sheet_clamp_grid_for_draping,
  and it neighbours blk_printed_open_grid_pad_on_porous_fabric and blk_roll_limited_wide_wiping_pad_face.
  Value added by the full text is the quantitative drape rule a cloth-holding face
  needs: pitch, a few percent slack, a stud rotation limit (40 deg) and a shear limit
  (30 deg), plus the mechanism of permanent wrinkles - contact under high friction
  freezes a segment and the leftover slack buckles. That is directly the failure we
  get pressing a microfibre cloth onto a concave bowl: too tight and the pad bridges,
  too slack and the cloth creases and slides off the pad. Printable as a plate of
  printed ball-and-socket studs (PLA or PETG, with a TPU socket liner) and each stud
  pinching the cloth at its head, so it satisfies criteria 1-3 on ordinary print mechanics;
  but this paper is a simulation study, so no print evidence exists and both evidence
  lists are empty - criterion 1 would have to rest on the mechanical argument. Actuation
  is passive pivoting with the host jaw closing the pins, and ''other'' because the
  source''s real machine actuates each gripper individually. bio_scale_mm [98, 100]
  is the device''s own cell (pitch and cloth length) since there is no organism; print_scale_mm
  [20, 40] is my proposal, a 4 by 6 grid to hold the 20 x 20 cm cloth folded in eight,
  chosen so several studs fall inside each folded panel rather than on a bare edge.
  Fetched text had the prefetch banner and arXiv boilerplate only; the model parameter
  table lost its row labels in extraction, so I did not use those values. Seed m002,
  source arXiv.'
provenance:
  query: fabric gripper
  seed: m002
  source: arxiv
  worker: m002
  batch: 3
---

# Pivoting-stud grid with controlled cloth slack

Organism: none (cloth-carrier face; the device part is an array of ball-jointed gripper studs that hold a fabric ply).

Structure. A grid of individually pivoting gripper studs, one per node, each free to rotate on a ball joint so its gripping face becomes tangent to whatever surface the cloth is being laid on; the cloth is clamped at the nodes only and hangs unsupported between them.

Function. Picks up a woven ply and drapes it onto a doubly curved tool without misplacing it, bridging it out of contact or locking wrinkles into it, which is exactly the requirement for pressing a cloth onto a concave bowl or a convex pipe.

Mechanism. Between any two studs the cloth forms a catenary with bending stiffness, so the drape is set by how much length the cell is given relative to its pitch: at 98 mm spacing with a 100 mm cell the ply carries slack and sags, at exactly matched length it pulls taut. Studs rotate up to 40 deg and the weave shears up to 30 deg by rotating tows about their cross-over points, which is what lets a flat ply cover double curvature; the diagonal of each cell goes straight when it is the shearing direction. Wrinkling is a slack-versus-friction race: once a sagging segment touches the surface under high friction it freezes there, so remaining slack buckles into a permanent wrinkle - hence a draping path that keeps every segment just short of contact.

Scale: organism 98 to 100 mm; proposed brick 20 to 40 mm.

References:
- Development of a Computationally Efficient Fabric Model for Optimization of Gripper Trajectories in Automated Composite Draping (2018), doi:10.1007/978-3-319-97773-7_96

Notes. MERGE candidate: same gripper array as blk_pivoting_sheet_clamp_grid_for_draping, and it neighbours blk_printed_open_grid_pad_on_porous_fabric and blk_roll_limited_wide_wiping_pad_face. Value added by the full text is the quantitative drape rule a cloth-holding face needs: pitch, a few percent slack, a stud rotation limit (40 deg) and a shear limit (30 deg), plus the mechanism of permanent wrinkles - contact under high friction freezes a segment and the leftover slack buckles. That is directly the failure we get pressing a microfibre cloth onto a concave bowl: too tight and the pad bridges, too slack and the cloth creases and slides off the pad. Printable as a plate of printed ball-and-socket studs (PLA or PETG, with a TPU socket liner) and each stud pinching the cloth at its head, so it satisfies criteria 1-3 on ordinary print mechanics; but this paper is a simulation study, so no print evidence exists and both evidence lists are empty - criterion 1 would have to rest on the mechanical argument. Actuation is passive pivoting with the host jaw closing the pins, and 'other' because the source's real machine actuates each gripper individually. bio_scale_mm [98, 100] is the device's own cell (pitch and cloth length) since there is no organism; print_scale_mm [20, 40] is my proposal, a 4 by 6 grid to hold the 20 x 20 cm cloth folded in eight, chosen so several studs fall inside each folded panel rather than on a bare edge. Fetched text had the prefetch banner and arXiv boilerplate only; the model parameter table lost its row labels in extraction, so I did not use those values. Seed m002, source arXiv.
