---
id: blk_co_printed_pla_tpu_gyroid_graded_core
name: Co-printed PLA-TPU gyroid graded core
organism: None reported (triply periodic minimal-surface lattice; engineering study,
  no organism in the source)
structure: 'A gyroid network of interlocking channels printed with two filaments in
  one job: stiff PLA regions and soft TPU regions woven together inside the same cellular
  body. Each material region is assigned its own properties, so the print is a single
  part with a designed soft-hard boundary.'
function: 'No organism. For a gripper it lets one printed body carry a stiffness map:
  local elastic modulus, yield stress and energy absorption land between the all-PLA
  and all-TPU gyroids, chosen by material ratio instead of by assembling several bricks.'
mechanism: The gyroid's continuous, interconnected sheet spreads deformation through
  the whole cell, so response scales with relative density. Splitting the same gyroid
  into a PLA region and a TPU region makes the composite properties intermediate between
  the two single-material gyroids, and relative density plus the TPU-to-PLA ratio
  are the two control knobs. A tetrahedral FEA mesh per material region was built
  to predict that nonlinear response, which is exactly the model a parameterised brick
  template needs.
bio_scale_mm:
- 1.0
- 80.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence:
- Multi-material gyroid lattices, PLA and TPU filaments in a single FDM build, Teawdeswan
  2024
- Low-density BCC lattices at 5/10/15% relative density, ABS filament, Parodo 2025
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: relative density
  min: 10
  max: null
  unit: '%'
  note: primary stiffness knob for gyroids (Teawdeswan 2024, no numbers in the abstract);
    the 10% floor is my reading of the ABS printing study, where 5% showed strut waviness
    and layer misalignment (Parodo 2025)
- name: TPU to PLA material ratio
  min: null
  max: null
  unit: ratio
  note: second knob; moves modulus, yield stress and energy absorption between the
    single-material limits (Teawdeswan 2024)
- name: gyroid cell size
  min: null
  max: null
  unit: mm
  note: not reported; must stay coarse enough for a 0.4 mm class bead to trace the
    minimal surface
- name: sheet thickness
  min: null
  max: null
  unit: mm
  note: not reported; in FDM it is quantised by extrusion width, which is why low-density
    TPMS prints drift from CAD
- name: material-region layout
  min: null
  max: null
  unit: type
  note: interpenetrating channels versus shell/core split of a cell; the source describes
    dividing the gyroid into two material regions without giving layouts
references:
- doi: 10.1115/msec2024-124099
  arxiv: null
  title: Numerical Simulation of Multi-Material Gyroid Structures Made by Fused Deposition
    Modeling
  year: 2024
  resolved: true
- doi: 10.3390/ma18071679
  arxiv: null
  title: Evaluation of the Accuracy of a Fused Deposition Modeling Process in the
    Production of Low-Density ABS Lattice Structures
  year: 2025
  resolved: true
tags:
- stiffen
- conform
- grasp
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: mechanism family of ''Elephant-trunk tapered TPMS lattice body'',
  ''Heel-pad compartmented lattice'' and ''Monolithic lattice envelope with sensing'';
  the new content is that softness grading becomes a dual-nozzle print setting rather
  than a separate brick, with a two-region FEA method already published. Doubts: this
  is a conference paper (IMECE volume 1) and I saw only its abstract, which reports
  simulation targets, not measured moduli, so the intermediate-property claim is modelled
  rather than tested; PLA-TPU interfacial bonding and purge/ooze between the two filaments
  are the practical risks for a load-bearing finger core. bio_scale_mm is again part
  scale, not anatomy: no organism is reported and the sources give no absolute cell
  dimensions, so [1, 80] is my proposal for cell-to-segment size.'
provenance:
  query: printed hair structures fused deposition modeling TPU
  seed: t011
  source: s2
  worker: t011
  batch: 2
---

# Co-printed PLA-TPU gyroid graded core

Organism: None reported (triply periodic minimal-surface lattice; engineering study, no organism in the source).

Structure. A gyroid network of interlocking channels printed with two filaments in one job: stiff PLA regions and soft TPU regions woven together inside the same cellular body. Each material region is assigned its own properties, so the print is a single part with a designed soft-hard boundary.

Function. No organism. For a gripper it lets one printed body carry a stiffness map: local elastic modulus, yield stress and energy absorption land between the all-PLA and all-TPU gyroids, chosen by material ratio instead of by assembling several bricks.

Mechanism. The gyroid's continuous, interconnected sheet spreads deformation through the whole cell, so response scales with relative density. Splitting the same gyroid into a PLA region and a TPU region makes the composite properties intermediate between the two single-material gyroids, and relative density plus the TPU-to-PLA ratio are the two control knobs. A tetrahedral FEA mesh per material region was built to predict that nonlinear response, which is exactly the model a parameterised brick template needs.

Scale: organism 1 to 80 mm; proposed brick 30 to 90 mm.

FDM evidence:
- Multi-material gyroid lattices, PLA and TPU filaments in a single FDM build, Teawdeswan 2024
- Low-density BCC lattices at 5/10/15% relative density, ABS filament, Parodo 2025

References:
- Numerical Simulation of Multi-Material Gyroid Structures Made by Fused Deposition Modeling (2024), doi:10.1115/msec2024-124099
- Evaluation of the Accuracy of a Fused Deposition Modeling Process in the Production of Low-Density ABS Lattice Structures (2025), doi:10.3390/ma18071679

Notes. Overlap: mechanism family of 'Elephant-trunk tapered TPMS lattice body', 'Heel-pad compartmented lattice' and 'Monolithic lattice envelope with sensing'; the new content is that softness grading becomes a dual-nozzle print setting rather than a separate brick, with a two-region FEA method already published. Doubts: this is a conference paper (IMECE volume 1) and I saw only its abstract, which reports simulation targets, not measured moduli, so the intermediate-property claim is modelled rather than tested; PLA-TPU interfacial bonding and purge/ooze between the two filaments are the practical risks for a load-bearing finger core. bio_scale_mm is again part scale, not anatomy: no organism is reported and the sources give no absolute cell dimensions, so [1, 80] is my proposal for cell-to-segment size.
