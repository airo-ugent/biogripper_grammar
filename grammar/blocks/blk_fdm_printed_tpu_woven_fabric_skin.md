---
id: blk_fdm_printed_tpu_woven_fabric_skin
name: FDM-printed TPU woven fabric skin
organism: None reported (engineered woven-like printed textiles; the sources give
  no organism)
structure: 'Fifteen ''woven-like'' textile layouts printed as thin flexible fabrics:
  interlacing printed bands that cross over each other, held at a fixed total thickness
  of 0.6 mm and laid down through 0.8, 1.0 and 1.5 mm nozzles in flexible TPU filament.
  The PLA counterpart in the same seed is a 2/1 twill weave printed directly by FDM,
  whose warp and weft rasters are not mechanically equivalent.'
function: No organism; these are engineered printed textiles. As a gripper skin they
  drape and shear far more easily than a solid sheet of the same thickness while still
  resisting punch load (strongest printed TPU fabric withstood 460 N ball burst) and
  springing back after stretch (2.5% residual strain after five cycles at 60 N).
mechanism: Load passes through the crossover points, where neighbouring printed bands
  rotate relative to one another, so in-plane bending is governed by the small section
  of each band rather than by the sheet. Through-thickness stacking of the bands carries
  burst and tensile load, with the strongest TPU fabric breaking at 230 N in tension
  at 647% elongation. The response is anisotropic, different in warp and weft, and
  extrusion temperature or layer height rather than print speed dominates the measured
  properties.
bio_scale_mm:
- 0.6
- 60.0
print_scale_mm:
- 40.0
- 110.0
fdm_evidence:
- Woven-like TPU fabric skins, 15 architectures, 0.8/1.0/1.5 mm nozzles, 0.6 mm total
  thickness, flexible TPU filament, Wong 2024
- 2/1 twill woven fabric coupons, PLA filament, tensile and flexural testing, Sapkota
  2025
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: nozzle diameter
  min: 0.8
  max: 1.5
  unit: mm
  note: three nozzle sizes used across the same fabric family (Wong 2024)
- name: fabric total thickness
  min: 0.6
  max: 0.6
  unit: mm
  note: held constant while per-layer height varied (Wong 2024)
- name: weave architecture
  min: null
  max: null
  unit: type
  note: 2/1 twill (Sapkota 2025) plus 15 woven-like variants (Wong 2024); a template
    should sweep plain, twill and basket weaves
- name: extrusion temperature
  min: null
  max: null
  unit: C
  note: with layer height, the most influential FDM parameter for tensile and flexural
    properties; settings not in the abstract (Sapkota 2025)
- name: layer height
  min: null
  max: null
  unit: mm
  note: co-dominant parameter (Sapkota 2025); value per layer not stated, only the
    0.6 mm stack total (Wong 2024)
- name: print speed
  min: null
  max: null
  unit: mm/s
  note: no significant effect on most properties (Sapkota 2025), so a template can
    leave it free
- name: weave orientation to load axis
  min: null
  max: null
  unit: deg
  note: warp/weft anisotropy means the skin should be rotatable relative to the wiping
    stroke
- name: printed band width
  min: null
  max: null
  unit: mm
  note: not reported; in a template it is set by nozzle diameter and extrusion width
references:
- doi: 10.1089/3dp.2023.0254
  arxiv: null
  title: Performance of Fused Deposition Modeling 3D Printed Fabric with Different
    Structures
  year: 2024
  resolved: true
- doi: 10.1177/15280837251339124
  arxiv: null
  title: Fused deposition modeling (FDM) process parameter optimization for mechanical
    properties of 3D-printed woven fabric structures using Taguchi method
  year: 2025
  resolved: true
- doi: 10.3390/fib13050064
  arxiv: null
  title: 'Greening Fused Deposition Modeling: A Critical Review of Plant Fiber-Reinforced
    PLA-Based 3D-Printed Biocomposites'
  year: 2025
  resolved: true
