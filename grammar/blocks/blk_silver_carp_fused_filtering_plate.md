---
id: blk_silver_carp_fused_filtering_plate
name: Silver carp fused filtering plate
organism: Hypophthalmichthys molitrix (silver carp)
structure: 'Two adjacent rows of gill rakers are stitched together into a single rigid
  plate: dermal bone fuses neighbouring rakers and the overlying epithelium closes
  into a continuous porous sheet with two different faces - a net-like matrix inside,
  a sponge-like field of differently sized pores outside. Earlier in life the same
  organ is a loose rake of separate lanceolate rakers.'
function: Captures particles from 4 to 80 um - phytoplankton and zooplankton - which
  is far finer than the retained-particle range of a typical teleost raker rake, and
  concentrates it into a mat that passes to the oesophagus.
mechanism: Graded through-holes in one sheet sieve by size, with differently sized
  openings on the outer face taking different size classes. Because the elements are
  fused, the plate carries the flow load itself, so the openings cannot splay open
  or collapse shut - that is what lets a fused sheet hold much finer openings than
  a loose rake of the same span. The ontogenetic sequence (separate rakers, then epithelial
  projections plus dermal ossification stitching them, then complete fusion) is a
  readable design route from bristle array to monolithic mesh.
bio_scale_mm:
- 0.004
- 0.085
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Silver carp and bighead carp gill rakers and filtering plates, µCT-segmented, reconstructed
  in 3D and printed in resin for flow-tank PIV, Cohen et al. 2018
actuation:
- passive
parameters:
- name: retained_particle_size
  min: 4
  max: 85
  unit: um
  note: 4-80 um in the ontogeny paper, 4-85 um in the modelling paper, same organ
- name: face_architecture
  min: null
  max: null
  unit: form
  note: inner face net-like matrix, outer face sponge-like with differently sized
    pores; two different apertures on the two faces of one sheet
- name: raker_rows_fused
  min: 2
  max: 2
  unit: count
  note: biserial fusion
- name: fusion_onset_standard_length
  min: 15
  max: 30
  unit: mm
  note: 'individual tightly packed rakers at 15-25 mm SL, stitching begins at 30 mm
    SL: a growth schedule, useful as a template knob for how much fusion to print'
- name: digitisation_voxel
  min: 15.2
  max: 17.0
  unit: um
  note: µCT resolution of the silver and bighead plates; practical floor for any scanned
    template
- name: printed_pore
  min: 1.5
  max: 4.0
  unit: mm
  note: 'proposed: coarsest honest FDM equivalent of the graded pore field; single-wall
    lattice at 0.4 mm nozzle'
- name: printed_wall_thickness
  min: 0.8
  max: 2.0
  unit: mm
  note: 'proposed: 2-5 perimeters of TPU or PETG so the sheet holds its openings under
    a pressed stroke'
- name: panel_span
  min: 40
  max: 120
  unit: mm
  note: proposed fingertip or palm panel; no plate length is reported in the sources
    I read
references:
- doi: 10.1002/jmor.20821
  arxiv: null
  title: 'Making a master filterer: Ontogeny of specialized filtering plates in silver
    carp (Hypophthalmichthys molitrix)'
  year: 2018
  resolved: true
- doi: 10.1242/jeb.183350
  arxiv: null
  title: 'Channeling vorticity: Modeling the filter-feeding mechanism in silver carp
    using μCT and 3D PIV'
  year: 2018
  resolved: true
tags:
- capture
- clean
confidence: 0.7
status: verified
restricted: false
notes: 'bio_scale_mm is the retained-particle window (4-85 um converted to mm), not
  a structural size: neither paper''s abstract I read gives plate length or pore dimensions,
  so I bracket the only scale they do report and the printed panel size is proposed,
  both stated in parameters. This is the strongest card of the seed for promotion
  evidence because a printed physical model of exactly this organ exists (resin, Cohen
  et al. 2018) - but it is not FDM, so criterion 1 rests on the mechanical argument
  that a 1.5-4 mm pore monolithic panel prints in one part. No existing brick covers
  a porous panel; nearest neighbours are pad_plain (solid) and pad_bristle (open array
  of elements). Directly relevant to the wet targets: a perforated pad drains the
  carrier liquid while keeping the debris, instead of pushing a slurry ahead of the
  wipe.'
provenance:
  query: gill rakers filter feeding particle capture
  seed: s097
  source: openalex
  worker: s097
  batch: 1
---

# Silver carp fused filtering plate

Organism: Hypophthalmichthys molitrix (silver carp).

Structure. Two adjacent rows of gill rakers are stitched together into a single rigid plate: dermal bone fuses neighbouring rakers and the overlying epithelium closes into a continuous porous sheet with two different faces - a net-like matrix inside, a sponge-like field of differently sized pores outside. Earlier in life the same organ is a loose rake of separate lanceolate rakers.

Function. Captures particles from 4 to 80 um - phytoplankton and zooplankton - which is far finer than the retained-particle range of a typical teleost raker rake, and concentrates it into a mat that passes to the oesophagus.

Mechanism. Graded through-holes in one sheet sieve by size, with differently sized openings on the outer face taking different size classes. Because the elements are fused, the plate carries the flow load itself, so the openings cannot splay open or collapse shut - that is what lets a fused sheet hold much finer openings than a loose rake of the same span. The ontogenetic sequence (separate rakers, then epithelial projections plus dermal ossification stitching them, then complete fusion) is a readable design route from bristle array to monolithic mesh.

Scale: organism 0.004 to 0.085 mm; proposed brick 40 to 120 mm.

Other print evidence (not FDM):
- Silver carp and bighead carp gill rakers and filtering plates, µCT-segmented, reconstructed in 3D and printed in resin for flow-tank PIV, Cohen et al. 2018

References:
- Making a master filterer: Ontogeny of specialized filtering plates in silver carp (Hypophthalmichthys molitrix) (2018), doi:10.1002/jmor.20821
- Channeling vorticity: Modeling the filter-feeding mechanism in silver carp using μCT and 3D PIV (2018), doi:10.1242/jeb.183350

Notes. bio_scale_mm is the retained-particle window (4-85 um converted to mm), not a structural size: neither paper's abstract I read gives plate length or pore dimensions, so I bracket the only scale they do report and the printed panel size is proposed, both stated in parameters. This is the strongest card of the seed for promotion evidence because a printed physical model of exactly this organ exists (resin, Cohen et al. 2018) - but it is not FDM, so criterion 1 rests on the mechanical argument that a 1.5-4 mm pore monolithic panel prints in one part. No existing brick covers a porous panel; nearest neighbours are pad_plain (solid) and pad_bristle (open array of elements). Directly relevant to the wet targets: a perforated pad drains the carrier liquid while keeping the debris, instead of pushing a slurry ahead of the wipe.
