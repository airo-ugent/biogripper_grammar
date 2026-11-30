---
id: blk_honeycomb_elastomer_interlayer_plate
name: Honeycomb elastomer interlayer plate armour
organism: Cingulata dermal armour (Dasypus novemcinctus band; Ouroborus cataphractus
  osteoderm island skin), abstracted
structure: Stiff outer plates separated by a continuous soft elastic layer, in the
  printed version a fused-filament thermoplastic polyurethane sheet either solid or
  honeycomb-cored, bonded between woven glass/polypropylene prepreg plies. The armour
  analogue is bony plates held in flexible skin; the printed analogue is a laminate
  whose interlayer is a printed lattice.
function: It bends along the soft layer while still carrying distributed normal load,
  and springs back afterwards instead of taking a permanent set. In the animal this
  is what lets a banded or plated animal flex and still resist puncture.
mechanism: 'Adding elastomeric interlayers lowered the flexural modulus of the laminate
  while raising how much plastic deformation it could sustain, and the honeycomb-cored
  TPU interlayer beat the solid one on geometric and mechanical consistency, on reduced
  delamination and fibre breakage, and on elastic recovery after testing, while also
  raising thermal stability over the baseline laminate (Duarte 2025). For a printed
  brick the same trick reads as: keep the load-bearing faces stiff in PETG or PLA
  and put a printed TPU honeycomb between them, so the section stays thin and recovers.
  The catch is that the two sources did not print the same part - only the TPU interlayer
  and the elastomer tensile specimens were made by fused filament, the stiff partner
  was prepreg.'
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence:
- Solid and honeycomb TPU interlayer sheets and polyurethane elastomer tensile specimens,
  printed by fused filament fabrication and bonded into glass-fibre/polypropylene
  laminates, TPU elastomer, Duarte 2025
other_print_evidence:
- Multi-layer laminates made as a hybrid of the FFF-printed TPU interlayers with woven
  glass-fibre polypropylene prepreg (not a print process), Duarte 2025
actuation:
- passive
- host_jaw
parameters:
- name: interlayer structure
  min: null
  max: null
  unit: null
  note: solid vs honeycomb TPU; honeycomb gave better consistency, less delamination
    and higher elastic recovery (Duarte 2025)
- name: honeycomb cell size
  min: 2
  max: 8
  unit: mm
  note: my proposal; the abstract gives no cell dimensions
- name: number of soft interlayers
  min: 1
  max: null
  unit: '-'
  note: 'three configurations only: baseline prepreg, solid-TPU and honeycomb-TPU
    multi-layer (Duarte 2025)'
- name: soft-phase modulus
  min: 26
  max: 40
  unit: MPa
  note: TPU 95A and Pebax Rnew 35R53 from the flexible-filament comparison in Schar
    2022
- name: rigide-phase modulus
  min: 1160
  max: null
  unit: MPa
  note: rigid PEBA grade (ISO 178) as the printable stand-in for the glass/polypropylene
    faces (Schar 2022)
- name: layer height for the printed interlayer
  min: 0.1
  max: 0.4
  unit: mm
  note: 0.10 mm optimal for TPU 95A by MCDM (Crespo-Sanchez 2026), 0.20-0.40 mm swept
    (Srinivasan 2026), 0.15-0.20 mm for hardness (Lesmana 2025)
- name: test mode to copy
  min: null
  max: null
  unit: null
  note: three-point bending on the laminates, tension on the printed elastomer (Duarte
    2025) - a brick should be bench-tested the same way
references:
- doi: 10.3390/polym17192622
  arxiv: null
  title: Multi-Layer Laminate of Fibreglass Thermoplastic Composite Reinforced with
    Fused Filament Fabrication TPU Layers
  year: 2025
  resolved: true
- doi: 10.3390/polym14235092
  arxiv: null
  title: Fused Filament Fabrication of Bio-Based Polyether-Block-Amide Polymers (PEBAX)
    and Their Related Properties
  year: 2022
  resolved: true
- doi: 10.3390/polym18121468
  arxiv: null
  title: Selection of 3D-Printing Optimal Parameters via MCDM for Maximizing the Thermomechanical
    Response of TPU and PEEK
  year: 2026
  resolved: true
- doi: 10.21009/jkem.10.1.2
  arxiv: null
  title: Analysis of the Effect of Print Speed and Layer Height on the Hardness of
    TPU-95A Filament 3D-Printed Products
  year: 2025
  resolved: true
