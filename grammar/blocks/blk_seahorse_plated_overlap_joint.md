---
id: blk_seahorse_plated_overlap_joint
name: Seahorse plated overlap joint
organism: Hippocampus (seahorses); imaged H. reidi and H. kuda
structure: The tail is a chain of articulating segments with a square cross-section,
  each segment built from four bony plates that meet at overlapping joints and surround
  a central vertebra. The plates run at about 1.5:1 biomineral to biopolymer by weight.
function: The tail works as a fifth limb, gripping and holding seagrass, mangrove
  root and reef, while the plated armour resists predators that attack by crushing.
mechanism: At each joint the plate edges ride over one another, so the chain bends
  at low resistance while the overlap keeps the plates located and the body covered.
  Under radial crush the armour buckles and deforms in a controlled way, flattening
  to nearly 50 per cent of its original width before the vertebral column fractures,
  which turns a bite into a long energy-absorbing stroke. The square section also
  adds contact area for wrapping and keeps the plates organised while the tail grips.
bio_scale_mm:
- 8.0
- 30.0
print_scale_mm:
- 12.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- host_jaw
parameters:
- name: plates per segment
  min: 4
  max: 4
  unit: count
  note: 'source: four bony plates around a central vertebra'
- name: segment width across flats
  min: 8
  max: 30
  unit: mm
  note: not reported by the review; estimate from the micro-CT segments in its fig.
    17b
- name: segment pitch (length)
  min: 6
  max: 25
  unit: mm
  note: not reported; printed knob
- name: plate overlap ratio
  min: 0.15
  max: 0.5
  unit: ratio
  note: '''overlapping joints'' stated, no number given'
- name: radial crush to failure
  min: 0.35
  max: 0.5
  unit: strain
  note: 'source: compressed up to nearly 50% of original width before the vertebral
    column fractures'
- name: central vertebral core fraction
  min: 0.15
  max: 0.4
  unit: ratio of width
  note: core present in figure; fraction not stated
- name: biomineral to biopolymer ratio
  min: 1.2
  max: 1.8
  unit: ratio by weight
  note: 'source table: 1.5:1 for seahorse bony plates; printed analogue is hard skin
    to soft core volume ratio'
references:
- doi: 10.1016/j.msec.2015.10.033
  arxiv: null
  title: Structure and mechanical properties of selected protective systems in marine
    organisms
  year: 2016
  resolved: true
tags:
- grasp
- wrap
- lock
- stiffen
- conform
confidence: 0.8
status: parked
restricted: false
notes: 'Overlap: this documents the same mechanism as the ''Seahorse square-ring spiral
  tail chain'' card, plus the taper, vertebra and intervertebral bricks. Its value
  is that it is a published anchor for that geometry: the review is Naleway, Taylor,
  Porter, Meyers & McKittrick (2016). It adds numbers: about 50% radial crush before
  vertebral fracture, four plates per square segment, 1.5:1 mineral to polymer. Two
  doubts: the crush figure is from excised (deceased) tail skeletons, so it is armour
  crush and not a live grasping measurement, and no segment dimension is given in
  the text, so bio_scale_mm [8, 30] is my estimate from the micro-CT images. Primary
  sources are the review''s refs [150] (Porter et al., Acta Biomater. 9 (2013) 6763-6770,
  deformable seahorse armour) and [154] (Porter, Adriaens, Hatton, Meyers & McKittrick,
  Science 349 (2015), ''Why the seahorse tail is square''), neither read here. No
  print evidence in the text.'
provenance:
  query: Structure and mechanical properties of selected protective systems in marine
    organisms
  seed: h03
  source: human
  worker: h03
  batch: 2
---

# Seahorse plated overlap joint

Organism: Hippocampus (seahorses); imaged H. reidi and H. kuda.

Structure. The tail is a chain of articulating segments with a square cross-section, each segment built from four bony plates that meet at overlapping joints and surround a central vertebra. The plates run at about 1.5:1 biomineral to biopolymer by weight.

Function. The tail works as a fifth limb, gripping and holding seagrass, mangrove root and reef, while the plated armour resists predators that attack by crushing.

Mechanism. At each joint the plate edges ride over one another, so the chain bends at low resistance while the overlap keeps the plates located and the body covered. Under radial crush the armour buckles and deforms in a controlled way, flattening to nearly 50 per cent of its original width before the vertebral column fractures, which turns a bite into a long energy-absorbing stroke. The square section also adds contact area for wrapping and keeps the plates organised while the tail grips.

Scale: organism 8 to 30 mm; proposed brick 12 to 45 mm.

References:
- Structure and mechanical properties of selected protective systems in marine organisms (2016), doi:10.1016/j.msec.2015.10.033

Notes. Overlap: this documents the same mechanism as the 'Seahorse square-ring spiral tail chain' card, plus the taper, vertebra and intervertebral bricks. Its value is that it is a published anchor for that geometry: the review is Naleway, Taylor, Porter, Meyers & McKittrick (2016). It adds numbers: about 50% radial crush before vertebral fracture, four plates per square segment, 1.5:1 mineral to polymer. Two doubts: the crush figure is from excised (deceased) tail skeletons, so it is armour crush and not a live grasping measurement, and no segment dimension is given in the text, so bio_scale_mm [8, 30] is my estimate from the micro-CT images. Primary sources are the review's refs [150] (Porter et al., Acta Biomater. 9 (2013) 6763-6770, deformable seahorse armour) and [154] (Porter, Adriaens, Hatton, Meyers & McKittrick, Science 349 (2015), 'Why the seahorse tail is square'), neither read here. No print evidence in the text.
