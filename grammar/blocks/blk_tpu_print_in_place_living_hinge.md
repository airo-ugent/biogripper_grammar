---
id: blk_tpu_print_in_place_living_hinge
name: TPU print-in-place living hinge
organism: None reported - engineered FFF one-piece living hinge (arthropod arthrodial
  membrane is the biological analog, carded for its printed parameters)
structure: A thin web of the same printed polymer joining two stiffer leaves, printed
  as one piece with no separate hardware; the source object is a one-piece cabinet
  hinge released as an open-source file and printed at 200 micron layer height.
function: Not applicable to an organism; in the source the printed hinge replaces
  a metal cabinet or chest hinge so household furniture can be repaired at home, and
  it is one of twenty flexible consumer substitutes made on a RepRap-class machine.
mechanism: 'Cyclic folding strain is carried elastically by the thin web, and a soft
  high-elongation polymer (85 Shore A TPU) lets it fold repeatedly where a stiff filament
  such as PLA fractures rather than tolerating repeated bending. The web thickness
  and any surface detail are bounded by the process: the study''s printability screen
  kept overhangs under 45 degrees, minimised the number and size of bridges, and assumed
  no feature finer than the nozzle diameter would be reproduced. No cycle-count test
  of the printed hinge is reported in the read sources.'
bio_scale_mm:
- 2.0
- 20.0
print_scale_mm:
- 20.0
- 120.0
fdm_evidence:
- Custom one-piece 'living' cabinet hinge, NinjaFlex TPU (85 Shore A) at 200 micron
  layer height on a Lulzbot Mini with FlexyStruder, Woern & Pearce 2017
other_print_evidence: []
actuation:
- passive
parameters:
- name: layer height
  min: 0.2
  max: 0.4
  unit: mm
  note: 200 micron for the living hinge; 250-400 micron for the other flexible prints
    in the same table
- name: hinge web thickness
  min: null
  max: null
  unit: mm
  note: not published; floor set by layer height and nozzle diameter (0.2 mm here),
    the key fatigue variable to sweep
- name: infill density
  min: 20
  max: 20
  unit: '%'
  note: single setting for all twenty NinjaFlex prints
- name: perimeter (shell) count
  min: 2
  max: 2
  unit: walls
  note: shell thickness given as 2 perimeters
- name: print speed
  min: 14
  max: 14
  unit: mm/s
  note: slow setting used for flexible filament
- name: nozzle temperature
  min: 230
  max: 230
  unit: degC
  note: bed 45 degC; retraction 4 mm/s for 2 mm; cooling fan after first layer; PVA
    glue stick on PEI
- name: material durometer
  min: 85
  max: 85
  unit: Shore A
  note: NinjaFlex; chosen to match the commercial parts being substituted
- name: maximum overhang angle
  min: 0
  max: 45
  unit: deg
  note: source's FFF geometry-amenability rule
references:
- doi: 10.3390/technologies5040071
  arxiv: null
  title: 'Distributed Manufacturing of Flexible Products: Technical Feasibility and
    Economic Viability'
  year: 2017
  resolved: true
- doi: 10.31224/8205
  arxiv: null
  title: 'Small-Scale FDM Prototyping for Early Design of Deployable Structures: Telescoping
    and Origami-Inspired Mechanism Case Studies'
  year: 2026
  resolved: true
tags:
- conform
- reach
confidence: 0.88
status: verified
restricted: false
notes: 'Overlap: this is the printed version of blk_arthropod_arthrodial_membrane_hinge
  and blk_crustacean_arthrodial_membrane_webbing, and it sits alongside blk_corner_fillet_compliant_flexure_hinge,
  blk_densely_spaced_multi_notch_flexure_hinge, blk_hinge_type_choice_in_a_compliant_finger,
  blk_compliant_tpu_jointless_latch_striker and brick flexure. What it adds is the
  only explicitly printed TPU living hinge in this batch plus a complete FFF parameter
  set for it. Yang 2026 (second reference) supplies the material-side caution: PLA
  ''thin components may fracture rather than tolerate repeated bending'', which is
  why the web should be TPU or PETG, and reports PETG fold regions that bend. bio_scale_mm
  2-20 mm is my estimate for the biological analog (an arthropod intersegmental membrane)
  because the engineering sources give no dimension for the printed hinge; print_scale_mm
  20-120 mm spans a fingertip-segment hinge up to a wrist strip and is bounded below
  by the 0.2 mm layer resolution that sets the minimum printable web. The same study
  printed open-loop and closed-loop flexible drive belts in NinjaFlex (relevant to
  blk_belt_driven_transverse_wrist_joint) but gave no belt geometry.'
provenance:
  query: TPU living hinge fatigue fused filament fabrication
  seed: t015
  source: openalex
  worker: t015
  batch: 2
---

# TPU print-in-place living hinge

Organism: None reported - engineered FFF one-piece living hinge (arthropod arthrodial membrane is the biological analog, carded for its printed parameters).

Structure. A thin web of the same printed polymer joining two stiffer leaves, printed as one piece with no separate hardware; the source object is a one-piece cabinet hinge released as an open-source file and printed at 200 micron layer height.

Function. Not applicable to an organism; in the source the printed hinge replaces a metal cabinet or chest hinge so household furniture can be repaired at home, and it is one of twenty flexible consumer substitutes made on a RepRap-class machine.

Mechanism. Cyclic folding strain is carried elastically by the thin web, and a soft high-elongation polymer (85 Shore A TPU) lets it fold repeatedly where a stiff filament such as PLA fractures rather than tolerating repeated bending. The web thickness and any surface detail are bounded by the process: the study's printability screen kept overhangs under 45 degrees, minimised the number and size of bridges, and assumed no feature finer than the nozzle diameter would be reproduced. No cycle-count test of the printed hinge is reported in the read sources.

Scale: organism 2 to 20 mm; proposed brick 20 to 120 mm.

FDM evidence:
- Custom one-piece 'living' cabinet hinge, NinjaFlex TPU (85 Shore A) at 200 micron layer height on a Lulzbot Mini with FlexyStruder, Woern & Pearce 2017

References:
- Distributed Manufacturing of Flexible Products: Technical Feasibility and Economic Viability (2017), doi:10.3390/technologies5040071
- Small-Scale FDM Prototyping for Early Design of Deployable Structures: Telescoping and Origami-Inspired Mechanism Case Studies (2026), doi:10.31224/8205

Notes. Overlap: this is the printed version of blk_arthropod_arthrodial_membrane_hinge and blk_crustacean_arthrodial_membrane_webbing, and it sits alongside blk_corner_fillet_compliant_flexure_hinge, blk_densely_spaced_multi_notch_flexure_hinge, blk_hinge_type_choice_in_a_compliant_finger, blk_compliant_tpu_jointless_latch_striker and brick flexure. What it adds is the only explicitly printed TPU living hinge in this batch plus a complete FFF parameter set for it. Yang 2026 (second reference) supplies the material-side caution: PLA 'thin components may fracture rather than tolerate repeated bending', which is why the web should be TPU or PETG, and reports PETG fold regions that bend. bio_scale_mm 2-20 mm is my estimate for the biological analog (an arthropod intersegmental membrane) because the engineering sources give no dimension for the printed hinge; print_scale_mm 20-120 mm spans a fingertip-segment hinge up to a wrist strip and is bounded below by the 0.2 mm layer resolution that sets the minimum printable web. The same study printed open-loop and closed-loop flexible drive belts in NinjaFlex (relevant to blk_belt_driven_transverse_wrist_joint) but gave no belt geometry.
