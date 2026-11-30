---
id: blk_elongate_by_narrowing_constant_volume
name: Elongate by narrowing, constant volume
organism: Octopus vulgaris (common octopus) arm
structure: Nearly incompressible muscle tissue laid as alternating transverse and
  longitudinal layers, cuffed by a helical oblique tunic, around the central nerve
  cord; the same cross-sectional layout is conserved all along the tapering arm.
function: On top of bend propagation, the part of the arm behind the bend lengthens
  - on average by a strain of 0.57 and in some movements up to 1.8 - so the tip covers
  distance by becoming longer and thinner rather than by unfolding a joint.
mechanism: Contracting the transverse layers squeezes the constant-volume tissue and
  the only way left for it to go is along the axis, giving elongation with a diameter
  drop; contracting the longitudinal layers does the opposite, shortening and broadening.
  The dynamical model finds that the observed elongation needs the longitudinal force
  to stay far below the transverse force, so the ratio between the two opposing sets
  is what selects elongating-versus-stiffening behaviour, and the arm must still pull
  with tens of newtons while doing it.
bio_scale_mm:
- 10.0
- 250.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence:
- low-hardness silicone arm segments that lengthen and shorten, cast in 3D-printed
  two-part moulds, mould print process unstated (Papadakis 2024)
actuation:
- tendon
- servo
- pneumatic
parameters:
- name: elongation by transverse contraction
  min: 70
  max: 70
  unit: '%'
  note: in tandem with the 23% diameter reduction (Margheri 2012)
- name: diameter reduction during elongation
  min: 23
  max: 23
  unit: '%'
  note: (Margheri 2012)
- name: elongation strain along the arm
  min: 0.16
  max: 1.8
  unit: ratio
  note: mean 0.57 +/- 0.41 over 64 movements, ranging from -0.12 (shortening) up to
    1.8 (Hanassy 2015)
- name: mean pulling force
  min: 40
  max: 40
  unit: N
  note: whole-arm pull measured in vivo (Margheri 2012)
- name: active shortening
  min: 20
  max: 20
  unit: '%'
  note: mean, occurring at 17.1 mm/s (Margheri 2012)
- name: longitudinal stiffening rate
  min: 2
  max: 2
  unit: N/(mm s)
  note: as high as this in the reaching arm (Margheri 2012)
- name: printed core diameter
  min: 8
  max: 15
  unit: mm
  note: proposal, bracketing the 10 mm biological arm diameter at the driven site
references:
- doi: 10.1088/1748-3182/7/2/025004
  arxiv: null
  title: 'Soft robotic arm inspired by the octopus: I. From biological functions to
    artificial requirements'
  year: 2012
  resolved: true
- doi: 10.1088/1748-3190/10/3/035001
  arxiv: null
  title: Stereotypical reaching movements of the octopus involve both bend propagation
    and arm elongation
  year: 2015
  resolved: true
- doi: 10.3390/biomimetics9120773
  arxiv: null
  title: An Octopus-Inspired Soft Pneumatic Robotic Arm
  year: 2024
  resolved: true
- doi: 10.1088/1748-3182/7/2/025005
  arxiv: null
  title: 'Soft-robotic arm inspired by the octopus: II. From artificial requirements
    to innovative technological solutions'
  year: 2012
  resolved: true
