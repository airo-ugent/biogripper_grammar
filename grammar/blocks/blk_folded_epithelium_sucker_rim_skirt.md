---
id: blk_folded_epithelium_sucker_rim_skirt
name: Folded epithelium sucker rim skirt
organism: Octopus vulgaris (common octopus), epithelial rim encircling the infundibulum
structure: A loose, deeply folded epithelial ring runs around the outer edge of the
  infundibulum disk, carrying numerous grooves and ridges, and it forms the outermost
  contact line of the sucker. The rim material is much softer and less structured
  than the dome above it, giving the sucker a stiff-to-soft transition from acetabulum
  to contact edge.
function: It supplies the watertight contact line on rough, gritty and wet substrates
  where a flat cup lip leaks, which is what lets an octopus anchor on barnacled rock
  and hold shell or prey for extended periods.
mechanism: The folds are spare length of very soft material that can flatten, spread
  and stretch over asperities so the seal line stays continuous instead of bridging
  them, and the ridge-and-groove texture keeps any remaining leak path long and tortuous.
  Adhesion is then set by the pressure difference across an intact seal, and cavitation
  of the water in tension, not the skirt itself, caps the load; on non-wettable surfaces
  no sub-ambient pressure can be reached at all.
bio_scale_mm:
- 2.0
- 40.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence:
- Soft conformable infundibulum-mimicking skirt cast in Ecoflex 00-30 around a stiffer
  Dragon Skin 00-10 acetabulum from powder-printed moulds, stiffness transition taken
  from the sucker design, Sareh 2017
- Rim-inspired unfoldable microtip pillars holding on moist, hairy and rough skin
  over 100 pull-off cycles at up to 11 N/cm2, meniscus-controlled moulding, Baik 2018
actuation:
- passive
- host_jaw
- vacuum
parameters:
- name: skirt outer diameter
  min: 2
  max: 40
  unit: mm
  note: distal to proximal sucker diameters (Tramacere 2014)
- name: rim fold relief height
  min: null
  max: null
  unit: mm
  note: '''deeply folded loose epithelium'' described, never measured'
- name: printable pleat pitch
  min: 1
  max: 4
  unit: mm
  note: proposed span for a folded printed skirt wall
- name: skirt wall thickness
  min: 0.8
  max: 2.5
  unit: mm
  note: 'proposed: soft lip that flattens over asperities under jaw load'
- name: skirt-to-shell stiffness ratio
  min: null
  max: null
  unit: ratio
  note: infundibulum soft, acetabulum stiffer; Sareh 2017 used a softer silicone skin
    over a stiffer shell
- name: attainable sub-ambient pressure
  min: 0.1
  max: 0.268
  unit: MPa
  note: up to 0.268 MPa below ambient on wettable surfaces; cavitation-limited elsewhere
    (Kier 2002)
references:
- doi: 10.1371/journal.pone.0065074
  arxiv: null
  title: The Morphology and Adhesion Mechanism of Octopus vulgaris Suckers
  year: 2013
  resolved: true
- doi: 10.3762/bjnano.5.66
  arxiv: null
  title: 'Hairy suckers: the surface microstructure and its possible functional significance
    in the Octopus vulgaris sucker'
  year: 2014
  resolved: true
- doi: 10.1093/icb/42.6.1146
  arxiv: null
  title: The Structure and Adhesive Mechanism of Octopus Suckers
  year: 2002
  resolved: true
- doi: 10.1098/rsif.2017.0395
  arxiv: null
  title: 'Anchoring like octopus: biologically inspired soft artificial sucker'
  year: 2017
  resolved: true
- doi: 10.1002/advs.201800100
  arxiv: null
  title: Highly Adaptable and Biocompatible Octopus-Like Adhesive Patches with Meniscus-Controlled
    Unfoldable 3D Microtips for Underwater Surface and Hairy Skin
  year: 2018
  resolved: true
tags:
- adhere
- conform
- grasp
- wipe
confidence: 0.6
status: verified
restricted: false
notes: 'Direct overlap with blk_cephalopod_sucker_rim_seal and a shape analogue in
  blk_clingfish_disc_margin_friction_skirt; what it adds is the compliance route,
  spare length stored as pleats rather than a thick soft pad, plus the wettability
  caveat from Kier 2002 that no rim geometry can produce sub-ambient pressure on a
  non-wettable surface, which matters for oily or soapy cleaning targets. Brick form:
  a pleated TPU skirt printed as one wall with a rigid rim holder, pressed into the
  surface by the host jaw and optionally vented through a central hole for release,
  needing no pump to conform. Print scale is our choice; no source gives a rim width.'
provenance:
  query: octopus sucker infundibulum structure
  seed: b033
  source: openalex
  worker: b033
  batch: 3
---

# Folded epithelium sucker rim skirt

Organism: Octopus vulgaris (common octopus), epithelial rim encircling the infundibulum.

Structure. A loose, deeply folded epithelial ring runs around the outer edge of the infundibulum disk, carrying numerous grooves and ridges, and it forms the outermost contact line of the sucker. The rim material is much softer and less structured than the dome above it, giving the sucker a stiff-to-soft transition from acetabulum to contact edge.

Function. It supplies the watertight contact line on rough, gritty and wet substrates where a flat cup lip leaks, which is what lets an octopus anchor on barnacled rock and hold shell or prey for extended periods.

Mechanism. The folds are spare length of very soft material that can flatten, spread and stretch over asperities so the seal line stays continuous instead of bridging them, and the ridge-and-groove texture keeps any remaining leak path long and tortuous. Adhesion is then set by the pressure difference across an intact seal, and cavitation of the water in tension, not the skirt itself, caps the load; on non-wettable surfaces no sub-ambient pressure can be reached at all.

Scale: organism 2 to 40 mm; proposed brick 20 to 45 mm.

Other print evidence (not FDM):
- Soft conformable infundibulum-mimicking skirt cast in Ecoflex 00-30 around a stiffer Dragon Skin 00-10 acetabulum from powder-printed moulds, stiffness transition taken from the sucker design, Sareh 2017
- Rim-inspired unfoldable microtip pillars holding on moist, hairy and rough skin over 100 pull-off cycles at up to 11 N/cm2, meniscus-controlled moulding, Baik 2018

References:
- The Morphology and Adhesion Mechanism of Octopus vulgaris Suckers (2013), doi:10.1371/journal.pone.0065074
- Hairy suckers: the surface microstructure and its possible functional significance in the Octopus vulgaris sucker (2014), doi:10.3762/bjnano.5.66
- The Structure and Adhesive Mechanism of Octopus Suckers (2002), doi:10.1093/icb/42.6.1146
- Anchoring like octopus: biologically inspired soft artificial sucker (2017), doi:10.1098/rsif.2017.0395
- Highly Adaptable and Biocompatible Octopus-Like Adhesive Patches with Meniscus-Controlled Unfoldable 3D Microtips for Underwater Surface and Hairy Skin (2018), doi:10.1002/advs.201800100

Notes. Direct overlap with blk_cephalopod_sucker_rim_seal and a shape analogue in blk_clingfish_disc_margin_friction_skirt; what it adds is the compliance route, spare length stored as pleats rather than a thick soft pad, plus the wettability caveat from Kier 2002 that no rim geometry can produce sub-ambient pressure on a non-wettable surface, which matters for oily or soapy cleaning targets. Brick form: a pleated TPU skirt printed as one wall with a rigid rim holder, pressed into the surface by the host jaw and optionally vented through a central hole for release, needing no pump to conform. Print scale is our choice; no source gives a rim width.
