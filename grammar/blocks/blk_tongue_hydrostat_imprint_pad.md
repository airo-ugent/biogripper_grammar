---
id: blk_tongue_hydrostat_imprint_pad
name: Tongue hydrostat imprint pad
organism: Mammalia tongue (muscular hydrostat, e.g. human/pig)
structure: A skeleton-free, fluid-filled soft body enclosed in a sealed skin, crossed
  internally by fibre bundles and connective walls, pressed against a hard surface
  by the surrounding musculature.
function: It shapes and holds the food bolus against the palate, moulding itself to
  whatever it presses on, then keeps that shaped form long enough to move or manipulate
  the load.
mechanism: 'Because the contained volume is nearly incompressible, local contraction
  redistributes the medium and the skin takes the shape of the counter-surface. Antagonistic
  activation of fibres raises the effective stiffness and yield of the same volume
  without changing its shape, so the freshly moulded negative imprint persists after
  the load drops. A printed version replaces muscle with a field-stiffenable medium
  in a sealed printed pocket: press to mould, switch the field to freeze the imprint,
  switch off to release.'
bio_scale_mm:
- 20.0
- 80.0
print_scale_mm:
- 50.0
- 110.0
fdm_evidence:
- Formable TPU cushions filled with magnetorheological fluid, additively manufactured
  by fused filament fabrication, then moulded to a freeform workpiece and stiffened
  in a magnetic field so they retain the negative form and increase form-fit friction
  (intelligent clamping jaw), Feng 2025
other_print_evidence: []
actuation:
- passive
- host_jaw
- other
parameters:
- name: ferromagnetic backing plate thickness
  min: 0.5
  max: 0.7
  unit: mm
  note: simulated magnetic adhesive force peaks at 0.5 mm; 0.7 mm stock (100 x 50
    x 0.7 mm) was used
- name: cushion thickness
  min: null
  max: null
  unit: mm
  note: source concludes the cushion should be as thin as possible because flux density
    is weakest at the centre of the contact face; two thicknesses were validated but
    the numbers are outside the text I read
- name: internal transverse walls
  min: null
  max: null
  unit: count
  note: 'several required: unreinforced TPU pockets distort badly once filled and
    cannot be sealed (Feng 2025 build recipe)'
- name: print orientation
  min: null
  max: null
  unit: upright
  note: pocket printed standing up, paused, syringe-filled, then printing resumed
    to seal; a large closure area spoils the seal
- name: filament moisture before sealing
  min: 0
  max: 1.89
  unit: wt%
  note: TPU absorbs up to 1.89 wt% in 24 h open; the resulting steam pores cause leaks
    in a fluid-filled pad
- name: filament drying
  min: 50
  max: 50
  unit: C
  note: at least 1 h at 50 C and 10% relative humidity before printing a sealable
    wall
- name: stiffening response time
  min: 1
  max: 100
  unit: ms
  note: liquid to semi-solid transition within milliseconds and reversible with field
    strength (squeeze mode, MRF-140CG carbonyl-iron medium)
- name: feeding system
  min: null
  max: null
  unit: direct drive
  note: 'short filament path mandatory for soft TPU: too little gear spring force
    under-extrudes, too much buckles the filament'
references:
- doi: 10.1007/s11740-025-01336-z
  arxiv: null
  title: Intelligent soft jaws for clamping complex geometric surfaces using active-controlled
    MRF in a 3D-printed TPU-cushion
  year: 2025
  resolved: true
tags:
- conform
- grasp
- wrap
- lock
- stiffen
confidence: 0.6
status: rejected
restricted: false
notes: 'Overlap: same conform-then-stiffen logic as jamming_string (blk_beaded_string)
  but the locking medium is a field-stiffenable fluid in a printed sealed pocket rather
  than beads under vacuum, so it belongs to the stiffness-switching family as well
  as conforming pads; the pad face itself overlaps pad_plain. Important caveat on
  grounding: Feng 2025 is a machining-fixture paper and claims no biological inspiration
  - the tongue/muscular-hydrostat framing is my own, and the card needs a zoology
  reference before promotion. The printed object is a vise jaw cushion (100 x 50 mm
  class), which is why print_scale_mm is set to 50-110 mm: a finger-sized pad that
  encapsulates a curved cleaning surface rather than a fingertip. The source also
  states the controllable clamping-force range is limited and the stiffness gain is
  modest, so expect a small stiffness ratio, not a hard lock; magnetic actuation is
  reported as other because no listed actuator class covers it. Only the first 20k
  characters of the full text were available, so quantitative cushion results are
  missing.'
provenance:
  query: soft fingertip lattice 3D printed TPU
  seed: s051
  source: s2
  worker: s051
  batch: 1
---

# Tongue hydrostat imprint pad

Organism: Mammalia tongue (muscular hydrostat, e.g. human/pig).

Structure. A skeleton-free, fluid-filled soft body enclosed in a sealed skin, crossed internally by fibre bundles and connective walls, pressed against a hard surface by the surrounding musculature.

Function. It shapes and holds the food bolus against the palate, moulding itself to whatever it presses on, then keeps that shaped form long enough to move or manipulate the load.

Mechanism. Because the contained volume is nearly incompressible, local contraction redistributes the medium and the skin takes the shape of the counter-surface. Antagonistic activation of fibres raises the effective stiffness and yield of the same volume without changing its shape, so the freshly moulded negative imprint persists after the load drops. A printed version replaces muscle with a field-stiffenable medium in a sealed printed pocket: press to mould, switch the field to freeze the imprint, switch off to release.

Scale: organism 20 to 80 mm; proposed brick 50 to 110 mm.

FDM evidence:
- Formable TPU cushions filled with magnetorheological fluid, additively manufactured by fused filament fabrication, then moulded to a freeform workpiece and stiffened in a magnetic field so they retain the negative form and increase form-fit friction (intelligent clamping jaw), Feng 2025

References:
- Intelligent soft jaws for clamping complex geometric surfaces using active-controlled MRF in a 3D-printed TPU-cushion (2025), doi:10.1007/s11740-025-01336-z

Notes. Overlap: same conform-then-stiffen logic as jamming_string (blk_beaded_string) but the locking medium is a field-stiffenable fluid in a printed sealed pocket rather than beads under vacuum, so it belongs to the stiffness-switching family as well as conforming pads; the pad face itself overlaps pad_plain. Important caveat on grounding: Feng 2025 is a machining-fixture paper and claims no biological inspiration - the tongue/muscular-hydrostat framing is my own, and the card needs a zoology reference before promotion. The printed object is a vise jaw cushion (100 x 50 mm class), which is why print_scale_mm is set to 50-110 mm: a finger-sized pad that encapsulates a curved cleaning surface rather than a fingertip. The source also states the controllable clamping-force range is limited and the stiffness gain is modest, so expect a small stiffness ratio, not a hard lock; magnetic actuation is reported as other because no listed actuator class covers it. Only the first 20k characters of the full text were available, so quantitative cushion results are missing.
