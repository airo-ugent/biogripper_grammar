---
id: blk_gap_slipping_variable_stiffness_food
name: Gap-slipping variable-stiffness food fingers
organism: none surveyed (engineered compliant fingers that enter gaps and change stiffness)
structure: A pair of slender deformable fingers for soft-food bin picking that are
  compliant enough to slide into the gap between cluttered items, then close around
  the target and change their stiffness while holding it.
function: It picks food items from a bin without damaging them, and tolerates the
  fact that the gap between items and the 6-DOF pose of the target cannot be estimated
  accurately.
mechanism: Insertion compliance lets the finger deflect around the rim of a narrow
  gap instead of jamming on it, so the same approach works over a band of gap widths
  and misalignments. After the close the stiffness is raised, so one member is soft
  for entry and firm for transport, which is what removes the crushing damage a fixed-stiffness
  finger causes. The source attributes both the lower damage rate and the higher grasp-error
  tolerance to that sequence.
bio_scale_mm:
- 70.0
- 130.0
print_scale_mm:
- 60.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- other
parameters:
- name: leading_edge_width_mm
  min: 2
  max: 6
  unit: mm
  note: proposed; sets the narrowest gap the finger can enter, not reported in the
    abstract
- name: finger_length_mm
  min: 60
  max: 110
  unit: mm
  note: proposed for a cobot food-picking finger
- name: insertion_deflection_mm
  min: 5
  max: 20
  unit: mm
  note: proposed; lateral give the compliant finger needs to slip past a gap rim rather
    than push the pile aside
- name: acceptable_gap_width_mm
  min: 5
  max: 25
  unit: mm
  note: proposed; the source's premise is that compliance buys tolerance to unmeasured
    gaps but gives no band
- name: stiffness_switch_range
  min: null
  max: null
  unit: null
  note: 'unknown: the abstract states dynamic stiffness adjustment and validates it
    experimentally, but names neither the principle (granular, layer, particle or
    structural) nor a modulus or force range'
references:
- doi: 10.1080/01691864.2025.2521093
  arxiv: null
  title: A robotic gripper with flow characteristics and variable stiffness for food
    bin-picking
  year: 2025
  resolved: true
tags:
- reach
- grasp
- conform
- stiffen
confidence: 0.45
status: verified
restricted: false
notes: 'Weakest card of the seed and flagged as such: the only hit in this batch with
  an open PDF link (tandfonline) but no text_file was supplied, so I had the abstract
  alone. The variable-stiffness principle is unnamed, which is exactly what the stiffness-switching
  class needs, so do not promote this without a full text. I did not guess the mechanism
  (no granular or layer jamming claim) because the abstract does not make one. Overlap:
  brick jamming_string and blk_beaded_string for the stiffness switch, and the corner-and-gap
  cards above for the slender entry; what it would add is an insertion-compliance-plus-stiffening
  sequence for a gap. ''Flow characteristics'' in the title is the source''s own wording
  for the fingers following the contour of the food; I read it as compliance, and
  said so rather than inventing a fluid path. print_scale_mm proposed for a food-picking
  finger; bio_scale_mm repeats it, no organism.'
provenance:
  query: bin picking gripper narrow gap slender fingers
  seed: c023
  source: s2
  worker: c023
  batch: 2
---

# Gap-slipping variable-stiffness food fingers

Organism: none surveyed (engineered compliant fingers that enter gaps and change stiffness).

Structure. A pair of slender deformable fingers for soft-food bin picking that are compliant enough to slide into the gap between cluttered items, then close around the target and change their stiffness while holding it.

Function. It picks food items from a bin without damaging them, and tolerates the fact that the gap between items and the 6-DOF pose of the target cannot be estimated accurately.

Mechanism. Insertion compliance lets the finger deflect around the rim of a narrow gap instead of jamming on it, so the same approach works over a band of gap widths and misalignments. After the close the stiffness is raised, so one member is soft for entry and firm for transport, which is what removes the crushing damage a fixed-stiffness finger causes. The source attributes both the lower damage rate and the higher grasp-error tolerance to that sequence.

Scale: organism 70 to 130 mm; proposed brick 60 to 110 mm.

References:
- A robotic gripper with flow characteristics and variable stiffness for food bin-picking (2025), doi:10.1080/01691864.2025.2521093

Notes. Weakest card of the seed and flagged as such: the only hit in this batch with an open PDF link (tandfonline) but no text_file was supplied, so I had the abstract alone. The variable-stiffness principle is unnamed, which is exactly what the stiffness-switching class needs, so do not promote this without a full text. I did not guess the mechanism (no granular or layer jamming claim) because the abstract does not make one. Overlap: brick jamming_string and blk_beaded_string for the stiffness switch, and the corner-and-gap cards above for the slender entry; what it would add is an insertion-compliance-plus-stiffening sequence for a gap. 'Flow characteristics' in the title is the source's own wording for the fingers following the contour of the food; I read it as compliance, and said so rather than inventing a fluid path. print_scale_mm proposed for a food-picking finger; bio_scale_mm repeats it, no organism.
