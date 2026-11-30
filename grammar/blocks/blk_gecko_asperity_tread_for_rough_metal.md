---
id: blk_gecko_asperity_tread_for_rough_metal
name: Gecko asperity tread for rough metal
organism: Gekko spp. (gecko), setae and spatulae as load-bearing surface asperities
structure: A continuous face of small, closely spaced compliant protrusions raised
  above a carrying shell, printed at FDM resolution rather than at the gecko's 5 um
  shaft and 200 nm spatula scale, with relief channels between the arrays. In the
  source the face is a tread pattern simulated and traction-tested on rough metal.
function: It gives traction and grip on surfaces a smooth pad cannot wet, notably
  rough metal, and in the source it was aimed at crawler and gripper contacts in low-gravity
  environments such as space stations, where normal preload is scarce.
mechanism: Splitting the contact into many asperities means a small preload presses
  many tips into the valleys of a rough surface, so real contact area rises faster
  than apparent area. Under shear the tips bend and catch on asperity edges, giving
  higher traction than a single flat knob. The relief between protrusions sheds debris,
  which is why the gecko array is self-cleaning and a printed tread keeps working
  after fouling.
bio_scale_mm:
- 2.0
- 20.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Resin-based 3D-printed gecko-inspired tread patterns, compared by finite-element
  simulation and experimental traction testing on rough metal surfaces - De 2025
actuation:
- passive
- host_jaw
parameters:
- name: pitch_mm
  min: 1
  max: 8
  unit: mm
  note: printable asperity spacing; matches the pad_tread 1.2-8 mm band
- name: relief_mm
  min: 0.4
  max: 3
  unit: mm
  note: protrusion height above its root, extending the 0.4-1.6 mm pad_tread relief
    at the coarse end
- name: contact_fraction
  min: 0.3
  max: 0.9
  unit: fraction
  note: share of face area that touches at working preload; the tuning knob the source's
    FEM study varies
- name: pattern
  min: null
  max: null
  unit: none
  note: knurl, hex channel, ridge or discrete post; the source says only tread patterns
- name: direction_deg
  min: 0
  max: 90
  unit: deg
  note: anisometry of the tread relative to travel, so shear-engage behaviour can
    be aimed along the wiping stroke
- name: material_shore_A
  min: null
  max: null
  unit: Shore A
  note: TPU 95A is the practical filament; the gecko shaft is 1.3-2.5 GPa beta-keratin
    and relies on slenderness, not softness
references:
- doi: 10.1115/ssdm2025-152355
  arxiv: null
  title: 'Gecko-Inspired Surface Microstructures: Friction Control and Adaptive Design
    for Space Environments'
  year: 2025
  resolved: true
- doi: 10.1007/s40544-013-0011-5
  arxiv: null
  title: Recent advances in gecko adhesion and friction mechanisms and development
    of gecko-inspired dry adhesive surfaces
  year: 2013
  resolved: true
tags:
- conform
- grasp
- wipe
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'No measured values are available to report: the De 2025 record is abstract-only
  (no text_file supplied) and its abstract states only that FEM simulation and experimental
  testing on rough metal surfaces validated the designs and showed superior traction,
  flexibility and durability for cost-effective resin-based 3D-printed tread patterns
  in low-gravity use, with no force, pressure or friction coefficient given. Zhou
  2013 (full text read) supplies the biology: apparent-versus-real contact scaling,
  self-cleaning of setal arrays, minimum adhesion at about 200 nm roughness, friction
  anisotropy with shear direction, and frictional-adhesion coupling where lateral
  sliding is needed to develop the strong adhesion. The print is photopolymer resin,
  so it belongs in other_print_evidence; there is no FDM claim anywhere in this card''s
  sources, and the seed''s only FDM statement is the review-level one recorded on
  card 1. print_scale_mm 20-60 mm is a jaw-insert face sized to a fingertip pad. Overlap:
  this card largely restates pad_tread, which already holds blk_knurled_tpu_friction_insert_face
  (FFF knurled inserts in a PLA jaw), blk_printed_soft_friction_jaw_insert, blk_layer_ridge_directional_friction_face,
  blk_honeycomb_pad_face_true_contact_friction and blk_tree_frog_hexagon_channel_fdm_tread,
  and it touches pad_microspine for the interlocking component. Its only new content
  is one printed reference outside the library, a resin-printed gecko tread validated
  on rough metal, plus the explicit low-preload rationale; mark it low novelty and
  prefer folding that reference into pad_tread rather than drawing a new brick. Doubt:
  at printed asperity scale nothing here is van der Waals adhesion, so it is a friction
  tread wearing gecko clothing, and calling it adhesion would overstate the evidence.'
