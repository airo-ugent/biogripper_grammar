---
id: blk_two_layer_dermis_stiffness_segregation
name: Two-layer dermis stiffness segregation
organism: Cucumaria frondosa (frondose sea cucumber)
structure: Two dermal layers, inner and outer, whose cells sit in the same fibril
  matrix but release different protein factors into it.
function: Gives the animal two independent handles on wall stiffness, one raising
  it and the other lowering it, and lets stiffness be tuned locally along the body.
mechanism: In vitro stiffness follows the extracellular Ca2+ level because Ca2+ gates
  secretion of the factors rather than acting on the matrix itself. A stiffening factor
  from the inner layer works without Ca2+ while a plasticizing factor from the outer
  layer works at normal Ca2+, so the two layers drive the same matrix to opposite
  states.
bio_scale_mm:
- 2.0
- 40.0
print_scale_mm:
- 40.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- other
parameters:
- name: inner_layer_share_pct
  min: 30
  max: 70
  unit: '%'
  note: proposed thickness split, the source gives no layer thickness
- name: layer_thickness_ratio
  min: 0.3
  max: 3.0
  unit: ratio
  note: proposed, tests whether a thicker engaging layer dominates
- name: layer_stagger_mm
  min: 0
  max: 10
  note: proposed offset between the two layers' keys so one bears first
- name: layer_key_pitch_mm
  min: 3
  max: 15
  note: proposed, shared with the fibril-sliding brick so one template spans both
- name: selective_engagement
  note: the two layers need separate tendon lines or separate slip thresholds; biological
    control is secretory and has no printable value
references:
- doi: 10.1242/jeb.202.17.2291
  arxiv: null
  title: Cell-derived stiffening and plasticizing factors in sea cucumber (Cucumaria
    frondosa) dermis
  year: 1999
  resolved: true
tags:
- stiffen
- conform
- grasp
- wrap
confidence: 0.3
status: verified
restricted: false
notes: 'Borrows the layout, not the chemistry: two independently addressable stiffness
  layers in one wall, one engaging under tension and one staying compliant, so a brick
  can be rigid where it bears and soft where it conforms. The underlying mechanism
  is cell secretion gated by Ca2+ and is not reproducible in a print, hence the low
  confidence. Weakest alone, strongest as a layer assignment on top of the fibril-sliding
  or jamming brick, so overlaps jamming_string. bio_scale_mm inferred, no dimensions
  in the abstract, no print evidence.'
provenance:
  query: sea cucumber dermis stiffness change
  seed: s041
  source: crossref
  worker: s041
  batch: 1
---

# Two-layer dermis stiffness segregation

Organism: Cucumaria frondosa (frondose sea cucumber).

Structure. Two dermal layers, inner and outer, whose cells sit in the same fibril matrix but release different protein factors into it.

Function. Gives the animal two independent handles on wall stiffness, one raising it and the other lowering it, and lets stiffness be tuned locally along the body.

Mechanism. In vitro stiffness follows the extracellular Ca2+ level because Ca2+ gates secretion of the factors rather than acting on the matrix itself. A stiffening factor from the inner layer works without Ca2+ while a plasticizing factor from the outer layer works at normal Ca2+, so the two layers drive the same matrix to opposite states.

Scale: organism 2 to 40 mm; proposed brick 40 to 110 mm.

References:
- Cell-derived stiffening and plasticizing factors in sea cucumber (Cucumaria frondosa) dermis (1999), doi:10.1242/jeb.202.17.2291

Notes. Borrows the layout, not the chemistry: two independently addressable stiffness layers in one wall, one engaging under tension and one staying compliant, so a brick can be rigid where it bears and soft where it conforms. The underlying mechanism is cell secretion gated by Ca2+ and is not reproducible in a print, hence the low confidence. Weakest alone, strongest as a layer assignment on top of the fibril-sliding or jamming brick, so overlaps jamming_string. bio_scale_mm inferred, no dimensions in the abstract, no print evidence.
