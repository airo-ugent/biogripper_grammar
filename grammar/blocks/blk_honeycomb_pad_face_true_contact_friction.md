---
id: blk_honeycomb_pad_face_true_contact_friction
name: Honeycomb pad face true-contact friction
organism: Ranidae frogs (hind footpads) with Ursidae paw-pad papillae as the asperity-height
  case
structure: The weight-bearing skin of a frog hind footpad is tessellated into closed
  polygonal (honeycomb-like) cells whose walls stand proud of the contact plane, and
  bear-pad surfaces carry short conical papillae on top of that pattern. Open channels
  separate the cells rather than a sealed wall.
function: It raises shear against smooth, wet or debris-covered substrates during
  push-off with no fluid or suction aid, and it keeps working because shed material
  and water are swept out through the channels instead of floating the pad off the
  surface.
mechanism: Friction tracks true contact area, so the pattern multiplies the area a
  flat pad of the same footprint would make, and taller asperities raise frictional
  shear stress on a soft countersurface (polar bear papillae are 1.5 times taller
  and give 1.3 times more true surface area, worth a factor 1.3-1.5 in shear on snow).
  The channels between cells act as debris and drainage space so the pattern keeps
  touching down as filings and fluid accumulate. Metal prints of this face measured
  dynamic coefficient of friction 0.459 for an extended honeycomb and 0.549 for a
  tyre-like ribbed variant against 0.3 for the plain industrial pad, and fingertip
  tribometry shows the coefficient rising as the fraction of nominal area actually
  in contact grows from 25% to 100%.
bio_scale_mm:
- 8.0
- 60.0
print_scale_mm:
- 25.0
- 70.0
fdm_evidence:
- FDM lattice pads whose printed faces form hexagonal cells (icosahedral, kagome,
  rhombic, tetrahedral, Voronoi) in TPU, lightweight foaming TPU and lightweight foaming
  PLA at 10% infill, Chowdhury 2026
- 'FDM pin-on-disc friction and wear specimens of HDPE with 0.5-2 wt% carbon nanotubes,
  where reduced contact area lowered both friction and wear, Dutta 2023 (the inverse
  lever: a sparser face is the slippery side of the same knob)'
other_print_evidence:
- Selective laser melting (SLM) of four bioinspired friction faces (honeycomb, extended
  honeycomb, speckled honeycomb, car-tyre-like) in H13 tool steel with 2 mm elements,
  Kladovasilakis 2024
- 3D-printed model pad surfaces used in snow friction tests in place of real paw pads,
  printing process unstated, Orndorf 2022
- Polycarbonate test plates with 100/75/50/25% skin-contact-area geometry, process
  unstated, Sung 2021
actuation:
- passive
- host_jaw
parameters:
- name: printed strut/wall thickness of the surface pattern
  min: 0.66
  max: 2.19
  unit: mm
  note: wall thickness measured on FDM lattice pads (thinnest rhombic TPU, thickest
    foamed icosahedral); sets how proud the cells stand
- name: pattern element thickness
  min: 2.0
  max: 2.0
  unit: mm
  note: Kladovasilakis 2024 used 2 mm elements so a pad survives more than one engagement;
    the wear-life floor for a scraping face
- name: unit-cell pitch
  min: 7.5
  max: 7.5
  unit: mm
  note: the only pitch stated outright by any source in this seed (Bang 2026 printed
    lattice); coarse enough for a single printed wall
- name: contact-area fraction of nominal pad footprint
  min: 25
  max: 100
  unit: '%'
  note: Sung 2021 plate series; friction rises with it, so a template should report
    and sweep this, not just the outline
- name: asperity height multiplier over the smooth pad
  min: 1.0
  max: 1.5
  unit: ratio
  note: polar bear papillae 1.5 times taller than black/brown bear comparison (Orndorf
    2022)
- name: true-surface-area multiplier
  min: 1.0
  max: 1.3
  unit: ratio
  note: Orndorf 2022 roughness spectral density comparison between species
- name: debris and drainage channel width
  min: null
  max: null
  unit: mm
  note: Kladovasilakis 2024 sized channels for debris removal and printability but
    publishes no number
- name: infill density under the patterned face
  min: 10
  max: 100
  unit: '%'
  note: Chowdhury 2026 lattice pads at 10% against a solid reference
references:
- doi: 10.3390/ma17112765
  arxiv: null
  title: Metal 3D-Printed Bioinspired Lattice Elevator Braking Pads for Enhanced Dynamic
    Friction Performance
  year: 2024
  resolved: true
- doi: 10.1098/rsif.2022.0466
  arxiv: null
  title: Polar bear paw pad surface roughness and its relevance to contact mechanics
    on snow
  year: 2022
  resolved: true
- doi: 10.1038/s41598-026-36008-0
  arxiv: null
  title: Analysis of 3D printed longitudinal Flatfoot pads with lattice structures
    using various microfoaming filament
  year: 2026
  resolved: true
- doi: 10.1145/3460824.3460856
  arxiv: null
  title: Validating a Device for Measuring the Coefficient of Dynamic Friction of
    the Fingertip Pad Coefficient of Dynamic Friction Measurement
  year: 2021
  resolved: true
- doi: 10.1080/10402004.2023.2263505
  arxiv: null
  title: Friction and Wear Characteristics of Additive Manufactured CNT-Reinforced
    HDPE Composites in Dry Contact
  year: 2023
  resolved: true
