---
id: blk_sea_urchin_spine_field
name: Sea urchin spine field
organism: Echinoidea (sea urchins), e.g. Strongylocentrotus spp.
structure: A flexible collagenous dermis carries hundreds of stiff, tapered spines,
  each seated on its own muscular ball-and-socket articulation and standing proud
  of the body surface. The field is dense enough that a gripping patch of a few centimetres
  contains scores of independently moving elements.
function: The animal walks on, wedges into and grips irregular rock, and rights itself
  on steep surfaces. Because every element finds its own hold, the animal is still
  attached when most spines touch nothing.
mechanism: 'Each spine pivots on its own low-stiffness joint, so pressing the field
  against relief lets elements deflect to different depths and the array conforms
  without needing to know the shape. Muscular bundles then load individual spines
  in normal direction and hold them, so total holding force is the sum of many small
  tip engagements with surface asperities rather than one large contact. Engagement
  is statistical: with only a fraction of elements loaded the patch still carries
  load, and an element that slips unloads instead of failing the grip.'
bio_scale_mm:
- 20.0
- 80.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence: []
other_print_evidence:
- 'Pin-array gripping unit: pins 3D-printed in carbon-fibre-reinforced polyphthalamide
  (PPA-CF), holders 3D-printed PLA, polycarbonate leaf springs, brass nail tips; print
  process not named (Nagaoka 2026)'
- 'Pin-array gripper prototype: holders and pins in ABS plastic, elastic elements
  in polycarbonate, brass nail spines, servo and link drive; no print stated (Kato
  2026)'
- Pin-pression gripper with electrically controlled pins, physically manufactured;
  process not stated (Xiao 2025)
actuation:
- passive
- servo
- host_jaw
parameters:
- name: pad footprint width
  min: 60
  max: 180
  unit: mm
  note: source units are 150 mm (Kato) and 180 mm (Nagaoka); lower value is my fingertip
    scale
- name: pins per pad
  min: 21
  max: 254
  unit: count
  note: 21 (Kato prototype), 66 (Nagaoka denser unit), 254 (OmniGripper cited by Xiao)
- name: pins per holder row
  min: 7
  max: 11
  unit: count
  note: both papers build the array as pins per holder, holders stacked in layers
- name: pin stroke / actuation range
  min: 20
  max: 150
  unit: mm
  note: Nagaoka used a 150 mm range matched to 100-200 mm rock relief; a fingertip
    brick needs far less
- name: pin diameter
  min: 2
  max: 5
  unit: mm
  note: 5 mm was the smallest commercial compression-spring bore, which pushed Nagaoka's
    pin to its physical minimum
- name: normal load per pin
  min: 0
  max: 5
  unit: N
  note: range assumed for the modelled normal force in Nagaoka
- name: holding force per pad
  min: 5
  max: 34
  unit: N
  note: Kato 5-10 N steady; Nagaoka average 34.1 N normal and 21.1 N tangential (minima
    7.39 and 6.11 N)
- name: engaged pins
  min: 10
  max: 100
  unit: '%'
  note: Nagaoka's Monte Carlo fit needed only about 10% of pins contacting the surface
references:
- doi: null
  arxiv: '2603.16543'
  title: A Pin-Array Structured Climbing Robot for Stable Locomotion on Steep Rocky
    Terrain
  year: 2026
  resolved: true
- doi: 10.1109/robio55434.2022.10011858
  arxiv: '2601.08143'
  title: A Pin-Array Structure for Gripping and Shape Recognition of Convex and Concave
    Terrain Profiles
  year: 2026
  resolved: true
- doi: 10.1145/3730880
  arxiv: '2505.18994'
  title: Designing Pin-pression Gripper and Learning its Dexterous Grasping with Online
    In-hand Adjustment
  year: 2025
  resolved: true
