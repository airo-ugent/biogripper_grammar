---
id: blk_human_fingertip_dual_stiffness_pad
name: Human fingertip dual-stiffness pad
organism: Homo sapiens (human fingertip pulp over the distal phalanx)
structure: The palmar fingertip is a soft rounded pad of pulp laid over the rigid
  distal phalanx, thickest at the contact centre, with a stiff nail plate on its dorsal
  face. Robotic copies restrict the compliant geometry to the object-contact region
  and leave the rest of the fingertip rigid.
function: It lets the tip sink onto small, thin or curved objects so a pinch stays
  stable at low normal force, which is how a person lifts a card from a stack or holds
  soft fruit without bruising it. For our gripper it is the pad that both conforms
  to a curved cleaning surface and carries the drag load behind it.
mechanism: 'Two stiffness scales in one contact body: the soft outer layer indents
  locally to grow real contact area while the hard backing behind it barely deforms,
  so the tip''s travel is spent at the contact instead of through the whole finger,
  which is the bending-versus-indentation strain-energy split in the PLATO fingertip
  model. Because the hard substrate lies close under the pad, indentation self-limits
  with depth, so light touch stays soft and heavy pinch gains firm support with no
  change of control. The i-HY hand reproduces the same two-regime behaviour (firm
  power grasp and low-stiffness fingertip grasp) from the passive mechanics of the
  finger alone.'
bio_scale_mm:
- 12.0
- 25.0
print_scale_mm:
- 8.0
- 30.0
fdm_evidence: []
other_print_evidence:
- 'Fingertip-localised dual-stiffness gripper for cherry-tomato harvesting: compliant
  TPU 95A fin-ray geometry restricted to the fruit-contact region plus a rigid PLA
  body, emulating the dual-stiffness human fingertip; materials named but no printing
  process stated (Singh 2026)'
actuation:
- passive
- host_jaw
parameters:
- name: length_mm
  min: 8.0
  max: 30.0
  unit: mm
  note: library tip range (grammar/bricks/pad_plain.yaml), 18 mm default; print_scale
    follows it because no source gives a fingertip size
- name: soft_layer_thickness_mm
  min: null
  max: null
  unit: mm
  note: not reported by any hit; propose 2 to 6 mm so the rigid backing stays a few
    millimetres under the contact, which is what makes indentation self-limiting
- name: pad_durometer
  min: 95.0
  max: 95.0
  unit: Shore A
  note: TPU 95A is the only stiffness named in these hits (Singh 2026) and matches
    the library's tpu95a enum; softer grades untested here
- name: backing_material
  min: null
  max: null
  unit: null
  note: PLA rigid body behind the compliant contact region in Singh 2026; library
    allows petg or pla, min wall 0.8 mm
- name: design_normal_force
  min: 3.92
  max: 3.92
  unit: N
  note: peak normal force measured for gripping off a cherry tomato (Singh 2026);
    their FEA gave 0.24 MPa von Mises at that load, a useful soft-layer stress target
- name: fingertip_normal_stiffness
  min: null
  max: null
  unit: N/mm
  note: no value in the hits; Shi and Lynch 2019 model each fingertip as a multidimensional
    spring at a position-controlled anchor, which is the QD knob a pad template should
    span
references:
- doi: null
  arxiv: '2602.05156'
  title: 'PLATO Hand: Shaping Contact Behavior with Fingernails for Precise Manipulation'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2610.18160'
  title: Force Sensor-Based Picking Pattern Analysis and Two-Jaw Gripper Design for
    Cherry Tomato Robotic Harvesting in Greenhouse
  year: 2026
  resolved: true
- doi: null
  arxiv: '1301.4394'
  title: A Compliant, Underactuated Hand for Robust Manipulation
  year: 2013
  resolved: true
- doi: null
  arxiv: '1909.10034'
  title: In-hand Sliding Regrasp with Spring-Sliding Compliance
  year: 2019
  resolved: true
