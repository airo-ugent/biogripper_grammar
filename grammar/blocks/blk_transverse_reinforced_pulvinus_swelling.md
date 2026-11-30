---
id: blk_transverse_reinforced_pulvinus_swelling
name: Transverse-reinforced pulvinus swelling sleeve
organism: Mimosa pudica L. pulvinus cortex and epidermis (Fabaceae)
structure: 'The outer sleeve of the pulvinus: flattened disk-like parenchyma cells
  whose walls carry aligned cellulose microfibrils with oblong, spindle-shaped primary
  pit fields, closed by an epidermis of oblong cells laid transverse to the organ''s
  long axis.'
function: It decides which way a volume change becomes a shape change, admitting axial
  extension and bending while resisting hoop expansion, so turgor differences give
  a directed bend instead of a symmetric puff.
mechanism: Reinforced wall directions are stiff, so swelling is channelled into the
  weak directions. The same constraint repeats at wall, cell, tissue and epidermal
  scales, so small anisotropic cell strains sum to organ-scale deformation. Isolating
  each level and swelling it osmotically, Sleboda et al. measured highly anisotropic
  tissue swelling and found the transverse-lobed epidermis adds much of the directional
  bias.
bio_scale_mm:
- 0.5
- 4.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- hydraulic
- pneumatic
- passive
parameters:
- name: reinforcement angle
  min: 0
  max: 90
  unit: deg
  note: print as straight-line infill or embedded filament angle; source gives direction,
    not value
- name: reinforcement spacing
  min: 0.4
  max: 3.0
  unit: mm
  note: proposed
- name: lobed-cell aspect ratio
  min: 1.5
  max: 6.0
  unit: ratio
  note: oblong spindle-shaped cells per Sleboda 2022; magnitude not stated
- name: lobe long-axis orientation
  min: 70
  max: 90
  unit: deg to organ axis
  note: epidermal cells reported transverse to the pulvinus long axis
- name: sleeve wall thickness
  min: 0.6
  max: 2.5
  unit: mm
  note: proposed
- name: pit window diameter
  min: 0.2
  max: 1.0
  unit: mm
  note: analogue of oblong primary pit fields as deliberate weak points; proposed
- name: constraint layers
  min: 1
  max: 4
  unit: count
  note: multiscale stacking; proposed
- name: swelling strain
  min: 2
  max: 20
  unit: percent
  note: proposed target for a fluid-filled printed sleeve
references:
- doi: 10.1101/2022.02.28.482281
  arxiv: null
  title: Multiscale structural anisotropy in pulvinus motor organs of the sensitive
    plant Mimosa pudica
  year: 2022
  resolved: true
tags:
- conform
- stiffen
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'This is a design rule rather than an actuator: the orientation of printed
  reinforcement steers an internal volume change into a chosen deformation, and it
  can be applied to the chambers of the other pulvinus cards. Overlap: blk_water_swollen_angled_fibre_helical_coil
  (status rejected in the batch-03 library) is the same anisotropic-reinforcement-plus-moisture
  principle but passive hygroscopic awn/pinecone bilayer; blk_infill_graded_tpu_friction_face
  uses infill anisotropy for friction grading, not swelling. No FDM or other printing
  evidence in this seed. All numeric ranges are proposals because the abstract reports
  orientation and cell shape, not millimetres; bio_scale_mm estimated.'
provenance:
  query: Mimosa pudica pulvinus
  seed: b019
  source: crossref
  worker: b019
  batch: 3
---

# Transverse-reinforced pulvinus swelling sleeve

Organism: Mimosa pudica L. pulvinus cortex and epidermis (Fabaceae).

Structure. The outer sleeve of the pulvinus: flattened disk-like parenchyma cells whose walls carry aligned cellulose microfibrils with oblong, spindle-shaped primary pit fields, closed by an epidermis of oblong cells laid transverse to the organ's long axis.

Function. It decides which way a volume change becomes a shape change, admitting axial extension and bending while resisting hoop expansion, so turgor differences give a directed bend instead of a symmetric puff.

Mechanism. Reinforced wall directions are stiff, so swelling is channelled into the weak directions. The same constraint repeats at wall, cell, tissue and epidermal scales, so small anisotropic cell strains sum to organ-scale deformation. Isolating each level and swelling it osmotically, Sleboda et al. measured highly anisotropic tissue swelling and found the transverse-lobed epidermis adds much of the directional bias.

Scale: organism 0.5 to 4 mm; proposed brick 20 to 60 mm.

References:
- Multiscale structural anisotropy in pulvinus motor organs of the sensitive plant Mimosa pudica (2022), doi:10.1101/2022.02.28.482281

Notes. This is a design rule rather than an actuator: the orientation of printed reinforcement steers an internal volume change into a chosen deformation, and it can be applied to the chambers of the other pulvinus cards. Overlap: blk_water_swollen_angled_fibre_helical_coil (status rejected in the batch-03 library) is the same anisotropic-reinforcement-plus-moisture principle but passive hygroscopic awn/pinecone bilayer; blk_infill_graded_tpu_friction_face uses infill anisotropy for friction grading, not swelling. No FDM or other printing evidence in this seed. All numeric ranges are proposals because the abstract reports orientation and cell shape, not millimetres; bio_scale_mm estimated.
