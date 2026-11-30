---
id: blk_baleen_horn_tube_lateral_bending
name: Baleen horn-tube lateral bending gradient
organism: Balaenidae and Balaenopteridae (bowhead and right whales, fin whale)
structure: Inside every baleen plate run parallel hollow horn tubes, and their geometry
  is not uniform across the rack. In bowhead and fin whales the lateral baleen has
  tubes with greater external diameter and greater hollow luminal diameter, but lower
  density, than the medial baleen.
function: Lateral compliance lets the outer plates of the rack splay away from contact
  and fold inward when the jaw closes, while the medial plates keep the sieve face
  steady. The result is one continuous sheet that is stiff along the filter and soft
  across it, without a joint or a second material.
mechanism: 'A row of hollow tubes behaves as a laminate: wider, thinner-walled and
  sparser tubes on the lateral side give a lower bending modulus in the direction
  that flattens the lumens, while the denser medial tubes resist that same load. Because
  the tubes run the length of the plate, the sheet stays strong in axial tension and
  compression while bending cheaply across. Printed as a strip with graded lumen diameter
  and tube spacing across its width, the stiffness ratio between the two directions
  becomes a geometry the template controls instead of a material change.'
bio_scale_mm:
- 3000.0
- 4000.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: tube_outer_diameter_mm
  min: 0.8
  max: 3.0
  unit: mm
  note: source gives relative sizes only (lateral greater than medial), no absolute
    diameters
- name: tube_wall_mm
  min: 0.2
  max: 0.8
  unit: mm
  note: lower wall thickness is the lateral, more compliant condition
- name: lumen_to_outer_ratio
  min: 0.3
  max: 0.8
  unit: null
  note: hollow luminal diameter relative to external diameter; the printed control
    on bending modulus
- name: tube_pitch_mm
  min: 1.2
  max: 4.0
  unit: mm
  note: spacing between tube centres; density varies with lumen size in the source
- name: lateral_to_medial_od_ratio
  min: 1.0
  max: 1.6
  unit: null
  note: size ratio across the strip that reproduces the reported gradient; ratio itself
    is not reported numerically
- name: lamina_thickness_mm
  min: 1.5
  max: 5.0
  unit: mm
  note: one tube layer; stack two plies with rotated orientation for a balanced sheet
- name: strip_length_mm
  min: 30.0
  max: 90.0
  unit: mm
  note: null
references:
- doi: 10.1242/jeb.189233
  arxiv: null
  title: How do baleen whales stow their filter? A comparative biomechanical analysis
    of baleen bending
  year: 2018
  resolved: true
tags:
- conform
- capture
confidence: 0.6
status: verified
restricted: false
notes: 'Grounding is one sentence of the Werth et al. abstract on internal horn tubes;
  the abstract states the lateral-versus-medial difference and infers greater capacity
  for lateral bending, so the laminate reading in the mechanism field is my mechanical
  inference and the printed gradient is a proposal, not a source parameter. Overlap:
  pad_scales (blk_snake_scale) is also direction-dependent but achieves it with anisotropic
  FRICTION from overlapping scales, whereas this is anisotropic BENDING STIFFNESS
  from a hollow-tube lamina, and it is a candidate source card for the stiffness-switching
  class''s interlocking-scale gap even though it is passive here. Confidence sits
  at 0.6 because 0.8 mm outer-diameter tubes with 0.2 mm walls are at the edge of
  a 0.4 mm FDM nozzle and the lumens will bridge or collapse in TPU; printing the
  lower bound of the tube range with the top of the wall range, or two rotated plies
  in PETG, is the safer first build. No source printed any version of this, so both
  evidence lists are empty.'
provenance:
  query: baleen filter mechanics
  seed: s098
  source: crossref
  worker: s098
  batch: 1
---

# Baleen horn-tube lateral bending gradient

Organism: Balaenidae and Balaenopteridae (bowhead and right whales, fin whale).

Structure. Inside every baleen plate run parallel hollow horn tubes, and their geometry is not uniform across the rack. In bowhead and fin whales the lateral baleen has tubes with greater external diameter and greater hollow luminal diameter, but lower density, than the medial baleen.

Function. Lateral compliance lets the outer plates of the rack splay away from contact and fold inward when the jaw closes, while the medial plates keep the sieve face steady. The result is one continuous sheet that is stiff along the filter and soft across it, without a joint or a second material.

Mechanism. A row of hollow tubes behaves as a laminate: wider, thinner-walled and sparser tubes on the lateral side give a lower bending modulus in the direction that flattens the lumens, while the denser medial tubes resist that same load. Because the tubes run the length of the plate, the sheet stays strong in axial tension and compression while bending cheaply across. Printed as a strip with graded lumen diameter and tube spacing across its width, the stiffness ratio between the two directions becomes a geometry the template controls instead of a material change.

Scale: organism 3000 to 4000 mm; proposed brick 30 to 90 mm.

References:
- How do baleen whales stow their filter? A comparative biomechanical analysis of baleen bending (2018), doi:10.1242/jeb.189233

Notes. Grounding is one sentence of the Werth et al. abstract on internal horn tubes; the abstract states the lateral-versus-medial difference and infers greater capacity for lateral bending, so the laminate reading in the mechanism field is my mechanical inference and the printed gradient is a proposal, not a source parameter. Overlap: pad_scales (blk_snake_scale) is also direction-dependent but achieves it with anisotropic FRICTION from overlapping scales, whereas this is anisotropic BENDING STIFFNESS from a hollow-tube lamina, and it is a candidate source card for the stiffness-switching class's interlocking-scale gap even though it is passive here. Confidence sits at 0.6 because 0.8 mm outer-diameter tubes with 0.2 mm walls are at the edge of a 0.4 mm FDM nozzle and the lumens will bridge or collapse in TPU; printing the lower bound of the tube range with the top of the wall range, or two rotated plies in PETG, is the safer first build. No source printed any version of this, so both evidence lists are empty.
