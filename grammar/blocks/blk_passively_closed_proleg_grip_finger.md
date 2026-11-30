---
id: blk_passively_closed_proleg_grip_finger
name: Passively closed proleg grip finger
organism: Lepidoptera larvae (caterpillar), proleg gripping a stem or branch
structure: A compliant finger pre-loaded onto the substrate by an elastic flexure,
  with a pulled element that pushes it away; around a dowel the fingers close into
  a ring with a soft conformable inner face.
function: A grip that is on by default and needs power only to let go, so the robot
  hangs on after power loss; the source's gripper easily supports the whole robot
  weight while crawling horizontally, vertically and along branches.
mechanism: The flexure is held pre-deflected, so its restoring force presses the finger
  normally onto the branch and friction plus hook engagement supply the holding force.
  Pulling the tendon rotates the finger about the flexure against that preload, the
  only energy the cycle spends. Grip and release being separate inputs lets release
  be phased against propulsion returned from body springs.
bio_scale_mm:
- 1.0
- 4.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence:
- compliant finger and elastic flexure gripper molded from silicone rubber (cast,
  not filament), Rozen-Levy et al. 2019
- opposable legs from a single hard-and-rubber print, process not named, Umedachi
  & Kawahara 2018
actuation:
- passive
- tendon
- host_jaw
parameters:
- name: finger_length_mm
  min: 30
  max: 80
  unit: mm
  note: mine
- name: substrate_diameter_mm
  min: 8
  max: 30
  unit: mm
  note: mine; source uses a dowel/branch, gives no diameter
- name: flexure_thickness_mm
  min: 0.8
  max: 2
  unit: mm
  note: mine; preload force at fixed deflection
- name: preload_deflection_mm
  min: 1
  max: 5
  unit: mm
  note: mine; assembly-time flexure deflection = holding-force knob
- name: release_stroke_mm
  min: 2
  max: 10
  unit: mm
  note: mine; tendon travel to open the grip
- name: material
  min: null
  max: null
  unit: null
  note: tpu95a|petg|pla; solid TPU skin over sparse infill as in pad_plain
references:
- doi: 10.1177/0278364919846358
  arxiv: null
  title: 'The design and development of Branch Bot: a branch-crawling, caterpillar-inspired,
    soft robot'
  year: 2019
  resolved: true
- doi: 10.1109/robosoft.2018.8405369
  arxiv: null
  title: Caterpillar-inspired crawling robot on a stick using active-release and passive-grip
    elastic legs
  year: 2018
  resolved: true
- doi: 10.5772/8918
  arxiv: null
  title: A Bio-Inspired Small-Sized Wall-Climbing Caterpillar Robot
  year: 2010
  resolved: true
tags:
- grasp
- wrap
- lock
- reach
confidence: 0.62
status: verified
restricted: false
notes: 'Overlap: closest to flexure (blk_tendon_fingers_that_encircle_a_limb) and
  ratchet (avian tendon lock), which also hold without continuous power. New content:
  normally-closed grip with actuated release on a rod or limb, i.e. clamping a pipe
  or steadying a limb while a wiping tip works. ''Easily able to support the weight
  of the robot'' is qualitative; no load in N, no coefficient, no stroke reported.
  The 2010 InTech chapter (full text read) says caterpillars attach by passive suckers
  on the prolegs and proposes low-frequency vibrating passive suction - vacuum family,
  so it is a reference here and not a card, per the batch''s adhesion-without-vacuum
  class. Bio 1-4 mm my estimate for one proleg; print 40-90 mm = replaceable finger
  on an RM49-class jaw.'
provenance:
  query: caterpillar inspired gripper
  seed: c027
  source: openalex
  worker: c027
  batch: 4
---

# Passively closed proleg grip finger

Organism: Lepidoptera larvae (caterpillar), proleg gripping a stem or branch.

Structure. A compliant finger pre-loaded onto the substrate by an elastic flexure, with a pulled element that pushes it away; around a dowel the fingers close into a ring with a soft conformable inner face.

Function. A grip that is on by default and needs power only to let go, so the robot hangs on after power loss; the source's gripper easily supports the whole robot weight while crawling horizontally, vertically and along branches.

Mechanism. The flexure is held pre-deflected, so its restoring force presses the finger normally onto the branch and friction plus hook engagement supply the holding force. Pulling the tendon rotates the finger about the flexure against that preload, the only energy the cycle spends. Grip and release being separate inputs lets release be phased against propulsion returned from body springs.

Scale: organism 1 to 4 mm; proposed brick 40 to 90 mm.

Other print evidence (not FDM):
- compliant finger and elastic flexure gripper molded from silicone rubber (cast, not filament), Rozen-Levy et al. 2019
- opposable legs from a single hard-and-rubber print, process not named, Umedachi & Kawahara 2018

References:
- The design and development of Branch Bot: a branch-crawling, caterpillar-inspired, soft robot (2019), doi:10.1177/0278364919846358
- Caterpillar-inspired crawling robot on a stick using active-release and passive-grip elastic legs (2018), doi:10.1109/robosoft.2018.8405369
- A Bio-Inspired Small-Sized Wall-Climbing Caterpillar Robot (2010), doi:10.5772/8918

Notes. Overlap: closest to flexure (blk_tendon_fingers_that_encircle_a_limb) and ratchet (avian tendon lock), which also hold without continuous power. New content: normally-closed grip with actuated release on a rod or limb, i.e. clamping a pipe or steadying a limb while a wiping tip works. 'Easily able to support the weight of the robot' is qualitative; no load in N, no coefficient, no stroke reported. The 2010 InTech chapter (full text read) says caterpillars attach by passive suckers on the prolegs and proposes low-frequency vibrating passive suction - vacuum family, so it is a reference here and not a card, per the batch's adhesion-without-vacuum class. Bio 1-4 mm my estimate for one proleg; print 40-90 mm = replaceable finger on an RM49-class jaw.
