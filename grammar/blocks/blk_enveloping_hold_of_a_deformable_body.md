---
id: blk_enveloping_hold_of_a_deformable_body
name: Enveloping hold of a deformable body
organism: Citrus spp. (the harvested fruit is the only biological object in the source;
  the gripper is not modelled on an organism)
structure: A three-finger underactuated end-effector whose fingers are driven by pneumatic
  muscles, so each finger's load path is shared and contact with the fruit decides
  how the fingers conform. Behind it sits an impedance layer that models the contact
  so the commanded damping can be re-tuned while the fingers are already pressing.
function: It harvests citrus by enveloping the fruit and squeezing with tracked force,
  reported at a 93.3% success rate with zero fruit damage. Read as a cleaning brick,
  the same envelope would press a wet sponge or a cloth pad onto a curved surface
  through distributed pressure over a wide arc instead of a point pinch.
mechanism: 'Underactuation lets the contact sequence redistribute finger force, so
  normal load spreads as the geometry finds the body''s shape rather than following
  programmed joint angles. A DDPG policy compensates the impedance damping online
  from force error, position error and their rates, cutting maximum force overshoot
  to 4.88% with 0.32 s settling in hardware (5.12% and 1.22 s in simulation), and
  it is that suppressed overshoot that keeps a fragile body undamaged. In a printed
  version the same force limiting comes from geometry: a soft TPU finger deflected
  until a stiffer back-ply or a stop takes the load, giving compliance on approach
  and a ceiling on squeeze.'
bio_scale_mm:
- 50.0
- 90.0
print_scale_mm:
- 45.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- passive
parameters:
- name: finger count
  min: 3
  max: 3
  unit: count
  note: The source builds a three-finger underactuated end-effector.
- name: enveloped body diameter
  min: 50
  max: 90
  unit: mm
  note: Citrus-scale estimate for the medium being held (sponge pad or fruit); the
    source gives no fruit or finger dimensions.
- name: finger wrap arc
  min: 90
  max: 220
  unit: deg
  note: Proposed; enough arc is needed to turn a squeeze into distributed pressure
    over the medium.
- name: fingertip normal stiffness
  min: 2
  max: 25
  unit: N/mm
  note: Proposed for a TPU finger; the source tunes damping rather than stiffness,
    and reports neither.
- name: peak grip force on the medium
  min: 5
  max: 40
  unit: N
  note: Proposed ceiling for a wet sponge or cloth pad; the source reports zero fruit
    damage but no force value.
- name: stiff back-ply thickness limiting finger deflection
  min: 1
  max: 4
  unit: mm
  note: Proposed PETG or PLA ply inside a printed TPU finger; geometric replacement
    for the tuned damping.
references:
- doi: 10.2139/ssrn.7114442
  arxiv: null
  title: A Compliant Grasping Method for a Citrus Harvesting End-Effector Based on
    DDPG-Driven Variable Damping Impedance Control
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.4
status: verified
restricted: false
notes: 'Weak novelty: the library already holds many enveloping and underactuated
  fingers, ''Gecko-skin friction lining for enveloping grasp'', ''Elephant trunk active
  envelope stiffness'', ''Impedance-matched soft module cascade'', ''Gap-slipping
  variable-stiffness food fingers'', ''Monolithic lattice envelope with sensing'',
  ''Conform-then-lock dual-layer jamming palm'' and ''Underactuated tendon finger
  with spring return'' among them. Its only distinct contribution to the cloth and
  sponge class is a quantified force budget for holding a fragile deformable medium
  without damage (93.3% success and zero fruit damage, hardware maximum force overshoot
  4.88% at 0.32 s settling, simulation 5.12% at 1.22 s), which is evidence for an
  existing brick family rather than a new brick; I would not promote it. The source''s
  drive is pneumatic muscles, not a printable element, so the printed part is the
  finger and the stop, and confidence is 0.4. bio_scale_mm [50, 90] is my estimate
  of a citrus fruit, the handled body, since the source reports no dimensions; print_scale_mm
  [45, 90] is the arc-height of one printed finger on a cobot jaw. No print evidence
  of any kind is stated, so both evidence lists are empty. The reference is an SSRN
  preprint DOI (10.2139/ssrn.7114442, year 2026 as given in the hits file) and should
  be re-resolved by the verifier before promotion. No full text was available for
  this seed and no embedded instructions were encountered.'
provenance:
  query: cloth grasping end effector
  seed: m021
  source: crossref
  worker: m021
  batch: 3
---

# Enveloping hold of a deformable body

Organism: Citrus spp. (the harvested fruit is the only biological object in the source; the gripper is not modelled on an organism).

Structure. A three-finger underactuated end-effector whose fingers are driven by pneumatic muscles, so each finger's load path is shared and contact with the fruit decides how the fingers conform. Behind it sits an impedance layer that models the contact so the commanded damping can be re-tuned while the fingers are already pressing.

Function. It harvests citrus by enveloping the fruit and squeezing with tracked force, reported at a 93.3% success rate with zero fruit damage. Read as a cleaning brick, the same envelope would press a wet sponge or a cloth pad onto a curved surface through distributed pressure over a wide arc instead of a point pinch.

Mechanism. Underactuation lets the contact sequence redistribute finger force, so normal load spreads as the geometry finds the body's shape rather than following programmed joint angles. A DDPG policy compensates the impedance damping online from force error, position error and their rates, cutting maximum force overshoot to 4.88% with 0.32 s settling in hardware (5.12% and 1.22 s in simulation), and it is that suppressed overshoot that keeps a fragile body undamaged. In a printed version the same force limiting comes from geometry: a soft TPU finger deflected until a stiffer back-ply or a stop takes the load, giving compliance on approach and a ceiling on squeeze.

Scale: organism 50 to 90 mm; proposed brick 45 to 90 mm.

References:
- A Compliant Grasping Method for a Citrus Harvesting End-Effector Based on DDPG-Driven Variable Damping Impedance Control (2026), doi:10.2139/ssrn.7114442

Notes. Weak novelty: the library already holds many enveloping and underactuated fingers, 'Gecko-skin friction lining for enveloping grasp', 'Elephant trunk active envelope stiffness', 'Impedance-matched soft module cascade', 'Gap-slipping variable-stiffness food fingers', 'Monolithic lattice envelope with sensing', 'Conform-then-lock dual-layer jamming palm' and 'Underactuated tendon finger with spring return' among them. Its only distinct contribution to the cloth and sponge class is a quantified force budget for holding a fragile deformable medium without damage (93.3% success and zero fruit damage, hardware maximum force overshoot 4.88% at 0.32 s settling, simulation 5.12% at 1.22 s), which is evidence for an existing brick family rather than a new brick; I would not promote it. The source's drive is pneumatic muscles, not a printable element, so the printed part is the finger and the stop, and confidence is 0.4. bio_scale_mm [50, 90] is my estimate of a citrus fruit, the handled body, since the source reports no dimensions; print_scale_mm [45, 90] is the arc-height of one printed finger on a cobot jaw. No print evidence of any kind is stated, so both evidence lists are empty. The reference is an SSRN preprint DOI (10.2139/ssrn.7114442, year 2026 as given in the hits file) and should be re-resolved by the verifier before promotion. No full text was available for this seed and no embedded instructions were encountered.
