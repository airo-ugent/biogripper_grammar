---
id: blk_shrink_tile_self_forming_shell
name: Shrink-tile self-forming shell
organism: none (flat-printed triangle-tile shell with shrinkable connectors)
structure: A flat print of rigid triangular tiles joined by narrow connectors, all
  one material, laid out by a mesh algorithm so that the connectors shrink on heating
  and pull the tiles into a designed doubly curved shell.
function: Produces a freeform concave or anticlastic shell with no supports, no mould
  and little post-processing, which is the shape of a concave wiping pad or a fingertip
  cap for curved surfaces.
mechanism: 'Thermal shrinkage of the connectors is the actuator: their contraction
  rotates and translates the tiles to the target mesh, so the curvature is programmed
  by layout rather than by printed-in residual strain. The tiles themselves stay dimensionally
  stable, so the shell keeps its face quality. The paper''s motivation is robustness:
  deformation depends on printing speed, layer thickness and heating temperature and
  on the environment, and the layout algorithm is what keeps the result on target.'
bio_scale_mm:
- 50.0
- 200.0
print_scale_mm:
- 45.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Flat-printed triangular tile mesh with shrinkable connectors in a single material,
  deployed by thermal shrinkage, printing process and filament not stated in the abstract,
  Yuan 2026
actuation:
- other
- passive
parameters:
- name: tile_edge
  min: 5
  max: 25
  unit: mm
  note: proposed; the abstract gives no tile dimension
- name: connector_width
  min: 0.8
  max: 4
  unit: mm
  note: proposed shrink-line width
- name: connector_area_fraction
  min: 5
  max: 30
  unit: '%'
  note: proposed share of the flat print that is shrinkable connector
- name: shell_span
  min: 45
  max: 90
  unit: mm
  note: proposed deployed shell footprint for a fingertip or palm cap
- name: heating_temperature
  min: 60
  max: 110
  unit: degC
  note: my proposal for PETG/PLA shrinkage; the source names heating temperature as
    a variable without values
- name: layer_thickness
  min: 0.1
  max: 0.3
  unit: mm
  note: named as one of the deformation drivers; no value range in the abstract
- name: print_speed
  min: null
  max: null
  unit: mm/s
  note: named as a deformation driver; no value in the abstract
references:
- doi: 10.1145/3778349
  arxiv: null
  title: 'FreeShell: A Context-Free 4D Printing Technique for Fabricating Complex
    3D Triangle Mesh Shells'
  year: 2026
  resolved: true
tags:
- conform
- wipe
confidence: 0.4
status: verified
restricted: false
notes: 'A fabrication method, not a biological mechanism, and the abstract reports
  no measured force, no dimensional accuracy number and no material, so fdm_evidence
  is empty by the brief''s rule and the build sits in other_print_evidence. Carded
  anyway because support-free concave shells are directly useful for wiping and scraping
  curved and concave surfaces, the stated gripper duty. Overlap: none of the existing
  bricks prints a curved shell without supports; it complements pad_plain and pad_core,
  which supply the contact face that such a shell would carry, and it shares flat-print-then-heat-deploy
  with the wave spring card. bio_scale_mm 50-200 mm is my assumption of demonstrated
  part scale, not a reported size; print_scale_mm 45-90 mm is a fingertip or palm
  cap. Doubt: a single-material shrink scheme needs a per-filament shrink calibration
  before it can hit a designed curvature, so this is a template-generating technique
  rather than a mechanism we can trust on the first print.'
provenance:
  query: 4D printed bistable shell PLA
  seed: s009
  source: openalex
  worker: s009
  batch: 4
---

# Shrink-tile self-forming shell

Organism: none (flat-printed triangle-tile shell with shrinkable connectors).

Structure. A flat print of rigid triangular tiles joined by narrow connectors, all one material, laid out by a mesh algorithm so that the connectors shrink on heating and pull the tiles into a designed doubly curved shell.

Function. Produces a freeform concave or anticlastic shell with no supports, no mould and little post-processing, which is the shape of a concave wiping pad or a fingertip cap for curved surfaces.

Mechanism. Thermal shrinkage of the connectors is the actuator: their contraction rotates and translates the tiles to the target mesh, so the curvature is programmed by layout rather than by printed-in residual strain. The tiles themselves stay dimensionally stable, so the shell keeps its face quality. The paper's motivation is robustness: deformation depends on printing speed, layer thickness and heating temperature and on the environment, and the layout algorithm is what keeps the result on target.

Scale: organism 50 to 200 mm; proposed brick 45 to 90 mm.

Other print evidence (not FDM):
- Flat-printed triangular tile mesh with shrinkable connectors in a single material, deployed by thermal shrinkage, printing process and filament not stated in the abstract, Yuan 2026

References:
- FreeShell: A Context-Free 4D Printing Technique for Fabricating Complex 3D Triangle Mesh Shells (2026), doi:10.1145/3778349

Notes. A fabrication method, not a biological mechanism, and the abstract reports no measured force, no dimensional accuracy number and no material, so fdm_evidence is empty by the brief's rule and the build sits in other_print_evidence. Carded anyway because support-free concave shells are directly useful for wiping and scraping curved and concave surfaces, the stated gripper duty. Overlap: none of the existing bricks prints a curved shell without supports; it complements pad_plain and pad_core, which supply the contact face that such a shell would carry, and it shares flat-print-then-heat-deploy with the wave spring card. bio_scale_mm 50-200 mm is my assumption of demonstrated part scale, not a reported size; print_scale_mm 45-90 mm is a fingertip or palm cap. Doubt: a single-material shrink scheme needs a per-filament shrink calibration before it can hit a designed curvature, so this is a template-generating technique rather than a mechanism we can trust on the first print.
