---
id: blk_carbon_loaded_tpu_self_sensing_flexure
name: Carbon-loaded TPU self-sensing flexure
organism: none - printed conductive composite (no organism appears in this seed's
  hits)
structure: Thermoplastic polyurethane filament mechanically blended with a carbon
  filler - carbon nanotube, carbon black, or graphite - at varied filler size and
  loading, printed into flexible parts that are also electrically conductive. The
  abstract describes printed C/TPU structures that are both mechanically compliant
  and conductive, with the loading and filament composition as the design variables.
function: One printed material that carries compliance and reports its own deformation,
  so a flexure throat, living hinge or pad printed from it can give bend or strain
  feedback with no separate sensor bonded or embedded after the print. The study positions
  the same composites for flexible electronics, EMI shielding, static elimination
  and sensing.
mechanism: Conductivity switches on abruptly once the CNT or carbon-black loading
  passes a percolation threshold the abstract puts at 8 to 10 percent by weight; just
  above that threshold the particle contact network is fragile, so stretching or bending
  the part changes the number of contacts and therefore its resistance. Graphite never
  formed a conductive path in the TPU yet its loading up to 40 percent by weight preserved
  the matrix's resistance to indentation, which separates the stiffening role of a
  filler from the sensing role. In both roles the filler also improves the mechanics
  of the composite relative to plain TPU.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 10.0
- 50.0
fdm_evidence:
- Flexible conductive structures printed from carbon-nanotube, carbon-black and graphite
  loaded TPU filaments, with the FDM printing condition selected in the study, Kim
  2020
other_print_evidence: []
actuation:
- passive
parameters:
- name: cnt_or_carbon_black_loading_wt_pct
  min: 8
  max: 10
  unit: wt%
  note: the percolation threshold band the abstract reports for the TPU/CNT and TPU/CCB
    filaments; a sensing trace is laid just above it, where resistance is most strain-sensitive
- name: graphite_loading_wt_pct
  min: 0
  max: 40
  unit: wt%
  note: 'graphite stayed non-percolating while indentation resistance of the matrix
    was maintained by weight up to 40 percent: the stiff-but-insulating variant for
    a non-sensing load-bearing arm'
- name: sensing_gauge_length_mm
  min: 10
  max: 50
  unit: mm
  note: resistive span between the two current leads; my proposal, the abstract gives
    no specimen size
- name: sensing_trace_width_mm
  min: 2
  max: 8
  unit: mm
  note: my proposal, one to a few raster widths laid across the flexure throat where
    strain is highest
- name: throat_thickness_mm
  min: 0.8
  max: 3.0
  unit: mm
  note: shared with the flexure brick's TPU 95A minimum wall (grammar/bricks/flexure.yaml);
    the conductive element has to sit on the same throat the hinge bends on
- name: layer_height_mm
  min: null
  max: null
  unit: mm
  note: the study states that printing parameters were optimised for these filaments;
    the values are not in the abstract and raster layout will set the resistance path
- name: filler_type
  min: null
  max: null
  unit: null
  note: three composites in the source - carbon nanotube, carbon black, graphite -
    of which only the first two percolate, so the choice splits a brick into sensing
    and stiffening regions
references:
- doi: 10.3390/polym12061224
  arxiv: null
  title: 3D-Printed Conductive Carbon-Infused Thermoplastic Polyurethane
  year: 2020
  resolved: true
