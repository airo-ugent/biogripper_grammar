---
id: blk_rolling_contact_flexure_knee_hinge
name: Rolling-contact flexure knee hinge
organism: Homo sapiens (human femorotibial knee); CORE/D-CORE compliant abstraction
structure: Two rigid cylindrical cams, one keyed into each link, held in surface contact
  and joined by thin elastic bands that stand in for the cruciate and collateral ligaments.
  Offsetting the distal cam's axis sideways and shrinking its diameter makes the hinge
  one-sided, and a standard prosthetic pyramid adapter sits on the proximal cam as
  the mounting interface.
function: 'In the leg, rolling contact with the ligaments taking up the slack lets
  the knee flex far past a hinge line without the bones sliding apart. In the machine
  version it replaces a pin hinge: no bearing, no lubrication, no clearance backlash,
  and the joint pulls itself back to its rest angle.'
mechanism: Because the load path is a rolling contact instead of a pivot, the instantaneous
  centre sits on the moving contact line and sliding friction and wear drop. The bands
  stretch and bend as the cams roll and store the energy that returns the joint to
  zero; too thick and the joint stiffens or the bands crack where they anchor into
  the cams, too thin and the zero position drifts. Shifting one cam axis off the other
  and making it three-quarters the diameter concentrates band strain on the side the
  joint should not bend, so the travel limit comes from geometry rather than from
  a stop.
bio_scale_mm:
- 60.0
- 120.0
print_scale_mm:
- 25.0
- 80.0
fdm_evidence:
- 'Rolling-contact compliant prosthetic knee joint printed as one piece by multi-material
  FDM: PET-G cylindrical cams, PA12+GF15 (nylon with 15% glass fibre) flexure bands,
  0.4 mm nozzle, 0.2 mm layer height, 100% infill with toolpaths aligned along the
  band and reduced print speed for the filled nylon; Kowalik et al. 2025'
other_print_evidence: []
actuation:
- passive
- servo
parameters:
- name: band_thickness_mm
  min: 1.0
  max: 1.5
  unit: mm
  note: 'best of a 0.5-2.5 mm sweep: no failure after about 300 cycles and enough
    stiffness to return to zero; 1.5-2.5 mm cracked at the cam anchors in 70-100 cycles;
    0.5-1.0 mm held no stable zero position'
- name: band_width_mm
  min: 8
  max: 15
  unit: mm
  note: width had no effect on breaking resistance, but above 10 mm the joint resisted
    twisting
- name: cam_axis_offset_mm
  min: 0
  max: 15
  unit: mm
  note: asymmetry that protects the bands from over-bending; the 15 mm value was chosen
    experimentally
- name: distal_to_proximal_cam_diameter_ratio
  min: 0.75
  max: 1.0
  unit: null
  note: shrinking the distal cam to 3/4 of the proximal one set the flexion stop
- name: flexion_limit_deg
  min: 130
  max: 142
  unit: deg
  note: 142 deg is the value the source takes as the standard knee-prosthesis maximum;
    the symmetric joint already over-bended at 130 deg
- name: layer_height_mm
  min: 0.2
  max: 0.2
  unit: mm
  note: with a 0.4 mm nozzle; toolpaths run along the band length so the fibres carry
    the band strain
- name: infill_pct
  min: 100
  max: 100
  unit: '%'
  note: compliant components printed solid
- name: cam_spacing_mm
  min: null
  max: null
  unit: mm
  note: a gap has to be left between the cams once the bands are thickened, or the
    joint turns rigid and loses rotation; value not reported
references:
- doi: 10.14313/jamris-2025-028
  arxiv: null
  title: A Kinematic Prototype of a Compliant Artificial Prosthetic Knee Joint
  year: 2025
  resolved: true
- doi: 10.3390/machines13110997
  arxiv: null
  title: Biomimetic Design and Optimization of a Rolling-Gear Knee Exoskeleton for
    High Kinematic Fidelity and Efficiency
  year: 2025
  resolved: true
- doi: 10.1109/southeastcon63549.2026.11476550
  arxiv: null
  title: Design and Preliminary Evaluation of a Compliant Rolling-Contact Bipedal
    Robot Guided by Human Motion Data
  year: 2026
  resolved: true
