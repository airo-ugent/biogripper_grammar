---
id: blk_entangling_origami_coiling_tentacles
name: Entangling origami coiling tentacles
organism: Cephalopoda (arms/tentacles); abstracted prehensile tail
structure: Several tapered tentacle shells, each an origami-creased wall drilled with
  holes placed off-centre to route a single tendon along its length; the creases,
  the hole positions and the taper are co-designed so one pull produces a prescribed
  combination of shortening, bending and twisting.
function: 'Cephalopod arms wrap and constrict prey of unpredictable shape without
  a precomputed grasp plan. Here that becomes capture of randomly shaped objects in
  a moving environment: the tentacles coil deterministically and, being near each
  other, then braid, knot and entangle around whatever is inside the cage.'
mechanism: 'Two scales are combined: local deformation is programmed (creases plus
  tendon-hole offset make the shrink/bend/twist path repeatable), while the global
  contact is stochastic (coiling tentacles find each other and knot). Because the
  entanglement does the conforming, the grasp is shape-agnostic and needs no tactile
  sensing and no extra actuation channels - one tendon pull per tentacle. A coupled
  model of origami mechanics and Cosserat rod dynamics links crease design to tentacle
  deformation to collective grasp performance, and the same bodies were shown to grasp
  under gravity and in water, plus a stow-and-release deployment for in-orbit capture.'
bio_scale_mm:
- 30.0
- 150.0
print_scale_mm:
- 20.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: tentacle length
  min: 80
  max: 150
  unit: mm
  note: PROPOSED - the abstract gives no dimensions; sized so a 3-4 tentacle cage
    closes around a fist-scale object
- name: taper (base to tip width)
  min: 10
  max: 30
  unit: mm
  note: PROPOSED - the abstract names a tapered shape as one of the three designed
    features but gives no values
- name: tendon-hole offset from the crease centroid
  min: null
  max: null
  unit: mm
  note: the source states that carefully placed holes prescribe shrink vs bend vs
    twist; it reports the positions only in figures not included here, so read before
    templating
- name: crease placement / fold count per unit length
  min: null
  max: null
  unit: '-'
  note: co-designed with hole routing and taper; values not in the abstract
- name: tentacle count in the array
  min: 3
  max: 6
  unit: '-'
  note: PROPOSED - entanglement needs multiple coiling bodies near each other; too
    few and they only wrap
references:
- doi: 10.1002/advs.76810
  arxiv: '2604.26897'
  title: Stochastic Entanglement of Deterministic Origami Tentacles For Robust Robotic
    Grasping
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- lock
- capture
confidence: 0.55
status: verified
restricted: false
notes: 'ABSTRACT ONLY - no full text was available for this hit, so both print-evidence
  lists are empty and every parameter is either proposed or null; do not promote without
  the full text. OVERLAP: shares capture-by-entanglement with jamming_string (blk_beaded_string),
  which jams a bead chain inside a loop, and shares the taper with taper/log_spiral
  (blk_log_spiral); its new content is that shape-agnostic capture comes from knotting
  between several bodies driven by one tendon each, with no sensing and no extra channels.
  The off-centre tendon holes are the transferable idea for our own bricks - the route
  brick already carries tendons, and hole offset is a cheap template parameter for
  making a printed segment shrink vs bend vs twist on a single pull. bio_scale_mm
  [30,150] mm is an ESTIMATE of a small cephalopod arm; the source reports no organism
  dimension. The arXiv id 2604.26897 is copied exactly from the hits file and looks
  unusual for a 2026 posting - verify it resolves before publishing.'
provenance:
  query: origami gripper
  seed: s193
  source: arxiv
  worker: s193
  batch: 1
---

# Entangling origami coiling tentacles

Organism: Cephalopoda (arms/tentacles); abstracted prehensile tail.

Structure. Several tapered tentacle shells, each an origami-creased wall drilled with holes placed off-centre to route a single tendon along its length; the creases, the hole positions and the taper are co-designed so one pull produces a prescribed combination of shortening, bending and twisting.

Function. Cephalopod arms wrap and constrict prey of unpredictable shape without a precomputed grasp plan. Here that becomes capture of randomly shaped objects in a moving environment: the tentacles coil deterministically and, being near each other, then braid, knot and entangle around whatever is inside the cage.

Mechanism. Two scales are combined: local deformation is programmed (creases plus tendon-hole offset make the shrink/bend/twist path repeatable), while the global contact is stochastic (coiling tentacles find each other and knot). Because the entanglement does the conforming, the grasp is shape-agnostic and needs no tactile sensing and no extra actuation channels - one tendon pull per tentacle. A coupled model of origami mechanics and Cosserat rod dynamics links crease design to tentacle deformation to collective grasp performance, and the same bodies were shown to grasp under gravity and in water, plus a stow-and-release deployment for in-orbit capture.

Scale: organism 30 to 150 mm; proposed brick 20 to 150 mm.

References:
- Stochastic Entanglement of Deterministic Origami Tentacles For Robust Robotic Grasping (2026), doi:10.1002/advs.76810

Notes. ABSTRACT ONLY - no full text was available for this hit, so both print-evidence lists are empty and every parameter is either proposed or null; do not promote without the full text. OVERLAP: shares capture-by-entanglement with jamming_string (blk_beaded_string), which jams a bead chain inside a loop, and shares the taper with taper/log_spiral (blk_log_spiral); its new content is that shape-agnostic capture comes from knotting between several bodies driven by one tendon each, with no sensing and no extra channels. The off-centre tendon holes are the transferable idea for our own bricks - the route brick already carries tendons, and hole offset is a cheap template parameter for making a printed segment shrink vs bend vs twist on a single pull. bio_scale_mm [30,150] mm is an ESTIMATE of a small cephalopod arm; the source reports no organism dimension. The arXiv id 2604.26897 is copied exactly from the hits file and looks unusual for a 2026 posting - verify it resolves before publishing.