tags:
- stiffen
- conform
- grasp
confidence: 0.6
status: verified
restricted: false
notes: 'Overlaps blk_armadillo_lizard_osteoderm_island_skin, blk_armadillo_osteoderm_layer_jamming,
  blk_overlapping_laminate_layer_jamming_sheath, blk_armadillo_banded_plate_chain
  and blk_dog_pad_honeycomb_with_papillae_cones; the contribution here is a printed,
  measured soft interlayer between stiff faces, which is the manufacturing route those
  cards need but do not cite. Only the abstract was available for Duarte 2025, so
  all quantitative claims are as stated in it - no absolute flexural numbers. Two
  honest caveats: the source tests a panel in three-point bending, not a directionally
  hinging plate band, so the armadillo framing is my abstraction; and the laminate
  is hybrid (prepreg plus printed TPU), so a monolithic TPU/PETG/PLA print reproduces
  the concept only as a stiff-face/soft-core geometry, which is why confidence is
  0.6. bio_scale_mm unsourced (armadillo band, my estimate); print_scale_mm 40-120
  mm is a wrist or finger blank.'
provenance:
  query: TPU 95A mechanical properties fused filament fabrication
  seed: t024
  source: openalex
  worker: t024
  batch: 2
---

# Honeycomb elastomer interlayer plate armour

Organism: Cingulata dermal armour (Dasypus novemcinctus band; Ouroborus cataphractus osteoderm island skin), abstracted.

Structure. Stiff outer plates separated by a continuous soft elastic layer, in the printed version a fused-filament thermoplastic polyurethane sheet either solid or honeycomb-cored, bonded between woven glass/polypropylene prepreg plies. The armour analogue is bony plates held in flexible skin; the printed analogue is a laminate whose interlayer is a printed lattice.

Function. It bends along the soft layer while still carrying distributed normal load, and springs back afterwards instead of taking a permanent set. In the animal this is what lets a banded or plated animal flex and still resist puncture.

Mechanism. Adding elastomeric interlayers lowered the flexural modulus of the laminate while raising how much plastic deformation it could sustain, and the honeycomb-cored TPU interlayer beat the solid one on geometric and mechanical consistency, on reduced delamination and fibre breakage, and on elastic recovery after testing, while also raising thermal stability over the baseline laminate (Duarte 2025). For a printed brick the same trick reads as: keep the load-bearing faces stiff in PETG or PLA and put a printed TPU honeycomb between them, so the section stays thin and recovers. The catch is that the two sources did not print the same part - only the TPU interlayer and the elastomer tensile specimens were made by fused filament, the stiff partner was prepreg.

Scale: organism 10 to 40 mm; proposed brick 40 to 120 mm.

FDM evidence:
- Solid and honeycomb TPU interlayer sheets and polyurethane elastomer tensile specimens, printed by fused filament fabrication and bonded into glass-fibre/polypropylene laminates, TPU elastomer, Duarte 2025

Other print evidence (not FDM):
- Multi-layer laminates made as a hybrid of the FFF-printed TPU interlayers with woven glass-fibre polypropylene prepreg (not a print process), Duarte 2025

References:
- Multi-Layer Laminate of Fibreglass Thermoplastic Composite Reinforced with Fused Filament Fabrication TPU Layers (2025), doi:10.3390/polym17192622
- Fused Filament Fabrication of Bio-Based Polyether-Block-Amide Polymers (PEBAX) and Their Related Properties (2022), doi:10.3390/polym14235092
- Selection of 3D-Printing Optimal Parameters via MCDM for Maximizing the Thermomechanical Response of TPU and PEEK (2026), doi:10.3390/polym18121468
- Analysis of the Effect of Print Speed and Layer Height on the Hardness of TPU-95A Filament 3D-Printed Products (2025), doi:10.21009/jkem.10.1.2

Notes. Overlaps blk_armadillo_lizard_osteoderm_island_skin, blk_armadillo_osteoderm_layer_jamming, blk_overlapping_laminate_layer_jamming_sheath, blk_armadillo_banded_plate_chain and blk_dog_pad_honeycomb_with_papillae_cones; the contribution here is a printed, measured soft interlayer between stiff faces, which is the manufacturing route those cards need but do not cite. Only the abstract was available for Duarte 2025, so all quantitative claims are as stated in it - no absolute flexural numbers. Two honest caveats: the source tests a panel in three-point bending, not a directionally hinging plate band, so the armadillo framing is my abstraction; and the laminate is hybrid (prepreg plus printed TPU), so a monolithic TPU/PETG/PLA print reproduces the concept only as a stiff-face/soft-core geometry, which is why confidence is 0.6. bio_scale_mm unsourced (armadillo band, my estimate); print_scale_mm 40-120 mm is a wrist or finger blank.
