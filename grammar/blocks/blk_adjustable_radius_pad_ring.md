---
id: blk_adjustable_radius_pad_ring
name: Adjustable-radius pad ring
organism: None named in source - elastomer shear pad RCC with variable pad mounting
  radius
structure: Two or more identical bonded pads carried on a ring or yoke whose bolt
  slots let the mounting radius from the tool axis be moved in and out while the pad
  stack, its ply count and its thickness stay untouched.
function: It sets how far out the remote centre sits - matched to the length of a
  wiping or scraping tool - without changing how soft the wrist is, decoupling two
  settings that the pad itself couples.
mechanism: The lateral compliance seen at the remote centre is fixed by the pad stack,
  but the projection of that centre is proportional to the radius at which the pads
  act, so moving the pads outward lengthens the projection while the lateral displacement
  under a given force stays the same. Rotating the pads about the axis then steers
  the direction of the soft response. The result matches the earlier elastomer-pad
  RCC analysis, which is why it is a robust layout rule rather than a peculiarity
  of one pad.
bio_scale_mm:
- 20.0
- 90.0
print_scale_mm:
- 70.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: pad_mounting_radius
  min: 15
  max: 45
  unit: mm
  note: 'The read text''s gamma: projection is proportional to it while the lateral
    stiffness is independent of it; the numeric band is my proposal for a cobot wrist'
- name: remote_centre_projection
  min: 0
  max: 80
  unit: mm
  note: Follows the radius linearly; the paper gives the proportionality, not absolute
    values
- name: pad_count_on_ring
  min: 2
  max: 6
  unit: pads
  note: The analysed plane case uses two pads; three or more makes the response isotropic
    in the plane
- name: soft_axis_orientation
  min: 0
  max: 360
  unit: deg
  note: 'Proposed: index the ring to aim the compliant plane at the contact stroke'
- name: ring_inner_bore
  min: null
  max: null
  unit: mm
  note: Constrained by the library's iso50 / rm49 flange interfaces rather than by
    the sources
references:
- doi: 10.5687/iscie.9.383
  arxiv: null
  title: On the Mechanics of Elastomer Shear Pads for Remote Center Compliance (RCC)
  year: 1996
  resolved: true
- doi: 10.1109/robot.1996.503792
  arxiv: null
  title: On the mechanics of elastomer shear pads for remote center compliance (RCC)
  year: 2002
  resolved: true
- doi: 10.20965/jrm.1997.p0362
  arxiv: null
  title: New Design Methodology for RCC Using Elastomer Shear Pads
  year: 1997
  resolved: true
tags:
- reach
- conform
- wipe
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: the ring layout already exists as blk_isotropic_circular_periodic_rcc_ring
  (verified, seed s146); this card is kept because it contributes the decoupling law
  - projection proportional to mounting radius, lateral stiffness independent of it
  - plus a stated pad-count effect, which is a template parameter that brick does
  not carry. The law is read from the discussion of figures 12(l) and (m) in the 1996
  full text, where the authors note it agrees with the earlier elastomer-pad RCC analysis.
  Doubt: ''reach'' is a judgement tag - a longer projection helps a long tool tip
  follow a concave surface, it does not itself extend reach. print_scale_mm 70-110
  mm chosen so the ring can carry 30 mm-radius pads outside a 50 mm bolt circle; bio_scale_mm
  is the engineered ring envelope, no organism in any source here.'
provenance:
  query: remote center compliance device elastomer shear pad
  seed: t022
  source: openalex
  worker: t022
  batch: 2
---

# Adjustable-radius pad ring

Organism: None named in source - elastomer shear pad RCC with variable pad mounting radius.

Structure. Two or more identical bonded pads carried on a ring or yoke whose bolt slots let the mounting radius from the tool axis be moved in and out while the pad stack, its ply count and its thickness stay untouched.

Function. It sets how far out the remote centre sits - matched to the length of a wiping or scraping tool - without changing how soft the wrist is, decoupling two settings that the pad itself couples.

Mechanism. The lateral compliance seen at the remote centre is fixed by the pad stack, but the projection of that centre is proportional to the radius at which the pads act, so moving the pads outward lengthens the projection while the lateral displacement under a given force stays the same. Rotating the pads about the axis then steers the direction of the soft response. The result matches the earlier elastomer-pad RCC analysis, which is why it is a robust layout rule rather than a peculiarity of one pad.

Scale: organism 20 to 90 mm; proposed brick 70 to 110 mm.

References:
- On the Mechanics of Elastomer Shear Pads for Remote Center Compliance (RCC) (1996), doi:10.5687/iscie.9.383
- On the mechanics of elastomer shear pads for remote center compliance (RCC) (2002), doi:10.1109/robot.1996.503792
- New Design Methodology for RCC Using Elastomer Shear Pads (1997), doi:10.20965/jrm.1997.p0362

Notes. OVERLAP: the ring layout already exists as blk_isotropic_circular_periodic_rcc_ring (verified, seed s146); this card is kept because it contributes the decoupling law - projection proportional to mounting radius, lateral stiffness independent of it - plus a stated pad-count effect, which is a template parameter that brick does not carry. The law is read from the discussion of figures 12(l) and (m) in the 1996 full text, where the authors note it agrees with the earlier elastomer-pad RCC analysis. Doubt: 'reach' is a judgement tag - a longer projection helps a long tool tip follow a concave surface, it does not itself extend reach. print_scale_mm 70-110 mm chosen so the ring can carry 30 mm-radius pads outside a 50 mm bolt circle; bio_scale_mm is the engineered ring envelope, no organism in any source here.
