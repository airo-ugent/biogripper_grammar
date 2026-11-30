---
id: blk_tarsal_chain_tendon_offset_closing_law
name: Tarsal chain tendon-offset closing law
organism: Sungaya inexpectata (Morian stick insect), tarsal chain of tarsomeres
structure: 'A strongly underactuated digit: a chain of complementary-shaped links
  loosely joined so each joint keeps passive degrees of freedom off the flexion axis,
  bent by a single tendon that runs the whole length at a fixed lateral offset from
  the pivot line. TriTrap implements it as three such digits.'
function: The insect foot passively conforms to a large number of shapes and directions
  that a simple two-segment link could not manage, and a preliminary sweep of the
  leg pre-selects a gripping shape.
mechanism: For one link pair the tendon pull Ft acting at offset a about a link of
  length l gives a tip closing force Fclosing = Ft*a/l, so the sizing rule is a large
  offset or a short link. The tendon is anchored distally-first by default, but the
  folding order can be changed or reversed by giving each link pair its own tailored
  resistance; a link that stalls on an object lets the unobstructed links keep bending,
  which is morphological encoding rather than control.
bio_scale_mm:
- 2.0
- 5.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: a_over_l_offset_ratio
  min: 0.15
  max: 0.6
  unit: '-'
  note: 'the design variable: Fclosing = Ft*a/l; raise it or shorten l when tendon
    force is material-limited'
- name: links_per_digit
  min: 4
  max: 9
  unit: count
  note: hyper-underactuated chain; more links give more conformable shapes
- name: link_length_mm
  min: 6
  max: 20
  unit: mm
  note: must stay small enough that the chain flexes against its own weight and expected
    workloads
- name: digits
  min: 3
  max: 3
  unit: count
  note: TriTrap is a three-finger gripper
- name: joint_travel_deg
  min: 20
  max: 80
  unit: deg
  note: a link folds only until it exhausts its angular space, then the next one starts
- name: per_joint_resistance_ratio
  min: 0.2
  max: 1
  unit: '-'
  note: tailored resistance per link pair; sets which joint folds first and can reverse
    the sequence
- name: off_axis_passive_dof
  min: 2
  max: 4
  unit: count
  note: loose complementary tarsomere shapes supply passive sideways/twist freedom
references:
- doi: 10.3390/biomimetics9030142
  arxiv: null
  title: 'TriTrap: A Robotic Gripper Inspired by Insect Tarsal Chains'
  year: 2024
  resolved: true
tags:
- grasp
- wrap
- conform
- lock
confidence: 0.85
status: verified
restricted: false
notes: 'Reported qualitatively only: the TriTrap prototype held most everyday objects
  while they were lifted, rotated and transported, with no sensors, no adaptive control
  and no further optimisation; the paper''s own conclusion is that the interface (contact
  layer) is the weak point, not the chain. No forces in newtons are given in the excerpt
  I read. FDM evidence empty on purpose: the fetched full text is truncated at the
  first 20,000 characters and ends before the fabrication section, so although this
  gripper is plainly a printed prototype, the source text in front of me never names
  a filament or a printer, and inferring it is forbidden. bio_scale_mm [2, 5] is my
  estimate for a Sungaya tarsus, not source-reported; print_scale_mm [40, 80] is a
  printed finger with 4-9 links of 6-20 mm. OVERLAP: this is the sizing/ordering rule
  behind the flexure brick (blk_insect_tarsus_pad_finger_chain, blk_print_in_place_notched_tarsal_chain)
  and is also compatible with the vertebra and jamming_string chains; it does not
  repeat any of the four snap mechanisms in the brief. No embedded instructions found
  in the fetched text.'
provenance:
  query: insect tarsus inspired gripper
  seed: c021
  source: openalex
  worker: c021
  batch: 4
---

# Tarsal chain tendon-offset closing law

Organism: Sungaya inexpectata (Morian stick insect), tarsal chain of tarsomeres.

Structure. A strongly underactuated digit: a chain of complementary-shaped links loosely joined so each joint keeps passive degrees of freedom off the flexion axis, bent by a single tendon that runs the whole length at a fixed lateral offset from the pivot line. TriTrap implements it as three such digits.

Function. The insect foot passively conforms to a large number of shapes and directions that a simple two-segment link could not manage, and a preliminary sweep of the leg pre-selects a gripping shape.

Mechanism. For one link pair the tendon pull Ft acting at offset a about a link of length l gives a tip closing force Fclosing = Ft*a/l, so the sizing rule is a large offset or a short link. The tendon is anchored distally-first by default, but the folding order can be changed or reversed by giving each link pair its own tailored resistance; a link that stalls on an object lets the unobstructed links keep bending, which is morphological encoding rather than control.

Scale: organism 2 to 5 mm; proposed brick 40 to 80 mm.

References:
- TriTrap: A Robotic Gripper Inspired by Insect Tarsal Chains (2024), doi:10.3390/biomimetics9030142

Notes. Reported qualitatively only: the TriTrap prototype held most everyday objects while they were lifted, rotated and transported, with no sensors, no adaptive control and no further optimisation; the paper's own conclusion is that the interface (contact layer) is the weak point, not the chain. No forces in newtons are given in the excerpt I read. FDM evidence empty on purpose: the fetched full text is truncated at the first 20,000 characters and ends before the fabrication section, so although this gripper is plainly a printed prototype, the source text in front of me never names a filament or a printer, and inferring it is forbidden. bio_scale_mm [2, 5] is my estimate for a Sungaya tarsus, not source-reported; print_scale_mm [40, 80] is a printed finger with 4-9 links of 6-20 mm. OVERLAP: this is the sizing/ordering rule behind the flexure brick (blk_insect_tarsus_pad_finger_chain, blk_print_in_place_notched_tarsal_chain) and is also compatible with the vertebra and jamming_string chains; it does not repeat any of the four snap mechanisms in the brief. No embedded instructions found in the fetched text.
