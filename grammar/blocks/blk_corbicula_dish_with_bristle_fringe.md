---
id: blk_corbicula_dish_with_bristle_fringe
name: Corbicula dish with bristle fringe
organism: Apis mellifera and Bombus spp. (honey bee, bumble bee)
structure: The outer face of the hind tibia is a broad, shallow dish with a smooth,
  nearly bare surface. Long stiff hairs stand in a fringe around its rim and overhang
  the mouth of the dish.
function: It carries a damp mass of loose pollen grains from flower to nest, a package
  of solid material held against the leg through flight and repeated take-off. The
  bee packs the mass in with the opposite leg and strips it off at the comb, so one
  basket is loaded and emptied many times per foraging trip.
mechanism: 'Concavity works with gravity and drag: both press the mass into the face
  rather than peeling it off, so the dish itself does no clamping work. The rim fringe
  is a compliant cage of many independent springs that spread apart where the packing
  leg pushes the mass through and close again behind it, trapping it by dozens of
  light line contacts instead of a seal. Because only the rim touches the load, the
  mass stays exposed and can be pulled off whole along the leg axis.'
bio_scale_mm:
- 2.5
- 9.5
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: dish width
  min: 30
  max: 70
  unit: mm
  note: fingertip scale; the bee's dish carries a 1.5 to 2.5 mm load
- name: dish depth to width
  min: 0.08
  max: 0.22
  unit: ratio
  note: shallow enough to be scraped empty by a stripper ridge
- name: rim hair length
  min: 3
  max: 12
  unit: mm
  note: must overhang the mouth to close the cage
- name: rim hair diameter
  min: 0.6
  max: 1.6
  unit: mm
  note: below about 0.6 mm TPU 95A hairs need drawn or strung bristles, not extruded
    ones
- name: rim hair pitch
  min: 1.5
  max: 6
  unit: mm
  note: sets the smallest retained particle, roughly half the pitch
- name: mouth slot width
  min: 12
  max: 45
  unit: mm
  note: gap the packed debris is pushed through
- name: wall thickness
  min: 1.2
  max: 3
  unit: mm
  note: stiff enough to tamp, thin enough to flex on impact
- name: retained particle size
  min: 0.3
  max: 8
  unit: mm
  note: bee case is grains of 2.5 to 250 um bound into loads of 1.5 to 2.5 mm; pitch
    scales the range
references:
- doi: 10.1007/0-306-48380-7_1016
  arxiv: null
  title: Corbicula
  year: 2006
  resolved: true
- doi: 10.36547/ae.2019.1.4.41-47
  arxiv: null
  title: Bee Pollen – Nutritional and Toxicological Aspects
  year: 2019
  resolved: true
- doi: 10.1080/01916122.2026.2695808
  arxiv: null
  title: Pollen composition in the corbicula reflects the foraging activity of sympatric
    honey bees and stingless bees in Indonesia
  year: 2026
  resolved: true
tags:
- capture
- clean
- conform
- brush
confidence: 0.66
status: verified
restricted: false
notes: 'First capture-class candidate in the library: no registered brick collects
  or retains loose debris. Overlaps pad_plain in mounting (a tip that replaces the
  flat pad) and pad_bristle in the bristle element (status template, still sources:
  [] and waiting on an insect grooming-comb card); unlike pad_bristle the bristles
  here retain a mass rather than make contact, so it is a cage, not a skin. Print
  scale chosen so the dish reads as a fingertip pad on a Robotiq 2F-85 or DG-2F tip
  and still leaves the tip bench its 2 mm patch cells. Sources report no leg dimensions:
  the 2.5 mm floor is the smallest face that can carry the 1.5 to 2.5 mm load measured
  by Fatrcová-Šramková 2019, and 9.5 mm is about a worker honey bee''s whole hind
  leg, so the range needs checking against Michener 1999 (10.1051/apido:19990108),
  which the hit set returned with an empty abstract, so its full text was not read
  here. The inward overhang of the hairs is my inference, not a source statement.
  No print evidence anywhere in this seed.'
provenance:
  query: bee pollen basket corbicula
  seed: s100
  source: openalex
  worker: s100
  batch: 1
---

# Corbicula dish with bristle fringe

Organism: Apis mellifera and Bombus spp. (honey bee, bumble bee).

Structure. The outer face of the hind tibia is a broad, shallow dish with a smooth, nearly bare surface. Long stiff hairs stand in a fringe around its rim and overhang the mouth of the dish.

Function. It carries a damp mass of loose pollen grains from flower to nest, a package of solid material held against the leg through flight and repeated take-off. The bee packs the mass in with the opposite leg and strips it off at the comb, so one basket is loaded and emptied many times per foraging trip.

Mechanism. Concavity works with gravity and drag: both press the mass into the face rather than peeling it off, so the dish itself does no clamping work. The rim fringe is a compliant cage of many independent springs that spread apart where the packing leg pushes the mass through and close again behind it, trapping it by dozens of light line contacts instead of a seal. Because only the rim touches the load, the mass stays exposed and can be pulled off whole along the leg axis.

Scale: organism 2.5 to 9.5 mm; proposed brick 30 to 70 mm.

References:
- Corbicula (2006), doi:10.1007/0-306-48380-7_1016
- Bee Pollen – Nutritional and Toxicological Aspects (2019), doi:10.36547/ae.2019.1.4.41-47
- Pollen composition in the corbicula reflects the foraging activity of sympatric honey bees and stingless bees in Indonesia (2026), doi:10.1080/01916122.2026.2695808

Notes. First capture-class candidate in the library: no registered brick collects or retains loose debris. Overlaps pad_plain in mounting (a tip that replaces the flat pad) and pad_bristle in the bristle element (status template, still sources: [] and waiting on an insect grooming-comb card); unlike pad_bristle the bristles here retain a mass rather than make contact, so it is a cage, not a skin. Print scale chosen so the dish reads as a fingertip pad on a Robotiq 2F-85 or DG-2F tip and still leaves the tip bench its 2 mm patch cells. Sources report no leg dimensions: the 2.5 mm floor is the smallest face that can carry the 1.5 to 2.5 mm load measured by Fatrcová-Šramková 2019, and 9.5 mm is about a worker honey bee's whole hind leg, so the range needs checking against Michener 1999 (10.1051/apido:19990108), which the hit set returned with an empty abstract, so its full text was not read here. The inward overhang of the hairs is my inference, not a source statement. No print evidence anywhere in this seed.
