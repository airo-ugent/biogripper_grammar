---
id: blk_circular_rib_base_fan_out_ring
name: Circular rib-base fan-out ring
organism: Dermaptera (earwig hindwing anal fan)
structure: 'A circle-shaped rib base at the middle of the anal fan: only the long
  ribs root in it, their roots spread along a circular arch, and every joint on it
  is a flat-foldable degree-four vertex instead of one shared pivot.'
function: Spreads the ribs uniformly on deployment and keeps the fan base thin and
  light, so the wing neither concentrates mass and volume in one pivot nor loses the
  even facet spacing flight needs. It is also the element that receives the opening
  motion started at the mid-wing (with the cerci) and hands it to the radial veins.
mechanism: 'Because the rotational axes of the long ribs stay parallel to the wing
  plane, deployment is an in-plane fan-out with no knuckle bulk, and decentralising
  the joints lets one input rotation split into several simultaneous crease rotations.
  Binder 2025 model a fan section of exactly this geometry and show bistable switching
  driven by a single elastic tendon, so one line opens and closes the whole stack.
  As a brick: a printed ring with several offset compliant knuckles around its rim,
  one tendon routed through it, a folded skin clipped between the knuckles.'
bio_scale_mm:
- 1.5
- 6.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Earwig fan frame with hinges placed along the ring fold to avoid interference, three-dimensional
  printed (process not stated), Saito 2020
actuation:
- tendon
- passive
- pneumatic
parameters:
- name: rib_base_arch_spread
  min: 180
  max: 360
  unit: deg
  note: roots lie on a circular arch; Saito's software extends the pattern around
    the base into symmetrical and fully circular models
- name: joint_valence
  min: 4
  max: 4
  unit: creases per vertex
  note: flat-foldable degree-four vertex at each rib joint (Saito 2020)
- name: long_to_short_rib_ratio
  min: 1
  max: 1
  unit: count
  note: long and short ribs alternate; only long ribs connect to the rib base
- name: swivel_axis_tilt
  min: 0
  max: 0
  unit: deg to wing plane
  note: rib rotational axes parallel to the plane - the reason the base stays thin
- name: actuating_tendon_count
  min: 1
  max: 1
  unit: count
  note: a single tendon is enough to show the bistable transition for a whole fan
    section (Binder 2025)
- name: proximal_to_distal_rib_length
  min: null
  max: null
  unit: '-'
  note: Binder 2025's two length inputs per fan unit; no ratio published in the text
    read
references:
- doi: 10.1073/pnas.2005769117
  arxiv: null
  title: 'Earwig fan designing: Biomimetic and evolutionary biology applications'
  year: 2020
  resolved: true
- doi: 10.3390/biomimetics11010009
  arxiv: null
  title: 'Quantifying Nature’s Bistability: Simulation of Earwig Fan Folding'
  year: 2025
  resolved: true
tags:
- wrap
- conform
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'Same fan as the first card, but this is the drive element rather than the
  crease geometry, and the piece to prototype first: one tendon pull becomes uniform
  fanning of a whole skin. Overlap: pairs with the existing route brick (tendon routing)
  and, as a multi-joint ring at the finger root, with the palm hub and the dxl_wrist;
  it differs from every current brick in being a distributed joint set whose axes
  lie in the panel plane. print_scale_mm 20-60 mm ring sized to mount at a finger
  root or wrist where a folded skin clips on; no source gives a printed ring size.
  bio_scale_mm estimated (rib base of a 12-20 mm earwig) - the texts read give geometry
  and ratios only. Doubt: the fan-fold geometry that the ring drives is still the
  thick-panel problem flagged in card 1.'
provenance:
  query: earwig wing folding
  seed: s198
  source: openalex
  worker: s198
  batch: 1
---

# Circular rib-base fan-out ring

Organism: Dermaptera (earwig hindwing anal fan).

Structure. A circle-shaped rib base at the middle of the anal fan: only the long ribs root in it, their roots spread along a circular arch, and every joint on it is a flat-foldable degree-four vertex instead of one shared pivot.

Function. Spreads the ribs uniformly on deployment and keeps the fan base thin and light, so the wing neither concentrates mass and volume in one pivot nor loses the even facet spacing flight needs. It is also the element that receives the opening motion started at the mid-wing (with the cerci) and hands it to the radial veins.

Mechanism. Because the rotational axes of the long ribs stay parallel to the wing plane, deployment is an in-plane fan-out with no knuckle bulk, and decentralising the joints lets one input rotation split into several simultaneous crease rotations. Binder 2025 model a fan section of exactly this geometry and show bistable switching driven by a single elastic tendon, so one line opens and closes the whole stack. As a brick: a printed ring with several offset compliant knuckles around its rim, one tendon routed through it, a folded skin clipped between the knuckles.

Scale: organism 1.5 to 6 mm; proposed brick 20 to 60 mm.

Other print evidence (not FDM):
- Earwig fan frame with hinges placed along the ring fold to avoid interference, three-dimensional printed (process not stated), Saito 2020

References:
- Earwig fan designing: Biomimetic and evolutionary biology applications (2020), doi:10.1073/pnas.2005769117
- Quantifying Nature’s Bistability: Simulation of Earwig Fan Folding (2025), doi:10.3390/biomimetics11010009

Notes. Same fan as the first card, but this is the drive element rather than the crease geometry, and the piece to prototype first: one tendon pull becomes uniform fanning of a whole skin. Overlap: pairs with the existing route brick (tendon routing) and, as a multi-joint ring at the finger root, with the palm hub and the dxl_wrist; it differs from every current brick in being a distributed joint set whose axes lie in the panel plane. print_scale_mm 20-60 mm ring sized to mount at a finger root or wrist where a folded skin clips on; no source gives a printed ring size. bio_scale_mm estimated (rib base of a 12-20 mm earwig) - the texts read give geometry and ratios only. Doubt: the fan-fold geometry that the ring drives is still the thick-panel problem flagged in card 1.
