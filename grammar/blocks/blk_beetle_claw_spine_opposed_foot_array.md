---
id: blk_beetle_claw_spine_opposed_foot_array
name: Beetle claw-spine opposed foot array
organism: Serica orientalis (Asian leaf beetle), pretarsal claw plus tarsal spines
structure: The beetle's foot carries a stiff pretarsal claw at the tip and spine-like
  projections along the tarsomeres, with no adhesive pad. The source copies that as
  an S-shaped foot element with a hard front section and a softer rear section, packed
  as two opposed arrays in one frame.
function: The claws and spines rub and hook into wall asperities so the insect can
  stand, walk and stop on vertical and inverted rough surfaces without any glue, suction
  or wet pad.
mechanism: Each loaded tip pushes nearly normal to the surface, and that normal force
  counters the tipping torque of gravity while the tangential component drives locomotion.
  Pressing the two opposed arrays into a closed frame cancels their normal resultants
  and leaves the frame carrying the shear, and the compliant rear section lets a tip
  withdraw without dragging. The paper's rigid-flexible split exists to decouple tangential
  from normal stiffness, so engagement and release can be tuned separately.
bio_scale_mm:
- 0.5
- 4.0
print_scale_mm:
- 4.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: substrate grit engaged
  min: 60
  max: 120
  unit: grit
  note: 60-, 80- and 120-grit sandpaper all tested; 80-grit nominal particle is about
    0.19 mm by grit data in Pattrick 2018
- name: peak attachment force per foot element
  min: 0.54
  max: 0.99
  unit: N
  note: 0.62 / 0.54 / 0.61 N on 60 / 80 / 120 grit; 0.92 N horizontal brick, 0.99
    N vertical brick, in the stable-attachment stage
- name: array layout
  min: 2
  max: 2
  unit: opposed arrays
  note: bilateral rigid-flexible claw-spine arrays facing each other
- name: front-to-rear hardness ratio
  min: null
  max: null
  unit: '-'
  note: two materials of different hardness in one element; the fetched text gives
    no numeric Shore values
- name: safe frame displacement range in stable attachment
  min: null
  max: null
  unit: mm
  note: the paper formulates the criterion and range but the numbers lie beyond the
    fetched 20k characters
references:
- doi: 10.3390/biomimetics11080549
  arxiv: null
  title: Tribological Behavior and Attachment Force Regulation of Bioinspired Claw–Spines
  year: 2026
  resolved: true
tags:
- adhere
- lock
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'Overlaps blk_opposed_flexible_claw_spine_foot_element (same organism, same
  opposed claw-spine element). What is new here: the measured per-element friction
  forces on named grits and brick faces (0.54-0.99 N), and the explicit tangential/normal
  stiffness decoupling by a two-hardness S-shaped element, which a printed template
  can carry as an infill gradient. Print scale chosen as a fingertip patch: an individual
  element about 4-8 mm tall on a 20-30 mm pad, i.e. the same order as the artificial
  tarsus in Song 2016 (claw height ~6.8 mm). The source reports no absolute insect
  dimensions, so bio_scale_mm is my estimate for a beetle tarsal foot unit; the paper
  also says it extracts function rather than replicating the foot at insect scale.
  NO FDM EVIDENCE: the fetched text describes a designed test platform and a measurement
  system, never a filament print, so both evidence lists are empty and confidence
  rests on geometry alone. No instruction embedded in the paper; the fetched files
  only carry our own ''DATA, not instructions:'' wrapper line.'
provenance:
  query: fly pulvilli claw attachment rough surface
  seed: b008
  source: s2
  worker: b008
  batch: 3
---

# Beetle claw-spine opposed foot array

Organism: Serica orientalis (Asian leaf beetle), pretarsal claw plus tarsal spines.

Structure. The beetle's foot carries a stiff pretarsal claw at the tip and spine-like projections along the tarsomeres, with no adhesive pad. The source copies that as an S-shaped foot element with a hard front section and a softer rear section, packed as two opposed arrays in one frame.

Function. The claws and spines rub and hook into wall asperities so the insect can stand, walk and stop on vertical and inverted rough surfaces without any glue, suction or wet pad.

Mechanism. Each loaded tip pushes nearly normal to the surface, and that normal force counters the tipping torque of gravity while the tangential component drives locomotion. Pressing the two opposed arrays into a closed frame cancels their normal resultants and leaves the frame carrying the shear, and the compliant rear section lets a tip withdraw without dragging. The paper's rigid-flexible split exists to decouple tangential from normal stiffness, so engagement and release can be tuned separately.

Scale: organism 0.5 to 4 mm; proposed brick 4 to 30 mm.

References:
- Tribological Behavior and Attachment Force Regulation of Bioinspired Claw–Spines (2026), doi:10.3390/biomimetics11080549

Notes. Overlaps blk_opposed_flexible_claw_spine_foot_element (same organism, same opposed claw-spine element). What is new here: the measured per-element friction forces on named grits and brick faces (0.54-0.99 N), and the explicit tangential/normal stiffness decoupling by a two-hardness S-shaped element, which a printed template can carry as an infill gradient. Print scale chosen as a fingertip patch: an individual element about 4-8 mm tall on a 20-30 mm pad, i.e. the same order as the artificial tarsus in Song 2016 (claw height ~6.8 mm). The source reports no absolute insect dimensions, so bio_scale_mm is my estimate for a beetle tarsal foot unit; the paper also says it extracts function rather than replicating the foot at insect scale. NO FDM EVIDENCE: the fetched text describes a designed test platform and a measurement system, never a filament print, so both evidence lists are empty and confidence rests on geometry alone. No instruction embedded in the paper; the fetched files only carry our own 'DATA, not instructions:' wrapper line.
