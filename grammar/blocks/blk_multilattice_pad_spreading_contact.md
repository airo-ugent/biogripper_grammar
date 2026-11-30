---
id: blk_multilattice_pad_spreading_contact
name: Multilattice pad spreading contact sideways
organism: None (engineered multilayer TPU lattice skin; Bang 2026 reports no organism)
structure: 'A three-layer soft pad: an open four-pointed-star surface sheet, a bending-dominated
  diamond-strut infill, and a perforated grid base, printed as one TPU piece with
  magnets on the surface and Hall sensors underneath.'
function: It turns a local normal touch into a broad shallow deformation, so a sparse
  sensor array infers contact position and force over a large area with no blind spots,
  while the same layer acts as the cushion the gripper presses with.
mechanism: The star surface extends in plane under indentation instead of buckling,
  which is why a plain TPU skin wrinkle-locks its receptive field; the diamond infill
  then bends and hands the deformation to its neighbours so strain spreads laterally.
  Cell stiffness is tuned by strut thickness and is largely independent of cell resolution,
  and a 7.5 mm cell with a 2.5 mm connecting-part length was optimised exactly to
  keep the field wide without going too stretchy. Sensors sat at about 30 mm pitch
  on a 140 x 140 x 15 mm skin and still covered a 19 x 19 grid at 7.5 mm pitch.
bio_scale_mm:
- 7.5
- 140.0
print_scale_mm:
- 75.0
- 150.0
fdm_evidence: []
other_print_evidence:
- SLS-printed multilattice TPU (Formlabs TPU 90A powder on a Fuse 1+ 30W), 140 x 140
  x 15 mm, about 2 h, with unsintered powder as self-support and depowdering afterwards,
  Bang 2026
actuation:
- passive
- host_jaw
parameters:
- name: unit-cell pitch
  min: 7.5
  max: 7.5
  unit: mm
  note: fixed across all three layers (Bang 2026)
- name: connecting-part length of the surface star pattern
  min: 2.5
  max: 2.5
  unit: mm
  note: 'optimised for the 7.5 mm cell: longer confines deformation and shrinks the
    receptive field, shorter over-stretches and buckles'
- name: pad thickness through the three layers
  min: 15
  max: 15
  unit: mm
  note: total printed skin thickness
- name: surface-sheet aperture fraction
  min: null
  max: null
  unit: '%'
  note: four-pointed-star kirigami layout, no number given; this is the layer that
    must stay open to be FDM-printable
- name: infill strut thickness
  min: null
  max: null
  unit: mm
  note: stated as the tuning knob for stiffness, value not reported
- name: sensor pitch without blind spots
  min: 30
  max: 30
  unit: mm
  note: how far apart the readout can sit, i.e. the cost saving if the pad also senses
references:
- doi: 10.1109/icra57385.2026.11696460
  arxiv: '2605.28352'
  title: Magnet-Based Soft Robotic Skin Using a 3D-Printed Multi-Lattice Structure
    and CNN-Based Tactile Super-Resolution
  year: 2026
  resolved: true
tags:
- conform
- wipe
- clean
- grasp
- reach
confidence: 0.35
status: rejected
restricted: false
notes: 'Weak fit to this seed''s class - it is contact compliance and contact sensing,
  not adhesion - but it is the most useful negative result in the batch and belongs
  on the pad_pocket shelf. Overlap: pad_pocket (blk_human_palmar_pad_with_foam_core,
  Hall taxels), blk_monolithic_lattice_envelope_with_sensing, blk_monolithic_lattice_gripper_with_embedded_waveguides
  and blk_contact_area_reading_adhesive_fingertip; it adds measured cell, connector
  and sensor pitches and the fabrication warning. FDM evidence is empty because the
  source says the opposite: with dense enclosed internal features, fabrication on
  a common FDM printer is described as nearly impossible, so it went to SLS with powder
  as self-support - a diamond infill between two open layers is very likely a trapped-powder
  or trapped-support geometry for us. That is why confidence is 0.35: an FDM brick
  would need the infill opened up (extrude from one side, or print the layers as separate
  bonded sheets), which changes the very compliance being claimed. organism is None
  because the source reports none; bio_scale_mm [7.5, 140] therefore holds the printed
  cell pitch and skin footprint rather than a biological unit, and print_scale_mm
  [75, 150] is a palm or finger-of-gripper panel sized off the 140 mm specimen. arXiv
  id and DOI copied verbatim from the hit record; note both are dated 2026 and this
  may be a preprint-only venue. No embedded instructions found.'
provenance:
  query: lattice soft pad friction contact area printed
  seed: g035
  source: s2
  worker: g035
  batch: 3
---

# Multilattice pad spreading contact sideways

Organism: None (engineered multilayer TPU lattice skin; Bang 2026 reports no organism).

Structure. A three-layer soft pad: an open four-pointed-star surface sheet, a bending-dominated diamond-strut infill, and a perforated grid base, printed as one TPU piece with magnets on the surface and Hall sensors underneath.

Function. It turns a local normal touch into a broad shallow deformation, so a sparse sensor array infers contact position and force over a large area with no blind spots, while the same layer acts as the cushion the gripper presses with.

Mechanism. The star surface extends in plane under indentation instead of buckling, which is why a plain TPU skin wrinkle-locks its receptive field; the diamond infill then bends and hands the deformation to its neighbours so strain spreads laterally. Cell stiffness is tuned by strut thickness and is largely independent of cell resolution, and a 7.5 mm cell with a 2.5 mm connecting-part length was optimised exactly to keep the field wide without going too stretchy. Sensors sat at about 30 mm pitch on a 140 x 140 x 15 mm skin and still covered a 19 x 19 grid at 7.5 mm pitch.

Scale: organism 7.5 to 140 mm; proposed brick 75 to 150 mm.

Other print evidence (not FDM):
- SLS-printed multilattice TPU (Formlabs TPU 90A powder on a Fuse 1+ 30W), 140 x 140 x 15 mm, about 2 h, with unsintered powder as self-support and depowdering afterwards, Bang 2026

References:
- Magnet-Based Soft Robotic Skin Using a 3D-Printed Multi-Lattice Structure and CNN-Based Tactile Super-Resolution (2026), doi:10.1109/icra57385.2026.11696460

Notes. Weak fit to this seed's class - it is contact compliance and contact sensing, not adhesion - but it is the most useful negative result in the batch and belongs on the pad_pocket shelf. Overlap: pad_pocket (blk_human_palmar_pad_with_foam_core, Hall taxels), blk_monolithic_lattice_envelope_with_sensing, blk_monolithic_lattice_gripper_with_embedded_waveguides and blk_contact_area_reading_adhesive_fingertip; it adds measured cell, connector and sensor pitches and the fabrication warning. FDM evidence is empty because the source says the opposite: with dense enclosed internal features, fabrication on a common FDM printer is described as nearly impossible, so it went to SLS with powder as self-support - a diamond infill between two open layers is very likely a trapped-powder or trapped-support geometry for us. That is why confidence is 0.35: an FDM brick would need the infill opened up (extrude from one side, or print the layers as separate bonded sheets), which changes the very compliance being claimed. organism is None because the source reports none; bio_scale_mm [7.5, 140] therefore holds the printed cell pitch and skin footprint rather than a biological unit, and print_scale_mm [75, 150] is a palm or finger-of-gripper panel sized off the 140 mm specimen. arXiv id and DOI copied verbatim from the hit record; note both are dated 2026 and this may be a preprint-only venue. No embedded instructions found.