tags:
- conform
- grasp
- wipe
confidence: 0.85
status: verified
restricted: false
notes: 'Overlap: gives a biological basis to brick pad_plain (currently biology: none,
  sources: []), and a two-material parameter set that pad_plain does not have. Second
  overlap worth flagging to the curator: in Singh 2026 the compliant part is fin-ray
  geometry used as a contact PAD rather than as a finger segment, so blk_fin_ray /
  brick fin_ray could cite this card for a tip use. bio_scale_mm 12 to 25 mm is not
  reported by any of these sources (none of them states human fingertip dimensions);
  it is the adult distal fingertip envelope, chosen so the printed range stays inside
  the library''s 8 to 30 mm tip bricks. The TPU 95A plus PLA evidence sits in other_print_evidence,
  not fdm_evidence, because the abstract names materials only and never says filament
  or FDM; a dual-material part is very likely fused filament but that is an inference
  I am not making. Doubt: the PLATO card content here rests on the abstract only,
  no full text was fetched for it; the 3.92 N figure is quoted as printed in the abstract
  (''3.92 and 0.45 N'', presumably mean and SD), so treat it as roughly 4 N, not as
  a hard maximum.'
provenance:
  query: compliant fingertip design
  seed: s052
  source: arxiv
  worker: s052
  batch: 1
---

# Human fingertip dual-stiffness pad

Organism: Homo sapiens (human fingertip pulp over the distal phalanx).

Structure. The palmar fingertip is a soft rounded pad of pulp laid over the rigid distal phalanx, thickest at the contact centre, with a stiff nail plate on its dorsal face. Robotic copies restrict the compliant geometry to the object-contact region and leave the rest of the fingertip rigid.

Function. It lets the tip sink onto small, thin or curved objects so a pinch stays stable at low normal force, which is how a person lifts a card from a stack or holds soft fruit without bruising it. For our gripper it is the pad that both conforms to a curved cleaning surface and carries the drag load behind it.

Mechanism. Two stiffness scales in one contact body: the soft outer layer indents locally to grow real contact area while the hard backing behind it barely deforms, so the tip's travel is spent at the contact instead of through the whole finger, which is the bending-versus-indentation strain-energy split in the PLATO fingertip model. Because the hard substrate lies close under the pad, indentation self-limits with depth, so light touch stays soft and heavy pinch gains firm support with no change of control. The i-HY hand reproduces the same two-regime behaviour (firm power grasp and low-stiffness fingertip grasp) from the passive mechanics of the finger alone.

Scale: organism 12 to 25 mm; proposed brick 8 to 30 mm.

Other print evidence (not FDM):
- Fingertip-localised dual-stiffness gripper for cherry-tomato harvesting: compliant TPU 95A fin-ray geometry restricted to the fruit-contact region plus a rigid PLA body, emulating the dual-stiffness human fingertip; materials named but no printing process stated (Singh 2026)

References:
- PLATO Hand: Shaping Contact Behavior with Fingernails for Precise Manipulation (2026), arXiv:2602.05156
- Force Sensor-Based Picking Pattern Analysis and Two-Jaw Gripper Design for Cherry Tomato Robotic Harvesting in Greenhouse (2026), arXiv:2610.18160
- A Compliant, Underactuated Hand for Robust Manipulation (2013), arXiv:1301.4394
- In-hand Sliding Regrasp with Spring-Sliding Compliance (2019), arXiv:1909.10034

Notes. Overlap: gives a biological basis to brick pad_plain (currently biology: none, sources: []), and a two-material parameter set that pad_plain does not have. Second overlap worth flagging to the curator: in Singh 2026 the compliant part is fin-ray geometry used as a contact PAD rather than as a finger segment, so blk_fin_ray / brick fin_ray could cite this card for a tip use. bio_scale_mm 12 to 25 mm is not reported by any of these sources (none of them states human fingertip dimensions); it is the adult distal fingertip envelope, chosen so the printed range stays inside the library's 8 to 30 mm tip bricks. The TPU 95A plus PLA evidence sits in other_print_evidence, not fdm_evidence, because the abstract names materials only and never says filament or FDM; a dual-material part is very likely fused filament but that is an inference I am not making. Doubt: the PLATO card content here rests on the abstract only, no full text was fetched for it; the 3.92 N figure is quoted as printed in the abstract ('3.92 and 0.45 N', presumably mean and SD), so treat it as roughly 4 N, not as a hard maximum.