tags:
- conform
- grasp
- lock
confidence: 0.6
status: verified
restricted: false
notes: 'Library gap: no existing brick is an array of independently compliant elements;
  pad_plain is an unpatterned tip, pad_scales is a directional scale field, pad_bristle
  is a grooming comb. PROVENANCE CAVEAT: none of the three hits is a biological paper
  - they credit contour gauges, pin-pression toys and the OmniGripper, never sea urchins
  - so the organism link is my analogy for the engineered mechanism, and bio_scale_mm
  (spiny patch of the test) is my estimate, not source-reported; only print_scale_mm
  and parameters come from the sources. print_scale_mm chosen by shrinking the 150-180
  mm climbing units to a gripper fingertip pad while keeping the 2-5 mm pin scale
  that FDM can hold. Split-pin (elastic element plus hard spine) plus a single horizontal
  slide that locks every pin is the one printed feature that reproduces the biology
  most cheaply; Xiao shows the same array can instead be driven pin-by-pin, which
  is far more hardware.'
provenance:
  query: pin array gripper
  seed: s062
  source: arxiv
  worker: s062
  batch: 1
---

# Sea urchin spine field

Organism: Echinoidea (sea urchins), e.g. Strongylocentrotus spp..

Structure. A flexible collagenous dermis carries hundreds of stiff, tapered spines, each seated on its own muscular ball-and-socket articulation and standing proud of the body surface. The field is dense enough that a gripping patch of a few centimetres contains scores of independently moving elements.

Function. The animal walks on, wedges into and grips irregular rock, and rights itself on steep surfaces. Because every element finds its own hold, the animal is still attached when most spines touch nothing.

Mechanism. Each spine pivots on its own low-stiffness joint, so pressing the field against relief lets elements deflect to different depths and the array conforms without needing to know the shape. Muscular bundles then load individual spines in normal direction and hold them, so total holding force is the sum of many small tip engagements with surface asperities rather than one large contact. Engagement is statistical: with only a fraction of elements loaded the patch still carries load, and an element that slips unloads instead of failing the grip.

Scale: organism 20 to 80 mm; proposed brick 60 to 120 mm.

Other print evidence (not FDM):
- Pin-array gripping unit: pins 3D-printed in carbon-fibre-reinforced polyphthalamide (PPA-CF), holders 3D-printed PLA, polycarbonate leaf springs, brass nail tips; print process not named (Nagaoka 2026)
- Pin-array gripper prototype: holders and pins in ABS plastic, elastic elements in polycarbonate, brass nail spines, servo and link drive; no print stated (Kato 2026)
- Pin-pression gripper with electrically controlled pins, physically manufactured; process not stated (Xiao 2025)

References:
- A Pin-Array Structured Climbing Robot for Stable Locomotion on Steep Rocky Terrain (2026), arXiv:2603.16543
- A Pin-Array Structure for Gripping and Shape Recognition of Convex and Concave Terrain Profiles (2026), doi:10.1109/robio55434.2022.10011858
- Designing Pin-pression Gripper and Learning its Dexterous Grasping with Online In-hand Adjustment (2025), doi:10.1145/3730880

Notes. Library gap: no existing brick is an array of independently compliant elements; pad_plain is an unpatterned tip, pad_scales is a directional scale field, pad_bristle is a grooming comb. PROVENANCE CAVEAT: none of the three hits is a biological paper - they credit contour gauges, pin-pression toys and the OmniGripper, never sea urchins - so the organism link is my analogy for the engineered mechanism, and bio_scale_mm (spiny patch of the test) is my estimate, not source-reported; only print_scale_mm and parameters come from the sources. print_scale_mm chosen by shrinking the 150-180 mm climbing units to a gripper fingertip pad while keeping the 2-5 mm pin scale that FDM can hold. Split-pin (elastic element plus hard spine) plus a single horizontal slide that locks every pin is the one printed feature that reproduces the biology most cheaply; Xiao shows the same array can instead be driven pin-by-pin, which is far more hardware.
