---
id: blk_slip_on_soft_fingertip_sleeve
name: Slip-on soft fingertip sleeve
organism: Homo sapiens (fingertip pulp pad beneath a stiff skin layer)
structure: A thin elastomer cap slipped over the end link of a rigid printed finger,
  so the printed structure carries the compression and the compliant layer sits on
  the contact face; the same device keeps its joints compliant with a separate 2 mm
  rubber sheet hinge.
function: 'Raises friction and contact area at the tip so a light grip holds the object:
  the printed cable hand wearing soft gel fingertip covers resisted 6.9 N of pull-out,
  while the one body-powered device in the comparison with no covering on its grasping
  surface resisted only 4.0 N and was called out as improvable through surface properties.'
mechanism: The sleeve deforms over the object, turning a hard link end into a conforming
  contact patch, so shear load goes into stretching the sleeve instead of into sliding
  on a single hard edge. The rigid core behind it keeps the layer from bulging under
  normal load, which is what holds the contact patch flush on a curved surface.
bio_scale_mm:
- 10.0
- 25.0
print_scale_mm:
- 12.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: sleeve_wall_thickness
  min: null
  max: null
  unit: mm
  note: not reported; 2.0 mm is the elastomer thickness the same device uses at its
    printed joints, and 1-2 mm multi-layer TPU 95A is my proposal
- name: tested_object_edge
  min: 25.0
  max: 25.0
  unit: mm
  note: edge of the cube used for both the pull-out test and the box-and-block dexterity
    test
- name: hand_breadth_reference
  min: 83.0
  max: 83.0
  unit: mm
  note: breadth of the printed hand the covers were fitted to
- name: hold_with_cover
  min: 6.9
  max: 6.9
  unit: N
  note: peak pull-out resisted by the printed hand in pinch grasp
- name: hold_without_cover
  min: 4.0
  max: 4.0
  unit: N
  note: peak pull-out of the bare split hook, the only device with nothing covering
    its grasping surface
- name: printed_hardness_reference
  min: 80.0
  max: 80.0
  unit: shore_a
  note: closest printed compliance reported in this batch is the Formlabs Flexible
    80A resin housing, not the sleeve
- name: cover_span
  min: null
  max: null
  unit: count
  note: tip-only versus full palmar surface is not reported; both are template options
    for a printed sleeve
references:
- doi: 10.1109/robosoft63089.2025.11020905
  arxiv: '2503.01585'
  title: Soft Everting Prosthetic Hand and Comparison with Existing Body-Powered Terminal
    Devices
  year: 2025
  resolved: true
tags:
- grasp
- conform
- wipe
confidence: 0.9
status: verified
restricted: false
notes: 'Both evidence lists are empty by rule: no source printed the sleeve, it was
  a bought micro-gel fingertip grip fitted onto a printed ABS hand, and I put the
  printed host in notes instead of pretending it is printed evidence for the pad.
  bio_scale_mm is my derivation, disclosed: the sources report no fingertip dimension,
  so [10, 25] mm comes from a tip roughly a fifth of the 83 mm hand breadth, capped
  at the 25 mm objects they tested. Print scale 12-40 mm lets one template cover a
  single tip sleeve or a sleeve running the whole palmar surface. Overlap: sits with
  pad_plain, pad_scales, pad_pocket and tip_bistable, and its novelty is only that
  it is a replaceable slip-on skin over a rigid printed tip plus a measured benefit
  for covering a printed tip - likely a merge or a variant, not a new brick. Confidence
  is high on printability (a TPU 95A overmould or slip-on cap prints with the tip)
  but the 2.9 N difference is one comparison on one device, not a parametric study.
  Task relevance: it is the cheapest way to keep a held microfibre cloth pad flush
  on a convex pipe or an inside corner (S3, S4), and it is the wear part a brush station
  would chew through.'
provenance:
  query: 3D printed prosthetic hand body-powered
  seed: s201
  source: s2
  worker: s201
  batch: 1
---

# Slip-on soft fingertip sleeve

Organism: Homo sapiens (fingertip pulp pad beneath a stiff skin layer).

Structure. A thin elastomer cap slipped over the end link of a rigid printed finger, so the printed structure carries the compression and the compliant layer sits on the contact face; the same device keeps its joints compliant with a separate 2 mm rubber sheet hinge.

Function. Raises friction and contact area at the tip so a light grip holds the object: the printed cable hand wearing soft gel fingertip covers resisted 6.9 N of pull-out, while the one body-powered device in the comparison with no covering on its grasping surface resisted only 4.0 N and was called out as improvable through surface properties.

Mechanism. The sleeve deforms over the object, turning a hard link end into a conforming contact patch, so shear load goes into stretching the sleeve instead of into sliding on a single hard edge. The rigid core behind it keeps the layer from bulging under normal load, which is what holds the contact patch flush on a curved surface.

Scale: organism 10 to 25 mm; proposed brick 12 to 40 mm.

References:
- Soft Everting Prosthetic Hand and Comparison with Existing Body-Powered Terminal Devices (2025), doi:10.1109/robosoft63089.2025.11020905

Notes. Both evidence lists are empty by rule: no source printed the sleeve, it was a bought micro-gel fingertip grip fitted onto a printed ABS hand, and I put the printed host in notes instead of pretending it is printed evidence for the pad. bio_scale_mm is my derivation, disclosed: the sources report no fingertip dimension, so [10, 25] mm comes from a tip roughly a fifth of the 83 mm hand breadth, capped at the 25 mm objects they tested. Print scale 12-40 mm lets one template cover a single tip sleeve or a sleeve running the whole palmar surface. Overlap: sits with pad_plain, pad_scales, pad_pocket and tip_bistable, and its novelty is only that it is a replaceable slip-on skin over a rigid printed tip plus a measured benefit for covering a printed tip - likely a merge or a variant, not a new brick. Confidence is high on printability (a TPU 95A overmould or slip-on cap prints with the tip) but the 2.9 N difference is one comparison on one device, not a parametric study. Task relevance: it is the cheapest way to keep a held microfibre cloth pad flush on a convex pipe or an inside corner (S3, S4), and it is the wear part a brush station would chew through.
