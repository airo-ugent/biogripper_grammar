---
id: blk_tip_concentrated_zero_gap_pinch
name: Tip-concentrated zero-gap pinch
organism: Homo sapiens (thumb-index fingertip pinch; bare hands were the benchmark
  condition)
structure: A pair of stiff fingers whose contact is confined to two small opposed
  tip faces that actually touch one another at full closure, with the finger axes
  toed inward so the load path terminates at the tips instead of running along the
  finger flank.
function: It grips and peels a thin flexible sheet, in the source's case a packaged
  bandage about 1 x 3 in (25 x 76 mm), without the mechanism bottoming out on its
  own mount before the object is clamped.
mechanism: Two failure modes were fixed. Rigid mounting hardware touched each other
  before the compliant fingers met, leaving a gap bigger than the sheet so no compressive
  force could build; the mount was redesigned until the fingers make direct contact
  when fully closed. And a compliant finger cannot deform around a planar flexible
  object, so force fell in a small region near the finger root and had to be placed
  precisely; a stiff finger toed inward (the comparator design uses 6 degrees) puts
  the force at the visible tip. Across eight participants, all sheets opened with
  the tip-concentrated grippers versus 65.8% with distributed-load fingers, though
  hands remained faster and less damaging than both.
bio_scale_mm:
- 12.0
- 20.0
print_scale_mm:
- 10.0
- 45.0
fdm_evidence: []
other_print_evidence:
- Compliant TPU gripper fingers replaced by rigid PLA fingers, and a redesigned finger
  mount, on a modified handheld gripper tool; the source names the materials but never
  states the manufacturing process, Georgadarellis 2026
actuation:
- host_jaw
- servo
- passive
parameters:
- name: finger toe-in angle
  min: 0
  max: 6
  unit: deg
  note: the concentrated-load condition used angled stiff fingers; the comparator
    design it copies angles 6 degrees inward
- name: closed gap between tip faces
  min: 0
  max: 0
  unit: mm
  note: must reach zero contact; a residual gap set by the mount, larger than the
    sheet, was the primary failure
- name: tip face width
  min: 3
  max: 10
  unit: mm
  note: my proposal; the source gives no tip dimensions
- name: finger length
  min: 30
  max: 60
  unit: mm
  note: my proposal for a cobot fingertip element
- name: grippable sheet thickness
  min: 0.3
  max: 5
  unit: mm
  note: implied by a packaged bandage; the source states only the 1 x 3 in plan size
- name: finger wall material
  min: null
  max: null
  unit: null
  note: 'categorical: rigid PLA out-performed compliant TPU for a limp planar sheet,
    which is a stiffness switch, not a geometry'
- name: handheld tool mass
  min: 400
  max: 780
  unit: g
  note: the stock tool weighs about 780 g and the study reports fatigue and obscured
    view as limits; upper bound is the reported value
references:
- doi: 10.1109/icra57385.2026.11696617
  arxiv: '2603.17189'
  title: Influence of Gripper Design on Human Demonstration Quality for Robot Learning
  year: 2026
  resolved: true
- doi: 10.1109/tase.2026.3731571
  arxiv: '2609.03362'
  title: 'ARTiS: An Adaptive Robotic Gripper for Enhanced Tool Manipulation in Disassembly
    Applications'
  year: 2026
  resolved: true
tags:
- grasp
- capture
- conform
- wipe
- clean
confidence: 0.8
status: verified
restricted: false
notes: 'Overlaps: ''Zero-gap overlapping mortise fingertips'', ''Thumb-index snap
  pinch for limp sheets'', ''Thumb-index snap-pinch fabric cusp grasp'', ''Soft fingertip
  pulp thin-sheet pinch'' and ''Point-line-plane cloth oppositional grasp'' already
  carry the geometry. The genuinely new contribution is measured, counter-directional
  evidence: for a thin flexible sheet the compliant TPU finger was the problem, not
  the solution, and stiffness plus a tip-only load path beat distributed full-surface
  contact on success rate, time and perceived workload. That should be recorded as
  a template warning against defaulting a cloth-pinch tip to soft TPU. bio_scale_mm
  is my estimate of a human fingertip pulp contact width (not a figure in the source);
  print_scale_mm is the whole printed finger element, chosen to match the 25-76 mm
  plan size of the sheet it has to pinch. ARTiS is cited as the opposite prescription
  (passively adaptive fingertips for maximum contact area) on a rigid tool body, which
  is why the two coexist on this card. The ''ALOHA'' cited by the source for the 6-degree
  toe-in is the Stanford teleoperation rig. No embedded instructions in the fetched
  text.'
provenance:
  query: gripper tool holding wiping task robot
  seed: m027
  source: s2
  worker: m027
  batch: 3
---

# Tip-concentrated zero-gap pinch

Organism: Homo sapiens (thumb-index fingertip pinch; bare hands were the benchmark condition).

Structure. A pair of stiff fingers whose contact is confined to two small opposed tip faces that actually touch one another at full closure, with the finger axes toed inward so the load path terminates at the tips instead of running along the finger flank.

Function. It grips and peels a thin flexible sheet, in the source's case a packaged bandage about 1 x 3 in (25 x 76 mm), without the mechanism bottoming out on its own mount before the object is clamped.

Mechanism. Two failure modes were fixed. Rigid mounting hardware touched each other before the compliant fingers met, leaving a gap bigger than the sheet so no compressive force could build; the mount was redesigned until the fingers make direct contact when fully closed. And a compliant finger cannot deform around a planar flexible object, so force fell in a small region near the finger root and had to be placed precisely; a stiff finger toed inward (the comparator design uses 6 degrees) puts the force at the visible tip. Across eight participants, all sheets opened with the tip-concentrated grippers versus 65.8% with distributed-load fingers, though hands remained faster and less damaging than both.

Scale: organism 12 to 20 mm; proposed brick 10 to 45 mm.

Other print evidence (not FDM):
- Compliant TPU gripper fingers replaced by rigid PLA fingers, and a redesigned finger mount, on a modified handheld gripper tool; the source names the materials but never states the manufacturing process, Georgadarellis 2026

References:
- Influence of Gripper Design on Human Demonstration Quality for Robot Learning (2026), doi:10.1109/icra57385.2026.11696617
- ARTiS: An Adaptive Robotic Gripper for Enhanced Tool Manipulation in Disassembly Applications (2026), doi:10.1109/tase.2026.3731571

Notes. Overlaps: 'Zero-gap overlapping mortise fingertips', 'Thumb-index snap pinch for limp sheets', 'Thumb-index snap-pinch fabric cusp grasp', 'Soft fingertip pulp thin-sheet pinch' and 'Point-line-plane cloth oppositional grasp' already carry the geometry. The genuinely new contribution is measured, counter-directional evidence: for a thin flexible sheet the compliant TPU finger was the problem, not the solution, and stiffness plus a tip-only load path beat distributed full-surface contact on success rate, time and perceived workload. That should be recorded as a template warning against defaulting a cloth-pinch tip to soft TPU. bio_scale_mm is my estimate of a human fingertip pulp contact width (not a figure in the source); print_scale_mm is the whole printed finger element, chosen to match the 25-76 mm plan size of the sheet it has to pinch. ARTiS is cited as the opposite prescription (passively adaptive fingertips for maximum contact area) on a rigid tool body, which is why the two coexist on this card. The 'ALOHA' cited by the source for the 6-degree toe-in is the Stanford teleoperation rig. No embedded instructions in the fetched text.
