---
id: blk_stepped_sucker_negative_pressure_cup
name: Stepped sucker negative-pressure cup
organism: Octopoda (octopus), sucker architecture abstracted into a stepped conical
  cup; the device is a microneedle-style patch
structure: 'A stepped cone instead of a smooth dome: a central core seated inside
  concentric grooved steps of shrinking diameter, so the wall presents several sealing
  lines at several radii at once. In the source the core is a hyaluronic-acid tip
  loaded with hirudin, set in a methyl vinyl ether-co-maleic anhydride groove.'
function: Pressed onto skin it adheres strongly by pulling a vacuum as it recovers,
  and holds long enough to keep drug flowing against the skin's natural rebound; the
  reported adhesion came from a negative pressure of about 35.54 kPa.
mechanism: Each step is a short cup with its own seal, so compressing the device stores
  elastic energy over several radii and its return to shape increases the volume trapped
  behind those seals, dropping the pressure between device and surface. A leak at
  one step leaves the others loaded, so pull-off load is shared rather than lost in
  a single unzip.
bio_scale_mm:
- 1.0
- 10.0
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- vacuum
- host_jaw
parameters:
- name: step_count
  min: 2
  max: 5
  unit: count
  note: proposed; the source's stepped architecture is not dimensioned in the abstract
- name: step_height_mm
  min: 0.5
  max: 2.5
  unit: mm
  note: proposed; sets the recovery stroke that generates the negative pressure
- name: step_diam_ratio
  min: 0.5
  max: 0.9
  unit: ratio
  note: consecutive step diameters
- name: outer_diam_mm
  min: 8
  max: 30
  unit: mm
  note: proposed for a fingertip cup; the source device is a patch
- name: wall_mm
  min: 0.8
  max: 2.0
  unit: mm
  note: proposed TPU wall that stores the spring-back energy
- name: negative_pressure_kPa
  min: 35.54
  max: 35.54
  unit: kPa
  note: the only measured value in the source, at its own scale
references:
- doi: 10.1002/smll.202512693
  arxiv: null
  title: Stepped Octopus-Inspired Architecture Microneedles for Pulmonary Embolism
    Prevention
  year: 2026
  resolved: true
- doi: 10.1002/admt.202301387
  arxiv: null
  title: 'Bionic Adhesion Systems: From Natural Design to Artificial Application'
  year: 2023
  resolved: true
tags:
- adhere
- conform
- reach
- grasp
confidence: 0.5
status: verified
restricted: false
notes: 'Abstract only, no full text supplied for this hit. The only mechanical number
  reported is a negative pressure of about 35.54 kPa generated during application;
  the other headline, survival raised to 80 percent in a murine acute pulmonary-embolism
  model, is pharmacology and not a mechanical result. Materials are hyaluronic acid
  and PVM/MA and the fabrication process is not stated, so nothing printed goes in
  either evidence field; the transferable idea is the stepped-cone geometry alone,
  printable in TPU as a stack of shallow terraced cups. bio_scale_mm 1-10 mm is a
  placeholder: the source gives no octopus dimensions and its own device is sub-millimetre
  to a few millimetres, and the 35.54 kPa will not transfer to a 20-50 mm printed
  cup without remeasuring. The biological link is architectural (the abstract says
  octopus-inspired) and names no species, so the organism field says abstracted. Overlap:
  no existing sucker brick; pairs with the grooved micro-sucker card, which multiplies
  seals laterally while this one multiplies them in depth, and both could share one
  pull-off and leak-down rig.'
provenance:
  query: octopus sucker teeth gripper
  seed: c020
  source: openalex
  worker: c020
  batch: 4
---

# Stepped sucker negative-pressure cup

Organism: Octopoda (octopus), sucker architecture abstracted into a stepped conical cup; the device is a microneedle-style patch.

Structure. A stepped cone instead of a smooth dome: a central core seated inside concentric grooved steps of shrinking diameter, so the wall presents several sealing lines at several radii at once. In the source the core is a hyaluronic-acid tip loaded with hirudin, set in a methyl vinyl ether-co-maleic anhydride groove.

Function. Pressed onto skin it adheres strongly by pulling a vacuum as it recovers, and holds long enough to keep drug flowing against the skin's natural rebound; the reported adhesion came from a negative pressure of about 35.54 kPa.

Mechanism. Each step is a short cup with its own seal, so compressing the device stores elastic energy over several radii and its return to shape increases the volume trapped behind those seals, dropping the pressure between device and surface. A leak at one step leaves the others loaded, so pull-off load is shared rather than lost in a single unzip.

Scale: organism 1 to 10 mm; proposed brick 20 to 50 mm.

References:
- Stepped Octopus-Inspired Architecture Microneedles for Pulmonary Embolism Prevention (2026), doi:10.1002/smll.202512693
- Bionic Adhesion Systems: From Natural Design to Artificial Application (2023), doi:10.1002/admt.202301387

Notes. Abstract only, no full text supplied for this hit. The only mechanical number reported is a negative pressure of about 35.54 kPa generated during application; the other headline, survival raised to 80 percent in a murine acute pulmonary-embolism model, is pharmacology and not a mechanical result. Materials are hyaluronic acid and PVM/MA and the fabrication process is not stated, so nothing printed goes in either evidence field; the transferable idea is the stepped-cone geometry alone, printable in TPU as a stack of shallow terraced cups. bio_scale_mm 1-10 mm is a placeholder: the source gives no octopus dimensions and its own device is sub-millimetre to a few millimetres, and the 35.54 kPa will not transfer to a 20-50 mm printed cup without remeasuring. The biological link is architectural (the abstract says octopus-inspired) and names no species, so the organism field says abstracted. Overlap: no existing sucker brick; pairs with the grooved micro-sucker card, which multiplies seals laterally while this one multiplies them in depth, and both could share one pull-off and leak-down rig.