tags:
- reach
- stiffen
- conform
confidence: 0.45
status: verified
restricted: false
notes: 'Overlap: blk_tendon_compressed_tongue_hydrostat, blk_elephant_trunk_muscular_hydrostat,
  blk_log_spiral, and the parked blk_cavity_free_muscular_hydrostat_body. What this
  card adds is the numeric shape budget (70% longer with 23% narrower, strains to
  1.8, 40 N, 2 N/(mm s)) which the earlier architecture cards do not carry, plus the
  design rule that the longitudinal pull must stay well below the transverse squeeze
  or the segment will shorten instead of reaching. Brick idea: a soft TPU core inside
  a counter-helical printed sleeve whose hoop diameter closes when one tendon is pulled,
  so the same input elongates and axially stiffens the segment; PETG for the sleeve,
  TPU for the core. Main doubt: printed TPU is not an incompressible coupled body,
  so a real constant-volume wall means either a closed bladder (then it is hydraulic,
  not FDM-only) or a dense fibre bundle that bulges into the sleeve; the elongation
  figures are also from a wet, buoyant animal, so the force side will not scale down.
  Print scale 60-150 mm keeps the 8-15 mm core printable in one pass with a printed
  sleeve over it. Only moulds are printed in Papadakis 2024, so nothing goes in fdm_evidence;
  Mazzolai 2012 II reports soft materials, mechanisms and actuators matching the biological
  compliance, elongation and force but names no process, so it is cited for the requirement
  only and contributes no print evidence.'
provenance:
  query: octopus arm stiffening reaching
  seed: j028
  source: openalex
  worker: j028
  batch: 3
---

# Elongate by narrowing, constant volume

Organism: Octopus vulgaris (common octopus) arm.

Structure. Nearly incompressible muscle tissue laid as alternating transverse and longitudinal layers, cuffed by a helical oblique tunic, around the central nerve cord; the same cross-sectional layout is conserved all along the tapering arm.

Function. On top of bend propagation, the part of the arm behind the bend lengthens - on average by a strain of 0.57 and in some movements up to 1.8 - so the tip covers distance by becoming longer and thinner rather than by unfolding a joint.

Mechanism. Contracting the transverse layers squeezes the constant-volume tissue and the only way left for it to go is along the axis, giving elongation with a diameter drop; contracting the longitudinal layers does the opposite, shortening and broadening. The dynamical model finds that the observed elongation needs the longitudinal force to stay far below the transverse force, so the ratio between the two opposing sets is what selects elongating-versus-stiffening behaviour, and the arm must still pull with tens of newtons while doing it.

Scale: organism 10 to 250 mm; proposed brick 60 to 150 mm.

Other print evidence (not FDM):
- low-hardness silicone arm segments that lengthen and shorten, cast in 3D-printed two-part moulds, mould print process unstated (Papadakis 2024)

References:
- Soft robotic arm inspired by the octopus: I. From biological functions to artificial requirements (2012), doi:10.1088/1748-3182/7/2/025004
- Stereotypical reaching movements of the octopus involve both bend propagation and arm elongation (2015), doi:10.1088/1748-3190/10/3/035001
- An Octopus-Inspired Soft Pneumatic Robotic Arm (2024), doi:10.3390/biomimetics9120773
- Soft-robotic arm inspired by the octopus: II. From artificial requirements to innovative technological solutions (2012), doi:10.1088/1748-3182/7/2/025005

Notes. Overlap: blk_tendon_compressed_tongue_hydrostat, blk_elephant_trunk_muscular_hydrostat, blk_log_spiral, and the parked blk_cavity_free_muscular_hydrostat_body. What this card adds is the numeric shape budget (70% longer with 23% narrower, strains to 1.8, 40 N, 2 N/(mm s)) which the earlier architecture cards do not carry, plus the design rule that the longitudinal pull must stay well below the transverse squeeze or the segment will shorten instead of reaching. Brick idea: a soft TPU core inside a counter-helical printed sleeve whose hoop diameter closes when one tendon is pulled, so the same input elongates and axially stiffens the segment; PETG for the sleeve, TPU for the core. Main doubt: printed TPU is not an incompressible coupled body, so a real constant-volume wall means either a closed bladder (then it is hydraulic, not FDM-only) or a dense fibre bundle that bulges into the sleeve; the elongation figures are also from a wet, buoyant animal, so the force side will not scale down. Print scale 60-150 mm keeps the 8-15 mm core printable in one pass with a printed sleeve over it. Only moulds are printed in Papadakis 2024, so nothing goes in fdm_evidence; Mazzolai 2012 II reports soft materials, mechanisms and actuators matching the biological compliance, elongation and force but names no process, so it is cited for the requirement only and contributes no print evidence.
