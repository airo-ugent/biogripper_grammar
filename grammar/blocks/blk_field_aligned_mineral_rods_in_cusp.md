---
id: blk_field_aligned_mineral_rods_in_cusp
name: Field-aligned mineral rods in cusp
organism: Acanthopleura hirtosa (chiton) developing radula tooth
structure: Inside the cusp, iron ions are complexed by an alpha-chitin organic matrix
  and 6-line ferrihydrite nanoparticles precipitate first on that scaffold, then transform
  into magnetite. Diamond nitrogen-vacancy imaging of one-micron sections shows long-range
  magnetic order appearing at the onset of magnetite mineralisation, with the magnetisation
  oriented perpendicular to the section, that is across the tooth width, at a stage
  when no common crystallographic orientation is visible in electron microscopy.
function: It builds a cutting cap out of disconnected nanoparticles that behave as
  one textured solid, and the source argues this magnetic order may assist the assembly
  of the ordered magnetite rods seen in a mature tooth. The finished tooth combines
  that texture with abrasion resistance and load bearing.
mechanism: 'The brick analogue is a tooth cap printed or dispensed from a magnetite-
  or carbonyl-iron-loaded elastomer while a modest field is applied, so the filler
  locks into aligned rods across the element''s width before the matrix sets. The
  resulting anisotropy is directional stiffness and toughness with no added part:
  the hard phase is continuous along the wear direction and discontinuous through
  the thickness. As the matrix wears back it exposes rod ends, so the texture itself
  renews the working face.'
bio_scale_mm:
- 0.02
- 0.2
print_scale_mm:
- 8.0
- 25.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: uniform background field used at the sample
  min: 30
  max: 30
  unit: G
  note: three-axis Helmholtz coil field used to read the vector magnetisation (McCoey
    2019); proposed as the order of magnitude for aligning filler during curing
- name: precursor particle size
  min: 1.0e-06
  max: 1.0e-05
  unit: mm
  note: ferrihydrite particles below 10 nm (McCoey 2019)
- name: length scale over which order is resolved
  min: 0.0003
  max: 0.002
  unit: mm
  note: 300 nm diffraction-limited vector reconstruction, order visible on 2 um scale
    bars from base to tip (McCoey 2019)
- name: number of easy axes of the mineral assembly
  min: 1
  max: 2
  unit: axes
  note: in mature tricuspid teeth of Acanthochiton rubrolinestus length and width
    magnetise more easily than thickness (cited in McCoey 2019); in A. hirtosa the
    developing order is across the width
- name: printed magnetic filler loading
  min: 20
  max: 60
  unit: vol percent
  note: design proposal, no source value; enough to couple but still extrudable
- name: printed rod spacing
  min: 0.4
  max: 2.0
  unit: mm
  note: design proposal, one to five extrusion widths apart
references:
- doi: 10.48550/arxiv.1902.09637
  arxiv: null
  title: Quantum magnetic imaging of iron biomineralisation in teeth of the chiton
    Acanthopleura hirtosa
  year: 2019
  resolved: true
tags:
- scrape
- stiffen
- clean
- conform
confidence: 0.4
status: parked
restricted: false
notes: 'Overlap: shares the internal-filler-in-soft-body idea with blk_bristled_magnetic_fibre_probe_tip
  and the hard-grit-in-organic-matrix idea with blk_chitin_matrix_grit_anchoring_scaffold;
  the new content is that the texture is set at manufacture by a field and is directional
  in a tooth-scale element, plus a citable DOI. Big doubt: this card is a materials-process
  brick rather than a kinematic one, and no source in this hit set prints or aligns
  anything - the claim of long-range order is the paper''s own interpretation, measured
  on 1 um sections, and the paper contrasts it with electron microscopy that finds
  no common crystallographic orientation. Confidence kept at 0.4; a magnetic-filler
  TPU cap is printable but the alignment step needs a fixture outside a normal FDM
  printer. bio_scale_mm bracketed from the paper''s scale bars as in card 1; print_scale_mm
  chosen as a replaceable cap that bonds onto a 20-40 mm fingertip.'
provenance:
  query: chiton radula teeth mineralised
  seed: z012
  source: openalex
  worker: z012
  batch: 2
---

# Field-aligned mineral rods in cusp

Organism: Acanthopleura hirtosa (chiton) developing radula tooth.

Structure. Inside the cusp, iron ions are complexed by an alpha-chitin organic matrix and 6-line ferrihydrite nanoparticles precipitate first on that scaffold, then transform into magnetite. Diamond nitrogen-vacancy imaging of one-micron sections shows long-range magnetic order appearing at the onset of magnetite mineralisation, with the magnetisation oriented perpendicular to the section, that is across the tooth width, at a stage when no common crystallographic orientation is visible in electron microscopy.

Function. It builds a cutting cap out of disconnected nanoparticles that behave as one textured solid, and the source argues this magnetic order may assist the assembly of the ordered magnetite rods seen in a mature tooth. The finished tooth combines that texture with abrasion resistance and load bearing.

Mechanism. The brick analogue is a tooth cap printed or dispensed from a magnetite- or carbonyl-iron-loaded elastomer while a modest field is applied, so the filler locks into aligned rods across the element's width before the matrix sets. The resulting anisotropy is directional stiffness and toughness with no added part: the hard phase is continuous along the wear direction and discontinuous through the thickness. As the matrix wears back it exposes rod ends, so the texture itself renews the working face.

Scale: organism 0.02 to 0.2 mm; proposed brick 8 to 25 mm.

References:
- Quantum magnetic imaging of iron biomineralisation in teeth of the chiton Acanthopleura hirtosa (2019), doi:10.48550/arxiv.1902.09637

Notes. Overlap: shares the internal-filler-in-soft-body idea with blk_bristled_magnetic_fibre_probe_tip and the hard-grit-in-organic-matrix idea with blk_chitin_matrix_grit_anchoring_scaffold; the new content is that the texture is set at manufacture by a field and is directional in a tooth-scale element, plus a citable DOI. Big doubt: this card is a materials-process brick rather than a kinematic one, and no source in this hit set prints or aligns anything - the claim of long-range order is the paper's own interpretation, measured on 1 um sections, and the paper contrasts it with electron microscopy that finds no common crystallographic orientation. Confidence kept at 0.4; a magnetic-filler TPU cap is printable but the alignment step needs a fixture outside a normal FDM printer. bio_scale_mm bracketed from the paper's scale bars as in card 1; print_scale_mm chosen as a replaceable cap that bonds onto a 20-40 mm fingertip.
