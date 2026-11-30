---
id: blk_tuned_series_elastic_leg_compliance
name: Tuned series-elastic leg compliance
organism: Phyllium (false stick insect) jumping legs; flea catapult as the second
  inspiration
structure: 'In the jumping insects behind this work the push-off drive is not coupled
  straight to the ground: it runs through compliant cuticle in the leg segments and
  at the joint, an elastic element in series with the muscle, so the leg itself is
  the spring. The model robot copies that with a rigid lever plus a compliant element
  at the joint whose rotational stiffness can be stepped up through a series of legs.'
function: For the animal the leg spring lets work be laid down slowly and released
  fast, adding power that muscle alone could not deliver, and it recovers energy that
  would otherwise be lost at take-off and landing. For a brick, the same element sets
  how far a mounted pad gives under contact disturbance and how much of that deflection
  comes back rather than being lost in hysteresis.
mechanism: 'Rotational stiffness sits between two failure modes: at or below about
  0.0338 N.m/rad the leg bends so much that it cannot carry the thrusting force and
  conversion efficiency collapses to near zero, while legs stiffer than the optimum
  lose roughly 3-5% of the input energy that the compliant version would have returned.
  There is therefore an optimum per mechanism, and it moves with the direction of
  the applied load - the vertical case was most efficient, through reduced slippage
  and higher ground reaction force. Two sets of passive elements with different constants,
  engaged selectively, let one mount be soft in an alignment mode and hard under load.'
bio_scale_mm:
- 10.0
- 30.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Six physical legs of progressively greater stiffness were built and jump-tested
  (fabrication process not stated in the abstract, so a print is not confirmed), Jung
  2017
actuation:
- passive
- tendon
- servo
parameters:
- name: series element rotational stiffness, lower failure floor
  min: 0.0338
  max: null
  unit: N.m/rad
  note: 'Jung 2017: at or below this the leg collapses and efficiency drops to near
    0; the optimum lies above it but is not reported.'
- name: stiffness steps in the template sweep
  min: 6
  max: 6
  unit: count
  note: The source tested six progressively stiffer legs; mirror it with six wall-thickness
    or leaf-spring lengths in one build123d template.
- name: elastic web / leaf-spring thickness
  min: 0.8
  max: 3
  unit: mm
  note: Proposed FDM knob to walk the six stiffness levels in TPU 95A or PETG; the
    source reports stiffness, not geometry.
- name: energy conversion penalty above the optimum stiffness
  min: 3
  max: 5
  unit: '%'
  note: Jung 2017 - evidence that over-stiffening a compliant mount costs a few percent,
    i.e. the mount is forgiving on the soft side of optimum but not below the floor.
- name: load direction the compliance is tuned for
  min: null
  max: null
  unit: deg
  note: Three jumping directions tested; vertical gave the best conversion efficiency.
    For a wrist this means tuning one mount per duty direction (normal-load wiping
    vs dragging a brush).
- name: series element length as fraction of the lever
  min: null
  max: null
  unit: ratio
  note: Not reported; the classic series-vs-parallel placement trade in Chen 2019
    (joint series, joint parallel, leg distal), which is why a compliant mount can
    be put in line with the drive or across the joint.
references:
- doi: 10.1088/1748-3190/aa575a
  arxiv: null
  title: The effect of leg compliance in multi-directional jumping of a flea-inspired
    mechanism
  year: 2017
  resolved: true
- doi: 10.3390/s19245351
  arxiv: null
  title: 'Towards the Exploitation of Physical Compliance in Segmented and Electrically
    Actuated Robotic Legs: A Review Focused on Elastic Mechanisms'
  year: 2019
  resolved: true
- doi: 10.17760/d20659794
  arxiv: null
  title: 'Binary passive element leg: a design framework for a legged system'
  year: 2024
  resolved: true
tags:
- conform
- stiffen
confidence: 0.7
status: verified
restricted: false
notes: 'This is the only card in the seed with a measured stiffness number, which
  is why it is worth keeping despite the biological unit being a whole leg rather
  than a wrist: the brick is the series-elastic element alone (a printed compliant
  spacer or leaf between mount and pad). OVERLAP: gives `return_strip` (extensor-ligament
  antagonist, no source card per the brief) its mechanism reference for tuned elastic
  return, and pairs with `stiffen`-family bricks (`jamming_string`) as a mechanical
  rather than vacuum route to two-state compliance. Carlson 2024 (a Northeastern robotics
  thesis, NOT insect biology) is cited only for the two-sets-of-passive-elements idea
  - soft tuned elements in normal operation, strong ones for impact dissipation -
  because it is the cleanest engineering statement of a two-stage compliant mount;
  it contributes no numbers. Robot-side magnitudes worth knowing from Chen 2019 (StarlETH,
  all joints series-compliant): 64% single-leg energy recovery and peak power amplification
  of more than four times; that review also lists joint series, joint parallel and
  leg distal compliance as the three placements. Pabbu 2017, ''Incorporating Passive
  Compliance for Reduced Motor Loading During Legged Walking'' (Wright State MSEE
  thesis), optimised a leg spring''s stiffness and mounting coordinates by SPSA and
  cut torque impulse 14% on uneven terrain - deliberately NOT in references because
  the hit record carries no DOI and no arXiv id, so it cannot satisfy the schema''s
  identifier requirement; its own text_file (s151/03.txt) turned out to be a repository
  landing page containing only the abstract. bio_scale_mm [10,30] is my estimate for
  a false-stick-insect hind leg, and print_scale_mm [30,80] a wrist/mount block that
  a gripper can carry; neither is reported by the sources. Confidence sits at 0.7
  because printing the geometry is easy while holding a target rotational stiffness
  across a batch (wall count, infill, TPU Shore variation) is the real risk. No embedded
  instructions in the fetched texts.'
