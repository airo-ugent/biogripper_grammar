---
id: blk_hawkmoth_proboscis_coil_stow_unfolding
name: Hawkmoth proboscis coil-stow unfolding reach
organism: Sphingidae (hawkmoths), named by the source as the inspiration for its multimodal
  deformation and distal sensing
structure: A hawkmoth proboscis rests as a compact coil and is paid out into a long,
  slender feeding tube. The robotic copy is a slender tube with two fabric-based pneumatic
  chambers running along a rigid helical spring skeleton that fixes the coiled rest
  state.
function: The animal folds a very long feeding tube into a small volume under the
  head and deploys it into deep flowers. The gripper keeps a 210 mm reach stowed at
  rest and unfolds, straightens and wraps to fetch objects out of deep, cluttered
  volumes, detecting contact at its tip.
mechanism: The stored coil gives a reach far greater than the envelope that holds
  it, which is what buys depth through a narrow opening. Inflating the two chambers
  together unfolds and straightens the tube; inflating them asymmetrically bends it,
  and continuing the bend couples into a wrap around the target, up to 7.5 N pull-off.
  A finger-worn glove maps 15 to 90 deg of finger flexion to injected air volume,
  and distal pressure feedback arrests crush - a compliant object's diameter recovered
  to 22.11 mm instead of 17.75 mm from an initial 25.03 mm.
bio_scale_mm:
- 50.0
- 110.0
print_scale_mm:
- 80.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- passive
parameters:
- name: maximum reachable depth
  min: 210
  max: 210
  unit: mm
  note: robot figure, above the 150 mm print envelope; a brick version scales it down
- name: maximum pull-off force
  min: 7.5
  max: 7.5
  unit: N
  note: measured
- name: commanded finger flexion angle
  min: 15
  max: 90
  unit: deg
  note: range over which shape-control accuracy and repeatability were evaluated
- name: pre-grasp object diameter
  min: 25.03
  max: 25.03
  unit: mm
  note: compliant test object
- name: post-grasp object diameter
  min: 17.75
  max: 22.11
  unit: mm
  note: open loop vs haptic-feedback loop; the gap is the crush that sensing recovers
- name: pneumatic chambers per tube
  min: 2
  max: 2
  unit: count
  note: fabric-based, driven independently or synergistically
- name: skeleton coil pitch and wire size
  min: null
  max: null
  unit: mm
  note: the rigid helical spring sets the stowed radius; no dimension given
references:
- doi: 10.1109/lra.2026.3726374
  arxiv: null
  title: A Bioinspired Multimodal Soft Gripper With Intuitive Teleoperation and Distal
    Sensing for Constrained-Space Manipulation
  year: 2026
  resolved: true
tags:
- reach
- wrap
- grasp
- capture
- conform
confidence: 0.45
status: verified
restricted: false
notes: 'Overlap: blk_proboscis_crescent_section_hydraulic and blk_bubble_train_film_intake_at_tip
  carry the same coilable-proboscis biology; the new content here is a built constrained-space
  gripper''s numbers (210 mm depth, 7.5 N, 15-90 deg mapping, crush recovery), not
  new zoology. Abstract only - no full text was supplied and I did not fetch one -
  so both print-evidence lists are empty because no process is named. FDM translation
  would be a printed TPU bellows tube over a printed or metal coil; the woven fabric
  chambers are the weak link, which caps confidence. Bio scale (proboscis length)
  is not reported by the source: [50, 110] mm is a generic Sphingidae figure and must
  be treated as unverified. Actuation is pneumatic, excluded by brief criterion 2,
  so this card is worth keeping mainly as a stow-small/reach-deep geometry argument.'
provenance:
  query: gripper confined space narrow clearance printed
  seed: c011
  source: s2
  worker: c011
  batch: 2
---

# Hawkmoth proboscis coil-stow unfolding reach

Organism: Sphingidae (hawkmoths), named by the source as the inspiration for its multimodal deformation and distal sensing.

Structure. A hawkmoth proboscis rests as a compact coil and is paid out into a long, slender feeding tube. The robotic copy is a slender tube with two fabric-based pneumatic chambers running along a rigid helical spring skeleton that fixes the coiled rest state.

Function. The animal folds a very long feeding tube into a small volume under the head and deploys it into deep flowers. The gripper keeps a 210 mm reach stowed at rest and unfolds, straightens and wraps to fetch objects out of deep, cluttered volumes, detecting contact at its tip.

Mechanism. The stored coil gives a reach far greater than the envelope that holds it, which is what buys depth through a narrow opening. Inflating the two chambers together unfolds and straightens the tube; inflating them asymmetrically bends it, and continuing the bend couples into a wrap around the target, up to 7.5 N pull-off. A finger-worn glove maps 15 to 90 deg of finger flexion to injected air volume, and distal pressure feedback arrests crush - a compliant object's diameter recovered to 22.11 mm instead of 17.75 mm from an initial 25.03 mm.

Scale: organism 50 to 110 mm; proposed brick 80 to 150 mm.

References:
- A Bioinspired Multimodal Soft Gripper With Intuitive Teleoperation and Distal Sensing for Constrained-Space Manipulation (2026), doi:10.1109/lra.2026.3726374

Notes. Overlap: blk_proboscis_crescent_section_hydraulic and blk_bubble_train_film_intake_at_tip carry the same coilable-proboscis biology; the new content here is a built constrained-space gripper's numbers (210 mm depth, 7.5 N, 15-90 deg mapping, crush recovery), not new zoology. Abstract only - no full text was supplied and I did not fetch one - so both print-evidence lists are empty because no process is named. FDM translation would be a printed TPU bellows tube over a printed or metal coil; the woven fabric chambers are the weak link, which caps confidence. Bio scale (proboscis length) is not reported by the source: [50, 110] mm is a generic Sphingidae figure and must be treated as unverified. Actuation is pneumatic, excluded by brief criterion 2, so this card is worth keeping mainly as a stow-small/reach-deep geometry argument.
