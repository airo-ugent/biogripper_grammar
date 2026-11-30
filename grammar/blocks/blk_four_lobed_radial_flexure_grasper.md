---
id: blk_four_lobed_radial_flexure_grasper
name: Four-lobed radial flexure grasper
organism: None - engineered grasper; the source's stated analogy is a human hand grasping,
  with no taxon studied
structure: A radially symmetric cage of four lobes around a central cavity, each pair
  joined by inner and outer flexure webs 0.5 mm thick and 10 mm tall, printed as one
  body 18.5 to 22.5 mm in diameter from the same TPU/magnet powder composite.
function: It opens and closes radially rather than curling, so it can envelope soft
  berries and geometrically irregular objects from outside, or press outward against
  a tube wall and hold a suspended 50 g load as an internal anchor.
mechanism: The two hinge sets give the lobe cage one folding degree of freedom, and
  the folding direction is chosen by how the printed body is magnetised, so identical
  geometry yields either an outward-expanding or an inward-contracting variant. Grip
  force is set by hinge bending stiffness against the field, not by inflation, so
  the lobes keep a conformal line contact on the bore wall. Because the lobes splay
  outward from a small package, the same element reaches into a confined tube and
  bears on its inside surface.
bio_scale_mm:
- 18.5
- 22.5
print_scale_mm:
- 18.5
- 60.0
fdm_evidence: []
other_print_evidence:
- Four-lobed expandable and contractable actuators with 0.5 mm by 10 mm hinge sets,
  TPU + 50 wt percent Nd2Fe14B powder composite, laser powder bed fusion (Sinterit
  Lisa Pro), Khan et al. 2026
- Grasped and anchored test geometries including a tube, UV resin print, Khan et al.
  2026
- Non-magnetic anisotropic-friction feet with asymmetric pointy surface microtextures,
  hard-tough resin eSun H200 on a Prusa SL1s, Khan et al. 2026
actuation:
- other
parameters:
- name: lobe_count
  min: 4
  max: 4
  unit: count
  note: radially symmetric four-lobe architecture in both variants
- name: hinge_thickness
  min: 0.5
  max: 1.2
  unit: mm
  note: 0.5 mm as printed in powder bed; FDM floor nearer 0.8-1.2 mm
- name: hinge_height
  min: 10
  max: 10
  unit: mm
  note: as printed, inner and outer hinge sets
- name: outer_diameter
  min: 18.5
  max: 22.5
  unit: mm
  note: the two as-printed variant diameters
- name: suspended_load
  min: 50
  max: 50
  unit: g
  note: held while anchored inside the bore, at 300 mT
- name: drive_field
  min: 300
  max: 300
  unit: mT
  note: uniform field for opening and closing; a Halbach array for the anchoring test
references:
- doi: 10.1088/1361-665x/ae8cc7
  arxiv: '2604.18090'
  title: Muscle-inspired magnetic actuators that push, pull, crawl, and grasp
  year: 2026
  resolved: true
tags:
- grasp
- conform
- reach
- lock
confidence: 0.4
status: verified
restricted: false
notes: 'Kept because the geometry, not the drive, is the brick: a four-lobed radial
  flexure cage that grips from the inside of a bore is the closest printed analogue
  in this batch to holding a 50 mL tube or wiping the inside of a bowl, and its lobe
  count, hinge height and diameter are template knobs. Overlaps blk_radial_expansion_burrow_anchor,
  blk_friction_plug_anchor_in_a_tube and blk_bristle_anchor_rings_in_a_bore on function
  (conformal outward grip in a bore); this card adds a hinge-geometry realization
  with dimensions instead of an inflatable or bristled one. Empty fdm_evidence on
  purpose: the source prints by laser powder bed fusion and drives magnetically, so
  a promotable brick would have to re-drive the same lobe cage by tendon, host jaw
  or passive deflection, which the source does not test; that is why confidence sits
  at 0.4. Doubt: hinge lengths, inner and outer angles and both diameters live in
  supplementary tables the extract does not include, and no grip force is reported.'
provenance:
  query: TPU flexure
  seed: t002
  source: arxiv
  worker: t002
  batch: 2
---

# Four-lobed radial flexure grasper

Organism: None - engineered grasper; the source's stated analogy is a human hand grasping, with no taxon studied.

Structure. A radially symmetric cage of four lobes around a central cavity, each pair joined by inner and outer flexure webs 0.5 mm thick and 10 mm tall, printed as one body 18.5 to 22.5 mm in diameter from the same TPU/magnet powder composite.

Function. It opens and closes radially rather than curling, so it can envelope soft berries and geometrically irregular objects from outside, or press outward against a tube wall and hold a suspended 50 g load as an internal anchor.

Mechanism. The two hinge sets give the lobe cage one folding degree of freedom, and the folding direction is chosen by how the printed body is magnetised, so identical geometry yields either an outward-expanding or an inward-contracting variant. Grip force is set by hinge bending stiffness against the field, not by inflation, so the lobes keep a conformal line contact on the bore wall. Because the lobes splay outward from a small package, the same element reaches into a confined tube and bears on its inside surface.

Scale: organism 18.5 to 22.5 mm; proposed brick 18.5 to 60 mm.

Other print evidence (not FDM):
- Four-lobed expandable and contractable actuators with 0.5 mm by 10 mm hinge sets, TPU + 50 wt percent Nd2Fe14B powder composite, laser powder bed fusion (Sinterit Lisa Pro), Khan et al. 2026
- Grasped and anchored test geometries including a tube, UV resin print, Khan et al. 2026
- Non-magnetic anisotropic-friction feet with asymmetric pointy surface microtextures, hard-tough resin eSun H200 on a Prusa SL1s, Khan et al. 2026

References:
- Muscle-inspired magnetic actuators that push, pull, crawl, and grasp (2026), doi:10.1088/1361-665x/ae8cc7

Notes. Kept because the geometry, not the drive, is the brick: a four-lobed radial flexure cage that grips from the inside of a bore is the closest printed analogue in this batch to holding a 50 mL tube or wiping the inside of a bowl, and its lobe count, hinge height and diameter are template knobs. Overlaps blk_radial_expansion_burrow_anchor, blk_friction_plug_anchor_in_a_tube and blk_bristle_anchor_rings_in_a_bore on function (conformal outward grip in a bore); this card adds a hinge-geometry realization with dimensions instead of an inflatable or bristled one. Empty fdm_evidence on purpose: the source prints by laser powder bed fusion and drives magnetically, so a promotable brick would have to re-drive the same lobe cage by tendon, host jaw or passive deflection, which the source does not test; that is why confidence sits at 0.4. Doubt: hinge lengths, inner and outer angles and both diameters live in supplementary tables the extract does not include, and no grip force is reported.
