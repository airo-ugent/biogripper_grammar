---
id: blk_dog_pad_honeycomb_with_papillae_cones
name: Dog pad honeycomb with papillae cones
organism: Canis lupus familiaris (German shepherd dog)
structure: Beneath the ground surface of the digitigrade pad is a thick layer of stratified
  epithelium organised as a honeycomb-like network, and each cell of that network
  has a conical dermal papilla embedded in it, projecting up from the dermis below.
  The layer is the outer structural skin of the pad and rides over the softer dermis,
  as seen in SEM and histology.
function: It attenuates the ground impact over a range of impact velocities while
  keeping the mechanical stress that reaches the soft dermal papillae and dermis low,
  which is part of why digitigrades move quickly and quietly on bare bone-and-skin
  contact.
mechanism: Load put on top of the honeycomb is shared by the walls of neighbouring
  cells and shed sideways, so the cones inside the cells are partly bypassed, which
  the source calls an off-loading mechanism. The cushioning becomes more pronounced
  as impact velocity rises, so the layer is inherently rate-sensitive without any
  active control. Dynamic finite-element models of this structured epidermis layer
  alone reproduced the attenuation across the tested velocity range.
bio_scale_mm:
- 20.0
- 45.0
print_scale_mm:
- 15.0
- 35.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: structured layer thickness (printed)
  min: 2
  max: 6
  unit: mm
  note: printed proposal; the abstract gives no thickness
- name: honeycomb cell pitch (printed)
  min: 2.5
  max: 8
  unit: mm
  note: 'FDM floor: with the 0.8 mm minimum wall of grammar/bricks/pad_plain.yaml,
    cells below about 2.5 mm print as solid'
- name: cell wall thickness
  min: 0.8
  max: 2
  unit: mm
  note: one to three extrusion widths
- name: cone height as fraction of layer
  min: 0.3
  max: 0.8
  unit: fraction
  note: printed proposal; cone tips should stay below the contact face so they never
    carry the first touch
- name: cone base diameter as fraction of cell
  min: 0.4
  max: 0.9
  unit: fraction
  note: printed proposal
- name: cells across pad width
  min: 3
  max: 10
  unit: count
  note: printed proposal; a coarse analogue of the biological network
- name: impact velocity range
  min: null
  max: null
  unit: m/s
  note: the source reports attenuation across a range of velocities but no numbers
    in the abstract
references:
- doi: 10.7287/peerj.preprints.2340
  arxiv: null
  title: 'How does paw pad of Canine attenuate ground impacts: a micromechanical finite
    element study'
  year: 2016
  resolved: true
- doi: 10.7287/peerj.preprints.2340v1
  arxiv: null
  title: 'How does paw pad of Canine attenuate ground impacts: a micromechanical finite
    element study'
  year: 2016
  resolved: true
tags:
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'Two hit records for one study (a v1 preprint DOI and the journal DOI); both
  copied exactly. Abstract-only - no text_file - so no SEM pitch, cell diameter, cone
  angle, layer thickness or velocity list is known to me, and both evidence lists
  are empty. Honest risk: the biological cell pitch is almost certainly well under
  a millimetre and cannot be reproduced at scale in FDM, so this card claims only
  a coarse analogue (a walled cell grid with conical cores) and its shear-lag off-loading
  may not survive that scale change; confidence is 0.5 for exactly that reason. Overlap:
  pad_plain (plain compliant pad) and pad_pocket - a stiff cell grid over a soft core
  is also a strain-amplifier lattice above a Hall taxel, which is the pad_pocket story;
  it may also collide with lattice-fingertip seeds s051 and s058. If promoted, print
  pad-down as one TPU95A part, or as a PETG wall network with a soft core.'
provenance:
  query: mammal foot pad structure cushioning
  seed: s053
  source: openalex
  worker: s053
  batch: 1
---

# Dog pad honeycomb with papillae cones

Organism: Canis lupus familiaris (German shepherd dog).

Structure. Beneath the ground surface of the digitigrade pad is a thick layer of stratified epithelium organised as a honeycomb-like network, and each cell of that network has a conical dermal papilla embedded in it, projecting up from the dermis below. The layer is the outer structural skin of the pad and rides over the softer dermis, as seen in SEM and histology.

Function. It attenuates the ground impact over a range of impact velocities while keeping the mechanical stress that reaches the soft dermal papillae and dermis low, which is part of why digitigrades move quickly and quietly on bare bone-and-skin contact.

Mechanism. Load put on top of the honeycomb is shared by the walls of neighbouring cells and shed sideways, so the cones inside the cells are partly bypassed, which the source calls an off-loading mechanism. The cushioning becomes more pronounced as impact velocity rises, so the layer is inherently rate-sensitive without any active control. Dynamic finite-element models of this structured epidermis layer alone reproduced the attenuation across the tested velocity range.

Scale: organism 20 to 45 mm; proposed brick 15 to 35 mm.

References:
- How does paw pad of Canine attenuate ground impacts: a micromechanical finite element study (2016), doi:10.7287/peerj.preprints.2340
- How does paw pad of Canine attenuate ground impacts: a micromechanical finite element study (2016), doi:10.7287/peerj.preprints.2340v1

Notes. Two hit records for one study (a v1 preprint DOI and the journal DOI); both copied exactly. Abstract-only - no text_file - so no SEM pitch, cell diameter, cone angle, layer thickness or velocity list is known to me, and both evidence lists are empty. Honest risk: the biological cell pitch is almost certainly well under a millimetre and cannot be reproduced at scale in FDM, so this card claims only a coarse analogue (a walled cell grid with conical cores) and its shear-lag off-loading may not survive that scale change; confidence is 0.5 for exactly that reason. Overlap: pad_plain (plain compliant pad) and pad_pocket - a stiff cell grid over a soft core is also a strain-amplifier lattice above a Hall taxel, which is the pad_pocket story; it may also collide with lattice-fingertip seeds s051 and s058. If promoted, print pad-down as one TPU95A part, or as a PETG wall network with a soft core.
