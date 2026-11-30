---
id: blk_inflated_liner_friction_locks_a_notched
name: Inflated liner friction-locks a notched spine
organism: Elephantidae trunk and Octopoda arm, named by Weng 2026 as the general inspiration
  for continuum robots; the lock itself is a robot
structure: Three modular joints in series, each a grid skeleton of thin disks on a
  central axis whose wall carries uniformly spaced elliptical notches, with four flat
  airbags laid axially inside the wall and arranged as an annular array around the
  joint. Drive ropes and their sheaths run circumferentially in the cross-section.
function: Deflated, the bags just slide inside the skeleton and the joint bends with
  near-constant curvature, set by the skeleton alone. Inflated, they press on the
  inner wall, freeze the local curvature and turn that segment into a rigid prop,
  so the robot can push a new segment forward while holding the rest; stiffness is
  dialed continuously with pressure and the rated stiff-mode load is 4.0 N.
mechanism: 'Stiffness is interfacial friction over a clamped sliding surface: inflation
  pressure sets the normal force between bag and notched wall, which resists relative
  sliding of the notch faces and so resists curvature change. Surface and geometric
  enhancement of the bag raises that friction and adds axial constraint, and the central
  axis stops the liner creeping axially and buckling non-uniformly under large bending,
  so the clamp cannot walk along the tube. Because the same ducts that carry the tendons
  are laid out as low-friction sheaths, the friction the design wants stays at the
  lock interface and is not lost to tendon wear; measured stiffness rise was 5.77x
  with transition disturbance below 1.32 mm at the remote end.'
bio_scale_mm:
- 20.0
- 60.0
print_scale_mm:
- 25.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Flat airbag liners manufactured per joint (Fig. 2b), material and process not stated
  in the portion I read, Weng 2026
- Skeleton minimum feature size checked against SLS/SLA process limits (bore diameter,
  wall thickness, narrowest notch), i.e. the design assumes powder-bed or vat printing
  rather than filament, Weng 2026
actuation:
- pneumatic
- tendon
parameters:
- name: airbags_per_segment
  min: 4
  max: 8
  unit: count
  note: four axially arranged flat bags per joint in an annular array; more bags per
    array raises the clamped area
- name: segments
  min: 1
  max: 3
  unit: count
  note: three independently lockable joints in series; each is locked or released
    separately
- name: notch_shape_and_pitch
  min: null
  max: null
  unit: mm
  note: uniformly distributed elliptical notches as the flexible units, pitched to
    keep curvature constant and avoid local hinge behaviour; no numeric pitch in the
    text I read
- name: outer_envelope_diameter
  min: null
  max: null
  unit: mm
  note: constrained only as D_max < D_req of the task channel; my proposal 25-80 mm
    is for a gripper finger or wrist segment
- name: liner_contact_roughness_or_profile
  min: null
  max: null
  unit: none
  note: surface and geometry enhancement of the bag is what makes the lock reproducible
    - the printable knob for the friction coefficient
- name: stiffness_ratio
  min: 5.77
  max: 5.77
  unit: x
  note: rigid mode over flexible mode, at 4.0 N rated load
- name: lock_transition_disturbance
  min: 0
  max: 1.32
  unit: mm
  note: remote-end offset during shape locking; trajectory error in flexible mode
    below 0.9 mm
- name: inflation_pressure
  min: null
  max: null
  unit: kPa
  note: continuously regulating stiffness; no value in the text I read
references:
- doi: 10.3390/biomimetics11020113
  arxiv: null
  title: Design and Implementation of a Three-Segment Tendon-Driven Continuum Robot
    with Variable Stiffness for Manipulation in Confined Spaces
  year: 2026
  resolved: true