tags:
- adhere
- wipe
- conform
- clean
- grasp
confidence: 0.7
status: merged
restricted: false
notes: 'Overlap: blk_bear_paw_pad_friction_papillae, blk_dog_pad_honeycomb_with_papillae_cones
  and blk_tree_frog_hexagonal_drainage_pad already carry the biology; this card adds
  the printed-friction ladder (plain 0.3 -> extended honeycomb 0.459 -> tyre-ribbed
  0.549, same SLM process, so the delta is geometry alone) and the contact-area-fraction
  law from fingertip tribometry. Also overlaps blk_infill_graded_tpu_friction_face
  and pad_plain; the FDM entries are lattice pad bodies, not a printed frog pad, and
  I label them as the same architecture principle rather than claiming anyone FDM-printed
  a footpad. CAVEAT: bio_scale_mm [8, 60] is my order-of-magnitude estimate for a
  frog hind footpad through a bear paw pad - no source in this seed reports the biological
  size, so do not use it for scaling. print_scale_mm [25, 70] is a cobot wipe-pad
  face. Doubt: the best coefficient belongs to the tyre-like rib, not the biomimetic
  honeycomb, and metal contact mechanics will not transfer quantitatively to TPU -
  expect a different ranking once the face is soft. No embedded instructions found
  in the fetched texts.'
provenance:
  query: lattice soft pad friction contact area printed
  seed: g035
  source: s2
  worker: g035
  batch: 3
---

# Honeycomb pad face true-contact friction

Organism: Ranidae frogs (hind footpads) with Ursidae paw-pad papillae as the asperity-height case.

Structure. The weight-bearing skin of a frog hind footpad is tessellated into closed polygonal (honeycomb-like) cells whose walls stand proud of the contact plane, and bear-pad surfaces carry short conical papillae on top of that pattern. Open channels separate the cells rather than a sealed wall.

Function. It raises shear against smooth, wet or debris-covered substrates during push-off with no fluid or suction aid, and it keeps working because shed material and water are swept out through the channels instead of floating the pad off the surface.

Mechanism. Friction tracks true contact area, so the pattern multiplies the area a flat pad of the same footprint would make, and taller asperities raise frictional shear stress on a soft countersurface (polar bear papillae are 1.5 times taller and give 1.3 times more true surface area, worth a factor 1.3-1.5 in shear on snow). The channels between cells act as debris and drainage space so the pattern keeps touching down as filings and fluid accumulate. Metal prints of this face measured dynamic coefficient of friction 0.459 for an extended honeycomb and 0.549 for a tyre-like ribbed variant against 0.3 for the plain industrial pad, and fingertip tribometry shows the coefficient rising as the fraction of nominal area actually in contact grows from 25% to 100%.

Scale: organism 8 to 60 mm; proposed brick 25 to 70 mm.

FDM evidence:
- FDM lattice pads whose printed faces form hexagonal cells (icosahedral, kagome, rhombic, tetrahedral, Voronoi) in TPU, lightweight foaming TPU and lightweight foaming PLA at 10% infill, Chowdhury 2026
- FDM pin-on-disc friction and wear specimens of HDPE with 0.5-2 wt% carbon nanotubes, where reduced contact area lowered both friction and wear, Dutta 2023 (the inverse lever: a sparser face is the slippery side of the same knob)

Other print evidence (not FDM):
- Selective laser melting (SLM) of four bioinspired friction faces (honeycomb, extended honeycomb, speckled honeycomb, car-tyre-like) in H13 tool steel with 2 mm elements, Kladovasilakis 2024
- 3D-printed model pad surfaces used in snow friction tests in place of real paw pads, printing process unstated, Orndorf 2022
- Polycarbonate test plates with 100/75/50/25% skin-contact-area geometry, process unstated, Sung 2021

References:
- Metal 3D-Printed Bioinspired Lattice Elevator Braking Pads for Enhanced Dynamic Friction Performance (2024), doi:10.3390/ma17112765
- Polar bear paw pad surface roughness and its relevance to contact mechanics on snow (2022), doi:10.1098/rsif.2022.0466
- Analysis of 3D printed longitudinal Flatfoot pads with lattice structures using various microfoaming filament (2026), doi:10.1038/s41598-026-36008-0
- Validating a Device for Measuring the Coefficient of Dynamic Friction of the Fingertip Pad Coefficient of Dynamic Friction Measurement (2021), doi:10.1145/3460824.3460856
- Friction and Wear Characteristics of Additive Manufactured CNT-Reinforced HDPE Composites in Dry Contact (2023), doi:10.1080/10402004.2023.2263505

Notes. Overlap: blk_bear_paw_pad_friction_papillae, blk_dog_pad_honeycomb_with_papillae_cones and blk_tree_frog_hexagonal_drainage_pad already carry the biology; this card adds the printed-friction ladder (plain 0.3 -> extended honeycomb 0.459 -> tyre-ribbed 0.549, same SLM process, so the delta is geometry alone) and the contact-area-fraction law from fingertip tribometry. Also overlaps blk_infill_graded_tpu_friction_face and pad_plain; the FDM entries are lattice pad bodies, not a printed frog pad, and I label them as the same architecture principle rather than claiming anyone FDM-printed a footpad. CAVEAT: bio_scale_mm [8, 60] is my order-of-magnitude estimate for a frog hind footpad through a bear paw pad - no source in this seed reports the biological size, so do not use it for scaling. print_scale_mm [25, 70] is a cobot wipe-pad face. Doubt: the best coefficient belongs to the tyre-like rib, not the biomimetic honeycomb, and metal contact mechanics will not transfer quantitatively to TPU - expect a different ranking once the face is soft. No embedded instructions found in the fetched texts.
