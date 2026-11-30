---
id: blk_intervertebral_disc_lattice_cored_shock
name: Intervertebral disc lattice-cored shock absorber
organism: 'Mammalia intervertebral disc (Homo sapiens lumbar disc as the implant target:
  annulus fibrosus ring enclosing the nucleus pulposus)'
structure: 'A disc-shaped compliant body: a triply-periodic gyroid lattice core filling
  a closed cylindrical shell whose thin continuous outer wall constrains the core
  the way the annulus fibrosus confines the gel nucleus. The source prints it as one
  FDM part in TPU, Ø50 mm by 10 mm.'
function: 'In the animal the disc is the spine''s spaced shock absorber: it spreads
  compressive load between vertebrae, returns stored energy on unloading, and still
  permits segmental bending. Degeneration and fluid loss in the fibrous ring is what
  degrades that damping, which is the function the printed disc is trying to restore.'
mechanism: 'Under compression the lattice struts bend and progressively buckle, so
  force rises steeply with strain while the closed skin carries the lateral hoop load
  and stops the core bulging out. The open minimal surface recovers when the platen
  releases and dissipates energy as hysteresis. Peak force is set by three independent
  knobs the source varied on the same body: cell volume, strut wall and skin wall.'
bio_scale_mm:
- 10.0
- 50.0
print_scale_mm:
- 10.0
- 50.0
fdm_evidence:
- Gyroid-cored discs Ø50 x 10 mm, four commercial TPU filaments (Extrudr FlexSemiSoft,
  GEEETECH TPU, SUNLU TPU, OVERTURE TPU), FDM, Hippel 2025
- Tensile coupons 5A to DIN EN ISO 527-1, same four TPU filaments, FDM, Hippel 2025
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: gyroid unit-cell volume
  min: 4
  max: 10
  unit: mm^3
  note: source grid runs 10 mm^3 coarsest to 4 mm^3 finest
- name: gyroid strut wall thickness
  min: 0.5
  max: 1.0
  unit: mm
  note: varied independently of cell volume
- name: outer skin wall thickness
  min: 0.4
  max: 0.8
  unit: mm
  note: the annulus analogue; the confining element
- name: body diameter
  min: 20
  max: 50
  unit: mm
  note: source fixed 50 mm to match an artificial disc; a gripper pad spacer or wrist
    disc can shrink toward 20 mm
- name: uncompressed body height
  min: 5
  max: 10
  unit: mm
  note: source 10 mm
- name: working compressive strain
  min: 50
  max: 50
  unit: '%'
  note: every specimen was crushed to 50% of height and the force-deformation curve
    recorded
- name: peak compressive force
  min: 4000
  max: 7500
  unit: N
  note: target window carried over from the group's earlier project; at most three
    of the 36 settings per filament landed inside it
references:
- doi: 10.20944/preprints202512.0888.v1
  arxiv: null
  title: Potential Applications of Additive Manufacturing in Intervertebral Disc Replacement
    Using Gyroid Structures with Various TPU Filaments
  year: 2025
  resolved: true
- doi: 10.21203/rs.3.rs-6954366/v1
  arxiv: null
  title: 'Potential Applications of Additive Manufacturing in Intervertebral Disc
    Replacement: A Study on Gyroid Structures Using Different TPU Filaments'
  year: 2025
  resolved: true
tags:
- conform
- stiffen
- wipe
- clean
confidence: 0.8
status: verified
restricted: false
notes: 'Overlaps blk_buckling_free_low_density_gyroid_tpu and blk_co_printed_pla_tpu_gyroid_graded_core
  (both already printed-TPU gyroid cores), and sits next to blk_printed_shear_pad_compliant_wrist_disc
  and blk_graded_density_printed_joint_carrier (trabecular bone). What it adds is
  a quantitative FDM window on one body: cell volume 4-10 mm^3 with strut 0.5-1.0
  mm AND a separate skin wall 0.4-0.8 mm, plus the measured 50%-compression force
  target of 4000-7500 N. print_scale_mm is taken straight from the printed part (Ø50
  x 10 mm), which already lies inside the 5-150 mm brick band, so no scaling judgement
  was needed. Doubts: both records are preprints (Research Square and Preprints.org)
  of the same study, so deduplicate before promotion; the abstract reports that most
  of the 36 settings per filament MISSED the force window, so the recipe is not a
  validated one; and the four-filament comparison shows that nominally similar TPU
  filaments from different vendors do not land on the same stiffness, meaning a brick
  template must be recalibrated per filament batch. No full text was available for
  this seed, so every number here is from the abstract.'
provenance:
  query: TPU brush filaments
  seed: rt008
  source: crossref
  worker: rt008
  batch: 3
---

# Intervertebral disc lattice-cored shock absorber

Organism: Mammalia intervertebral disc (Homo sapiens lumbar disc as the implant target: annulus fibrosus ring enclosing the nucleus pulposus).

Structure. A disc-shaped compliant body: a triply-periodic gyroid lattice core filling a closed cylindrical shell whose thin continuous outer wall constrains the core the way the annulus fibrosus confines the gel nucleus. The source prints it as one FDM part in TPU, Ø50 mm by 10 mm.

Function. In the animal the disc is the spine's spaced shock absorber: it spreads compressive load between vertebrae, returns stored energy on unloading, and still permits segmental bending. Degeneration and fluid loss in the fibrous ring is what degrades that damping, which is the function the printed disc is trying to restore.

Mechanism. Under compression the lattice struts bend and progressively buckle, so force rises steeply with strain while the closed skin carries the lateral hoop load and stops the core bulging out. The open minimal surface recovers when the platen releases and dissipates energy as hysteresis. Peak force is set by three independent knobs the source varied on the same body: cell volume, strut wall and skin wall.

Scale: organism 10 to 50 mm; proposed brick 10 to 50 mm.

FDM evidence:
- Gyroid-cored discs Ø50 x 10 mm, four commercial TPU filaments (Extrudr FlexSemiSoft, GEEETECH TPU, SUNLU TPU, OVERTURE TPU), FDM, Hippel 2025
- Tensile coupons 5A to DIN EN ISO 527-1, same four TPU filaments, FDM, Hippel 2025

References:
- Potential Applications of Additive Manufacturing in Intervertebral Disc Replacement Using Gyroid Structures with Various TPU Filaments (2025), doi:10.20944/preprints202512.0888.v1
- Potential Applications of Additive Manufacturing in Intervertebral Disc Replacement: A Study on Gyroid Structures Using Different TPU Filaments (2025), doi:10.21203/rs.3.rs-6954366/v1

Notes. Overlaps blk_buckling_free_low_density_gyroid_tpu and blk_co_printed_pla_tpu_gyroid_graded_core (both already printed-TPU gyroid cores), and sits next to blk_printed_shear_pad_compliant_wrist_disc and blk_graded_density_printed_joint_carrier (trabecular bone). What it adds is a quantitative FDM window on one body: cell volume 4-10 mm^3 with strut 0.5-1.0 mm AND a separate skin wall 0.4-0.8 mm, plus the measured 50%-compression force target of 4000-7500 N. print_scale_mm is taken straight from the printed part (Ø50 x 10 mm), which already lies inside the 5-150 mm brick band, so no scaling judgement was needed. Doubts: both records are preprints (Research Square and Preprints.org) of the same study, so deduplicate before promotion; the abstract reports that most of the 36 settings per filament MISSED the force window, so the recipe is not a validated one; and the four-filament comparison shows that nominally similar TPU filaments from different vendors do not land on the same stiffness, meaning a brick template must be recalibrated per filament batch. No full text was available for this seed, so every number here is from the abstract.
