---
id: blk_accelerator_muscle_elastic_pre_charge
name: Accelerator muscle elastic pre-charge strike
organism: Chamaeleonidae (chameleons)
structure: A thick-walled muscular chamber, the accelerator muscle, that the animal
  stretches to well beyond twice its resting length while charging the shot; the tongue
  tip then travels free of the head after release.
function: It buys a very fast, very long reach for prey capture, with the tip still
  extending while it is airborne so that capture happens on contact far outside the
  mouth.
mechanism: 'Charging is hydrostatic: pressurising the chamber elongates it and stores
  strain energy in its own elastic components instead of delivering all the work directly.
  Release fires the stored energy, and marker films show the muscle keeps lengthening
  after the projection begins, throughout the ballistic phase until prey capture,
  so the element must absorb stretch after it has already been tripped.'
bio_scale_mm:
- 5.0
- 150.0
print_scale_mm:
- 25.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- hydraulic
- other
parameters:
- name: pre-strain of the elastic element
  min: 267
  max: 267
  unit: '% of resting length'
  note: total accelerator muscle elongation reported by Schwenk 2025 from x-ray films
    of a chameleon with implanted markers
- name: stretch still absorbed after release
  min: null
  max: null
  unit: fraction of stroke
  note: the abstract says elongation continues through the whole ballistic phase but
    gives no split
- name: charge-to-release latch threshold
  min: null
  max: null
  unit: N
  note: not in the abstract; needs full text
- name: printed striker stroke
  min: 25
  max: 70
  unit: mm
  note: proposed
- name: projected reach / body length
  min: null
  max: null
  unit: ratio
  note: not given in this abstract
references:
- doi: 10.1093/icb/icaf080
  arxiv: null
  title: 'Lizard and Snake Tongues as Muscular Hydrostats: Morphology, Function, and
    Diversity'
  year: 2025
  resolved: true
tags:
- capture
- reach
- grasp
- lock
confidence: 0.55
status: parked
restricted: false
notes: 'Overlaps blk_spiral_fibre_accelerator_muscle_sleeve (geometry of the same
  muscle) and blk_frog_tongue_coiling_strike_column, blk_trap_jaw_ant_latched_spring_strike,
  blk_click_beetle_latched_resilin_thoracic_spring (latch-and-release family). New
  content: the charge-then-fire SEQUENCE is hydrostatic preloading, plus the only
  hard number in this seed (267% pre-strain) and the requirement that the printed
  elastic element keeps taking stretch after it trips, which most printed snap-through
  bricks do not do. bio_scale_mm is my estimate (accelerator muscle in a small chameleon
  up to full projected tongue reach); no mm figure is reported in the abstract. Confidence
  is the lowest of the batch because a 267% repeatedly re-stretched element in one
  FDM material is demanding - likely PETG spring plus TPU sleeve, and the release
  impulse is a fatigue risk. No print evidence.'
provenance:
  query: muscular hydrostats tongues trunks tentacles
  seed: z015
  source: crossref
  worker: z015
  batch: 2
---

# Accelerator muscle elastic pre-charge strike

Organism: Chamaeleonidae (chameleons).

Structure. A thick-walled muscular chamber, the accelerator muscle, that the animal stretches to well beyond twice its resting length while charging the shot; the tongue tip then travels free of the head after release.

Function. It buys a very fast, very long reach for prey capture, with the tip still extending while it is airborne so that capture happens on contact far outside the mouth.

Mechanism. Charging is hydrostatic: pressurising the chamber elongates it and stores strain energy in its own elastic components instead of delivering all the work directly. Release fires the stored energy, and marker films show the muscle keeps lengthening after the projection begins, throughout the ballistic phase until prey capture, so the element must absorb stretch after it has already been tripped.

Scale: organism 5 to 150 mm; proposed brick 25 to 70 mm.

References:
- Lizard and Snake Tongues as Muscular Hydrostats: Morphology, Function, and Diversity (2025), doi:10.1093/icb/icaf080

Notes. Overlaps blk_spiral_fibre_accelerator_muscle_sleeve (geometry of the same muscle) and blk_frog_tongue_coiling_strike_column, blk_trap_jaw_ant_latched_spring_strike, blk_click_beetle_latched_resilin_thoracic_spring (latch-and-release family). New content: the charge-then-fire SEQUENCE is hydrostatic preloading, plus the only hard number in this seed (267% pre-strain) and the requirement that the printed elastic element keeps taking stretch after it trips, which most printed snap-through bricks do not do. bio_scale_mm is my estimate (accelerator muscle in a small chameleon up to full projected tongue reach); no mm figure is reported in the abstract. Confidence is the lowest of the batch because a 267% repeatedly re-stretched element in one FDM material is demanding - likely PETG spring plus TPU sleeve, and the release impulse is a fatigue risk. No print evidence.
