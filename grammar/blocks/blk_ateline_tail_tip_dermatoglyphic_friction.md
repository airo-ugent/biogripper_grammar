---
id: blk_ateline_tail_tip_dermatoglyphic_friction
name: Ateline tail-tip dermatoglyphic friction pad
organism: Atelidae (howler, spider, woolly and muriqui monkeys)
structure: A hairless friction field on the underside of the tail tip, backed by soft
  tissue and covered in fine interlocking skin ridges (dermatoglyphics) rather than
  scales or spines. It sits at the end of a long, slender, finely articulated tail.
function: It is the contact surface the tail grips a branch with while sustaining
  the animal's whole body mass, and it works as a tactile surface for the grip. Capuchins
  hold with a shorter, fully furred tail and have no such pad.
mechanism: 'Pressing a soft, ridge-textured field into a round substrate grows the
  real contact area, and the ridges deform and engage surface asperities, so grip
  comes from contact area plus soft-tissue hysteresis instead of suction or hooks.
  The pad is ventral, so inside a coil it faces the substrate and the animal''s weight
  loads it in compression: pulling along the tail presses the pad harder into the
  branch rather than shearing it free.'
bio_scale_mm:
- 20.0
- 70.0
print_scale_mm:
- 12.0
- 35.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: pad_length_mm
  min: 12
  max: 35
  unit: mm
  note: printed brick size; no dimension is reported in the abstract
- name: pad_width_mm
  min: 8
  max: 22
  unit: mm
  note: proposed; must stay narrower than the tip it wraps
- name: pad_thickness_mm
  min: 1.5
  max: 5.0
  unit: mm
  note: soft skin over a rigid core; drives conformability
- name: ridge_pitch_mm
  min: 0.6
  max: 3.0
  unit: mm
  note: dermatoglyphic ridge spacing; source gives none, range chosen around a 0.4
    mm FDM nozzle
- name: ridge_height_mm
  min: 0.3
  max: 1.2
  unit: mm
  note: proposed; two to three perimeters tall in TPU
- name: pad_curvature_radius_mm
  min: 4
  max: 30
  unit: mm
  note: backing curvature to match a branch, pipe or bowl wall being wrapped
- name: pad_coverage_arc_deg
  min: 90
  max: 200
  unit: deg
  note: share of the tip circumference left bare on one side, as in a ventral-only
    pad; proposed
references:
- doi: 10.1002/9781119179313.wbprim0456
  arxiv: null
  title: Prehensile Tail
  year: 2017
  resolved: true
- doi: 10.1002/9781118584538.ieba0396
  arxiv: null
  title: Prehensile tail
  year: 2018
  resolved: true
- doi: 10.5206/wurjhns.2017-18.4
  arxiv: null
  title: 'Evolutionary GEM: The Evolution of the Primate Prehensile Tail'
  year: 2017
  resolved: true
tags:
- grasp
- wrap
- conform
- adhere
confidence: 0.6
status: verified
restricted: false
notes: 'Overlaps pad_plain and pad_scales. pad_scales is directional sawtooth scales
  (snake ventral scales); this is a ridge-textured soft pad whose grip is isotropic-ish
  and grows with normal load, so it belongs as a second tip-pad source card, not a
  duplicate. The two Bezanson encyclopedia entries are the same text under two DOIs
  (2017 and 2018); both are cited because both abstracts were in the hit list, but
  they are one source. Print scale chosen as a fingertip pad (12-35 mm) rather than
  1:1 with the biological pad because the brick mounts on a gripper fingertip, and
  the sources report no dimensions at all: bio_scale_mm is an order-of-magnitude estimate
  of the bare field on a 4-10 kg ateline tail, not a source value. The claim that
  a ventral pad is loaded in compression inside a coil is my inference from ''ventrodistal
  pad'' plus ''sustains the entire mass'', not a stated finding. Mechanical argument
  for promotion: a 0.6-3 mm ridge pitch printed pad-down in TPU 95A at 0.2 mm layer
  height is within FDM resolution, and the ridges only need to survive rubbing on
  a wet surface, which is a coupon test, not an unknown.'
provenance:
  query: chameleon tail prehensile coiling
  seed: s005
  source: crossref
  worker: s005
  batch: 1
---

# Ateline tail-tip dermatoglyphic friction pad

Organism: Atelidae (howler, spider, woolly and muriqui monkeys).

Structure. A hairless friction field on the underside of the tail tip, backed by soft tissue and covered in fine interlocking skin ridges (dermatoglyphics) rather than scales or spines. It sits at the end of a long, slender, finely articulated tail.

Function. It is the contact surface the tail grips a branch with while sustaining the animal's whole body mass, and it works as a tactile surface for the grip. Capuchins hold with a shorter, fully furred tail and have no such pad.

Mechanism. Pressing a soft, ridge-textured field into a round substrate grows the real contact area, and the ridges deform and engage surface asperities, so grip comes from contact area plus soft-tissue hysteresis instead of suction or hooks. The pad is ventral, so inside a coil it faces the substrate and the animal's weight loads it in compression: pulling along the tail presses the pad harder into the branch rather than shearing it free.

Scale: organism 20 to 70 mm; proposed brick 12 to 35 mm.

References:
- Prehensile Tail (2017), doi:10.1002/9781119179313.wbprim0456
- Prehensile tail (2018), doi:10.1002/9781118584538.ieba0396
- Evolutionary GEM: The Evolution of the Primate Prehensile Tail (2017), doi:10.5206/wurjhns.2017-18.4

Notes. Overlaps pad_plain and pad_scales. pad_scales is directional sawtooth scales (snake ventral scales); this is a ridge-textured soft pad whose grip is isotropic-ish and grows with normal load, so it belongs as a second tip-pad source card, not a duplicate. The two Bezanson encyclopedia entries are the same text under two DOIs (2017 and 2018); both are cited because both abstracts were in the hit list, but they are one source. Print scale chosen as a fingertip pad (12-35 mm) rather than 1:1 with the biological pad because the brick mounts on a gripper fingertip, and the sources report no dimensions at all: bio_scale_mm is an order-of-magnitude estimate of the bare field on a 4-10 kg ateline tail, not a source value. The claim that a ventral pad is loaded in compression inside a coil is my inference from 'ventrodistal pad' plus 'sustains the entire mass', not a stated finding. Mechanical argument for promotion: a 0.6-3 mm ridge pitch printed pad-down in TPU 95A at 0.2 mm layer height is within FDM resolution, and the ridges only need to survive rubbing on a wet surface, which is a coupon test, not an unknown.
