---
id: blk_nodus_jointed_spar_and_membrane_face
name: Nodus-jointed spar and membrane face
organism: Odonata fore- and hindwing (dragonfly wing membrane stretched between longitudinal
  veins and crossveins, flexed at nodus joints)
structure: A thin membrane panel stiffened by a network of tubular spars (the longitudinal
  veins) joined by crossveins, with a few localised soft nodes where the spars articulate.
  The panel keeps its area; bending and twist are concentrated at the nodes.
function: It gives a large, very light surface that holds shape under load yet deforms
  in a controlled, repeatable way, which is what the sources credit for dragonfly
  manoeuvrability and gliding performance.
mechanism: In-plane stiffness and shape come from the spar geometry, while out-of-plane
  twist is released at the soft joints, so the panel conforms locally to a curved
  surface without gross bending or stretching. Zhang showed the flexibility of the
  whole structure is governed by the vein layout and by the nodus condition (open,
  closed with limiter, rigid), i.e. panel compliance is programmed by where the soft
  nodes sit.
bio_scale_mm:
- 25.0
- 100.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Dragonfly-inspired nodus-structured wing models (three vein layouts) fabricated
  for wind-tunnel deformation visualisation, process unstated in the abstract - Zhang
  2018
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: face plate length
  min: 40
  max: 110
  unit: mm
  note: proposed fingertip face
- name: skin thickness
  min: 0.8
  max: 2.4
  unit: mm
  note: proposed one-to-three-wall membrane
- name: spar height
  min: 2
  max: 6
  unit: mm
  note: proposed vein analogue, PETG or PLA
- name: spar spacing
  min: 4
  max: 14
  unit: mm
  note: proposed
- name: node spacing along spar
  min: 10
  max: 30
  unit: mm
  note: proposed; sets the twist wavelength
- name: node soft length
  min: 1.5
  max: 6.0
  unit: mm
  note: proposed TPU segment in an otherwise hard spar
- name: panel twist under edge load
  min: null
  max: null
  unit: deg
  note: Zhang reports deformation qualitatively from high-speed images, no twist numbers
references:
- doi: 10.1038/s41598-018-24237-x
  arxiv: null
  title: Deformation behavior of dragonfly-inspired nodus structured wing in gliding
    flight through experimental visualization approach
  year: 2018
  resolved: true
- doi: 10.1002/jmor.10992
  arxiv: null
  title: Resilin in dragonfly and damselfly wings and its implications for wing flexibility
  year: 2011
  resolved: true
tags:
- conform
- wipe
- clean
- reach
confidence: 0.55
status: parked
restricted: false
notes: 'This is the softest card: the anatomy of the vein network is general odonate
  knowledge and the two abstracts only support ''vein structure and nodus state govern
  panel flexibility'', so the cleaning benefit (a thin face that conforms to a concave
  surface while resisting in-plane stretch, carrying cloth or a scraper edge) is my
  inference, not the sources''. Overlap: blk_fin_ray (segmented spars with membrane)
  is the closest brick and this adds articulated nodes between spars; blk_knitted_origami_stiff_panel_soft_crease
  reaches the same stiff-panel-soft-crease abstraction by knitting, and pad_plain''s
  blk_auxetic_rib_conforming_contact_liner already covers conforming faces - the difference
  here is that the panel itself is the structure, printable as a thin skin plus a
  spar lattice with TPU nodes in one setup. Confidence 0.55 because a 1 mm bridged
  skin plus soft nodes is at the edge of what the H2D holds reliably.'
provenance:
  query: dragonfly wing nodus flexibility
  seed: b013
  source: crossref
  worker: b013
  batch: 3
---

# Nodus-jointed spar and membrane face

Organism: Odonata fore- and hindwing (dragonfly wing membrane stretched between longitudinal veins and crossveins, flexed at nodus joints).

Structure. A thin membrane panel stiffened by a network of tubular spars (the longitudinal veins) joined by crossveins, with a few localised soft nodes where the spars articulate. The panel keeps its area; bending and twist are concentrated at the nodes.

Function. It gives a large, very light surface that holds shape under load yet deforms in a controlled, repeatable way, which is what the sources credit for dragonfly manoeuvrability and gliding performance.

Mechanism. In-plane stiffness and shape come from the spar geometry, while out-of-plane twist is released at the soft joints, so the panel conforms locally to a curved surface without gross bending or stretching. Zhang showed the flexibility of the whole structure is governed by the vein layout and by the nodus condition (open, closed with limiter, rigid), i.e. panel compliance is programmed by where the soft nodes sit.

Scale: organism 25 to 100 mm; proposed brick 40 to 120 mm.

Other print evidence (not FDM):
- Dragonfly-inspired nodus-structured wing models (three vein layouts) fabricated for wind-tunnel deformation visualisation, process unstated in the abstract - Zhang 2018

References:
- Deformation behavior of dragonfly-inspired nodus structured wing in gliding flight through experimental visualization approach (2018), doi:10.1038/s41598-018-24237-x
- Resilin in dragonfly and damselfly wings and its implications for wing flexibility (2011), doi:10.1002/jmor.10992

Notes. This is the softest card: the anatomy of the vein network is general odonate knowledge and the two abstracts only support 'vein structure and nodus state govern panel flexibility', so the cleaning benefit (a thin face that conforms to a concave surface while resisting in-plane stretch, carrying cloth or a scraper edge) is my inference, not the sources'. Overlap: blk_fin_ray (segmented spars with membrane) is the closest brick and this adds articulated nodes between spars; blk_knitted_origami_stiff_panel_soft_crease reaches the same stiff-panel-soft-crease abstraction by knitting, and pad_plain's blk_auxetic_rib_conforming_contact_liner already covers conforming faces - the difference here is that the panel itself is the structure, printable as a thin skin plus a spar lattice with TPU nodes in one setup. Confidence 0.55 because a 1 mm bridged skin plus soft nodes is at the edge of what the H2D holds reliably.