tags:
- conform
- grasp
- reach
confidence: 0.8
status: promoted
restricted: false
notes: 'Best source card this seed offers for the library brick `flexure` (currently
  a compliant-mechanism hinge with no source card): it is a flexure-band hinge that
  additionally removes the pin, and it comes with a printed parameter sweep. Overlaps
  `dxl_joint` if the proximal cam is bolted to a servo horn, and the pyramid adapter
  on that cam is the same job as our `iso50`/`dg2f_tip` interfaces. bio_scale_mm is
  my estimate, not a source figure - no text in this seed reports anatomical knee
  dimensions. print_scale_mm is also proposed rather than reported: the paper printed
  a knee-sized joint but gives no cam diameters, so I chose a two-segment-finger or
  wrist envelope that keeps its 8-15 mm band widths and 1-1.5 mm band thicknesses
  printable on a 0.4 mm nozzle. Two caveats: the working bands were glass-filled nylon,
  outside our TPU/PETG/PLA set, and a TPU 95A band at 1-1.5 mm will be far softer
  than PA12+GF15, so the thickness sweep must be redone; and ~300 cycles to first
  cracking is thin for a gripper cycled all day. The SoutheastCon 2026 hit is the
  same pattern in a monolithic one-piece leg with a compliant rolling knee and compliant
  foot (abstract only, no dimensions, no printing claim) - the closest thing here
  to printing a whole finger as one part, and a lead worth pulling.'
provenance:
  query: rolling contact knee joint robot servo
  seed: s170
  source: s2
  worker: s170
  batch: 1
---

# Rolling-contact flexure knee hinge

Organism: Homo sapiens (human femorotibial knee); CORE/D-CORE compliant abstraction.

Structure. Two rigid cylindrical cams, one keyed into each link, held in surface contact and joined by thin elastic bands that stand in for the cruciate and collateral ligaments. Offsetting the distal cam's axis sideways and shrinking its diameter makes the hinge one-sided, and a standard prosthetic pyramid adapter sits on the proximal cam as the mounting interface.

Function. In the leg, rolling contact with the ligaments taking up the slack lets the knee flex far past a hinge line without the bones sliding apart. In the machine version it replaces a pin hinge: no bearing, no lubrication, no clearance backlash, and the joint pulls itself back to its rest angle.

Mechanism. Because the load path is a rolling contact instead of a pivot, the instantaneous centre sits on the moving contact line and sliding friction and wear drop. The bands stretch and bend as the cams roll and store the energy that returns the joint to zero; too thick and the joint stiffens or the bands crack where they anchor into the cams, too thin and the zero position drifts. Shifting one cam axis off the other and making it three-quarters the diameter concentrates band strain on the side the joint should not bend, so the travel limit comes from geometry rather than from a stop.

Scale: organism 60 to 120 mm; proposed brick 25 to 80 mm.

FDM evidence:
- Rolling-contact compliant prosthetic knee joint printed as one piece by multi-material FDM: PET-G cylindrical cams, PA12+GF15 (nylon with 15% glass fibre) flexure bands, 0.4 mm nozzle, 0.2 mm layer height, 100% infill with toolpaths aligned along the band and reduced print speed for the filled nylon; Kowalik et al. 2025

References:
- A Kinematic Prototype of a Compliant Artificial Prosthetic Knee Joint (2025), doi:10.14313/jamris-2025-028
- Biomimetic Design and Optimization of a Rolling-Gear Knee Exoskeleton for High Kinematic Fidelity and Efficiency (2025), doi:10.3390/machines13110997
- Design and Preliminary Evaluation of a Compliant Rolling-Contact Bipedal Robot Guided by Human Motion Data (2026), doi:10.1109/southeastcon63549.2026.11476550

Notes. Best source card this seed offers for the library brick `flexure` (currently a compliant-mechanism hinge with no source card): it is a flexure-band hinge that additionally removes the pin, and it comes with a printed parameter sweep. Overlaps `dxl_joint` if the proximal cam is bolted to a servo horn, and the pyramid adapter on that cam is the same job as our `iso50`/`dg2f_tip` interfaces. bio_scale_mm is my estimate, not a source figure - no text in this seed reports anatomical knee dimensions. print_scale_mm is also proposed rather than reported: the paper printed a knee-sized joint but gives no cam diameters, so I chose a two-segment-finger or wrist envelope that keeps its 8-15 mm band widths and 1-1.5 mm band thicknesses printable on a 0.4 mm nozzle. Two caveats: the working bands were glass-filled nylon, outside our TPU/PETG/PLA set, and a TPU 95A band at 1-1.5 mm will be far softer than PA12+GF15, so the thickness sweep must be redone; and ~300 cycles to first cracking is thin for a gripper cycled all day. The SoutheastCon 2026 hit is the same pattern in a monolithic one-piece leg with a compliant rolling knee and compliant foot (abstract only, no dimensions, no printing claim) - the closest thing here to printing a whole finger as one part, and a lead worth pulling.
