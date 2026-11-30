---
id: blk_peel_front_release_of_toe_pad
name: Peel-front release of toe pad
organism: Gekko gecko (tokay gecko), Gekkonidae
structure: A gecko toe is a stack of roughly twenty lamellae, each carrying setal
  arrays, and the animal releases it by hyperextending the toe so the pad lifts from
  its distal edge as one peeling front, like the end of a pressure-sensitive tape.
function: Detaches millions of setae in about 15 ms with almost no pull-off force,
  which is what lets a gecko run faster than 1 m/s on ceilings and re-attach on the
  next step.
mechanism: 'Peel mechanics: holding the contact near a zero peel angle during the
  grip maximises adhesion, while lifting the trailing edge to a peel angle at or beyond
  90 deg minimises release force, and the toe-grip versus toe-release actuation switches
  between the two. Each spatula is a strip only about 200 nm wide carrying roughly
  10 nN, so detachment is a crack running along the pad rather than a uniform pull-off.
  Peel strength moves by about an order of magnitude with peel angle, which is why
  a joint-driven peel beats a normal pull.'
bio_scale_mm:
- 2.0
- 14.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Tilted PDMS microflap surfaces showing stick-slip peeling and adhesion hysteresis
  that grew with flap density from 0 to 100 per cent, forming process unstated in
  abstract, Das et al. 2013
actuation:
- tendon
- servo
- host_jaw
- passive
parameters:
- name: peel angle during grip
  min: 0
  max: 30
  unit: deg
  note: gripping drives the spatular strip toward 0 deg; detachment observed at 30
    deg shaft angle
- name: peel angle during release
  min: 60
  max: 120
  unit: deg
  note: releasing actuation pushes the peel angle to or past 90 deg (Tian model in
    Zhou et al. 2013)
- name: lamellae per toe
  min: 15
  max: 25
  unit: count
  note: about twenty rows reported; print as 5-10 discrete pad strips on one fingertip
- name: setal arrays per lamella
  min: 10
  max: 25
  unit: count
  note: about twenty reported; template knob is strips per printed pad segment
- name: peel-front length on printed pad
  min: 8.0
  max: 30.0
  unit: mm
  note: width of the edge the crack runs across; equals the pad width if the strip
    is mounted on one proximal edge only
- name: release time
  min: 15
  max: 100
  unit: ms
  note: whole-foot detachment in about 15 ms and step intervals of tens of ms, i.e.
    the peel tendon must be able to move this fast
- name: pad skin thickness
  min: 1.0
  max: 4.0
  unit: mm
  note: thin enough to bend to a 90 deg peel without a hinge; Kendall peeling assumes
    a strip whose elastic term is small
- name: detach-to-grip force ratio
  min: null
  max: null
  unit: ratio
  note: sources report the change qualitatively as more than three orders of magnitude
    between gripping and releasing
references:
- doi: 10.1093/icb/42.6.1081
  arxiv: null
  title: Mechanisms of Adhesion in Geckos
  year: 2002
  resolved: true
- doi: 10.1007/s40544-013-0011-5
  arxiv: null
  title: Recent advances in gecko adhesion and friction mechanisms and development
    of gecko-inspired dry adhesive surfaces
  year: 2013
  resolved: true
- doi: 10.1021/la403420f
  arxiv: null
  title: JKR Theory for the Stick–Slip Peeling and Adhesion Hysteresis of Gecko Mimetic
    Patterned Surfaces with a Smooth Glass Surface
  year: 2013
  resolved: true
- doi: 10.12794/metadc407812
  arxiv: null
  title: Dynamic Adhesion and Self-cleaning Mechanisms of Gecko Setae and Spatulae
  year: 2013
  resolved: true
tags:
- adhere
- conform
- wipe
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'Overlaps blk_gecko_toe_pad_self_peeling_release, blk_branched_setae_double_peel_release
  and blk_tendon_loaded_adhesive_tiles_with_peel_release. This is the joint-level
  half of gecko adhesion, so it is the part FDM can reproduce best without any nanoscale
  claim: a TPU pad strip printed with a raised lip at one end, bonded along its proximal
  edge only, and curled off by the existing finger tendon. Highest confidence of the
  seed for that reason; print_scale_mm set by the span of a fingertip phalanx on our
  finger geometry so the peel front runs the full pad width.'
provenance:
  query: gecko setae directional adhesion mechanics
  seed: g017
  source: openalex
  worker: g017
  batch: 3
---

# Peel-front release of toe pad

Organism: Gekko gecko (tokay gecko), Gekkonidae.

Structure. A gecko toe is a stack of roughly twenty lamellae, each carrying setal arrays, and the animal releases it by hyperextending the toe so the pad lifts from its distal edge as one peeling front, like the end of a pressure-sensitive tape.

Function. Detaches millions of setae in about 15 ms with almost no pull-off force, which is what lets a gecko run faster than 1 m/s on ceilings and re-attach on the next step.

Mechanism. Peel mechanics: holding the contact near a zero peel angle during the grip maximises adhesion, while lifting the trailing edge to a peel angle at or beyond 90 deg minimises release force, and the toe-grip versus toe-release actuation switches between the two. Each spatula is a strip only about 200 nm wide carrying roughly 10 nN, so detachment is a crack running along the pad rather than a uniform pull-off. Peel strength moves by about an order of magnitude with peel angle, which is why a joint-driven peel beats a normal pull.

Scale: organism 2 to 14 mm; proposed brick 30 to 90 mm.

Other print evidence (not FDM):
- Tilted PDMS microflap surfaces showing stick-slip peeling and adhesion hysteresis that grew with flap density from 0 to 100 per cent, forming process unstated in abstract, Das et al. 2013

References:
- Mechanisms of Adhesion in Geckos (2002), doi:10.1093/icb/42.6.1081
- Recent advances in gecko adhesion and friction mechanisms and development of gecko-inspired dry adhesive surfaces (2013), doi:10.1007/s40544-013-0011-5
- JKR Theory for the Stick–Slip Peeling and Adhesion Hysteresis of Gecko Mimetic Patterned Surfaces with a Smooth Glass Surface (2013), doi:10.1021/la403420f
- Dynamic Adhesion and Self-cleaning Mechanisms of Gecko Setae and Spatulae (2013), doi:10.12794/metadc407812

Notes. Overlaps blk_gecko_toe_pad_self_peeling_release, blk_branched_setae_double_peel_release and blk_tendon_loaded_adhesive_tiles_with_peel_release. This is the joint-level half of gecko adhesion, so it is the part FDM can reproduce best without any nanoscale claim: a TPU pad strip printed with a raised lip at one end, bonded along its proximal edge only, and curled off by the existing finger tendon. Highest confidence of the seed for that reason; print_scale_mm set by the span of a fingertip phalanx on our finger geometry so the peel front runs the full pad width.
