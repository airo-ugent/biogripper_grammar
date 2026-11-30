---
id: blk_soft_printed_skin_over_rigid_backbone
name: Soft printed skin over rigid backbone
organism: Vertebrata digit (rigid phalanges joined by a softer palmar layer; the human
  fingertip pulp is the existing pad brick)
structure: 'A two-layer finger: rigid printed links and plates on the back carry the
  load, while a thin rubber-like cushion covers the palmar face of the phalanges and
  the palm, seated in printed spacings so it lifts out. In the source the covers are
  separate printed parts at fingertip, phalange and palm scale.'
function: The soft outer layer stops the hand slipping on the object at low normal
  force and protects fragile surfaces, while the skeleton takes the structural load;
  the same recess can hold a tactile sensor instead of the cushion, so the fingertip
  skin and the sensing are one interface.
mechanism: Grip force is bounded by motor torque and by the strength of the finger
  material, so the rigid layer sets the load path while the thin soft layer conforms
  locally and adds real contact area and hysteresis. Keeping the load-bearing surfaces
  flat and putting the compliant layer in a slot is the same decision that makes the
  part printable, because printer support material can then be removed by hand without
  damaging the fit. Swapping the soft element for a sensor needs only a minor change
  to the finger and palm geometry, so wear, friction and sensing are all local to
  one replaceable part.
bio_scale_mm:
- 15.0
- 25.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence:
- soft rubber-like printed fingertip, phalange and palm covers over an ABS skeleton
  (rubber-like printing material named, process not named), Telegenov 2015
actuation:
- passive
- host_jaw
- servo
parameters:
- name: cushion_thickness
  min: null
  max: null
  unit: mm
  note: described only as thin rubber cushions; no number in the source
- name: cover_span
  min: null
  max: null
  unit: '-'
  note: fingertip, phalange and palm covers, each in its own spacing
- name: load_bearing_surface_geometry
  min: null
  max: null
  unit: '-'
  note: flat faces specified so supports pull off by hand, a direct design-for-fused-deposition
    rule
- name: sensor_swap_recess
  min: null
  max: null
  unit: '-'
  note: cushion slot can take tactile sensors with minor finger and palm changes
- name: joint_pivots
  min: null
  max: null
  unit: '-'
  note: printed pivots with retaining rings both sides, optional metal shafts machined
    from the supplied models
references:
- doi: 10.1109/access.2015.2433937
  arxiv: null
  title: A Low-Cost Open-Source 3-D-Printed Three-Finger Gripper Platform for Research
    and Educational Permissions
  year: 2015
  resolved: true
tags:
- grasp
- conform
- wipe
- clean
confidence: 0.85
status: rejected
restricted: false
notes: 'Weakest of the set on evidence and it may deserve a merge: pad_plain already
  carries blk_mammalian_fingertip_digital_pulp and blk_heel_pad_compartmented_lattice,
  pad_pocket covers a tactile recess in a pad, and the family of two-layer pads covers
  the rest. The reason to keep it is the finger level rather than the tip: a replaceable
  soft skin that is seated in a slot on a rigid skeleton, doubling as the sensor recess,
  plus the explicit design-for-printability rule of flat load-bearing faces so supports
  come off by hand. Reference title is quoted as printed in the hits file; the paper''s
  own title ends ''for Research and Educational Purposes'' and the hits record has
  ''Permissions'' in that position. No thickness or durometer anywhere in what I read,
  and the printing process is never named, so all print evidence sits in other_print_evidence.
  bio_scale_mm is my estimate of a digital pulp pad, print_scale_mm the finger it
  covers.'
provenance:
  query: XL-320 servo gripper printed fingers
  seed: v022
  source: s2
  worker: v022
  batch: 2
---

# Soft printed skin over rigid backbone

Organism: Vertebrata digit (rigid phalanges joined by a softer palmar layer; the human fingertip pulp is the existing pad brick).

Structure. A two-layer finger: rigid printed links and plates on the back carry the load, while a thin rubber-like cushion covers the palmar face of the phalanges and the palm, seated in printed spacings so it lifts out. In the source the covers are separate printed parts at fingertip, phalange and palm scale.

Function. The soft outer layer stops the hand slipping on the object at low normal force and protects fragile surfaces, while the skeleton takes the structural load; the same recess can hold a tactile sensor instead of the cushion, so the fingertip skin and the sensing are one interface.

Mechanism. Grip force is bounded by motor torque and by the strength of the finger material, so the rigid layer sets the load path while the thin soft layer conforms locally and adds real contact area and hysteresis. Keeping the load-bearing surfaces flat and putting the compliant layer in a slot is the same decision that makes the part printable, because printer support material can then be removed by hand without damaging the fit. Swapping the soft element for a sensor needs only a minor change to the finger and palm geometry, so wear, friction and sensing are all local to one replaceable part.

Scale: organism 15 to 25 mm; proposed brick 40 to 80 mm.

Other print evidence (not FDM):
- soft rubber-like printed fingertip, phalange and palm covers over an ABS skeleton (rubber-like printing material named, process not named), Telegenov 2015

References:
- A Low-Cost Open-Source 3-D-Printed Three-Finger Gripper Platform for Research and Educational Permissions (2015), doi:10.1109/access.2015.2433937

Notes. Weakest of the set on evidence and it may deserve a merge: pad_plain already carries blk_mammalian_fingertip_digital_pulp and blk_heel_pad_compartmented_lattice, pad_pocket covers a tactile recess in a pad, and the family of two-layer pads covers the rest. The reason to keep it is the finger level rather than the tip: a replaceable soft skin that is seated in a slot on a rigid skeleton, doubling as the sensor recess, plus the explicit design-for-printability rule of flat load-bearing faces so supports come off by hand. Reference title is quoted as printed in the hits file; the paper's own title ends 'for Research and Educational Purposes' and the hits record has 'Permissions' in that position. No thickness or durometer anywhere in what I read, and the printing process is never named, so all print evidence sits in other_print_evidence. bio_scale_mm is my estimate of a digital pulp pad, print_scale_mm the finger it covers.
