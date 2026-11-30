---
id: blk_closed_nodus_flex_limiter_hinge_stop
name: Closed nodus flex-limiter hinge stop
organism: Anisoptera (dragonfly) wing nodus, replicated as micro-air-vehicle wing
  models with an added flex-limiter
structure: 'Two nodus layouts compared on the same vein network: an open nodus where
  the spars meet only through the soft joint, and a closed nodus where a rigid bridging
  element (the flex-limiter) spans the joint and shares load with the veins. A third,
  fully rigid vein model has no compliant element at all.'
function: In the wing the nodus sets how much the leading edge bends during gliding
  while the veins keep their alignment; for a brick the same layout gives a joint
  that yields easily and then keeps carrying load once the limiter engages.
mechanism: 'Zhang''s wind-tunnel visualisation found the nodus dominates wing flexibility,
  and that the closed nodus with a flex-limiter lets the vein structure stay flexible
  without losing the strength and rigidity of the joint. The compliance and the load
  path are separated: the soft web provides deflection, the hard limiter provides
  the post-yield stiffness and a travel limit.'
bio_scale_mm:
- 0.3
- 2.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Open-nodus, closed-nodus-with-flex-limiter and rigid vein wing models fabricated
  and tested in a wind tunnel with high-speed visualisation, process unstated in the
  abstract - Zhang 2018
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: nodus type
  min: null
  max: null
  unit: state
  note: open / closed with flex-limiter / rigid - the three arms Zhang 2018 compared
- name: limiter engagement gap
  min: 0.3
  max: 2.0
  unit: mm
  note: proposed free travel before the hard stop carries load
- name: limiter bridge width
  min: 3
  max: 12
  unit: mm
  note: proposed, print-in-place PETG or PLA bridge across a TPU web
- name: hinge web thickness
  min: 1.0
  max: 4.0
  unit: mm
  note: proposed
- name: joint depth (spar height)
  min: 5
  max: 15
  unit: mm
  note: proposed
- name: spar spacing across the face
  min: 3
  max: 12
  unit: mm
  note: proposed; vein analogue
- name: deflection limit
  min: 10
  max: 45
  unit: deg
  note: proposed; set by the gap and the bridge geometry
- name: limiter pre-load interference
  min: 0.0
  max: 0.4
  unit: mm
  note: proposed negative gap for a stop that stiffens instead of clacking
references:
- doi: 10.1038/s41598-018-24237-x
  arxiv: null
  title: Deformation behavior of dragonfly-inspired nodus structured wing in gliding
    flight through experimental visualization approach
  year: 2018
  resolved: true
tags:
- conform
- stiffen
- scrape
- wipe
confidence: 0.75
status: verified
restricted: false
notes: 'New element relative to the library: blk_corner_fillet_compliant_flexure_hinge,
  blk_densely_spaced_multi_notch_flexure_hinge and blk_hinge_type_choice_in_a_compliant_finger
  give hinge compliance but no hard post-yield load path; blk_compliant_bead_jamming_hinge
  and the jamming_string brick reach a stiffness rise by a different route (granular
  jamming) and need actuation to do it, while this stop is purely geometric. Useful
  where a scraping or wiping joint must not over-bend under a reaction load, and where
  the hinge must still push. Doubt: the evidence is an aeroelastic gliding demo at
  MAV scale, qualitative in the abstract, so the post-yield stiffness claim needs
  a bench coupon. bio_scale_mm inferred, not reported; print_scale_mm chosen so the
  joint plus its stop fits a cobot finger link.'
provenance:
  query: dragonfly wing nodus flexibility
  seed: b013
  source: crossref
  worker: b013
  batch: 3
---

# Closed nodus flex-limiter hinge stop

Organism: Anisoptera (dragonfly) wing nodus, replicated as micro-air-vehicle wing models with an added flex-limiter.

Structure. Two nodus layouts compared on the same vein network: an open nodus where the spars meet only through the soft joint, and a closed nodus where a rigid bridging element (the flex-limiter) spans the joint and shares load with the veins. A third, fully rigid vein model has no compliant element at all.

Function. In the wing the nodus sets how much the leading edge bends during gliding while the veins keep their alignment; for a brick the same layout gives a joint that yields easily and then keeps carrying load once the limiter engages.

Mechanism. Zhang's wind-tunnel visualisation found the nodus dominates wing flexibility, and that the closed nodus with a flex-limiter lets the vein structure stay flexible without losing the strength and rigidity of the joint. The compliance and the load path are separated: the soft web provides deflection, the hard limiter provides the post-yield stiffness and a travel limit.

Scale: organism 0.3 to 2 mm; proposed brick 15 to 60 mm.

Other print evidence (not FDM):
- Open-nodus, closed-nodus-with-flex-limiter and rigid vein wing models fabricated and tested in a wind tunnel with high-speed visualisation, process unstated in the abstract - Zhang 2018

References:
- Deformation behavior of dragonfly-inspired nodus structured wing in gliding flight through experimental visualization approach (2018), doi:10.1038/s41598-018-24237-x

Notes. New element relative to the library: blk_corner_fillet_compliant_flexure_hinge, blk_densely_spaced_multi_notch_flexure_hinge and blk_hinge_type_choice_in_a_compliant_finger give hinge compliance but no hard post-yield load path; blk_compliant_bead_jamming_hinge and the jamming_string brick reach a stiffness rise by a different route (granular jamming) and need actuation to do it, while this stop is purely geometric. Useful where a scraping or wiping joint must not over-bend under a reaction load, and where the hinge must still push. Doubt: the evidence is an aeroelastic gliding demo at MAV scale, qualitative in the abstract, so the post-yield stiffness claim needs a bench coupon. bio_scale_mm inferred, not reported; print_scale_mm chosen so the joint plus its stop fits a cobot finger link.
