---
id: blk_ventral_bulb_flip_clamp
name: Ventral-bulb flip clamp
organism: Elephas maximus (Asian elephant)
structure: A thickened ventral lip (the bulb) at the trunk tip, split from the rest
  of the trunk by a deep longitudinal ridge, with a single dorsal finger above it.
  In cross-section a specialised group of longitudinal fascicles converges on that
  ridge instead of running parallel, and radial fascicles wrap orthogonally around
  the bulb.
function: 'Clamps an object behind the trunk tip: the trunk passes distal to the item,
  the grip tightens and the bulb folds backwards, trapping the item between the bulb
  and the ventral trunk face. It is used on cobs and stalks and combines with wrapping
  for larger objects.'
mechanism: 'Contracting the converging fascicles retracts the bulb proximally while
  the most distal radial fascicles elongate it, so the lip swings back against the
  trunk body. The clamp is self-tightening: pull on the trapped object increases the
  pinch between bulb and trunk wall rather than stripping it. The converging fascicle
  group is present in all three E. maximus specimens and absent in L. africana, and
  the behaviour was never observed in the African species.'
bio_scale_mm:
- 10.0
- 30.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- pneumatic
- host_jaw
parameters:
- name: bulb hinge-ridge depth
  min: 2
  max: 8
  unit: mm
  note: my proposal, scaled from the 10 mm cross-section scale bar in Eigen 2025 fig.
    5; the ridge is the anatomical hinge line the fibre band turns around
- name: flip angle of the lip
  min: 0
  max: 150
  unit: deg
  note: from the resting wrap position to fully retracted clamp behind the tip (behaviour
    shown in fig. 5a, b, f)
- name: converging band share of the ventral wall
  min: 10
  max: 35
  unit: '% of printed strands'
  note: not quantified by the paper, which gives only longitudinal/radial/transversal
    shares; proposed as a template range for the retractor band
- name: longitudinal fascicle share, E. maximus tip
  min: 50
  max: 66
  unit: '%'
  note: ~50% overall and 60% in the proximal slice per the results text; the abstract
    says two thirds, so the band covers both
- name: clamp gap for a folded wipe pad
  min: 3
  max: 25
  unit: mm
  note: 'my proposal: folded cloth through sponge thickness'
- name: bulb length
  min: 10
  max: 25
  unit: mm
  note: print value; the bulb reads as a shortened, thickened ventral finger against
    the 20 mm frontal scale bar
references:
- doi: 10.1038/s42003-025-08998-6
  arxiv: null
  title: Elephant trunk tip musculature reflects species differences in grasping behavior
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- lock
- wipe
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: same behaviour as blk_asian_elephant_ventral_bulb_wrap_clamp; what
  this card adds is the microCT-identified muscular substrate - a fibre band that
  converges on and breaks at a deep ridge, worked against distal radial fascicles
  - which is the part a print must copy, not the lip shape. Best idea in the seed
  for the batch class: a back-of-finger clamp that traps the cloth against the finger''s
  own ventral face, because wiping drag then loads the clamp instead of peeling the
  pad off; it needs no fastener and no vacuum. SIZING: no printed version reported,
  so 30-70 mm is my choice for a distal phalanx with a flip lip on a cobot finger.
  DOUBT: Eigen 2025 is internally inconsistent on the E. maximus longitudinal fraction
  (abstract two thirds vs results ~50% overall, 60% proximal), and the backward clamp
  is an observation on zoo animals plus anatomy, not a measured force; I have not
  claimed a force for it.'
provenance:
  query: elephant trunk tip pinching
  seed: m018
  source: openalex
  worker: m018
  batch: 3
---

# Ventral-bulb flip clamp

Organism: Elephas maximus (Asian elephant).

Structure. A thickened ventral lip (the bulb) at the trunk tip, split from the rest of the trunk by a deep longitudinal ridge, with a single dorsal finger above it. In cross-section a specialised group of longitudinal fascicles converges on that ridge instead of running parallel, and radial fascicles wrap orthogonally around the bulb.

Function. Clamps an object behind the trunk tip: the trunk passes distal to the item, the grip tightens and the bulb folds backwards, trapping the item between the bulb and the ventral trunk face. It is used on cobs and stalks and combines with wrapping for larger objects.

Mechanism. Contracting the converging fascicles retracts the bulb proximally while the most distal radial fascicles elongate it, so the lip swings back against the trunk body. The clamp is self-tightening: pull on the trapped object increases the pinch between bulb and trunk wall rather than stripping it. The converging fascicle group is present in all three E. maximus specimens and absent in L. africana, and the behaviour was never observed in the African species.

Scale: organism 10 to 30 mm; proposed brick 30 to 70 mm.

References:
- Elephant trunk tip musculature reflects species differences in grasping behavior (2025), doi:10.1038/s42003-025-08998-6

Notes. OVERLAP: same behaviour as blk_asian_elephant_ventral_bulb_wrap_clamp; what this card adds is the microCT-identified muscular substrate - a fibre band that converges on and breaks at a deep ridge, worked against distal radial fascicles - which is the part a print must copy, not the lip shape. Best idea in the seed for the batch class: a back-of-finger clamp that traps the cloth against the finger's own ventral face, because wiping drag then loads the clamp instead of peeling the pad off; it needs no fastener and no vacuum. SIZING: no printed version reported, so 30-70 mm is my choice for a distal phalanx with a flip lip on a cobot finger. DOUBT: Eigen 2025 is internally inconsistent on the E. maximus longitudinal fraction (abstract two thirds vs results ~50% overall, 60% proximal), and the backward clamp is an observation on zoo animals plus anatomy, not a measured force; I have not claimed a force for it.
