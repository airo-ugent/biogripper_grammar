---
id: blk_hornet_tarsal_chain_with_sawtooth_pads
name: Hornet tarsal chain with sawtooth pads
organism: hornet (Vespidae) tarsus - the source states the gripper structure is based
  on hornet tarsus morphology at proportional scale
structure: 'An underactuated, single cable-driven compliant finger whose segments
  follow the tarsus: successive tarsomere-like links with a torsion spring at each
  joint, a pulley-like element on the drive side, and soft adhesive pads with an asymmetric
  sawtooth-like surface attached to the tarsal segments.'
function: One tarsal mechanism does both jobs the insect uses it for - grasping many
  object types and adhering to different surface types - and it rebounds to its open
  pose automatically when the cable relaxes. Across 35 objects of various sizes, shapes
  and weights the gripper grasped all of them, against 81.90% for an industrial soft
  gripper and 91.43% for a rigid one.
mechanism: A single cable closes the chain, and the pulley-like routing is there to
  raise the grasping torque the cable can produce at the joints. The joint torsion
  springs store the closing work and open the finger again without an antagonist line,
  so the return is built into the segments. The asymmetric sawtooth pads on the segments
  deflect easily one way and engage the other, so a light wrap resists pull-out on
  smooth and rough surfaces alike.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 40.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: drive cables
  min: 1
  max: 1
  unit: cable
  note: single cable drives the whole tarsal chain (underactuated)
- name: torsion springs
  min: null
  max: null
  unit: per joint
  note: one at each tarsal joint, for automatic rebound to the open pose; joint count
    not stated
- name: pulley torque amplification
  min: null
  max: null
  unit: ratio
  note: pulley-like structure added to increase generated grasping torque; the ratio
    is not in the abstract
- name: sawtooth pad surface
  min: null
  max: null
  unit: null
  note: asymmetric sawtooth-like structure on soft pads on the tarsal segments; pitch
    and depth not in the abstract
- name: morphology scaling
  min: null
  max: null
  unit: null
  note: gripper built on hornet tarsus morphology at proportional scale; factor not
    stated
- name: validation set
  min: 35
  max: 35
  unit: objects
  note: 100% grasp success; soft 81.90%, rigid 91.43% average
references:
- doi: 10.1109/lra.2023.3251186
  arxiv: null
  title: Insect Tarsus-Inspired Compliant Robotic Gripper With Soft Adhesive Pads
    for Versatile and Stable Object Grasping
  year: 2023
  resolved: true
tags:
- grasp
- wrap
- conform
- adhere
- capture
confidence: 0.5
status: parked
restricted: false
notes: 'Abstract-only hit (no text_file), so nothing beyond the abstract is claimed
  and every unread dimension is left null. bio_scale_mm is [0, 0] because the hornet
  tarsal-chain size is not reported there - do not promote without the full text.
  Declared overlap: repeats the mechanism of the verified blk_tarsal_chain_with_torsion_spring_return
  (that card is carded from a beetle tarsal chain); what this one adds is the hornet
  reference, the single-cable plus pulley torque amplification, and the asymmetric
  sawtooth pad, which is also the brief''s gap 6 (hooks on fabric and foam) and overlaps
  blk_zoned_directional_tarsal_pads, blk_insect_claw_frictional_self_lock_on_protrusions,
  blk_claw_seta_hybrid_tarsal_tip and the pad_microspine template brick. No print
  evidence readable, so promotion criterion 1 rests on the mechanical argument (a
  printed tarsomere chain with metal torsion springs), and criterion 2 is met (tendon
  plus passive return). Confidence is for the chain and pads together, with the cable
  and springs as bought-in parts.'
provenance:
  query: XM430 robotic gripper
  seed: v043
  source: openalex
  worker: v043
  batch: 2
---

# Hornet tarsal chain with sawtooth pads

Organism: hornet (Vespidae) tarsus - the source states the gripper structure is based on hornet tarsus morphology at proportional scale.

Structure. An underactuated, single cable-driven compliant finger whose segments follow the tarsus: successive tarsomere-like links with a torsion spring at each joint, a pulley-like element on the drive side, and soft adhesive pads with an asymmetric sawtooth-like surface attached to the tarsal segments.

Function. One tarsal mechanism does both jobs the insect uses it for - grasping many object types and adhering to different surface types - and it rebounds to its open pose automatically when the cable relaxes. Across 35 objects of various sizes, shapes and weights the gripper grasped all of them, against 81.90% for an industrial soft gripper and 91.43% for a rigid one.

Mechanism. A single cable closes the chain, and the pulley-like routing is there to raise the grasping torque the cable can produce at the joints. The joint torsion springs store the closing work and open the finger again without an antagonist line, so the return is built into the segments. The asymmetric sawtooth pads on the segments deflect easily one way and engage the other, so a light wrap resists pull-out on smooth and rough surfaces alike.

Scale: organism 0 to 0 mm; proposed brick 40 to 110 mm.

References:
- Insect Tarsus-Inspired Compliant Robotic Gripper With Soft Adhesive Pads for Versatile and Stable Object Grasping (2023), doi:10.1109/lra.2023.3251186

Notes. Abstract-only hit (no text_file), so nothing beyond the abstract is claimed and every unread dimension is left null. bio_scale_mm is [0, 0] because the hornet tarsal-chain size is not reported there - do not promote without the full text. Declared overlap: repeats the mechanism of the verified blk_tarsal_chain_with_torsion_spring_return (that card is carded from a beetle tarsal chain); what this one adds is the hornet reference, the single-cable plus pulley torque amplification, and the asymmetric sawtooth pad, which is also the brief's gap 6 (hooks on fabric and foam) and overlaps blk_zoned_directional_tarsal_pads, blk_insect_claw_frictional_self_lock_on_protrusions, blk_claw_seta_hybrid_tarsal_tip and the pad_microspine template brick. No print evidence readable, so promotion criterion 1 rests on the mechanical argument (a printed tarsomere chain with metal torsion springs), and criterion 2 is met (tendon plus passive return). Confidence is for the chain and pads together, with the cable and springs as bought-in parts.
