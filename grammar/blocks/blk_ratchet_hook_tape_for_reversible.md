---
id: blk_ratchet_hook_tape_for_reversible
name: Ratchet hook tape for reversible attachment
organism: Galium aparine (cleavers, goosegrass; Rubiaceae), hook-climbing stem and
  fruitlets
structure: The stem and fruits carry a dense carpet of recurved, rigid-tipped hook
  hairs all facing backward along the axis, a ratchet-like array rather than an even
  brush; Fiorello 2020 derived their artificial hook shape and spacing from a morphometric
  survey of these natural hooks, mounted on a flexible backing.
function: It lets the plant hook neighbours and litter to climb and to hitch fruit
  onto passers-by, grabbing rough or looped material and letting go when pulled the
  other way. Engineered as a tape it is reversible dry attachment that a mobile platform
  used to climb a 45-degree incline.
mechanism: 'Each hook engages a loop or asperity in form closure: loaded along the
  drag direction the tip digs in and the shank carries tension, loaded perpendicular
  or backward the shank bends and the tip slides free, so strength is highly directional.
  A flexible backing keeps only the hooks actually in contact loaded, so the array
  shares load instead of peeling from one edge. Measured on the printed prototype,
  shear strength far exceeded pull-off (13.8 versus 0.4 N/cm2) and a single hook separated
  at up to 0.26 N depending on load orientation.'
bio_scale_mm:
- 2.0
- 20.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Flexible directional microhook array printed by 3D direct laser lithography from
  Galium aparine morphometrics, tested on abrasives, fabrics and artificial skin;
  polymer and process not filament (Fiorello 2020)
actuation:
- passive
- host_jaw
parameters:
- name: pull-off areal force
  min: 0
  max: 0.4
  unit: N/cm2
  note: up to F-perpendicular 0.4 N/cm2 for the microhook array
- name: shear areal force
  min: 0
  max: 13.8
  unit: N/cm2
  note: up to F-parallel 13.8 N/cm2 on abrasives, fabrics and artificial skin
- name: shear to pull-off ratio
  min: 34
  max: 34
  unit: ratio
  note: computed here from the two areal forces above; the design target is load-carry
    in shear and easy release normal to the surface
- name: single-hook separation force
  min: 0
  max: 0.26
  unit: N
  note: contact separation force of one artificial hook over different load orientations
- name: usable incline angle
  min: 0
  max: 45
  unit: deg
  note: demonstrated by a patterned directional-hook tape driven up inclined surfaces
    on a mobile platform
- name: hook directionality
  min: null
  max: null
  unit: 'null'
  note: all hooks recurved the same way, from the natural ratchet; pitch and hook
    height in um, below FDM resolution
references:
- doi: 10.1002/adfm.202003380
  arxiv: null
  title: Climbing Plant‐Inspired Micropatterned Devices for Reversible Attachment
  year: 2020
  resolved: true
tags:
- adhere
- lock
- grasp
- reach
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: shares the epizoochory hook idea with blk_burdock_burr_hook_array,
  blk_burdock_burr_hook_on_a_fibre_loop and blk_burdock_burr_hooked_bract_array, and
  with pad_microspine. Its value is the engineering numbers on a fabricated device
  rather than a biological survey: measured shear/pull-off anisotropy, per-hook separation
  force, and a tape climbing 45 degrees, i.e. the load-per-area a printed hook fingertip
  skin should be specified against. Best gripper use is a directional hook skin that
  anchors a finger against a curtain, cloth or foam block and releases on a normal-direction
  peel instead of a shear. The prototype is two-photon / direct laser lithography
  at micrometre hook pitch, far below FDM, so a filament print must trade quantity
  of hooks for hook size; confidence 0.5 reflects that the mechanism reproduces but
  the force per area almost certainly will not. I only had this hit''s abstract (no
  text_file), so hook morphometrics are unquantified here. bio_scale_mm is the hook-bearing
  stem or fruitlet appendage and is a flagged estimate - the abstract states no sizes.
  print_scale_mm is my own choice (patch of a fingertip skin), not from a printed
  robotic version; no FDM evidence in any source.'
provenance:
  query: plant trichome hooks insect attachment
  seed: o012
  source: openalex
  worker: o012
  batch: 2
---

# Ratchet hook tape for reversible attachment

Organism: Galium aparine (cleavers, goosegrass; Rubiaceae), hook-climbing stem and fruitlets.

Structure. The stem and fruits carry a dense carpet of recurved, rigid-tipped hook hairs all facing backward along the axis, a ratchet-like array rather than an even brush; Fiorello 2020 derived their artificial hook shape and spacing from a morphometric survey of these natural hooks, mounted on a flexible backing.

Function. It lets the plant hook neighbours and litter to climb and to hitch fruit onto passers-by, grabbing rough or looped material and letting go when pulled the other way. Engineered as a tape it is reversible dry attachment that a mobile platform used to climb a 45-degree incline.

Mechanism. Each hook engages a loop or asperity in form closure: loaded along the drag direction the tip digs in and the shank carries tension, loaded perpendicular or backward the shank bends and the tip slides free, so strength is highly directional. A flexible backing keeps only the hooks actually in contact loaded, so the array shares load instead of peeling from one edge. Measured on the printed prototype, shear strength far exceeded pull-off (13.8 versus 0.4 N/cm2) and a single hook separated at up to 0.26 N depending on load orientation.

Scale: organism 2 to 20 mm; proposed brick 30 to 80 mm.

Other print evidence (not FDM):
- Flexible directional microhook array printed by 3D direct laser lithography from Galium aparine morphometrics, tested on abrasives, fabrics and artificial skin; polymer and process not filament (Fiorello 2020)

References:
- Climbing Plant‐Inspired Micropatterned Devices for Reversible Attachment (2020), doi:10.1002/adfm.202003380

Notes. Overlap: shares the epizoochory hook idea with blk_burdock_burr_hook_array, blk_burdock_burr_hook_on_a_fibre_loop and blk_burdock_burr_hooked_bract_array, and with pad_microspine. Its value is the engineering numbers on a fabricated device rather than a biological survey: measured shear/pull-off anisotropy, per-hook separation force, and a tape climbing 45 degrees, i.e. the load-per-area a printed hook fingertip skin should be specified against. Best gripper use is a directional hook skin that anchors a finger against a curtain, cloth or foam block and releases on a normal-direction peel instead of a shear. The prototype is two-photon / direct laser lithography at micrometre hook pitch, far below FDM, so a filament print must trade quantity of hooks for hook size; confidence 0.5 reflects that the mechanism reproduces but the force per area almost certainly will not. I only had this hit's abstract (no text_file), so hook morphometrics are unquantified here. bio_scale_mm is the hook-bearing stem or fruitlet appendage and is a flagged estimate - the abstract states no sizes. print_scale_mm is my own choice (patch of a fingertip skin), not from a printed robotic version; no FDM evidence in any source.
