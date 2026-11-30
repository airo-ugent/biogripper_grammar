---
id: blk_printed_weave_with_warp_weft_anisotropy
name: Printed weave with warp-weft anisotropy
organism: None reported (FDM-printed textile surrogate in plain, twill and basket
  weave designs; no organism)
structure: 'A printed sheet built as an imitation fabric: interlacing warp and weft
  strands in a chosen weave pattern, so the part carries textile directions instead
  of printer layer directions.'
function: In the source it tunes strength and flexibility of a printed textile-like
  part independently. For a gripper it is a printable wipe or brush backing whose
  stiffness is graded by pattern rather than by wall thickness.
mechanism: Load along a strand direction is carried by continuous material, while
  load across the interlacings is much weaker, which is the warp/weft anisotropy the
  tensile tests show. Layer height was the dominant factor on strength and weave design
  the dominant factor on modulus, so twill with taller layers and a hotter nozzle
  came out most flexible and basket weave at moderate settings strongest. The consequence
  for a template is that the print direction must be declared, since the pad behaves
  differently along and across it.
bio_scale_mm:
- 40.0
- 80.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence:
- Woven-fabric structures printed in PLA filament on an FDM machine, tensile and flexural
  testing in warp and weft directions, Taguchi L9 over layer height and temperature,
  Adanur 2025
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: weave design
  min: null
  max: null
  unit: null
  note: plain, twill and basket compared; twill most flexible, basket strongest
- name: layer height
  min: null
  max: null
  unit: mm
  note: significant influence on strength; larger layer height gave more flexible
    twill, L9 levels not in the abstract
- name: nozzle temperature
  min: null
  max: null
  unit: C
  note: higher temperature with twill favoured flexibility; levels not in the abstract
- name: load direction relative to weave
  min: null
  max: null
  unit: deg
  note: warp versus weft, 0 and 90 deg; notable differences in mechanical behaviour
    reported
- name: tensile strength
  min: null
  max: null
  unit: MPa
  note: regression-optimal combinations identified in the paper, values not in the
    abstract
- name: flexural modulus
  min: null
  max: null
  unit: MPa
  note: governed mainly by weave design
references:
- doi: 10.63456/tsrj-1-1-17
  arxiv: null
  title: Optimization of design and FDM Process Parameters for Enhanced Mechanical
    Performance of 3D Printed Woven Fabric Structures
  year: 2025
  resolved: true
tags:
- conform
- stiffen
- wipe
- clean
confidence: 0.7
status: verified
restricted: false
notes: Overlaps blk_fdm_printed_tpu_woven_fabric_skin, which already prints a TPU
  weave; this card adds a second FDM material (PLA), the finding that layer height
  governs strength while weave design governs modulus, and the warp/weft anisotropy
  caution a template must carry. Abstract only, the OA link was not fetched, so no
  Taguchi levels or moduli could be quoted. No organism, so bio_scale_mm is an assumed
  specimen scale.
provenance:
  query: 3D printed hook array fabric attachment
  seed: p009
  source: s2
  worker: p009
  batch: 3
---

# Printed weave with warp-weft anisotropy

Organism: None reported (FDM-printed textile surrogate in plain, twill and basket weave designs; no organism).

Structure. A printed sheet built as an imitation fabric: interlacing warp and weft strands in a chosen weave pattern, so the part carries textile directions instead of printer layer directions.

Function. In the source it tunes strength and flexibility of a printed textile-like part independently. For a gripper it is a printable wipe or brush backing whose stiffness is graded by pattern rather than by wall thickness.

Mechanism. Load along a strand direction is carried by continuous material, while load across the interlacings is much weaker, which is the warp/weft anisotropy the tensile tests show. Layer height was the dominant factor on strength and weave design the dominant factor on modulus, so twill with taller layers and a hotter nozzle came out most flexible and basket weave at moderate settings strongest. The consequence for a template is that the print direction must be declared, since the pad behaves differently along and across it.

Scale: organism 40 to 80 mm; proposed brick 30 to 80 mm.

FDM evidence:
- Woven-fabric structures printed in PLA filament on an FDM machine, tensile and flexural testing in warp and weft directions, Taguchi L9 over layer height and temperature, Adanur 2025

References:
- Optimization of design and FDM Process Parameters for Enhanced Mechanical Performance of 3D Printed Woven Fabric Structures (2025), doi:10.63456/tsrj-1-1-17

Notes. Overlaps blk_fdm_printed_tpu_woven_fabric_skin, which already prints a TPU weave; this card adds a second FDM material (PLA), the finding that layer height governs strength while weave design governs modulus, and the warp/weft anisotropy caution a template must carry. Abstract only, the OA link was not fetched, so no Taguchi levels or moduli could be quoted. No organism, so bio_scale_mm is an assumed specimen scale.
