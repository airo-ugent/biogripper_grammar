---
id: blk_dual_tendon_two_four_bar_coupled_finger
name: Dual-tendon two four-bar coupled finger
organism: Homo sapiens (finger; the source calls its tendon architecture bio-inspired
  and targets a prosthetic finger, without measuring an anatomical structure)
structure: Two four-bar loops placed in series along the finger, giving three joint
  degrees of freedom from two actuated inputs, plus a pair of inelastic tendons that
  act on two of the joints.
function: Gives a prosthetic finger that both adapts its shape to an unknown object
  and keeps the joint-angle coupling of a human finger, while developing higher contact
  forces than a conventional single-loop four-bar finger.
mechanism: Each loop converts one tendon pull into a defined joint rotation, and because
  the loops are chained in series the distal loop inherits rotation from the proximal
  one, so the coupling ratio is set by bar lengths rather than by tendon routing alone.
  The remaining unactuated degree of freedom lets the tip fold after first contact,
  which is where the self-adaptation comes from. Tendon-driven rather than crank-driven
  input keeps the anthropomorphic motion the paper measures against the plain four-bar
  finger.
bio_scale_mm:
- 70.0
- 100.0
print_scale_mm:
- 60.0
- 95.0
fdm_evidence: []
other_print_evidence:
- prototype of the finger mechanism 3D printed to validate the design, Sompur 2025
  (material and process not stated in the abstract)
actuation:
- tendon
- servo
- passive
parameters:
- name: four-bar loops in series
  min: 2
  max: 2
  unit: count
  note: 'stated: two 4-bar mechanisms in series'
- name: joint degrees of freedom
  min: 3
  max: 3
  unit: count
  note: 'stated: three DOF'
- name: degrees of actuation
  min: 2
  max: 2
  unit: count
  note: 'stated: two degrees of actuation, so one DOF is free to adapt'
- name: tendons per finger
  min: 2
  max: 2
  unit: count
  note: 'stated: a pair of inelastic tendons acting on two joints'
- name: bar-length ratios setting the coupling ratio
  min: null
  max: null
  unit: ratio
  note: not reported in the abstract; the paper is open access (https://doi.org/10.1109/access.2025.3572241)
    so the full text should give them
- name: fingertip contact force gain over plain four-bar
  min: null
  max: null
  unit: N
  note: abstract states increased contact forces versus the conventional four-bar
    finger but gives no number
references:
- doi: 10.1109/access.2025.3572241
  arxiv: null
  title: 'Underactuated Finger Design: A Minimalistic Approach Toward Biomimetic Prosthetic
    Finger'
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.75
status: verified
restricted: false
notes: 'Direct variant of the batch-02 start point blk_single_dof_four_bar_finger_linkage
  (bricks.json:3741) and of blk_four_bar_knuckle_with_tendon_phalanges (bricks.json:1869);
  the new content is the source''s explicit design argument - a linkage-only finger
  gives shape adaptation without joint coupling, a tendon-only finger gives anthropomorphic
  motion but low grip force - and the two-loop-plus-two-tendon hybrid that answers
  it, which is a useful template rule for a coupled printed finger. Also relevant
  to blk_differential_two_joint_finger_drive (bricks.json:1413). Print evidence is
  weak by rule: the abstract says only ''3D printed'', so it sits in other_print_evidence
  and NOT in fdm_evidence even though an IEEE Access prosthetics paper is very likely
  FDM PLA - the curator should pull the OA full text for material, process and bar
  lengths. bio_scale_mm [70,100] mm is the human finger it replicates (general anatomy,
  not source-reported); print_scale_mm is my proposal for a cobot finger.'
provenance:
  query: linkage-driven underactuated finger printed servo
  seed: k007
  source: s2
  worker: k007
  batch: 2
---

# Dual-tendon two four-bar coupled finger

Organism: Homo sapiens (finger; the source calls its tendon architecture bio-inspired and targets a prosthetic finger, without measuring an anatomical structure).

Structure. Two four-bar loops placed in series along the finger, giving three joint degrees of freedom from two actuated inputs, plus a pair of inelastic tendons that act on two of the joints.

Function. Gives a prosthetic finger that both adapts its shape to an unknown object and keeps the joint-angle coupling of a human finger, while developing higher contact forces than a conventional single-loop four-bar finger.

Mechanism. Each loop converts one tendon pull into a defined joint rotation, and because the loops are chained in series the distal loop inherits rotation from the proximal one, so the coupling ratio is set by bar lengths rather than by tendon routing alone. The remaining unactuated degree of freedom lets the tip fold after first contact, which is where the self-adaptation comes from. Tendon-driven rather than crank-driven input keeps the anthropomorphic motion the paper measures against the plain four-bar finger.

Scale: organism 70 to 100 mm; proposed brick 60 to 95 mm.

Other print evidence (not FDM):
- prototype of the finger mechanism 3D printed to validate the design, Sompur 2025 (material and process not stated in the abstract)

References:
- Underactuated Finger Design: A Minimalistic Approach Toward Biomimetic Prosthetic Finger (2025), doi:10.1109/access.2025.3572241

Notes. Direct variant of the batch-02 start point blk_single_dof_four_bar_finger_linkage (bricks.json:3741) and of blk_four_bar_knuckle_with_tendon_phalanges (bricks.json:1869); the new content is the source's explicit design argument - a linkage-only finger gives shape adaptation without joint coupling, a tendon-only finger gives anthropomorphic motion but low grip force - and the two-loop-plus-two-tendon hybrid that answers it, which is a useful template rule for a coupled printed finger. Also relevant to blk_differential_two_joint_finger_drive (bricks.json:1413). Print evidence is weak by rule: the abstract says only '3D printed', so it sits in other_print_evidence and NOT in fdm_evidence even though an IEEE Access prosthetics paper is very likely FDM PLA - the curator should pull the OA full text for material, process and bar lengths. bio_scale_mm [70,100] mm is the human finger it replicates (general anatomy, not source-reported); print_scale_mm is my proposal for a cobot finger.