provenance:
  query: 3D printed gecko-inspired adhesive
  seed: g006
  source: openalex
  worker: g006
  batch: 4
---

# Gecko asperity tread for rough metal

Organism: Gekko spp. (gecko), setae and spatulae as load-bearing surface asperities.

Structure. A continuous face of small, closely spaced compliant protrusions raised above a carrying shell, printed at FDM resolution rather than at the gecko's 5 um shaft and 200 nm spatula scale, with relief channels between the arrays. In the source the face is a tread pattern simulated and traction-tested on rough metal.

Function. It gives traction and grip on surfaces a smooth pad cannot wet, notably rough metal, and in the source it was aimed at crawler and gripper contacts in low-gravity environments such as space stations, where normal preload is scarce.

Mechanism. Splitting the contact into many asperities means a small preload presses many tips into the valleys of a rough surface, so real contact area rises faster than apparent area. Under shear the tips bend and catch on asperity edges, giving higher traction than a single flat knob. The relief between protrusions sheds debris, which is why the gecko array is self-cleaning and a printed tread keeps working after fouling.

Scale: organism 2 to 20 mm; proposed brick 20 to 60 mm.

Other print evidence (not FDM):
- Resin-based 3D-printed gecko-inspired tread patterns, compared by finite-element simulation and experimental traction testing on rough metal surfaces - De 2025

References:
- Gecko-Inspired Surface Microstructures: Friction Control and Adaptive Design for Space Environments (2025), doi:10.1115/ssdm2025-152355
- Recent advances in gecko adhesion and friction mechanisms and development of gecko-inspired dry adhesive surfaces (2013), doi:10.1007/s40544-013-0011-5

Notes. No measured values are available to report: the De 2025 record is abstract-only (no text_file supplied) and its abstract states only that FEM simulation and experimental testing on rough metal surfaces validated the designs and showed superior traction, flexibility and durability for cost-effective resin-based 3D-printed tread patterns in low-gravity use, with no force, pressure or friction coefficient given. Zhou 2013 (full text read) supplies the biology: apparent-versus-real contact scaling, self-cleaning of setal arrays, minimum adhesion at about 200 nm roughness, friction anisotropy with shear direction, and frictional-adhesion coupling where lateral sliding is needed to develop the strong adhesion. The print is photopolymer resin, so it belongs in other_print_evidence; there is no FDM claim anywhere in this card's sources, and the seed's only FDM statement is the review-level one recorded on card 1. print_scale_mm 20-60 mm is a jaw-insert face sized to a fingertip pad. Overlap: this card largely restates pad_tread, which already holds blk_knurled_tpu_friction_insert_face (FFF knurled inserts in a PLA jaw), blk_printed_soft_friction_jaw_insert, blk_layer_ridge_directional_friction_face, blk_honeycomb_pad_face_true_contact_friction and blk_tree_frog_hexagon_channel_fdm_tread, and it touches pad_microspine for the interlocking component. Its only new content is one printed reference outside the library, a resin-printed gecko tread validated on rough metal, plus the explicit low-preload rationale; mark it low novelty and prefer folding that reference into pad_tread rather than drawing a new brick. Doubt: at printed asperity scale nothing here is van der Waals adhesion, so it is a friction tread wearing gecko clothing, and calling it adhesion would overstate the evidence.
