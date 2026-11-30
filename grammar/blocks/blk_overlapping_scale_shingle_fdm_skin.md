---
id: blk_overlapping_scale_shingle_fdm_skin
name: Overlapping scale shingle FDM skin
organism: Reptile skins as design model - snake and crocodile scale fields (Pythonidae,
  Crocodylia body scales); the printed part is a flexible scale-patterned sheet
structure: A scale pattern digitised from reference images of animal skin is turned
  into a repeatable unit cell and printed as a thin sheet whose surface is an array
  of overlapping scale tiles, sized in advance to fit a small printer bed and joined
  by seams into larger panels, sometimes integrated with a textile backing.
function: 'In the source the aim is look and hand feel rather than traction - a cruelty-free
  stand-in for crocodile, snake and zebra skins in garments - which is exactly why
  it is useful here: it shows the shingle geometry can be printed as one compliant
  piece in soft filament without post-processing.'
mechanism: The scales are printed as shallow overlapping shells so the sheet can bend
  across the shingle direction without the tiles separating; panel size is limited
  by the bed, so the design works by tiling unit patterns, tuning the Z-offset so
  the first layer releases, and controlling seams between printed patches. Compliance
  in two directions comes from the shell thickness and the tile layout rather than
  from a soft material alone.
bio_scale_mm:
- 20.0
- 100.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence:
- Snake, crocodile and zebra skin patterned flexible textile sheets printed by FDM
  (fused deposition modelling) in TPU, ABS and PLA filament with no post-processing,
  Lee 2026
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: scale_unit_repeat_mm
  min: 5
  max: 20
  unit: mm
  note: size of one repeatable printed tile; no numeric value in the extracted text
- name: sheet_thickness_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: proposal for a shingled skin thin enough to drape on a curved pad
- name: layer_height_mm
  min: 0.16
  max: 0.3
  unit: mm
  note: proposal; sources report iterative print-parameter tuning without values
- name: z_offset_mm
  min: 0.05
  max: 0.15
  unit: mm
  note: Z-offset tuning was one of the reported fixes for bed adhesion and release;
    no value given
- name: seam_spacing_mm
  min: 2
  max: 10
  unit: mm
  note: seam optimisation between tiled panels is reported as a fix for limited print
    size; no value given
- name: material
  min: null
  max: null
  unit: null
  note: TPU, ABS and PLA named as the filaments used; only TPU and PLA are relevant
    to our brick library
references:
- doi: 10.1186/s40691-026-00460-3
  arxiv: null
  title: '3D-printed textiles as sustainable alternatives to animal skins: Development
    and application'
  year: 2026
  resolved: true
tags:
- conform
- wrap
- wipe
confidence: 0.7
status: merged
restricted: false
notes: 'Overlaps pad_scales only in the geometric sense (shingled scale array) and
  pad_core/pad_plain in the sense of a compliant skin over a pad; the card earns its
  place as the only FDM evidence in this batch for printing a whole flexible overlapping-scale
  SHEET in TPU, which is the manufacturing route for a scale skin you slip over a
  PLA fingertip instead of texturing the pad face. Caveats, stated plainly: it is
  a design-led fashion study, the scales were digitised from reference images rather
  than measured on a specimen so no species or scale dimension is claimed, and there
  is no friction, adhesion or wear measurement anywhere in it - so no measured value
  can be recorded, and the functional claim (directional traction) is mine, not the
  authors''. The extracted 20,000 characters stop before the results section, so all
  print specifics are the abstract''s own words (Z-offset tuning, seam optimisation,
  fabric integration, limited print size, adhesion issues, wearability constraints).
  Confidence 0.7 refers to printability of the shingle geometry, not to traction performance.
  bio_scale_mm [20, 100] mm is the skin patch the pattern imitates, estimate not source-reported;
  print_scale_mm [40, 120] mm is a sleeve long enough to cover a finger segment.'
provenance:
  query: snake scale skin 3D printed
  seed: c012
  source: openalex
  worker: c012
  batch: 4
---

# Overlapping scale shingle FDM skin

Organism: Reptile skins as design model - snake and crocodile scale fields (Pythonidae, Crocodylia body scales); the printed part is a flexible scale-patterned sheet.

Structure. A scale pattern digitised from reference images of animal skin is turned into a repeatable unit cell and printed as a thin sheet whose surface is an array of overlapping scale tiles, sized in advance to fit a small printer bed and joined by seams into larger panels, sometimes integrated with a textile backing.

Function. In the source the aim is look and hand feel rather than traction - a cruelty-free stand-in for crocodile, snake and zebra skins in garments - which is exactly why it is useful here: it shows the shingle geometry can be printed as one compliant piece in soft filament without post-processing.

Mechanism. The scales are printed as shallow overlapping shells so the sheet can bend across the shingle direction without the tiles separating; panel size is limited by the bed, so the design works by tiling unit patterns, tuning the Z-offset so the first layer releases, and controlling seams between printed patches. Compliance in two directions comes from the shell thickness and the tile layout rather than from a soft material alone.

Scale: organism 20 to 100 mm; proposed brick 40 to 120 mm.

FDM evidence:
- Snake, crocodile and zebra skin patterned flexible textile sheets printed by FDM (fused deposition modelling) in TPU, ABS and PLA filament with no post-processing, Lee 2026

References:
- 3D-printed textiles as sustainable alternatives to animal skins: Development and application (2026), doi:10.1186/s40691-026-00460-3

Notes. Overlaps pad_scales only in the geometric sense (shingled scale array) and pad_core/pad_plain in the sense of a compliant skin over a pad; the card earns its place as the only FDM evidence in this batch for printing a whole flexible overlapping-scale SHEET in TPU, which is the manufacturing route for a scale skin you slip over a PLA fingertip instead of texturing the pad face. Caveats, stated plainly: it is a design-led fashion study, the scales were digitised from reference images rather than measured on a specimen so no species or scale dimension is claimed, and there is no friction, adhesion or wear measurement anywhere in it - so no measured value can be recorded, and the functional claim (directional traction) is mine, not the authors'. The extracted 20,000 characters stop before the results section, so all print specifics are the abstract's own words (Z-offset tuning, seam optimisation, fabric integration, limited print size, adhesion issues, wearability constraints). Confidence 0.7 refers to printability of the shingle geometry, not to traction performance. bio_scale_mm [20, 100] mm is the skin patch the pattern imitates, estimate not source-reported; print_scale_mm [40, 120] mm is a sleeve long enough to cover a finger segment.
