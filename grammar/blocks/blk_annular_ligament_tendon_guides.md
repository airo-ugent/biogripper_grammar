---
id: blk_annular_ligament_tendon_guides
name: Annular ligament tendon guides
organism: Lagothrix lagotricha, Ateles paniscus, Alouatta and Cebus apella (prehensile-tailed
  platyrrhines), with Macaca fascicularis and Callithrix jacchus dissected for comparison
structure: 'Fibrous rings on the long insertion tendons at each vertebra they pass:
  the extensor caudae lateralis tendons are surrounded by a fibrous annular ligament
  at the level of the prezygapophysis of each caudal vertebra, and near the tail tip
  the medial-network tendons of flexor caudae longus are ringed in the same way at
  the level of the sesamoid of each caudal vertebra, where they join a short flexor
  caudae brevis tendon on the apex of the hemapophysis.'
function: It holds a long tendon against its vertebra across every joint it crosses,
  so the tendon's pull rotates the joint it is meant to rotate instead of bowing away
  from the chain, and the sesamoid carries the wear at the insertion.
mechanism: A ring at each joint fixes the tendon's path, converting one straight muscle
  shortening into an angular deflection at each joint in a set ratio, and it keeps
  the tendon on its flanges when the chain is highly flexed or loaded in tension.
  In the tail tip the rings sit on the hemal sesamoids, that is, on the ventral anchor
  points of a wrap, so the guide and the load anchor are the same feature at the same
  place. A brick is a band of printed eyelet rings fused to the ventral flange of
  each link, pitch equal to one link, with a narrow throat at the crown and one or
  two rings per link wherever the route turns.
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 12.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
parameters:
- name: rings_per_joint
  min: 1
  max: 1
  unit: null
  note: 'reported arrangement: one annular ligament at the prezygapophysis of each
    caudal vertebra on the extensor tendons, and one at the sesamoid of each caudal
    vertebra on the distal flexor tendons'
- name: ring_inner_over_tendon_clearance
  min: 1.3
  max: 2.0
  unit: null
  note: proposed ratio of ring bore to tendon diameter
- name: tendon_diameter_mm
  min: 0.8
  max: 2.0
  unit: mm
  note: proposed; the paper gives no diameter
- name: ring_wall_mm
  min: 1.2
  max: 2.4
  unit: mm
  note: proposed ring section, printed in one material with the link
- name: ring_neck_mm
  min: 3
  max: 6
  unit: mm
  note: proposed minimum where the ring meets its flange so it does not peel off under
    sustained tendon load
- name: route_wrap_angle_deg
  min: 30
  max: 120
  unit: deg
  note: proposed engagement at a ring where the route turns onto a flange
- name: shared_anchor_load_paths
  min: 2
  max: 3
  unit: null
  note: the hemapophysis apex and its sesamoid carry the short brevis tendon and a
    long flexor tendon, sometimes fused at the insertion
- name: ring_pitch_mm
  min: 10
  max: 35
  unit: mm
  note: proposed; equals one link pitch
references:
- doi: 10.1002/jmor.1052240308
  arxiv: null
  title: Comparative and functional myology of the prehensile tail in New World monkeys
  year: 1995
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.75
status: merged
restricted: false
notes: 'Clear overlap with blk_annular_pulley_tendon_trochlea (batch 01, human flexor
  sheath A1 and A3): the same engineering element, so this should be a merge that
  adds a second, non-human vertebrate reference for rings on a multi-joint chain and
  the detail that the distal rings coincide with the ventral wrap anchors rather than
  sitting separately. New from the full text, beyond any abstract: rings at two distinct
  vertebral landmarks (prezygapophysis dorsally, hemal sesamoid ventrally), one per
  vertebra, on two independent tendon networks, and that the flexor brevis and longus
  tendons may fuse at the shared insertion. Supports bricks route and vertebra. bio_scale_mm
  [10, 60] is my estimate of one ring with its sesamoid anchor and the tendon run
  it governs, scaled from the 320-838 mm tails of table 1 - the paper reports no millimetre
  size for any ligament, so every value in parameters except the per-joint count is
  proposed. Print argument only, no source printed it; the natural build is PETG rings
  fused to PETG links with a TPU hinge web, or all-TPU 95A for a lower-friction bore.
  No embedded instruction in the source.'
provenance:
  query: Comparative and functional myology of the prehensile tail in New World monkeys
  seed: h02
  source: human
  worker: h02
  batch: 2
---

# Annular ligament tendon guides

Organism: Lagothrix lagotricha, Ateles paniscus, Alouatta and Cebus apella (prehensile-tailed platyrrhines), with Macaca fascicularis and Callithrix jacchus dissected for comparison.

Structure. Fibrous rings on the long insertion tendons at each vertebra they pass: the extensor caudae lateralis tendons are surrounded by a fibrous annular ligament at the level of the prezygapophysis of each caudal vertebra, and near the tail tip the medial-network tendons of flexor caudae longus are ringed in the same way at the level of the sesamoid of each caudal vertebra, where they join a short flexor caudae brevis tendon on the apex of the hemapophysis.

Function. It holds a long tendon against its vertebra across every joint it crosses, so the tendon's pull rotates the joint it is meant to rotate instead of bowing away from the chain, and the sesamoid carries the wear at the insertion.

Mechanism. A ring at each joint fixes the tendon's path, converting one straight muscle shortening into an angular deflection at each joint in a set ratio, and it keeps the tendon on its flanges when the chain is highly flexed or loaded in tension. In the tail tip the rings sit on the hemal sesamoids, that is, on the ventral anchor points of a wrap, so the guide and the load anchor are the same feature at the same place. A brick is a band of printed eyelet rings fused to the ventral flange of each link, pitch equal to one link, with a narrow throat at the crown and one or two rings per link wherever the route turns.

Scale: organism 10 to 60 mm; proposed brick 12 to 60 mm.

References:
- Comparative and functional myology of the prehensile tail in New World monkeys (1995), doi:10.1002/jmor.1052240308

Notes. Clear overlap with blk_annular_pulley_tendon_trochlea (batch 01, human flexor sheath A1 and A3): the same engineering element, so this should be a merge that adds a second, non-human vertebrate reference for rings on a multi-joint chain and the detail that the distal rings coincide with the ventral wrap anchors rather than sitting separately. New from the full text, beyond any abstract: rings at two distinct vertebral landmarks (prezygapophysis dorsally, hemal sesamoid ventrally), one per vertebra, on two independent tendon networks, and that the flexor brevis and longus tendons may fuse at the shared insertion. Supports bricks route and vertebra. bio_scale_mm [10, 60] is my estimate of one ring with its sesamoid anchor and the tendon run it governs, scaled from the 320-838 mm tails of table 1 - the paper reports no millimetre size for any ligament, so every value in parameters except the per-joint count is proposed. Print argument only, no source printed it; the natural build is PETG rings fused to PETG links with a TPU hinge web, or all-TPU 95A for a lower-friction bore. No embedded instruction in the source.