tags:
- grasp
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: this is the printed-material evidence the batch-01 card blk_self_sensing_monolithic_flexure_finger
  lacks (that card carries no FDM evidence and its only reference is an IEEE supplementary-media
  record), and it is a conductive variant of the repo brick flexure; it is also a
  no-sensor alternative to brick pad_pocket, whose tip sensing is a Hall taxel in
  a printed pocket. Merge into flexure or pad_pocket rather than promote as a biological
  brick. Scope warning: this is a material and sensing mechanism, not a joint geometry
  - it gives a brick a property (self-sensing) rather than a shape, and the abstract
  reports no gripper, no grasp test, no gauge factor and no cyclic or drift data,
  so the sensing half is unproven for manipulation and the electromechanical stability
  of filled elastomers is the real risk. FDM is stated explicitly in the abstract
  (''an FDM printing condition was adjusted'', filament composition varied), so unlike
  the sibling card this one legitimately fills fdm_evidence. The source is a single-author
  Polymers article and I read only its abstract, so filler loadings other than the
  8-10 percent threshold and the 40 percent graphite figure are not quoted; all lengths
  above are my proposals and labelled as such. actuation is passive because the abstract
  names no drive; the joint this material would be printed in is tendon- or servo-driven
  and the curator should record that on the brick. No embedded instructions - only
  a Crossref abstract was fetched.'
provenance:
  query: flexure hinge thermoplastic polyurethane 3D printed stiffness
  seed: t017
  source: crossref
  worker: t017
  batch: 2
---

# Carbon-loaded TPU self-sensing flexure

Organism: none - printed conductive composite (no organism appears in this seed's hits).

Structure. Thermoplastic polyurethane filament mechanically blended with a carbon filler - carbon nanotube, carbon black, or graphite - at varied filler size and loading, printed into flexible parts that are also electrically conductive. The abstract describes printed C/TPU structures that are both mechanically compliant and conductive, with the loading and filament composition as the design variables.

Function. One printed material that carries compliance and reports its own deformation, so a flexure throat, living hinge or pad printed from it can give bend or strain feedback with no separate sensor bonded or embedded after the print. The study positions the same composites for flexible electronics, EMI shielding, static elimination and sensing.

Mechanism. Conductivity switches on abruptly once the CNT or carbon-black loading passes a percolation threshold the abstract puts at 8 to 10 percent by weight; just above that threshold the particle contact network is fragile, so stretching or bending the part changes the number of contacts and therefore its resistance. Graphite never formed a conductive path in the TPU yet its loading up to 40 percent by weight preserved the matrix's resistance to indentation, which separates the stiffening role of a filler from the sensing role. In both roles the filler also improves the mechanics of the composite relative to plain TPU.

Scale: organism 0 to 0 mm; proposed brick 10 to 50 mm.

FDM evidence:
- Flexible conductive structures printed from carbon-nanotube, carbon-black and graphite loaded TPU filaments, with the FDM printing condition selected in the study, Kim 2020

References:
- 3D-Printed Conductive Carbon-Infused Thermoplastic Polyurethane (2020), doi:10.3390/polym12061224

Notes. Overlap: this is the printed-material evidence the batch-01 card blk_self_sensing_monolithic_flexure_finger lacks (that card carries no FDM evidence and its only reference is an IEEE supplementary-media record), and it is a conductive variant of the repo brick flexure; it is also a no-sensor alternative to brick pad_pocket, whose tip sensing is a Hall taxel in a printed pocket. Merge into flexure or pad_pocket rather than promote as a biological brick. Scope warning: this is a material and sensing mechanism, not a joint geometry - it gives a brick a property (self-sensing) rather than a shape, and the abstract reports no gripper, no grasp test, no gauge factor and no cyclic or drift data, so the sensing half is unproven for manipulation and the electromechanical stability of filled elastomers is the real risk. FDM is stated explicitly in the abstract ('an FDM printing condition was adjusted', filament composition varied), so unlike the sibling card this one legitimately fills fdm_evidence. The source is a single-author Polymers article and I read only its abstract, so filler loadings other than the 8-10 percent threshold and the 40 percent graphite figure are not quoted; all lengths above are my proposals and labelled as such. actuation is passive because the abstract names no drive; the joint this material would be printed in is tendon- or servo-driven and the curator should record that on the brick. No embedded instructions - only a Crossref abstract was fetched.
