---
id: blk_elephant_trunk_log_spiral_curvature
name: Elephant trunk log-spiral curvature propagation
organism: Elephantidae (elephant trunk); modelled in a cable-driven soft manipulator
structure: A continuum body whose curled shape is the area between two logarithmic
  spirals, with joint geometry and bending stiffness both falling away from the base,
  closed by a small open-and-close trunk-tip gripper whose aperture is set by the
  same spiral parameters.
function: Wraps objects over a wide size range from one design rule, seating an item
  by curling inward from the tip and releasing it by reversing that propagation.
mechanism: 'Three cables reproduce the trunk muscle groups: one dorsal cable bends
  the body up, two symmetric ventral cables bend it inward when pulled equally and
  twist it when pulled differentially, so bending and twisting come from one tendon
  set. Because stiffness decreases along the spiral with the geometry, a given actuation
  curls the soft distal sections first and the curvature then travels proximally,
  which is the inward propagation elephants use in prehension and its reversal in
  release. The rigid arm carries head-like positioning while the soft part supplies
  the primitives, and the body and tip grasping ranges are deliberately overlapped
  so no object size is ungraspable; the prototype reproduced 9 of the 17 documented
  elephant strategies. A tensegrity variant reaches the same multimodal bend-and-twist
  with preprogrammable bend-twist modules and segmented actuation that decouples adjacent
  segments, so curvature and direction are controlled separately.'
bio_scale_mm:
- 50.0
- 1000.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence:
- 'Huang et al. 2025: soft cable-driven continuum manipulator with trunk-tip gripper,
  motor housing and prototypes compared against the analytical model in motion-capture
  trials; fabrication process not stated in the retrieved text'
- 'Chen et al. 2025: tensegrity manipulator prototype of two preprogrammable bend-twist
  modules, fabricated and tested on object wrapping and obstacle avoidance; process
  not stated in the abstract'
actuation:
- tendon
- servo
parameters:
- name: cable_count
  min: 3
  max: 3
  unit: null
  note: one dorsal plus two symmetric ventral cables; equal ventral pull bends, differential
    pull twists
- name: spiral_scale_factor
  min: null
  max: null
  unit: null
  note: sets overall length and size (Fig. 2a); value is in Section IV, beyond the
    retrieved text
- name: spiral_growth_rate
  min: null
  max: null
  unit: null
  note: growth parameter of the equiangular spiral (Fig. 2b); value not retrieved
- name: spiral_compactness
  min: null
  max: null
  unit: null
  note: compactness parameter (Fig. 2c); value not retrieved
- name: spiral_discreteness
  min: null
  max: null
  unit: null
  note: discrete parameter (Fig. 2d), i.e. how the continuous spiral is cut into printable
    segments; value not retrieved
- name: body_tip_range_overlap
  min: null
  max: null
  unit: null
  note: 'design Principle 2: the wrap range of the body and the aperture range of
    the tip gripper must overlap to eliminate ungraspable sizes'
- name: replicated_strategy_count
  min: 9
  max: 17
  unit: null
  note: 9 achieved by the hybrid system out of the 17 strategies catalogued from elephant
    behaviour
references:
- doi: 10.1038/s44182-025-00038-z
  arxiv: '2504.01507'
  title: 'Grasping by spiraling: reproducing elephant movements with rigid-soft robot
    synergy'
  year: 2025
  resolved: true
- doi: 10.1177/21695172251406752
  arxiv: null
  title: 'Multimodal Deformation in Tensegrity Manipulators: Preprogrammable Bend-Twist
    Modules for Dexterous Grasping Inspired by Elephant Trunks'
  year: 2025
  resolved: true
