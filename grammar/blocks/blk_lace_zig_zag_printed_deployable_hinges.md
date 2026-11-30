---
id: blk_lace_zig_zag_printed_deployable_hinges
name: Lace zig-zag printed deployable hinges
organism: none (FDM print-path strategy for deployable metamaterials)
structure: A single continuous zig-zag filament path laid down by fused deposition
  modelling, so the printed sheet is a cord of thread-like struts joined at hinge
  vertices rather than a filled lattice.
function: Prints compact millimetre-scale deployable structures that unfold under
  uniaxial tension into a mechanically stable cellular state, and carries load, absorbs
  impact and survives cycling once deployed.
mechanism: 'The vertices of the zig-zag act as plastic hinges: pulling along one axis
  rotates them and the ribbon deploys from compact to open, with the nonlinear deployment
  force predicted by the authors'' theoretical model. Spatially grading the path geometry
  makes only part of the sheet deploy, which is how they programme morphing shapes.
  The deployed state is a cellular solid, tested in compression, bending, impact and
  cyclic loading.'
bio_scale_mm:
- 1.0
- 10.0
print_scale_mm:
- 50.0
- 150.0
fdm_evidence:
- millimetre-scale deployable lace metamaterials with tunable zig-zag path geometry
  and graded variants, FDM filament (fused deposition modelling named in the abstract),
  Meng 2025
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: zig-zag segment length
  min: 2
  max: 20
  unit: mm
  note: proposed; the abstract's tunable path geometry, no values in the abstract
- name: zig-zag amplitude
  min: 1
  max: 10
  unit: mm
  note: proposed; sets deployed cell height
- name: hinge vertex radius
  min: 0.4
  max: 3
  unit: mm
  note: proposed; the hinge forms here, so it governs deployment load
- name: filament path width
  min: 0.4
  max: 2
  unit: mm
  note: proposed single-extrusion width; print quality varied with printing parameters
    in the study
- name: compactness (deployed/compact length)
  min: 1.5
  max: 10
  unit: ratio
  note: proposed; amplitude to segment-length ratio sets it
- name: gradient of geometry along sheet
  min: 0
  max: 100
  unit: '%'
  note: the abstract introduces spatial gradients for programmable morphing
- name: sheet size
  min: 50
  max: 150
  unit: mm
  note: proposed fingertip or palm-pad envelope
references:
- doi: 10.1080/17452759.2025.2590577
  arxiv: null
  title: Lace 3D printing for deployable mechanical metamaterials
  year: 2025
  resolved: true
tags:
- conform
- stiffen
- wipe
- reach
confidence: 0.85
status: verified
restricted: false
notes: 'Abstract only, but it is explicit that the process is fused deposition modelling
  with a continuous filament path, so this is the seed''s only printed-process brick
  and the highest-confidence card here. Overlap: no existing brick is a print-path
  strategy; the nearest are blk_heel_pad_compartmented_lattice (a filled lattice core
  for pad_plain) and blk_constant_force_tapered_waterbomb_panel (a foldable panel
  that deploys and then holds load). The new content is a single-extrusion zig-zag
  path that prints hinges rather than a lattice, which suits TPU sheets and a compact
  tool that opens against a concave bowl. bio_scale_mm is the source''s own ''millimetre-scale''
  description of the printed unit, stated as 1-10 mm; it is not an organism size,
  and the organism field is ''none'' per brief-02. Plastic-hinge deployment implies
  permanent set at the hinges, so a repeated deploy/release wiping pad needs the elastomeric
  variant; that is the main doubt.'
provenance:
  query: 3D printed bistable beam snap-through PETG
  seed: t019
  source: openalex
  worker: t019
  batch: 2
---

# Lace zig-zag printed deployable hinges

Organism: none (FDM print-path strategy for deployable metamaterials).

Structure. A single continuous zig-zag filament path laid down by fused deposition modelling, so the printed sheet is a cord of thread-like struts joined at hinge vertices rather than a filled lattice.

Function. Prints compact millimetre-scale deployable structures that unfold under uniaxial tension into a mechanically stable cellular state, and carries load, absorbs impact and survives cycling once deployed.

Mechanism. The vertices of the zig-zag act as plastic hinges: pulling along one axis rotates them and the ribbon deploys from compact to open, with the nonlinear deployment force predicted by the authors' theoretical model. Spatially grading the path geometry makes only part of the sheet deploy, which is how they programme morphing shapes. The deployed state is a cellular solid, tested in compression, bending, impact and cyclic loading.

Scale: organism 1 to 10 mm; proposed brick 50 to 150 mm.

FDM evidence:
- millimetre-scale deployable lace metamaterials with tunable zig-zag path geometry and graded variants, FDM filament (fused deposition modelling named in the abstract), Meng 2025

References:
- Lace 3D printing for deployable mechanical metamaterials (2025), doi:10.1080/17452759.2025.2590577

Notes. Abstract only, but it is explicit that the process is fused deposition modelling with a continuous filament path, so this is the seed's only printed-process brick and the highest-confidence card here. Overlap: no existing brick is a print-path strategy; the nearest are blk_heel_pad_compartmented_lattice (a filled lattice core for pad_plain) and blk_constant_force_tapered_waterbomb_panel (a foldable panel that deploys and then holds load). The new content is a single-extrusion zig-zag path that prints hinges rather than a lattice, which suits TPU sheets and a compact tool that opens against a concave bowl. bio_scale_mm is the source's own 'millimetre-scale' description of the printed unit, stated as 1-10 mm; it is not an organism size, and the organism field is 'none' per brief-02. Plastic-hinge deployment implies permanent set at the hinges, so a repeated deploy/release wiping pad needs the elastomeric variant; that is the main doubt.
