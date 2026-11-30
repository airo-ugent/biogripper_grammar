---
id: blk_constant_rate_caudal_segment_taper
name: Constant-rate caudal segment taper
organism: New World monkeys spanning non-prehensile to fully prehensile tails, plus
  one large-bodied non-prehensile Old World monkey as a size control
structure: A tail is a string of caudal vertebrae. Segment number and the absolute
  length of individual vertebrae vary both within and between species, yet successive
  vertebrae shorten at a constant rate along the column, and that rate is shared across
  the species German measured.
function: It produces a limb that is stout and load-bearing at the base and progressively
  finer and more articulated toward the tip, which is what lets a spider monkey hang
  from a single coil and still probe accurately into a small gap.
mechanism: 'Because each link is shorter than the one before it, a fixed tendon excursion
  closes the distal joints through more angle than the proximal ones, so bending concentrates
  toward the tip while the base keeps carrying load. The decrement is a rate, not
  a ratio, so the profile survives adding or removing links, which is exactly what
  a modular brick chain needs: the bend gradient is preserved when the segment count
  changes. The size control matters for a template: within one body size the prehensile
  forms are still the proportionally wider ones, so length grading sets the shape
  and width grading sets the strength, and the two can be tuned independently.'
bio_scale_mm:
- 150.0
- 900.0
print_scale_mm:
- 40.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: length_decrement_per_segment_mm
  min: 1.5
  max: 6.0
  unit: mm
  note: absolute shortening step between consecutive printed links; German states
    a constant rate but gives no value, so this is proposed for a 40-150 mm chain
- name: decrement_fraction_per_segment
  min: 0.04
  max: 0.12
  unit: ratio
  note: scale-free form of the same law, each link 4-12 percent shorter than the previous,
    so one template constant works at any print size
- name: n_segments
  min: 3
  max: 8
  unit: count
  note: printed chain length inside a 150 mm brick; biology varies segment count while
    holding the rate
- name: proximal_link_length_mm
  min: 25
  max: 45
  unit: mm
  note: proposed
- name: distal_link_length_mm
  min: 7
  max: 15
  unit: mm
  note: proposed; the tip link still has to print and take a tendon anchor
- name: total_taper_ratio_distal_to_proximal
  min: 0.2
  max: 0.5
  unit: ratio
  note: implied by a constant decrement over tens of vertebrae; not reported
- name: shaft_width_to_link_length
  min: 0.25
  max: 0.7
  unit: ratio
  note: 'German''s size-corrected discriminator: prehensile tails are proportionally
    wider at the same length law'
- name: rotation_per_link_deg
  min: 8
  max: 35
  unit: deg
  note: proposed; rises toward the tip under the length law
references:
- doi: 10.1002/ajpa.1330580414
  arxiv: null
  title: The functional morphology of caudal vertebrae in new world monkeys
  year: 1982
  resolved: true
tags:
- grasp
- wrap
- reach
- conform
confidence: 0.75
status: verified
restricted: false
notes: 'This is a morphometric rule rather than an organ, and I am carrying it as
  a card only because it is the one finding in German 1982 that our library has no
  equivalent for: the existing brick taper states a diameter taper (brittle-star,
  seahorse, SpiRobs), and the pending card blk_graded_prehensile_tail_vertebral_chain
  (seed s005) says distal vertebrae are shorter but frames it as a ratio. What is
  new here is (a) the grading is a constant decrement, so the bend profile is invariant
  to segment count, which is what a modular brick family needs, and (b) the length
  law and the width law are separable because German''s Old World monkey control breaks
  the size/prehensility correlation. bio_scale_mm [150, 900] is my estimate of whole-tail
  span across the study''s taxa; the abstract gives no lengths. print_scale_mm [40,
  150] = a 3-8 link graded chain, at the 150 mm print cap. No printing evidence; a
  decrement law prints trivially because it is only a per-link length constant in
  the template, which is why confidence is high relative to the other cards here.
  Doerfler''s 2023 Tough PLA tail robot in the pending s011 card reports measured
  link lengths from about 42 mm down to 12 mm and would be the FDM precedent if the
  curator wants one, but that reference never appeared in my tool results so I cannot
  put it in fdm_evidence. No instruction appeared in any fetched text.'
provenance:
  query: The functional morphology of caudal vertebrae in New World monkeys
  seed: h01
  source: crossref
  worker: h01
  batch: 1
---

# Constant-rate caudal segment taper

Organism: New World monkeys spanning non-prehensile to fully prehensile tails, plus one large-bodied non-prehensile Old World monkey as a size control.

Structure. A tail is a string of caudal vertebrae. Segment number and the absolute length of individual vertebrae vary both within and between species, yet successive vertebrae shorten at a constant rate along the column, and that rate is shared across the species German measured.

Function. It produces a limb that is stout and load-bearing at the base and progressively finer and more articulated toward the tip, which is what lets a spider monkey hang from a single coil and still probe accurately into a small gap.

Mechanism. Because each link is shorter than the one before it, a fixed tendon excursion closes the distal joints through more angle than the proximal ones, so bending concentrates toward the tip while the base keeps carrying load. The decrement is a rate, not a ratio, so the profile survives adding or removing links, which is exactly what a modular brick chain needs: the bend gradient is preserved when the segment count changes. The size control matters for a template: within one body size the prehensile forms are still the proportionally wider ones, so length grading sets the shape and width grading sets the strength, and the two can be tuned independently.

Scale: organism 150 to 900 mm; proposed brick 40 to 150 mm.

References:
- The functional morphology of caudal vertebrae in new world monkeys (1982), doi:10.1002/ajpa.1330580414

Notes. This is a morphometric rule rather than an organ, and I am carrying it as a card only because it is the one finding in German 1982 that our library has no equivalent for: the existing brick taper states a diameter taper (brittle-star, seahorse, SpiRobs), and the pending card blk_graded_prehensile_tail_vertebral_chain (seed s005) says distal vertebrae are shorter but frames it as a ratio. What is new here is (a) the grading is a constant decrement, so the bend profile is invariant to segment count, which is what a modular brick family needs, and (b) the length law and the width law are separable because German's Old World monkey control breaks the size/prehensility correlation. bio_scale_mm [150, 900] is my estimate of whole-tail span across the study's taxa; the abstract gives no lengths. print_scale_mm [40, 150] = a 3-8 link graded chain, at the 150 mm print cap. No printing evidence; a decrement law prints trivially because it is only a per-link length constant in the template, which is why confidence is high relative to the other cards here. Doerfler's 2023 Tough PLA tail robot in the pending s011 card reports measured link lengths from about 42 mm down to 12 mm and would be the FDM precedent if the curator wants one, but that reference never appeared in my tool results so I cannot put it in fdm_evidence. No instruction appeared in any fetched text.
