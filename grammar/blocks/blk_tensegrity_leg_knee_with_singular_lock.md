---
id: blk_tensegrity_leg_knee_with_singular_lock
name: Tensegrity leg knee with singular lock
organism: Homo sapiens (human leg skeletal-muscular morphology)
structure: A leg built as a tensegrity unit - isolated compression struts suspended
  in a continuous tensioned rope network - whose knee separates rolling from sliding,
  with a four-bar element whose singular folded position acts as a stop and a rope
  that unlocks it the way a muscle would.
function: It reproduces the knee's variable instantaneous centre of rotation so the
  gait looks biological and the frame absorbs vibration, and it switches the joint
  between compliant and rigid in situ without a knee actuator at all. One DC motor
  at the hip plus ground contact under the foot drives a full single-leg cycle.
mechanism: Rolling and sliding are routed through different elements, so the joint
  centre migrates as it does in the anatomy. The tensegrity frame is highly deformable
  and self-recovers its shape when the load leaves it, and as the four-bar passes
  through its singular position the geometry locks and the leg becomes rigid; changing
  rope tension unlocks it again, so the compliance-rigidity-compliance transition
  is structural rather than a brake. This is what removes the joint motors that otherwise
  dominate cost and maintenance in legged robots.
bio_scale_mm:
- 60.0
- 120.0
print_scale_mm:
- 50.0
- 130.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
- tendon
parameters:
- name: rolling_sliding_separation
  min: null
  max: null
  unit: null
  note: the design distinguishes rolling from sliding elements to recreate the variable
    ICR; counts and lengths not in the retrieved abstract
- name: four_bar_singular_offset_mm
  min: null
  max: null
  unit: mm
  note: distance of the four-bar from the singular (locked) position, which sets how
    much knee travel is available before the joint goes rigid
- name: rope_unlocking_tension
  min: null
  max: null
  unit: null
  note: the muscle-analogue rope that releases the lock; no threshold reported
- name: tensegrity strut_count
  min: null
  max: null
  unit: null
  note: strut and cable counts of the unit govern deformability and self-recovery;
    abstract only, values unknown
- name: actuated_dof_count
  min: 1
  max: 1
  unit: null
  note: one motor at the hip for a complete single-leg cycle, no knee motor
references:
- doi: 10.1002/advs.202411351
  arxiv: null
  title: Legged Robot with Tensegrity Feature Bionic Knee Joint
  year: 2025
  resolved: true
tags:
- lock
- stiffen
- grasp
confidence: 0.4
status: verified
restricted: false
notes: Abstract only - no dimensions, materials, mass or fabrication statement, so
  every parameter is a placeholder and both print-evidence lists are empty. Overlaps
  `jamming_string` (stiffness switching without vacuum) and `ratchet` (hold without
  power); the new idea is a purely geometric singular-position lock plus self-recovering
  frame compliance, which for our brick set is a finger or wrist that goes rigid while
  pressing on a surface and springs back when it lifts, with the servo only proximal
  - the D7 combination. bio_scale_mm is my estimate for a human knee; print_scale_mm
  is my proposal for a full one-printer-pass finger-length tensegrity segment and
  is the least certain of the four. The hit is open access (oa_url present), so pulling
  the full text for strut and rope counts is the single check needed before this card
  is worth promoting.
provenance:
  query: rolling contact knee joint robot servo
  seed: s170
  source: s2
  worker: s170
  batch: 1
---

# Tensegrity leg knee with singular lock

Organism: Homo sapiens (human leg skeletal-muscular morphology).

Structure. A leg built as a tensegrity unit - isolated compression struts suspended in a continuous tensioned rope network - whose knee separates rolling from sliding, with a four-bar element whose singular folded position acts as a stop and a rope that unlocks it the way a muscle would.

Function. It reproduces the knee's variable instantaneous centre of rotation so the gait looks biological and the frame absorbs vibration, and it switches the joint between compliant and rigid in situ without a knee actuator at all. One DC motor at the hip plus ground contact under the foot drives a full single-leg cycle.

Mechanism. Rolling and sliding are routed through different elements, so the joint centre migrates as it does in the anatomy. The tensegrity frame is highly deformable and self-recovers its shape when the load leaves it, and as the four-bar passes through its singular position the geometry locks and the leg becomes rigid; changing rope tension unlocks it again, so the compliance-rigidity-compliance transition is structural rather than a brake. This is what removes the joint motors that otherwise dominate cost and maintenance in legged robots.

Scale: organism 60 to 120 mm; proposed brick 50 to 130 mm.

References:
- Legged Robot with Tensegrity Feature Bionic Knee Joint (2025), doi:10.1002/advs.202411351

Notes. Abstract only - no dimensions, materials, mass or fabrication statement, so every parameter is a placeholder and both print-evidence lists are empty. Overlaps `jamming_string` (stiffness switching without vacuum) and `ratchet` (hold without power); the new idea is a purely geometric singular-position lock plus self-recovering frame compliance, which for our brick set is a finger or wrist that goes rigid while pressing on a surface and springs back when it lifts, with the servo only proximal - the D7 combination. bio_scale_mm is my estimate for a human knee; print_scale_mm is my proposal for a full one-printer-pass finger-length tensegrity segment and is the least certain of the four. The hit is open access (oa_url present), so pulling the full text for strut and rope counts is the single check needed before this card is worth promoting.