- doi: 10.3390/asi8020042
  arxiv: null
  title: The Development of a Robust Rigid–Flexible Interface and Continuum Model
    for an Elephant’s Trunk Using Hybrid Coordinate Formulations
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- reach
- capture
confidence: 0.75
status: verified
restricted: false
notes: Merge candidate with blk_log_spiral / bricks log_spiral and taper, which already
  carry the SpiRobs eTPU-95A Bambu-Lab FDM evidence; I did not read or see an abstract
  for SpiRobs in this session so it is not cited here and no FDM line is claimed from
  it. What this card adds over that brick is the 1-dorsal-plus-2-ventral cable pattern
  that turns bending and twisting into one tendon set, the tip-gripper and body range-overlap
  principle, and the tensegrity preprogrammed bend-twist module as an alternative
  realisation. bio_scale_mm is an estimate for a trunk, not a source figure (50-2000
  mm is the existing brick's range for the same appendage); print_scale_mm is a wrist-to-tip
  chain length for a cobot gripper rather than a whole arm. The Ghoneimy reference
  is a continuum model of the head-to-trunk interface, included as the modelling basis
  for the rigid-arm-plus-soft-trunk split, not as print evidence.
provenance:
  query: elephant trunk grasping biomechanics
  seed: s003
  source: s2
  worker: s003
  batch: 1
---

# Elephant trunk log-spiral curvature propagation

Organism: Elephantidae (elephant trunk); modelled in a cable-driven soft manipulator.

Structure. A continuum body whose curled shape is the area between two logarithmic spirals, with joint geometry and bending stiffness both falling away from the base, closed by a small open-and-close trunk-tip gripper whose aperture is set by the same spiral parameters.

Function. Wraps objects over a wide size range from one design rule, seating an item by curling inward from the tip and releasing it by reversing that propagation.

Mechanism. Three cables reproduce the trunk muscle groups: one dorsal cable bends the body up, two symmetric ventral cables bend it inward when pulled equally and twist it when pulled differentially, so bending and twisting come from one tendon set. Because stiffness decreases along the spiral with the geometry, a given actuation curls the soft distal sections first and the curvature then travels proximally, which is the inward propagation elephants use in prehension and its reversal in release. The rigid arm carries head-like positioning while the soft part supplies the primitives, and the body and tip grasping ranges are deliberately overlapped so no object size is ungraspable; the prototype reproduced 9 of the 17 documented elephant strategies. A tensegrity variant reaches the same multimodal bend-and-twist with preprogrammable bend-twist modules and segmented actuation that decouples adjacent segments, so curvature and direction are controlled separately.

Scale: organism 50 to 1000 mm; proposed brick 60 to 150 mm.

Other print evidence (not FDM):
- Huang et al. 2025: soft cable-driven continuum manipulator with trunk-tip gripper, motor housing and prototypes compared against the analytical model in motion-capture trials; fabrication process not stated in the retrieved text
- Chen et al. 2025: tensegrity manipulator prototype of two preprogrammable bend-twist modules, fabricated and tested on object wrapping and obstacle avoidance; process not stated in the abstract

References:
- Grasping by spiraling: reproducing elephant movements with rigid-soft robot synergy (2025), doi:10.1038/s44182-025-00038-z
- Multimodal Deformation in Tensegrity Manipulators: Preprogrammable Bend-Twist Modules for Dexterous Grasping Inspired by Elephant Trunks (2025), doi:10.1177/21695172251406752
- The Development of a Robust Rigid–Flexible Interface and Continuum Model for an Elephant’s Trunk Using Hybrid Coordinate Formulations (2025), doi:10.3390/asi8020042

Notes. Merge candidate with blk_log_spiral / bricks log_spiral and taper, which already carry the SpiRobs eTPU-95A Bambu-Lab FDM evidence; I did not read or see an abstract for SpiRobs in this session so it is not cited here and no FDM line is claimed from it. What this card adds over that brick is the 1-dorsal-plus-2-ventral cable pattern that turns bending and twisting into one tendon set, the tip-gripper and body range-overlap principle, and the tensegrity preprogrammed bend-twist module as an alternative realisation. bio_scale_mm is an estimate for a trunk, not a source figure (50-2000 mm is the existing brick's range for the same appendage); print_scale_mm is a wrist-to-tip chain length for a cobot gripper rather than a whole arm. The Ghoneimy reference is a continuum model of the head-to-trunk interface, included as the modelling basis for the rigid-arm-plus-soft-trunk split, not as print evidence.
