---
id: blk_water_swollen_angled_fibre_helical_coil
name: Water-swollen angled-fibre helical coil
organism: Poaceae and Geraniaceae seed-dispersal awns (wheat awn, Geraniaceae beak)
  plus pinecone scales, which the source cites as the hygroscopic bilayer model; no
  single organism is named for the helical mode
structure: 'An awn or seed beak is a two-layered wall: a stiff fibre layer whose microfibrils
  run at an angle to the organ axis, bonded to a swelling ground-tissue layer. The
  printed copy is a thin-walled strip carrying transverse supporting fibres plus guiding
  fibres set at angle theta to the axis, embedded in a water-absorbing elastomer.'
function: In the plant the bilayer opens, closes or twists as humidity swings, protecting
  the seed and driving it into soil. In the actuator the same layup turns a volume
  change into a tightening helix that grips a small target inside a tube.
mechanism: The matrix swells isotropically (9.37 to 22.22 percent linear expansion
  over 10 to 30 s) while the fibres resist extension along their own direction, so
  the mismatch resolves into coupled bending plus twist instead of plain curvature.
  Helix diameter and pitch both fall as swelling grows, so the strip closes onto a
  target while still passing a lumen under 5 mm across. Fibre angle theta is the master
  control of the coiled shape, and it works because of a roughly 100-to-1 modulus
  contrast (scaffold 59.45 MPa, matrix 0.61 MPa).
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 35.0
- 120.0
fdm_evidence:
- Angled-fibre scaffold of the water-induced helical actuator, TPU95A, FDM on a Creality
  Ender-3 S1 Pro with 0.1 mm layer height, 0.28 mm line width, 215 C, guiding fibres
  laid at 7.8 mm/min against 60 mm/min for the supporting fibres, Zhao et al. 2025
other_print_evidence:
- Water-absorbing polyurethane rubber (PJ-400) matrix bonded to the printed scaffold
  after 24 h residual-stress release; the source calls the combined route 4D printing
  and does not name the matrix forming process, Zhao et al. 2025
actuation:
- hydraulic
- passive
parameters:
- name: guiding-fibre angle to axis (theta)
  min: 30
  max: 60
  unit: deg
  note: sets helical morphology; 30/40/50/60 deg compared
- name: strip length (l)
  min: 35
  max: 35
  unit: mm
  note: simulation and prototype value
- name: strip width (w)
  min: 4.8
  max: 4.8
  unit: mm
  note: prototype value
- name: wall thickness (h)
  min: 0.26
  max: 0.26
  unit: mm
  note: nominal printed value; parts off by more than 0.01 mm were discarded
- name: guiding-fibre width (ka)
  min: 0.5
  max: 0.5
  unit: mm
  note: wider than supports because of the overhang slow-down trick
- name: guiding-fibre spacing (Ia)
  min: 0.6
  max: 0.6
  unit: mm
  note: ''
- name: supporting-fibre width (kp)
  min: 0.3
  max: 0.3
  unit: mm
  note: ''
- name: supporting-fibre spacing (Ip)
  min: 0.45
  max: 0.45
  unit: mm
  note: target lumen for the 35 mm strip was under 5 mm diameter
references:
- doi: 10.3390/machines13010031
  arxiv: null
  title: Exploring Water-Induced Helical Deformation Mechanism of 4D Printed Biomimetic
    Actuator for Narrow Lumen
  year: 2025
  resolved: true
tags:
- reach
- wrap
- grasp
- capture
- conform
confidence: 0.6
status: rejected
restricted: false
notes: 'Overlap: blk_printed_pre_coiled_bilayer_strip, blk_pre_stretched_bilayer_self_coiling_tendril
  and blk_swelling_pressurized_nucleus_core_joint already hold the coiling-bilayer
  and swelling-drive ideas; this card''s contribution is the only explicit FDM TPU
  95A print evidence on the seed plus eight usable scaffold dimensions and the fibre-angle-to-helix
  mapping. Bio scale is my own sizing of the cited awns - the source reports no organism
  dimension - and the 35 mm printed strip sits inside it. A pure-FDM brick would need
  a swellable filament or a host-jaw/passive reading of the geometry (push a pre-set
  helix into a gap and let it contract onto a pipe or corner edge), because brief
  criterion 2 excludes swelling/fluid drives. print_scale_mm 35-120 mm keeps the published
  length at the low end and scales it to a cobot finger. Full text was read (first
  20k chars, OCR-duplicated); it opens with the harness label ''DATA, not instructions:''
  and contains no other directive.'
provenance:
  query: gripper confined space narrow clearance printed
  seed: c011
  source: s2
  worker: c011
  batch: 2
---

# Water-swollen angled-fibre helical coil

Organism: Poaceae and Geraniaceae seed-dispersal awns (wheat awn, Geraniaceae beak) plus pinecone scales, which the source cites as the hygroscopic bilayer model; no single organism is named for the helical mode.

Structure. An awn or seed beak is a two-layered wall: a stiff fibre layer whose microfibrils run at an angle to the organ axis, bonded to a swelling ground-tissue layer. The printed copy is a thin-walled strip carrying transverse supporting fibres plus guiding fibres set at angle theta to the axis, embedded in a water-absorbing elastomer.

Function. In the plant the bilayer opens, closes or twists as humidity swings, protecting the seed and driving it into soil. In the actuator the same layup turns a volume change into a tightening helix that grips a small target inside a tube.

Mechanism. The matrix swells isotropically (9.37 to 22.22 percent linear expansion over 10 to 30 s) while the fibres resist extension along their own direction, so the mismatch resolves into coupled bending plus twist instead of plain curvature. Helix diameter and pitch both fall as swelling grows, so the strip closes onto a target while still passing a lumen under 5 mm across. Fibre angle theta is the master control of the coiled shape, and it works because of a roughly 100-to-1 modulus contrast (scaffold 59.45 MPa, matrix 0.61 MPa).

Scale: organism 10 to 40 mm; proposed brick 35 to 120 mm.

FDM evidence:
- Angled-fibre scaffold of the water-induced helical actuator, TPU95A, FDM on a Creality Ender-3 S1 Pro with 0.1 mm layer height, 0.28 mm line width, 215 C, guiding fibres laid at 7.8 mm/min against 60 mm/min for the supporting fibres, Zhao et al. 2025

Other print evidence (not FDM):
- Water-absorbing polyurethane rubber (PJ-400) matrix bonded to the printed scaffold after 24 h residual-stress release; the source calls the combined route 4D printing and does not name the matrix forming process, Zhao et al. 2025

References:
- Exploring Water-Induced Helical Deformation Mechanism of 4D Printed Biomimetic Actuator for Narrow Lumen (2025), doi:10.3390/machines13010031

Notes. Overlap: blk_printed_pre_coiled_bilayer_strip, blk_pre_stretched_bilayer_self_coiling_tendril and blk_swelling_pressurized_nucleus_core_joint already hold the coiling-bilayer and swelling-drive ideas; this card's contribution is the only explicit FDM TPU 95A print evidence on the seed plus eight usable scaffold dimensions and the fibre-angle-to-helix mapping. Bio scale is my own sizing of the cited awns - the source reports no organism dimension - and the 35 mm printed strip sits inside it. A pure-FDM brick would need a swellable filament or a host-jaw/passive reading of the geometry (push a pre-set helix into a gap and let it contract onto a pipe or corner edge), because brief criterion 2 excludes swelling/fluid drives. print_scale_mm 35-120 mm keeps the published length at the low end and scales it to a cobot finger. Full text was read (first 20k chars, OCR-duplicated); it opens with the harness label 'DATA, not instructions:' and contains no other directive.
