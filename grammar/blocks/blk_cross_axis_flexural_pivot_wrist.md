---
id: blk_cross_axis_flexural_pivot_wrist
name: Cross-axis flexural pivot wrist
organism: Homo sapiens (radiocarpal condylar joint, hinge geometry abstracted)
structure: Two pairs of thin crossing beam hinges (bi-beams) sharing an axis region,
  so one monolithic part carries both wrist rotations with no pins, bearings or assembly;
  low-stiffness in bending and stiff in the transmitted directions.
function: Matches the human wrist arc, returns to neutral when unloaded, and stays
  free of friction and play because all motion is elastic strain in the beams rather
  than clearance between parts.
mechanism: 'Each beam pair is a leaf hinge whose torsional compliance comes from bending
  the beam, and the crossing of the two pairs decouples the two rotation axes. External
  forces would buckle those beams, so passive contact profiles are placed through
  the joint centroid by the bi-beam constraint model: the beams then see bending only
  and the travel stays repeatable at +/-80 deg. Tendon pulls on moment arms drive
  it; with no pull it is a passive centring joint.'
bio_scale_mm:
- 38.0
- 50.0
print_scale_mm:
- 50.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Monolithic two-DoF compliant wrist built as a single additive-manufactured component,
  material and machine not named in the abstract, Baggetta 2024
actuation:
- tendon
- passive
parameters:
- name: flexion/extension travel
  min: 40
  max: 80
  unit: deg per direction
  note: human +/-40 deg (Cappello 2023); the printed CAFP wrist measured +/-80 deg
    (Baggetta 2024)
- name: ulnar/radial travel
  min: 20
  max: 40
  unit: deg per direction
  note: +/-40 deg measured on the monolithic wrist (Baggetta 2024)
- name: beams per hinge axis
  min: null
  max: null
  unit: count
  note: the bi-beam constraint model is the synthesis method; the exact count is not
    in the abstract
- name: passive contact stop offset from beam centroid
  min: null
  max: null
  unit: mm
  note: the centroid approach prevents CAFP beam buckling under external force; value
    not reported, and it is the main knob for a build123d template
- name: hinge neck thickness
  min: null
  max: null
  unit: mm
  note: not reported; trades travel against load torque, and it is the feature an
    FDM print resolves worst
- name: unit outer diameter
  min: 38
  max: 50
  unit: mm
  note: anthropometric wrist envelope reported in Cappello 2023
references:
- doi: 10.1109/tmech.2023.3345215
  arxiv: null
  title: A Monolithic Cable-Driven Compliant Wrist for Prosthetic Arms
  year: 2024
  resolved: true
- doi: 10.1109/lra.2022.3208692
  arxiv: null
  title: A 2-Degree-of-Freedom Quasi-Passive Prosthetic Wrist With Two Levels of Compliance
  year: 2023
  resolved: true
tags:
- conform
- reach
- grasp
confidence: 0.8
status: verified
restricted: false
notes: 'Sizing: bio 38-50 mm is the anthropometric envelope of Cappello 2023 (the
  Baggetta abstract reports only range of motion, no mm). Print 50-90 mm so the same
  hinge works as a cobot wrist adapter between an iso50-class flange and a pad hub;
  the flexure necks stay above 1 mm at that scale. Library fit: this is the strongest
  candidate source card for the registry gap flexure (currently biology none, no source
  card) and a compliant sibling of wrist and dxl_wrist. Doubt: the abstract says additive
  manufacturing and single monolithic component without naming the process, so it
  goes under other_print_evidence and not FDM - do not upgrade that without the full
  text. Printing risk is layer-wise anisotropy and hinge fatigue: PETG or PLA hinges
  at this neck size are the uncertain part, TPU 95A the safer first coupon (a two-beam
  cross-axis coupon with an 8 mm neck is the test to run before committing a template).'
provenance:
  query: prosthetic wrist flexion passive compliant
  seed: s154
  source: s2
  worker: s154
  batch: 1
---

# Cross-axis flexural pivot wrist

Organism: Homo sapiens (radiocarpal condylar joint, hinge geometry abstracted).

Structure. Two pairs of thin crossing beam hinges (bi-beams) sharing an axis region, so one monolithic part carries both wrist rotations with no pins, bearings or assembly; low-stiffness in bending and stiff in the transmitted directions.

Function. Matches the human wrist arc, returns to neutral when unloaded, and stays free of friction and play because all motion is elastic strain in the beams rather than clearance between parts.

Mechanism. Each beam pair is a leaf hinge whose torsional compliance comes from bending the beam, and the crossing of the two pairs decouples the two rotation axes. External forces would buckle those beams, so passive contact profiles are placed through the joint centroid by the bi-beam constraint model: the beams then see bending only and the travel stays repeatable at +/-80 deg. Tendon pulls on moment arms drive it; with no pull it is a passive centring joint.

Scale: organism 38 to 50 mm; proposed brick 50 to 90 mm.

Other print evidence (not FDM):
- Monolithic two-DoF compliant wrist built as a single additive-manufactured component, material and machine not named in the abstract, Baggetta 2024

References:
- A Monolithic Cable-Driven Compliant Wrist for Prosthetic Arms (2024), doi:10.1109/tmech.2023.3345215
- A 2-Degree-of-Freedom Quasi-Passive Prosthetic Wrist With Two Levels of Compliance (2023), doi:10.1109/lra.2022.3208692

Notes. Sizing: bio 38-50 mm is the anthropometric envelope of Cappello 2023 (the Baggetta abstract reports only range of motion, no mm). Print 50-90 mm so the same hinge works as a cobot wrist adapter between an iso50-class flange and a pad hub; the flexure necks stay above 1 mm at that scale. Library fit: this is the strongest candidate source card for the registry gap flexure (currently biology none, no source card) and a compliant sibling of wrist and dxl_wrist. Doubt: the abstract says additive manufacturing and single monolithic component without naming the process, so it goes under other_print_evidence and not FDM - do not upgrade that without the full text. Printing risk is layer-wise anisotropy and hinge fatigue: PETG or PLA hinges at this neck size are the uncertain part, TPU 95A the safer first coupon (a two-beam cross-axis coupon with an 8 mm neck is the test to run before committing a template).
