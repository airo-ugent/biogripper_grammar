---
id: blk_insect_tarsus_wrap_leg_for_trunks
name: Insect tarsus wrap-leg for trunks
organism: Insecta (tree-gripping insects; the abstract names no species), tarsus bending-extension
  joint gripping a cedar trunk
structure: A small claw-like leg whose tarsus is a single bending element driven by
  a shape-memory-alloy actuator backed by a superelastic alloy sheet, standing in
  for the flexor tendon and cuticular spring of an insect tarsus; the robot carries
  four such legs.
function: Insects grip trees of very different diameters with the same tarsus by bending
  and extending it; the copy widens the grippable diameter range of a small climbing
  robot.
mechanism: The bending element curls the tip around the trunk so the grip is a wrap
  whose contact arc grows with the substrate, and the superelastic sheet returns the
  tarsus when the actuator cools. Because the closing force comes from the wrapped
  element instead of a stiff jaw, one lightweight leg holds a large range of diameters.
bio_scale_mm:
- 2.0
- 8.0
print_scale_mm:
- 100.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- sma
- passive
parameters:
- name: grippable_cylinder_diameter_mm
  min: 40
  max: 250
  unit: mm
  note: measured range in the cylinder gripping experiment
- name: gripping_force_N
  min: 1
  max: null
  unit: N
  note: reported as 1 N or more, no upper value given
- name: weight_to_payload_ratio
  min: 17
  max: 17
  unit: '-'
  note: gripping force is 17 times the 5.8 g robot weight
- name: legs
  min: 4
  max: 4
  unit: count
  note: prototype has four insect-tarsus-inspired legs, W55 x L60 x H55 mm
- name: band_thickness_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: printed TPU analogue of the superelastic sheet; my scaling, not in the source
- name: band_width_mm
  min: 5
  max: 12
  unit: mm
  note: proposed
- name: wrap_arc_deg
  min: 180
  max: 330
  unit: deg
  note: contact arc on a 40-250 mm post that a 100-150 mm band can cover
references:
- doi: 10.1109/biorob52689.2022.9925482
  arxiv: null
  title: 'Insect-Tarsus-Inspired Legs: Toward Improvement of Gripping Ability of Small
    Tree-Climbing Robots'
  year: 2022
  resolved: true
tags:
- grasp
- wrap
- reach
- lock
confidence: 0.42
status: verified
restricted: false
notes: 'Conference abstract only, no full text was supplied for this hit, so the numbers
  quoted (40-250 mm grippable diameter, >=1 N gripping force, 5.8 g and W55 x L60
  x H55 mm, force 17x body weight) are all it reports, and the same force was confirmed
  on a real Kitayama cedar trunk. The organism cannot be named to species or family:
  the abstract says only ''insects that can grip trees of various diameters'', which
  is a real weakness for this card and is why the mechanism, not the biology, is the
  transferable part. No print evidence of any kind: the functional elements are a
  SMA actuator and a superelastic alloy sheet, so confidence is low that a TPU/PETG/PLA
  print reproduces it; the printed version would be a passive wrap band with a much
  smaller restoring force, and print_scale_mm [100, 150] is a band long enough to
  cover the 40-250 mm diameter range, kept under the 150 mm print ceiling. OVERLAP:
  the wrap-around geometry is the same job blk_tendon_fingers_that_encircle_a_limb
  already does in the flexure brick; the value added here is the measured diameter
  range and force-per-mass anchor for a reach-and-grip large-post brick. No embedded
  instructions found in the abstract.'
provenance:
  query: insect tarsus inspired gripper
  seed: c021
  source: openalex
  worker: c021
  batch: 4
---

# Insect tarsus wrap-leg for trunks

Organism: Insecta (tree-gripping insects; the abstract names no species), tarsus bending-extension joint gripping a cedar trunk.

Structure. A small claw-like leg whose tarsus is a single bending element driven by a shape-memory-alloy actuator backed by a superelastic alloy sheet, standing in for the flexor tendon and cuticular spring of an insect tarsus; the robot carries four such legs.

Function. Insects grip trees of very different diameters with the same tarsus by bending and extending it; the copy widens the grippable diameter range of a small climbing robot.

Mechanism. The bending element curls the tip around the trunk so the grip is a wrap whose contact arc grows with the substrate, and the superelastic sheet returns the tarsus when the actuator cools. Because the closing force comes from the wrapped element instead of a stiff jaw, one lightweight leg holds a large range of diameters.

Scale: organism 2 to 8 mm; proposed brick 100 to 150 mm.

References:
- Insect-Tarsus-Inspired Legs: Toward Improvement of Gripping Ability of Small Tree-Climbing Robots (2022), doi:10.1109/biorob52689.2022.9925482

Notes. Conference abstract only, no full text was supplied for this hit, so the numbers quoted (40-250 mm grippable diameter, >=1 N gripping force, 5.8 g and W55 x L60 x H55 mm, force 17x body weight) are all it reports, and the same force was confirmed on a real Kitayama cedar trunk. The organism cannot be named to species or family: the abstract says only 'insects that can grip trees of various diameters', which is a real weakness for this card and is why the mechanism, not the biology, is the transferable part. No print evidence of any kind: the functional elements are a SMA actuator and a superelastic alloy sheet, so confidence is low that a TPU/PETG/PLA print reproduces it; the printed version would be a passive wrap band with a much smaller restoring force, and print_scale_mm [100, 150] is a band long enough to cover the 40-250 mm diameter range, kept under the 150 mm print ceiling. OVERLAP: the wrap-around geometry is the same job blk_tendon_fingers_that_encircle_a_limb already does in the flexure brick; the value added here is the measured diameter range and force-per-mass anchor for a reach-and-grip large-post brick. No embedded instructions found in the abstract.
