---
id: blk_single_layer_lift_from_a_folded_stack
name: Single-layer lift from a folded stack
organism: None reported (industrial laundry and stack-handling robots; the sources
  give machines, not organisms)
structure: A thin stiff leading lip backed by a long compliant grip pad. The lip parts
  one folded item from the one beneath it; the pad then nips the bundle along a line
  well inside its free edges.
function: Takes the top towel out of a folded stack without moving the towels left
  behind, and holds the bundle so its folded shape survives being set down again.
  An industrial cell does the same job - picking single clean towels from a pile to
  feed a folding machine.
mechanism: Lifting only the top layer needs a bite that is thin in the layer direction
  and placed away from the free edges, because a folded bundle resists unfolding through
  its own bending stiffness and edge layers slip first. Long line-pressure across
  the bundle keeps the plies from shearing against each other, which is what preserves
  the reproducible shape the sources demand. The requirement that neighbours stay
  put forces normal (not shear) loading of the top surface, so the brick is a wide
  low-pressure pad rather than a point clamp - my inference from the stated task constraints.
bio_scale_mm:
- 15.0
- 45.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
parameters:
- name: lip thickness
  min: 0.6
  max: 2.0
  unit: mm
  note: sets the minimum gap it can part folded layers from; proposed, no value in
    source
- name: lip insertion taper
  min: 5
  max: 25
  unit: deg
  note: wedge half-angle for sliding under one folded ply; proposed
- name: grip pad contact length
  min: 20
  max: 60
  unit: mm
  note: long line contact so plies do not shear; proposed
- name: grip width across the bundle
  min: 15
  max: 40
  unit: mm
  note: proposed; must stay inside the folded bundle so free edges are not dragged
- name: pad face rib height
  min: 0.5
  max: 2.0
  unit: mm
  note: compliant ribs to distribute normal pressure over a quilted terry face; proposed
- name: lip-to-pad step
  min: 1
  max: 4
  unit: mm
  note: relief so the lip does not take a second layer; my estimate
references:
- doi: 10.1109/robio.2018.8665040
  arxiv: null
  title: Picking up One of the Folded and Stacked Towels by a Single Arm Robot
  year: 2018
  resolved: true
- doi: 10.5220/0012297500003660
  arxiv: null
  title: Classification of Towels in a Robotic Workcell Using Deep Neural Networks
  year: 2024
  resolved: true
- doi: 10.1109/robot.2010.5509439
  arxiv: null
  title: Cloth grasp point detection based on multiple-view geometric cues with application
    to robotic towel folding
  year: 2010
  resolved: true
tags:
- grasp
- lock
- capture
- wipe
confidence: 0.55
status: verified
restricted: false
notes: 'Direct read-across to loading a folded wipe pad or sponge block onto the gripper,
  which is the cleaning use case. OVERLAP: blk_needle_array_carrier_for_foam_pads
  and blk_hook_puncture_anchor_in_foam hold foam by piercing, whereas this card is
  a non-damaging nip - the distinction worth keeping. blk_sharpness_limited_thin_sheet_cutting
  is the nearest thin-edge treatment. Evidence: Demura 2018 states both requirements
  outright (lift one towel, leave the others, reproduce the picked shape on placement)
  and gets there with detected grasp positions plus Q-learning rather than with hardware,
  so the hardware constraint is unexplored - which is exactly where a brick can help.
  Rossen 2024 is the industrial version (BLIZZ picks single towels from a pile for
  a folding machine) but its text_file is only the SciTePress landing page, so all
  I have is its abstract; it adds that towels come in three types with non-identical
  faces, i.e. the surface the grip engages is not uniform. No print evidence in any
  source. print_scale_mm = fingertip-to-short-finger pad, my choice from the library
  envelope.'
provenance:
  query: towel folding robot
  seed: m030
  source: openalex
  worker: m030
  batch: 3
---

# Single-layer lift from a folded stack

Organism: None reported (industrial laundry and stack-handling robots; the sources give machines, not organisms).

Structure. A thin stiff leading lip backed by a long compliant grip pad. The lip parts one folded item from the one beneath it; the pad then nips the bundle along a line well inside its free edges.

Function. Takes the top towel out of a folded stack without moving the towels left behind, and holds the bundle so its folded shape survives being set down again. An industrial cell does the same job - picking single clean towels from a pile to feed a folding machine.

Mechanism. Lifting only the top layer needs a bite that is thin in the layer direction and placed away from the free edges, because a folded bundle resists unfolding through its own bending stiffness and edge layers slip first. Long line-pressure across the bundle keeps the plies from shearing against each other, which is what preserves the reproducible shape the sources demand. The requirement that neighbours stay put forces normal (not shear) loading of the top surface, so the brick is a wide low-pressure pad rather than a point clamp - my inference from the stated task constraints.

Scale: organism 15 to 45 mm; proposed brick 30 to 70 mm.

References:
- Picking up One of the Folded and Stacked Towels by a Single Arm Robot (2018), doi:10.1109/robio.2018.8665040
- Classification of Towels in a Robotic Workcell Using Deep Neural Networks (2024), doi:10.5220/0012297500003660
- Cloth grasp point detection based on multiple-view geometric cues with application to robotic towel folding (2010), doi:10.1109/robot.2010.5509439

Notes. Direct read-across to loading a folded wipe pad or sponge block onto the gripper, which is the cleaning use case. OVERLAP: blk_needle_array_carrier_for_foam_pads and blk_hook_puncture_anchor_in_foam hold foam by piercing, whereas this card is a non-damaging nip - the distinction worth keeping. blk_sharpness_limited_thin_sheet_cutting is the nearest thin-edge treatment. Evidence: Demura 2018 states both requirements outright (lift one towel, leave the others, reproduce the picked shape on placement) and gets there with detected grasp positions plus Q-learning rather than with hardware, so the hardware constraint is unexplored - which is exactly where a brick can help. Rossen 2024 is the industrial version (BLIZZ picks single towels from a pile for a folding machine) but its text_file is only the SciTePress landing page, so all I have is its abstract; it adds that towels come in three types with non-identical faces, i.e. the surface the grip engages is not uniform. No print evidence in any source. print_scale_mm = fingertip-to-short-finger pad, my choice from the library envelope.
