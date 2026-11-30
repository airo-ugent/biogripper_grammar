---
id: blk_thin_wall_pla_bristle_beats_soft_resin
name: Thin-wall PLA bristle beats soft resin
organism: None reported (synthetic bristle; stiff chitin setae with a thin wall are
  the biological counterpart, not cited by the source)
structure: A single upright bristle printed from ordinary rigid filament, made compliant
  purely by giving it a small wall thickness and a free length several tens of times
  larger.
function: It delivers the same vibration rectification and brush compliance that a
  soft elastomer bristle is supposed to give, while every part of the brick comes
  off the same spool as the body and the bristle keeps its shape under repeated dragging.
mechanism: 'Cantilever bending stiffness goes as E w t^3 / L^3, so thickness is cubed
  while modulus enters only linearly: shaving the wall buys far more compliance than
  dropping to a soft Shore-A filament. The source states its PLA bristles are flexible
  enough precisely because of their small thickness, and reports (via its reference
  51) that PLA bristles out-performed bristles in a BFlex resin-like material for
  self-rotating bodies. Practical corollary: TPU is the wrong default for a bristle
  array whose job is repeated shear; tune geometry first, durometer second.'
bio_scale_mm:
- 2.0
- 20.0
print_scale_mm:
- 3.0
- 25.0
fdm_evidence:
- Bristles of the Swarmodroid body printed rigid PLA on the same FDM machine as the
  cap and base, Dmitriev et al. 2023 (arXiv 2305.13510)
other_print_evidence:
- Comparison bristles in 'BFlex resin-like material' (process unstated, and reported
  secondhand through the paper's own reference 51, which I did not read), cited by
  Dmitriev et al. 2023 (arXiv 2305.13510)
actuation:
- passive
- other
- host_jaw
parameters:
- name: bristle wall thickness
  min: 0.4
  max: 1.6
  unit: mm
  note: PROPOSED spanning a few perimeters; the source names a 'small thickness' but
    its numeral is lost in our extract
- name: bristle free length
  min: 3
  max: 25
  unit: mm
  note: PROPOSED; the other half of the compliance budget, stiffness scales with L^-3
- name: slenderness length over thickness
  min: 5
  max: 40
  unit: '-'
  note: PROPOSED template range; below 5 a rigid-filament bristle is effectively a
    post
- name: bristle inclination from normal
  min: null
  max: null
  unit: deg
  note: material-specific optimum in the source; value not legible
- name: root fillet radius
  min: 0.2
  max: 1.0
  unit: mm
  note: PROPOSED; the thin wall makes the root the fatigue site
- name: printing orientation
  min: null
  max: null
  unit: null
  note: bristles must be printed along their axis, not as horizontal spans, or the
    thin wall is a perimeters-only cantilever of layer bonds
references:
- doi: 10.1109/access.2025.3640538
  arxiv: '2305.13510'
  title: 'Swarmodroid & AMPy: Reconfigurable Bristle-Bots and Software Package for
    Robotic Active Matter Studies'
  year: 2023
  resolved: true
tags:
- brush
- clean
- conform
- wipe
confidence: 0.8
status: merged
restricted: false
notes: 'This is the most useful thing the seed produced for the ''TPU and PETG compliant
  elements'' class, and it is a negative result worth recording: a rigid PLA bristle
  printed on the same machine as the body beat a soft resin bristle for the rotating
  gait. Overlaps pad_bristle and blk_tapered_rooted_hair_bristle_array and blk_resilin_graded_bristle_socket,
  all of which assume graded softness; this card is about getting softness from wall
  thickness instead. The material comparison is hearsay one step removed (the paper''s
  Ref 51, whose abstract I never saw), so it is cited as a report, not as an independent
  print record, and Ref 51 is deliberately absent from references. bio_scale_mm is
  a bracket for one bristle of a palm-sized robot, and print_scale_mm one bristle
  of a printed brush - no numeral in the source was readable.'
provenance:
  query: printed bristles
  seed: t007
  source: arxiv
  worker: t007
  batch: 2
---

# Thin-wall PLA bristle beats soft resin

Organism: None reported (synthetic bristle; stiff chitin setae with a thin wall are the biological counterpart, not cited by the source).

Structure. A single upright bristle printed from ordinary rigid filament, made compliant purely by giving it a small wall thickness and a free length several tens of times larger.

Function. It delivers the same vibration rectification and brush compliance that a soft elastomer bristle is supposed to give, while every part of the brick comes off the same spool as the body and the bristle keeps its shape under repeated dragging.

Mechanism. Cantilever bending stiffness goes as E w t^3 / L^3, so thickness is cubed while modulus enters only linearly: shaving the wall buys far more compliance than dropping to a soft Shore-A filament. The source states its PLA bristles are flexible enough precisely because of their small thickness, and reports (via its reference 51) that PLA bristles out-performed bristles in a BFlex resin-like material for self-rotating bodies. Practical corollary: TPU is the wrong default for a bristle array whose job is repeated shear; tune geometry first, durometer second.

Scale: organism 2 to 20 mm; proposed brick 3 to 25 mm.

FDM evidence:
- Bristles of the Swarmodroid body printed rigid PLA on the same FDM machine as the cap and base, Dmitriev et al. 2023 (arXiv 2305.13510)

Other print evidence (not FDM):
- Comparison bristles in 'BFlex resin-like material' (process unstated, and reported secondhand through the paper's own reference 51, which I did not read), cited by Dmitriev et al. 2023 (arXiv 2305.13510)

References:
- Swarmodroid & AMPy: Reconfigurable Bristle-Bots and Software Package for Robotic Active Matter Studies (2023), doi:10.1109/access.2025.3640538

Notes. This is the most useful thing the seed produced for the 'TPU and PETG compliant elements' class, and it is a negative result worth recording: a rigid PLA bristle printed on the same machine as the body beat a soft resin bristle for the rotating gait. Overlaps pad_bristle and blk_tapered_rooted_hair_bristle_array and blk_resilin_graded_bristle_socket, all of which assume graded softness; this card is about getting softness from wall thickness instead. The material comparison is hearsay one step removed (the paper's Ref 51, whose abstract I never saw), so it is cited as a report, not as an independent print record, and Ref 51 is deliberately absent from references. bio_scale_mm is a bracket for one bristle of a palm-sized robot, and print_scale_mm one bristle of a printed brush - no numeral in the source was readable.
