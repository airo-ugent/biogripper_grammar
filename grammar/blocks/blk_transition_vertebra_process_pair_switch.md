---
id: blk_transition_vertebra_process_pair_switch
name: Transition vertebra process-pair switch
organism: 'Platyrrhini (New World monkeys: Cebus albifrons, Alouatta villosa, Ateles
  geoffroyi, Pithecia, Chiropotes), with Presbytis as a large non-prehensile catarrhine
  control'
structure: One landmark caudal vertebra part way down the tail where the bone changes
  from carrying a single pair of transverse processes to carrying two pairs. German
  notes that several other features change at the same place and that the changes
  usually all fall on one bone.
function: It marks the boundary between the proximal tail, whose motions of abduction,
  adduction, flexion and extension are much the same in grasping and non-grasping
  species, and the distal tail, whose extra process pairs serve the muscles of a grasping
  tip. The bone is the skeleton's index of where the chain's actuator budget changes.
mechanism: Each extra process pair gives a link another attachment and lever station,
  so a distal link can be rolled as well as swung while a proximal link cannot. The
  load-bearing result for a template is that in New World monkeys the switch sits
  at a constant proportion of the tail whatever the tail's function or absolute length,
  and only the non-prehensile catarrhine control moves it further forward. Its position
  is therefore written as a fraction of the link count or of chain length rather than
  as a fixed link index, so one constant survives adding or removing links.
bio_scale_mm:
- 4.0
- 40.0
print_scale_mm:
- 12.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: transition_fraction_of_chain
  min: 0.3
  max: 0.6
  unit: ratio
  note: proposed. German locates the transition as percent of bones and percent of
    tail length preceding it, and reports it as constant across the platyrrhines;
    the figure values are not in the extracted text
- name: process_pairs_proximal_segment
  min: 1
  max: 1
  unit: count
  note: 'source statement: vertebrae before the transition have a single pair of transverse
    processes'
- name: process_pairs_distal_segment
  min: 2
  max: 2
  unit: count
  note: 'source statement: vertebrae after the transition have two pairs'
- name: landmark_bone_count
  min: 1
  max: 1
  unit: count
  note: 'source statement: the several coincident changes usually occur in one bone,
    so the switch is a single step, not a ramp'
- name: links_per_chain
  min: 3
  max: 8
  unit: count
  note: proposed for a brick inside the 150 mm cap; the source measured 17 to 35 bones
    per tail, so a printed chain is a scaled section
- name: node_pair_angular_spacing_deg
  min: 60
  max: 120
  unit: deg
  note: proposed; how the added second anchor pair is spread around the link to bias
    roll versus lateral bend
- name: tendon_anchor_bore_diameter_mm
  min: 1.6
  max: 4.0
  unit: mm
  note: proposed for 1 to 3 mm cord or a printed eyelet on a 0.4 mm nozzle
references:
- doi: 10.1002/ajpa.1330580414
  arxiv: null
  title: The Functional Morphology of Caudal Vertebrae in New World Monkeys
  year: 1982
  resolved: true
tags:
- grasp
- wrap
- reach
- conform
confidence: 0.72
status: merged
restricted: false
notes: 'OVERLAP: batch-01 seed h01 mined this same paper from its abstract into blk_flared_vertebral_wings_for_axial_twist,
  which already carries a proposed parameter wing_pairs_per_segment 1 to 2. That card
  guesses the two-pair state as a design option; German''s text makes it a real, positioned
  anatomical step whose location is scale-invariant, which is the new content here
  and the reason this is a separate card rather than a re-find. Also supports the
  empty `route` brick (tendon anchors on a segment) alongside blk_offset_tendon_nodes_on_a_vertebra.
  Fig. 4 shows an Ateles third vertebra as proximal type and a tenth as distal type,
  so in spider monkeys the step lies between those; the exact fraction is only in
  Figure 5, whose values the PDF text extraction lost. bio_scale_mm [4, 40] is my
  estimate for one caudal vertebra with its process pairs, not a source measurement;
  print_scale_mm [12, 45] is one distal link with two anchor pairs, the smallest part
  that still shows the step. Both evidence lists are empty: nothing in this 1982 paper
  was printed, and the library''s own printed precedent for tendon-process links is
  Doerfler 2023 in blk_spider_monkey_prehensile_tail_chain, which I did not read and
  therefore do not cite. Printability argument is plain: two node pairs on a PETG
  or PLA link with a thin TPU hinge web, no unsupported features.'
provenance:
  query: The functional morphology of caudal vertebrae in New World monkeys
  seed: h01
  source: human
  worker: h01
  batch: 2
---

# Transition vertebra process-pair switch

Organism: Platyrrhini (New World monkeys: Cebus albifrons, Alouatta villosa, Ateles geoffroyi, Pithecia, Chiropotes), with Presbytis as a large non-prehensile catarrhine control.

Structure. One landmark caudal vertebra part way down the tail where the bone changes from carrying a single pair of transverse processes to carrying two pairs. German notes that several other features change at the same place and that the changes usually all fall on one bone.

Function. It marks the boundary between the proximal tail, whose motions of abduction, adduction, flexion and extension are much the same in grasping and non-grasping species, and the distal tail, whose extra process pairs serve the muscles of a grasping tip. The bone is the skeleton's index of where the chain's actuator budget changes.

Mechanism. Each extra process pair gives a link another attachment and lever station, so a distal link can be rolled as well as swung while a proximal link cannot. The load-bearing result for a template is that in New World monkeys the switch sits at a constant proportion of the tail whatever the tail's function or absolute length, and only the non-prehensile catarrhine control moves it further forward. Its position is therefore written as a fraction of the link count or of chain length rather than as a fixed link index, so one constant survives adding or removing links.

Scale: organism 4 to 40 mm; proposed brick 12 to 45 mm.

References:
- The Functional Morphology of Caudal Vertebrae in New World Monkeys (1982), doi:10.1002/ajpa.1330580414

Notes. OVERLAP: batch-01 seed h01 mined this same paper from its abstract into blk_flared_vertebral_wings_for_axial_twist, which already carries a proposed parameter wing_pairs_per_segment 1 to 2. That card guesses the two-pair state as a design option; German's text makes it a real, positioned anatomical step whose location is scale-invariant, which is the new content here and the reason this is a separate card rather than a re-find. Also supports the empty `route` brick (tendon anchors on a segment) alongside blk_offset_tendon_nodes_on_a_vertebra. Fig. 4 shows an Ateles third vertebra as proximal type and a tenth as distal type, so in spider monkeys the step lies between those; the exact fraction is only in Figure 5, whose values the PDF text extraction lost. bio_scale_mm [4, 40] is my estimate for one caudal vertebra with its process pairs, not a source measurement; print_scale_mm [12, 45] is one distal link with two anchor pairs, the smallest part that still shows the step. Both evidence lists are empty: nothing in this 1982 paper was printed, and the library's own printed precedent for tendon-process links is Doerfler 2023 in blk_spider_monkey_prehensile_tail_chain, which I did not read and therefore do not cite. Printability argument is plain: two node pairs on a PETG or PLA link with a thin TPU hinge web, no unsupported features.
