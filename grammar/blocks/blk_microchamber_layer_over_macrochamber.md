---
id: blk_microchamber_layer_over_macrochamber
name: Microchamber layer over macrochamber body
organism: Homo sapiens (human plantar heel fat pad)
structure: The heel pad is split into a thin superficial microchamber layer of small
  fat chambers and a much thicker deep macrochamber layer of large chambers, both
  held between the sole skin and the calcaneus. The shallow chambers are rich in elastic
  fibres, the deep ones mix collagen and elastic fibres in roughly equal amounts.
function: The shallow stiff layer spreads the point load under the skin while the
  deep soft layer takes almost all of the compression of stance. In heel-pain patients
  the deep layer compresses more and recovers less thickness once the load is removed.
mechanism: Loaded from 0 to 100% body weight the superficial microchamber layer shows
  no significant thickness change, while the deep macrochamber layer changes thickness
  significantly and follows different paths in loading and unloading. Because the
  deep layer is far thicker, the composite pad stiffness sits close to the deep-layer
  value, so the gradient is built from chamber size and wall fibre mix, not from different
  materials. The result is a cushion whose stiff thin face protects the interface
  and whose soft thick body does the work and re-inflates on release.
bio_scale_mm:
- 12.19
- 20.7
print_scale_mm:
- 4.0
- 10.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: whole pad thickness, unloaded to loaded
  min: 12.19
  max: 20.7
  unit: mm
  note: radiographic means in 160 plantar-heel-pain patients (Barua 2019); this is
    the through-thickness of the whole pad, layer thicknesses are not reported
- name: deep layer share of pad thickness
  min: 0.5
  max: 0.85
  unit: ratio
  note: sources only say the macrochamber layer is 'much thicker'; the span is my
    proposal for a template
- name: compressibility index (loaded/unloaded thickness)
  min: 0.57
  max: 0.61
  unit: ratio
  note: Barua 2019 by age group (0.57 under 40, 0.61 over 40); Wang 1999 gives 0.586
    for intact pads under 0.6 kg/cm2
- name: applied load sweep
  min: 0
  max: 100
  unit: '% body weight'
  note: Maemichi 2024 ultrasound protocol, up then down
- name: printed stiff-face thickness
  min: 1
  max: 2
  unit: mm
  note: proposed quarter of a 6-8 mm printed pad, mirroring the thin microchamber
    layer; no source value
- name: chamber size ratio, deep to shallow
  min: 2
  max: 5
  unit: ratio
  note: no measured chamber diameters in these hits; proposed as the main template
    knob
references:
- doi: 10.1177/24730114241247824
  arxiv: null
  title: Functional Morphologic Changes of the Heel Fat Pad and Plantar Fascia in
    Patients With Heel Pain During Weightbearing and Nonweightbearing
  year: 2024
  resolved: true
- doi: 10.22271/ortho.2019.v5.i4j.1734
  arxiv: null
  title: 'Clinico-radiological study of heel pain patients with special reference
    to heel pad thickness: A hospital based study'
  year: 2019
  resolved: true
tags:
- conform
- wipe
- stiffen
- grasp
confidence: 0.7
status: verified
restricted: false
notes: 'Overlaps blk_heel_fat_pad_microchamber_macrochamber (status merged) and blk_microchamber_macrochamber_layered_pad,
  which already carry the anatomy, and blk_cat_paw_pad_two_layer_lattice_cushion /
  blk_two_layer_dermis_stiffness_segregation for the layered-cushion idea. What this
  seed adds is in vivo function and a test target rather than anatomy: only the deep
  layer changes thickness across a 0-100% body-weight sweep, and the fibre-composition
  reason (elastin-rich small chambers shallow, collagen+elastin large chambers deep,
  pad stiffness following the thick deep layer). print_scale_mm is the printed fingertip
  pad through-thickness on a face of roughly 20-35 mm; chosen by scaling the 12-21
  mm human pad to a cobot tip, since no source built one. Maemichi''s text_file held
  only ICMJE disclosure forms, so that card content comes from its abstract alone.
  Barua 2019 is a small hospital series quoted as published (abstract says HPCI 0.58
  mm, text 0.59 mm; the index is dimensionless). No printed version in any hit, so
  confidence rests on the geometry being an ordinary two-density lattice.'
provenance:
  query: heel pad adipose chambers
  seed: rz003
  source: openalex
  worker: rz003
  batch: 3
---

# Microchamber layer over macrochamber body

Organism: Homo sapiens (human plantar heel fat pad).

Structure. The heel pad is split into a thin superficial microchamber layer of small fat chambers and a much thicker deep macrochamber layer of large chambers, both held between the sole skin and the calcaneus. The shallow chambers are rich in elastic fibres, the deep ones mix collagen and elastic fibres in roughly equal amounts.

Function. The shallow stiff layer spreads the point load under the skin while the deep soft layer takes almost all of the compression of stance. In heel-pain patients the deep layer compresses more and recovers less thickness once the load is removed.

Mechanism. Loaded from 0 to 100% body weight the superficial microchamber layer shows no significant thickness change, while the deep macrochamber layer changes thickness significantly and follows different paths in loading and unloading. Because the deep layer is far thicker, the composite pad stiffness sits close to the deep-layer value, so the gradient is built from chamber size and wall fibre mix, not from different materials. The result is a cushion whose stiff thin face protects the interface and whose soft thick body does the work and re-inflates on release.

Scale: organism 12.19 to 20.7 mm; proposed brick 4 to 10 mm.

References:
- Functional Morphologic Changes of the Heel Fat Pad and Plantar Fascia in Patients With Heel Pain During Weightbearing and Nonweightbearing (2024), doi:10.1177/24730114241247824
- Clinico-radiological study of heel pain patients with special reference to heel pad thickness: A hospital based study (2019), doi:10.22271/ortho.2019.v5.i4j.1734

Notes. Overlaps blk_heel_fat_pad_microchamber_macrochamber (status merged) and blk_microchamber_macrochamber_layered_pad, which already carry the anatomy, and blk_cat_paw_pad_two_layer_lattice_cushion / blk_two_layer_dermis_stiffness_segregation for the layered-cushion idea. What this seed adds is in vivo function and a test target rather than anatomy: only the deep layer changes thickness across a 0-100% body-weight sweep, and the fibre-composition reason (elastin-rich small chambers shallow, collagen+elastin large chambers deep, pad stiffness following the thick deep layer). print_scale_mm is the printed fingertip pad through-thickness on a face of roughly 20-35 mm; chosen by scaling the 12-21 mm human pad to a cobot tip, since no source built one. Maemichi's text_file held only ICMJE disclosure forms, so that card content comes from its abstract alone. Barua 2019 is a small hospital series quoted as published (abstract says HPCI 0.58 mm, text 0.59 mm; the index is dimensionless). No printed version in any hit, so confidence rests on the geometry being an ordinary two-density lattice.