tags:
- conform
- wipe
- clean
confidence: 0.85
status: verified
restricted: false
notes: 'The seed asked for printed hair structures and returned process/fabric papers
  instead, so this card has no organism; library precedent is ''Auxetic lattice orientation-tuned
  caging finger'' (organism ''No organism in source''). bio_scale_mm carries printed-part
  scale, not anatomy: 0.6 mm is the reported fabric thickness and 60 mm is my assumed
  clamped patch, since no specimen size is given. print_scale_mm 40-110 mm is my proposal
  for a skin that wraps one fingertip pad or the palmar face of a finger segment,
  i.e. pad_* brick footprints. No existing library brick covers a printed textile
  skin; the nearest, ''Lotus-leaf micro-hair self-cleaning skin'', is a hair array,
  not an interlacing weave. Tahir 2025 is cited only for the spun-yarn/cellulose-fibre-reinforced
  PLA route that would let a stiff printed fabric be made; I saw its abstract and
  introduction, not the whole 64-page review. No hit printed PETG, so the PETG half
  of the class is unevidenced here.'
provenance:
  query: printed hair structures fused deposition modeling TPU
  seed: t011
  source: s2
  worker: t011
  batch: 2
---

# FDM-printed TPU woven fabric skin

Organism: None reported (engineered woven-like printed textiles; the sources give no organism).

Structure. Fifteen 'woven-like' textile layouts printed as thin flexible fabrics: interlacing printed bands that cross over each other, held at a fixed total thickness of 0.6 mm and laid down through 0.8, 1.0 and 1.5 mm nozzles in flexible TPU filament. The PLA counterpart in the same seed is a 2/1 twill weave printed directly by FDM, whose warp and weft rasters are not mechanically equivalent.

Function. No organism; these are engineered printed textiles. As a gripper skin they drape and shear far more easily than a solid sheet of the same thickness while still resisting punch load (strongest printed TPU fabric withstood 460 N ball burst) and springing back after stretch (2.5% residual strain after five cycles at 60 N).

Mechanism. Load passes through the crossover points, where neighbouring printed bands rotate relative to one another, so in-plane bending is governed by the small section of each band rather than by the sheet. Through-thickness stacking of the bands carries burst and tensile load, with the strongest TPU fabric breaking at 230 N in tension at 647% elongation. The response is anisotropic, different in warp and weft, and extrusion temperature or layer height rather than print speed dominates the measured properties.

Scale: organism 0.6 to 60 mm; proposed brick 40 to 110 mm.

FDM evidence:
- Woven-like TPU fabric skins, 15 architectures, 0.8/1.0/1.5 mm nozzles, 0.6 mm total thickness, flexible TPU filament, Wong 2024
- 2/1 twill woven fabric coupons, PLA filament, tensile and flexural testing, Sapkota 2025

References:
- Performance of Fused Deposition Modeling 3D Printed Fabric with Different Structures (2024), doi:10.1089/3dp.2023.0254
- Fused deposition modeling (FDM) process parameter optimization for mechanical properties of 3D-printed woven fabric structures using Taguchi method (2025), doi:10.1177/15280837251339124
- Greening Fused Deposition Modeling: A Critical Review of Plant Fiber-Reinforced PLA-Based 3D-Printed Biocomposites (2025), doi:10.3390/fib13050064

Notes. The seed asked for printed hair structures and returned process/fabric papers instead, so this card has no organism; library precedent is 'Auxetic lattice orientation-tuned caging finger' (organism 'No organism in source'). bio_scale_mm carries printed-part scale, not anatomy: 0.6 mm is the reported fabric thickness and 60 mm is my assumed clamped patch, since no specimen size is given. print_scale_mm 40-110 mm is my proposal for a skin that wraps one fingertip pad or the palmar face of a finger segment, i.e. pad_* brick footprints. No existing library brick covers a printed textile skin; the nearest, 'Lotus-leaf micro-hair self-cleaning skin', is a hair array, not an interlacing weave. Tahir 2025 is cited only for the spun-yarn/cellulose-fibre-reinforced PLA route that would let a stiff printed fabric be made; I saw its abstract and introduction, not the whole 64-page review. No hit printed PETG, so the PETG half of the class is unevidenced here.