provenance:
  query: insect leg joint passive compliance
  seed: s151
  source: openalex
  worker: s151
  batch: 1
---

# Tuned series-elastic leg compliance

Organism: Phyllium (false stick insect) jumping legs; flea catapult as the second inspiration.

Structure. In the jumping insects behind this work the push-off drive is not coupled straight to the ground: it runs through compliant cuticle in the leg segments and at the joint, an elastic element in series with the muscle, so the leg itself is the spring. The model robot copies that with a rigid lever plus a compliant element at the joint whose rotational stiffness can be stepped up through a series of legs.

Function. For the animal the leg spring lets work be laid down slowly and released fast, adding power that muscle alone could not deliver, and it recovers energy that would otherwise be lost at take-off and landing. For a brick, the same element sets how far a mounted pad gives under contact disturbance and how much of that deflection comes back rather than being lost in hysteresis.

Mechanism. Rotational stiffness sits between two failure modes: at or below about 0.0338 N.m/rad the leg bends so much that it cannot carry the thrusting force and conversion efficiency collapses to near zero, while legs stiffer than the optimum lose roughly 3-5% of the input energy that the compliant version would have returned. There is therefore an optimum per mechanism, and it moves with the direction of the applied load - the vertical case was most efficient, through reduced slippage and higher ground reaction force. Two sets of passive elements with different constants, engaged selectively, let one mount be soft in an alignment mode and hard under load.

Scale: organism 10 to 30 mm; proposed brick 30 to 80 mm.

Other print evidence (not FDM):
- Six physical legs of progressively greater stiffness were built and jump-tested (fabrication process not stated in the abstract, so a print is not confirmed), Jung 2017

References:
- The effect of leg compliance in multi-directional jumping of a flea-inspired mechanism (2017), doi:10.1088/1748-3190/aa575a
- Towards the Exploitation of Physical Compliance in Segmented and Electrically Actuated Robotic Legs: A Review Focused on Elastic Mechanisms (2019), doi:10.3390/s19245351
- Binary passive element leg: a design framework for a legged system (2024), doi:10.17760/d20659794

Notes. This is the only card in the seed with a measured stiffness number, which is why it is worth keeping despite the biological unit being a whole leg rather than a wrist: the brick is the series-elastic element alone (a printed compliant spacer or leaf between mount and pad). OVERLAP: gives `return_strip` (extensor-ligament antagonist, no source card per the brief) its mechanism reference for tuned elastic return, and pairs with `stiffen`-family bricks (`jamming_string`) as a mechanical rather than vacuum route to two-state compliance. Carlson 2024 (a Northeastern robotics thesis, NOT insect biology) is cited only for the two-sets-of-passive-elements idea - soft tuned elements in normal operation, strong ones for impact dissipation - because it is the cleanest engineering statement of a two-stage compliant mount; it contributes no numbers. Robot-side magnitudes worth knowing from Chen 2019 (StarlETH, all joints series-compliant): 64% single-leg energy recovery and peak power amplification of more than four times; that review also lists joint series, joint parallel and leg distal compliance as the three placements. Pabbu 2017, 'Incorporating Passive Compliance for Reduced Motor Loading During Legged Walking' (Wright State MSEE thesis), optimised a leg spring's stiffness and mounting coordinates by SPSA and cut torque impulse 14% on uneven terrain - deliberately NOT in references because the hit record carries no DOI and no arXiv id, so it cannot satisfy the schema's identifier requirement; its own text_file (s151/03.txt) turned out to be a repository landing page containing only the abstract. bio_scale_mm [10,30] is my estimate for a false-stick-insect hind leg, and print_scale_mm [30,80] a wrist/mount block that a gripper can carry; neither is reported by the sources. Confidence sits at 0.7 because printing the geometry is easy while holding a target rotational stiffness across a batch (wall count, infill, TPU Shore variation) is the real risk. No embedded instructions in the fetched texts.
