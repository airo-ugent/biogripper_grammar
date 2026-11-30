---
id: blk_self_closing_grooved_sheet_metatongue
name: Self-closing grooved sheet metatongue
organism: Trochilidae (hummingbird tongue), abstracted into a grooved elastomer sheet
  by Siefert et al.
structure: 'A flat elastic ribbon carrying a row of vertical open grooves: a thin
  bottom web of thickness e between walls of height h and width w standing d apart,
  running a length L. Each groove stands in for one curved lamella of the tongue,
  and many of them share one web.'
function: A passive, pumpless liquid catcher that captures, aliquots and confines
  fluid at the same time, which is what a wet wipe tip that carries its own dosing
  fluid needs. Liquid scarcity and abundance are both handled, by dipping one end
  or by immersing the whole ribbon and withdrawing it.
mechanism: Capillary rise in a wetting groove pulls on the base of its walls and applies
  a torque to the thin web, so the sheet curves. Below a critical stiffness (their
  transition parameter Lambda below 1) the curvature grows until neighbouring wall
  tops meet, sealing each groove into a pipe and rolling the ribbon into a tube whose
  bore then fills by a second capillary rise, more than doubling the rise height and
  jumping the captured volume. The curl stops at self-contact, so the tube radius
  is set by wall height and groove pitch, and a withdrawn immersed ribbon traps liquid
  by the same closure with its yield set by withdrawal speed against draining; Kim
  et al. add that an open channel costs less hydraulically than a closed tube and
  that uptake peaks near a semicircular cross-section.
bio_scale_mm:
- 0.15
- 10.0
print_scale_mm:
- 26.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: bottom web thickness e
  min: 0.2
  max: 0.8
  unit: mm
  note: silicone device 135 +/- 10 um; printed as one perimeter line
- name: wall height h
  min: 2
  max: 6
  unit: mm
  note: silicone device 800 +/- 50 um and 810 +/- 40 um
- name: wall width w
  min: 0.8
  max: 1.6
  unit: mm
  note: silicone device 360 +/- 20 um to 400 +/- 40 um
- name: groove width d
  min: 1.5
  max: 3
  unit: mm
  note: silicone device 700 +/- 40 um and 700 +/- 50 um
- name: ribbon length L
  min: 26
  max: 40
  unit: mm
  note: 'as built by the source: 26.1 +/- 0.2 mm and 40 +/- 0.2 mm'
- name: closure transition parameter Lambda
  min: 0
  max: 1
  unit: dimensionless
  note: Lambda below 1 closes the groove and tubes the sheet; the real tongue is estimated
    at about 0.01. Bending modulus B = E e^3 L / (12 (1 - nu^2)), so keep webs single-perimeter
    and L short when printing in stiffer TPU
- name: dip and withdrawal speed
  min: 50
  max: 200
  unit: mm/min
  note: the source withdraws at 200 mm/min; captured volume is set by withdrawal against
    draining
- name: working liquid viscosity
  min: 9.5
  max: 960
  unit: mPa.s
  note: silicone oils V10 (9.5e-3 Pa.s) and V1000 (0.96 Pa.s), both with surface tension
    0.021 N/m
references:
- doi: 10.1038/s41467-025-60203-8
  arxiv: null
  title: Elastocapillary sequential fluid capture in hummingbird-inspired grooved
    sheets
  year: 2025
  resolved: true
- doi: 10.48550/arxiv.2410.10461
  arxiv: null
  title: Elastocapillary sequential fluid capture in hummingbird-inspired grooved
    sheets
  year: 2024
  resolved: true
- doi: 10.1098/rspb.2012.1837
  arxiv: null
  title: 'The hummingbird''s tongue: a self-assembling capillary syphon'
  year: 2012
  resolved: true
- doi: 10.1073/pnas.1016944108
  arxiv: null
  title: The hummingbird tongue is a fluid trap, not a capillary tube
  year: 2011
  resolved: true
