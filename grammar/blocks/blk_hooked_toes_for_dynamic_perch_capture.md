---
id: blk_hooked_toes_for_dynamic_perch_capture
name: Hooked toes for dynamic perch capture
organism: Aves (perching birds); robotic leg and foot
structure: A perching foot of several long, freely splaying toes ahead of a springy
  leg, with the toe ends curved so they present a hook rather than a flat pad.
function: 'Captures a branch on the first pass while the animal is still moving through
  the foliage, absorbing the impact and holding on as the body settles. The robot
  version aims at the same case: a perch that is moving relative to the platform and
  cannot be approached with static precision.'
mechanism: 'Capture comes from contact geometry and compliance instead of placement
  accuracy: the leg''s compliance takes the momentum, and the splayed hooked toes
  slide into an enclosing wrap as the continuing motion keeps loading them, so the
  grip tightens the more the platform pulls away. That closing is the load-driven
  route of the previous card, which is why no branch position needs to be sensed during
  the strike. As a brick this is a hooked tip row on a compliant mount that snags
  and holds on a rough or curved target.'
bio_scale_mm:
- 20.0
- 80.0
print_scale_mm:
- 40.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: toe_splay_deg
  min: 60
  max: 200
  unit: deg
  note: proposed opening fan of the capture fan
- name: toe_count
  min: 2
  max: 4
  unit: count
  note: opposing digits; not stated in the available abstract
- name: claw_curvature_radius_mm
  min: 3
  max: 15
  unit: mm
  note: proposed hook radius at the toe end
- name: claw_height_mm
  min: 2
  max: 8
  unit: mm
  note: proposed engagement depth into a rough or curved target
- name: leg_compliance_travel_mm
  min: 10
  max: 45
  unit: mm
  note: impact-absorption stroke; proposed
references:
- doi: 10.1126/scirobotics.abj7562
  arxiv: null
  title: Bird-inspired dynamic grasping and perching in arboreal environments
  year: 2021
  resolved: true
- doi: 10.1115/imece2018-86615
  arxiv: null
  title: Computational Design of a Bird-Inspired Perching Landing Gear Mechanism
  year: 2018
  resolved: true
tags:
- grasp
- wrap
- conform
- lock
confidence: 0.45
status: verified
restricted: false
notes: 'Weakest card of the set and deliberately low confidence: the Science Robotics
  hit supplied only a one-sentence abstract (''Bird-inspired robotic leg and foot
  design enables dynamic grasping and perching in arboreal environments'') and no
  full text was prefetched for this seed, so the toe count, the claw geometry and
  the leg compliance are my reconstruction of a bird perching foot and the paper''s
  title, not reported findings. Read the full text before promoting, and check whether
  it is really about hooked toes or about a compliant underactuated foot with a different
  capture strategy. Overlap: partially redundant with the two other cards from this
  seed and with blk_bird_tendon_lock on the bird-foot anatomy; the distinct content
  is the impact-absorbing engagement phase, which also touches the wrist and compliant-mount
  class (seeds s145, s152) and the claw/spine-array territory of s125 and s10. print_scale_mm
  40-150 mm = a hooked tip fan on a compliant mount sized to a cobot fingertip; bio_scale_mm
  estimated from a large passerine foot span, not a source figure. No print evidence
  in any available text.'
provenance:
  query: bird foot perching grasp mechanism robot
  seed: s013
  source: crossref
  worker: s013
  batch: 1
---

# Hooked toes for dynamic perch capture

Organism: Aves (perching birds); robotic leg and foot.

Structure. A perching foot of several long, freely splaying toes ahead of a springy leg, with the toe ends curved so they present a hook rather than a flat pad.

Function. Captures a branch on the first pass while the animal is still moving through the foliage, absorbing the impact and holding on as the body settles. The robot version aims at the same case: a perch that is moving relative to the platform and cannot be approached with static precision.

Mechanism. Capture comes from contact geometry and compliance instead of placement accuracy: the leg's compliance takes the momentum, and the splayed hooked toes slide into an enclosing wrap as the continuing motion keeps loading them, so the grip tightens the more the platform pulls away. That closing is the load-driven route of the previous card, which is why no branch position needs to be sensed during the strike. As a brick this is a hooked tip row on a compliant mount that snags and holds on a rough or curved target.

Scale: organism 20 to 80 mm; proposed brick 40 to 150 mm.

References:
- Bird-inspired dynamic grasping and perching in arboreal environments (2021), doi:10.1126/scirobotics.abj7562
- Computational Design of a Bird-Inspired Perching Landing Gear Mechanism (2018), doi:10.1115/imece2018-86615

Notes. Weakest card of the set and deliberately low confidence: the Science Robotics hit supplied only a one-sentence abstract ('Bird-inspired robotic leg and foot design enables dynamic grasping and perching in arboreal environments') and no full text was prefetched for this seed, so the toe count, the claw geometry and the leg compliance are my reconstruction of a bird perching foot and the paper's title, not reported findings. Read the full text before promoting, and check whether it is really about hooked toes or about a compliant underactuated foot with a different capture strategy. Overlap: partially redundant with the two other cards from this seed and with blk_bird_tendon_lock on the bird-foot anatomy; the distinct content is the impact-absorbing engagement phase, which also touches the wrist and compliant-mount class (seeds s145, s152) and the claw/spine-array territory of s125 and s10. print_scale_mm 40-150 mm = a hooked tip fan on a compliant mount sized to a cobot fingertip; bio_scale_mm estimated from a large passerine foot span, not a source figure. No print evidence in any available text.
