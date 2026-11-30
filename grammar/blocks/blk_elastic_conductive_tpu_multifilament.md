---
id: blk_elastic_conductive_tpu_multifilament
name: Elastic conductive TPU multifilament yarn
organism: None reported (engineered TPU multifilament yarn with a carbon-nanotube
  elastomer coating; the source names no organism). The nearest structural analogue
  already in the library is a tuft of parallel setae or brush filaments.
structure: A tow of many continuous parallel thermoplastic polyurethane microfilaments,
  i.e. a yarn rather than a solid printed body, dipped or coated with a cured skin
  of TPU dissolved with carbon nanotubes in N-Methyl-2-pyrrolidone, the solids and
  CNT fractions varied per batch.
function: For the source it is a fibre that conducts electricity while stretching,
  aimed at smart textiles worn next to the body and at soft robotics, where existing
  conductive threads and wires fail at low elongation. As a brick it is the same bundle
  doubling as a compliant elastic filament tuft and as its own strain readout.
mechanism: Mechanical load is carried by the filament bundle, so bending stiffness
  per filament is tiny and the tuft conforms to a curved surface, while electrical
  continuity lives in the percolating CNT network inside an elastomer coating that
  strains with the fibres instead of cracking; conductivity survives elongation up
  to 100%. Coating solids content and CNT fraction are the two levers trading conductivity
  against stiffness.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 5.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: conductive elongation range
  min: 0
  max: 100
  unit: '%'
  note: conductivity maintained up to 100% elongation
- name: coating solids content
  min: null
  max: null
  unit: '%'
  note: varied in the study; the abstract gives no values
- name: CNT fraction in coating
  min: null
  max: null
  unit: wt%
  note: varied in the study; the abstract gives no values
- name: filaments per tow
  min: null
  max: null
  unit: count
  note: reported only as multifilament yarn
- name: tuft or stitched patch length
  min: 5
  max: 60
  unit: mm
  note: proposed for a pad patch or embedded loop, not from the source
references:
- doi: 10.3390/ma14237158
  arxiv: null
  title: Development of an Elastic, Electrically Conductive Coating for TPU Filaments
  year: 2021
  resolved: true
tags:
- brush
- conform
- wipe
confidence: 0.45
status: verified
restricted: false
notes: 'Overlap: same design space as blk_carbon_loaded_tpu_self_sensing_flexure,
  blk_carbon_filled_tpu_tunable_compliant, blk_self_sensing_monolithic_flexure_finger
  and blk_capacitive_electrodes_behind_a_tpu_wall, but the conductor here is a coated
  yarn, not a printed composite, so it can be potted or stitched into a printed TPU
  pad instead of being co-printed. It is also the only hit in this seed that is literally
  a bundle of brush-like TPU filaments, which is why it survived an otherwise materials-only
  seed. fdm_evidence and other_print_evidence are both empty on purpose: the process
  is solution coating of a spun yarn, nothing was printed, so per the rules neither
  list may be padded. bio_scale_mm [0,0] means no functional-unit size is reported
  and there is no organism. print_scale_mm is my proposal for a tuft that fits a fingertip
  pad. Residual risk for a brick: the coating is not an FDM step, and CNT contact
  resistance under repeated wiping abrasion is untested.'
provenance:
  query: TPU brush filaments
  seed: rt008
  source: crossref
  worker: rt008
  batch: 3
---

# Elastic conductive TPU multifilament yarn

Organism: None reported (engineered TPU multifilament yarn with a carbon-nanotube elastomer coating; the source names no organism). The nearest structural analogue already in the library is a tuft of parallel setae or brush filaments..

Structure. A tow of many continuous parallel thermoplastic polyurethane microfilaments, i.e. a yarn rather than a solid printed body, dipped or coated with a cured skin of TPU dissolved with carbon nanotubes in N-Methyl-2-pyrrolidone, the solids and CNT fractions varied per batch.

Function. For the source it is a fibre that conducts electricity while stretching, aimed at smart textiles worn next to the body and at soft robotics, where existing conductive threads and wires fail at low elongation. As a brick it is the same bundle doubling as a compliant elastic filament tuft and as its own strain readout.

Mechanism. Mechanical load is carried by the filament bundle, so bending stiffness per filament is tiny and the tuft conforms to a curved surface, while electrical continuity lives in the percolating CNT network inside an elastomer coating that strains with the fibres instead of cracking; conductivity survives elongation up to 100%. Coating solids content and CNT fraction are the two levers trading conductivity against stiffness.

Scale: organism 0 to 0 mm; proposed brick 5 to 60 mm.

References:
- Development of an Elastic, Electrically Conductive Coating for TPU Filaments (2021), doi:10.3390/ma14237158

Notes. Overlap: same design space as blk_carbon_loaded_tpu_self_sensing_flexure, blk_carbon_filled_tpu_tunable_compliant, blk_self_sensing_monolithic_flexure_finger and blk_capacitive_electrodes_behind_a_tpu_wall, but the conductor here is a coated yarn, not a printed composite, so it can be potted or stitched into a printed TPU pad instead of being co-printed. It is also the only hit in this seed that is literally a bundle of brush-like TPU filaments, which is why it survived an otherwise materials-only seed. fdm_evidence and other_print_evidence are both empty on purpose: the process is solution coating of a spun yarn, nothing was printed, so per the rules neither list may be padded. bio_scale_mm [0,0] means no functional-unit size is reported and there is no organism. print_scale_mm is my proposal for a tuft that fits a fingertip pad. Residual risk for a brick: the coating is not an FDM step, and CNT contact resistance under repeated wiping abrasion is untested.