tags:
- stiffen
- lock
- conform
- reach
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: closest to ''Inflation-locked two-axis finger knuckle'', ''Slider-group
  radial anchor by mechanical inflation'', ''Pressurized thin shell, incompressible
  core'', ''Tendon-driven finger with jamming sheath'' and ''Peristaltic dual-anchor
  segment chain''. Value added: the friction-lock is tuned continuously by pressure
  rather than two-state, the anti-axial-slip key (central axis) is called out as what
  makes a friction clamp hold, and the operating order is a control recipe a template
  can copy - form, lock, advance: depressurise and bend only the target segment while
  the others are locked. No FDM evidence, so fdm_evidence is empty: the paper''s own
  manufacturability check is written against SLS/SLA minimum feature sizes and the
  airbag process is not stated, so a TPU-printed bladder here is my proposal, not
  their result. That is also why confidence is 0.5 - a leak-tight printed bladder
  with a high-friction lining at 25-80 mm is plausible but unproven in these sources,
  and the elephant-trunk/octopus-arm mention in the introduction is generic inspiration,
  so neither bio_scale_mm nor print_scale_mm comes from a measured organism; both
  are proposed joint-segment envelopes.'
provenance:
  query: variable stiffness layer friction sliding tendon
  seed: j027
  source: openalex
  worker: j027
  batch: 3
---

# Inflated liner friction-locks a notched spine

Organism: Elephantidae trunk and Octopoda arm, named by Weng 2026 as the general inspiration for continuum robots; the lock itself is a robot.

Structure. Three modular joints in series, each a grid skeleton of thin disks on a central axis whose wall carries uniformly spaced elliptical notches, with four flat airbags laid axially inside the wall and arranged as an annular array around the joint. Drive ropes and their sheaths run circumferentially in the cross-section.

Function. Deflated, the bags just slide inside the skeleton and the joint bends with near-constant curvature, set by the skeleton alone. Inflated, they press on the inner wall, freeze the local curvature and turn that segment into a rigid prop, so the robot can push a new segment forward while holding the rest; stiffness is dialed continuously with pressure and the rated stiff-mode load is 4.0 N.

Mechanism. Stiffness is interfacial friction over a clamped sliding surface: inflation pressure sets the normal force between bag and notched wall, which resists relative sliding of the notch faces and so resists curvature change. Surface and geometric enhancement of the bag raises that friction and adds axial constraint, and the central axis stops the liner creeping axially and buckling non-uniformly under large bending, so the clamp cannot walk along the tube. Because the same ducts that carry the tendons are laid out as low-friction sheaths, the friction the design wants stays at the lock interface and is not lost to tendon wear; measured stiffness rise was 5.77x with transition disturbance below 1.32 mm at the remote end.

Scale: organism 20 to 60 mm; proposed brick 25 to 80 mm.

Other print evidence (not FDM):
- Flat airbag liners manufactured per joint (Fig. 2b), material and process not stated in the portion I read, Weng 2026
- Skeleton minimum feature size checked against SLS/SLA process limits (bore diameter, wall thickness, narrowest notch), i.e. the design assumes powder-bed or vat printing rather than filament, Weng 2026

References:
- Design and Implementation of a Three-Segment Tendon-Driven Continuum Robot with Variable Stiffness for Manipulation in Confined Spaces (2026), doi:10.3390/biomimetics11020113

Notes. Overlap: closest to 'Inflation-locked two-axis finger knuckle', 'Slider-group radial anchor by mechanical inflation', 'Pressurized thin shell, incompressible core', 'Tendon-driven finger with jamming sheath' and 'Peristaltic dual-anchor segment chain'. Value added: the friction-lock is tuned continuously by pressure rather than two-state, the anti-axial-slip key (central axis) is called out as what makes a friction clamp hold, and the operating order is a control recipe a template can copy - form, lock, advance: depressurise and bend only the target segment while the others are locked. No FDM evidence, so fdm_evidence is empty: the paper's own manufacturability check is written against SLS/SLA minimum feature sizes and the airbag process is not stated, so a TPU-printed bladder here is my proposal, not their result. That is also why confidence is 0.5 - a leak-tight printed bladder with a high-friction lining at 25-80 mm is plausible but unproven in these sources, and the elephant-trunk/octopus-arm mention in the introduction is generic inspiration, so neither bio_scale_mm nor print_scale_mm comes from a measured organism; both are proposed joint-segment envelopes.