tags:
- capture
- conform
- reach
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'The best fit of this seed to reach into narrow spaces: the brick is a flat
  ribbon that slides into a kerf, joint or gap no finger fits, and only after it meets
  liquid does it close into a tube that holds the fluid in its core, so insertion
  thickness and holding volume are decoupled. The shape change also stiffens the probe
  from open grooves to a sealed tube, which may help against buckling on push-in.
  Overlaps: ''Proboscis crescent-section hydraulic spring'' (crescent section plus
  fluid, but a spring not a catcher), ''Mucus-channel fluid reservoir pad'', ''Antennal
  scrobe retention channel'' and ''Branching food-groove debris channels'' (channels
  that hold or move fluid without capillary closure), ''Tree-frog wet capillary toe
  pad'' and ''Elongated pad cells for wet friction'' (wet pads, no pumping), and the
  tip_bistable family for the other route to a triggered shape change. print_scale_mm
  uses the sizes the source actually built (26.1 mm and 40 mm long ribbons); I kept
  grooves at 1.5 to 3 mm rather than the source 0.7 mm because that is near an FDM
  floor for a stable free-standing wall. Two caveats: the evidence lists are empty
  on purpose because the prototypes are silicone rubber and their ''Elastomer preparation''
  methods section falls outside the first 20,000 characters supplied, so no source
  here names a printing process for this mechanism; and the article''s printed relations
  for groove count and tube inner radius came through the text layer garbled, so I
  did not reproduce them as formulas. The arXiv DOI 10.48550/arxiv.2410.10461 is only
  the MATLAB code companion to the Nature Communications paper, same title and author
  list.'
provenance:
  query: hummingbird tongue fluid trapping
  seed: r142
  source: openalex
  worker: r142
  batch: 2
---

# Self-closing grooved sheet metatongue

Organism: Trochilidae (hummingbird tongue), abstracted into a grooved elastomer sheet by Siefert et al..

Structure. A flat elastic ribbon carrying a row of vertical open grooves: a thin bottom web of thickness e between walls of height h and width w standing d apart, running a length L. Each groove stands in for one curved lamella of the tongue, and many of them share one web.

Function. A passive, pumpless liquid catcher that captures, aliquots and confines fluid at the same time, which is what a wet wipe tip that carries its own dosing fluid needs. Liquid scarcity and abundance are both handled, by dipping one end or by immersing the whole ribbon and withdrawing it.

Mechanism. Capillary rise in a wetting groove pulls on the base of its walls and applies a torque to the thin web, so the sheet curves. Below a critical stiffness (their transition parameter Lambda below 1) the curvature grows until neighbouring wall tops meet, sealing each groove into a pipe and rolling the ribbon into a tube whose bore then fills by a second capillary rise, more than doubling the rise height and jumping the captured volume. The curl stops at self-contact, so the tube radius is set by wall height and groove pitch, and a withdrawn immersed ribbon traps liquid by the same closure with its yield set by withdrawal speed against draining; Kim et al. add that an open channel costs less hydraulically than a closed tube and that uptake peaks near a semicircular cross-section.

Scale: organism 0.15 to 10 mm; proposed brick 26 to 45 mm.

References:
- Elastocapillary sequential fluid capture in hummingbird-inspired grooved sheets (2025), doi:10.1038/s41467-025-60203-8
- Elastocapillary sequential fluid capture in hummingbird-inspired grooved sheets (2024), doi:10.48550/arxiv.2410.10461
- The hummingbird's tongue: a self-assembling capillary syphon (2012), doi:10.1098/rspb.2012.1837
- The hummingbird tongue is a fluid trap, not a capillary tube (2011), doi:10.1073/pnas.1016944108

Notes. The best fit of this seed to reach into narrow spaces: the brick is a flat ribbon that slides into a kerf, joint or gap no finger fits, and only after it meets liquid does it close into a tube that holds the fluid in its core, so insertion thickness and holding volume are decoupled. The shape change also stiffens the probe from open grooves to a sealed tube, which may help against buckling on push-in. Overlaps: 'Proboscis crescent-section hydraulic spring' (crescent section plus fluid, but a spring not a catcher), 'Mucus-channel fluid reservoir pad', 'Antennal scrobe retention channel' and 'Branching food-groove debris channels' (channels that hold or move fluid without capillary closure), 'Tree-frog wet capillary toe pad' and 'Elongated pad cells for wet friction' (wet pads, no pumping), and the tip_bistable family for the other route to a triggered shape change. print_scale_mm uses the sizes the source actually built (26.1 mm and 40 mm long ribbons); I kept grooves at 1.5 to 3 mm rather than the source 0.7 mm because that is near an FDM floor for a stable free-standing wall. Two caveats: the evidence lists are empty on purpose because the prototypes are silicone rubber and their 'Elastomer preparation' methods section falls outside the first 20,000 characters supplied, so no source here names a printing process for this mechanism; and the article's printed relations for groove count and tube inner radius came through the text layer garbled, so I did not reproduce them as formulas. The arXiv DOI 10.48550/arxiv.2410.10461 is only the MATLAB code companion to the Nature Communications paper, same title and author list.
