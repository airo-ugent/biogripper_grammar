---
id: blk_one_way_compliant_fingertip_edge
name: One-way compliant fingertip edge
organism: Homo sapiens (fingertip joint with directional ligament restraint)
structure: A soft thin fingertip edge carried on a joint that yields when the edge
  is dragged along a surface and locks when the same tip is loaded straight down,
  the way a finger joint folds back but is checked against over-extension.
function: It lets a fingertip slide under the edge of a flat or crumpled sheet to
  separate one layer, then press down on that layer without bucking the whole stack
  back up. For a cleaning gripper it is how you get one sheet out of a nested stack
  of wipes.
mechanism: The yield is directional, so a drag force along the surface rotates the
  compliant tip out of the way while a normal force drives it against its one-way
  stop and it behaves rigidly. That lets a very thin edge be inserted despite imperfect
  absolute positioning, because the error is absorbed by the joint instead of by crushing
  the fabric, while the same tip still transmits a full pressing force once it is
  in place. Donaire 2020 implements exactly this property on a printed gripper, with
  a passive compliant rotation on the bottom fingertips allowed in one direction only
  and stiff when touched from above.
bio_scale_mm:
- 10.0
- 20.0
print_scale_mm:
- 12.0
- 25.0
fdm_evidence: []
other_print_evidence:
- 3D-printed thin fingertips with one-way passive compliant rotation on the cloth
  gripper (printing process not stated), Donaire 2020
actuation:
- passive
- host_jaw
parameters:
- name: tip edge thickness
  min: 0.8
  max: 2.5
  unit: mm
  note: proposed; the source asks for thin fingertips to slide under a flat cloth
    and gives no dimension
- name: one-way yield rotation
  min: 10
  max: 30
  unit: deg
  note: proposed travel for the passive rotation; Donaire 2020 shows the joint (u4/u5)
    but no stop angle
- name: compliant hinge length
  min: 6
  max: 18
  unit: mm
  note: proposed monolithic hinge inside the tip brick
- name: downward locking load
  min: 2
  max: 15
  unit: N
  note: proposed load the locked direction must carry while flattening a cloth against
    a surface
- name: absorbable positioning error
  min: 1
  max: 8
  unit: mm
  note: proposed; this is why the joint exists in Donaire 2020, to cover gripper placement
    error against a table
- name: grasp-point tolerance on crumpled media
  min: null
  max: null
  unit: null
  note: a thin one-way edge lowers the need for exact point selection, which Um 2021
    instead solves with a donut-shaped contact-zone cost function
references:
- doi: 10.1109/lra.2020.3015172
  arxiv: null
  title: A Versatile Gripper for Cloth Manipulation
  year: 2020
  resolved: true
- doi: 10.1109/case49439.2021.9551603
  arxiv: null
  title: Suction Point Selection Algorithm Based on Point Cloud for Plastic Waste
    Sorting
  year: 2021
  resolved: true
tags:
- reach
- grasp
- capture
- conform
confidence: 0.75
status: merged
restricted: false
notes: 'Highest-confidence brick of the seed because it is pure geometry: a monolithic
  one-way hinge with a hard stop prints in one piece in TPU or PETG. Overlaps existing
  flexure (compliant-mechanism hinge) but the anisotropy here is in stiffness direction
  rather than friction, so it is the structural sibling of pad_scales and should likely
  be a tip-family brick built on a flexure-derived hinge, not a new hinge type. Overlaps
  the mechanism class reach into narrow spaces. The anatomical reading (a finger joint
  restrained from over-extension) is my own analogy for the property: Donaire 2020
  reports only the robotic one-way passive rotation, so the organism line is a design
  analogy, not sourced anatomy. bio_scale_mm and print_scale_mm both describe the
  thin distal tip blade at fingertip scale; no source in this seed reports any size
  for it.'
provenance:
  query: crumpled cloth grasp point gripper
  seed: s183
  source: s2
  worker: s183
  batch: 1
---

# One-way compliant fingertip edge

Organism: Homo sapiens (fingertip joint with directional ligament restraint).

Structure. A soft thin fingertip edge carried on a joint that yields when the edge is dragged along a surface and locks when the same tip is loaded straight down, the way a finger joint folds back but is checked against over-extension.

Function. It lets a fingertip slide under the edge of a flat or crumpled sheet to separate one layer, then press down on that layer without bucking the whole stack back up. For a cleaning gripper it is how you get one sheet out of a nested stack of wipes.

Mechanism. The yield is directional, so a drag force along the surface rotates the compliant tip out of the way while a normal force drives it against its one-way stop and it behaves rigidly. That lets a very thin edge be inserted despite imperfect absolute positioning, because the error is absorbed by the joint instead of by crushing the fabric, while the same tip still transmits a full pressing force once it is in place. Donaire 2020 implements exactly this property on a printed gripper, with a passive compliant rotation on the bottom fingertips allowed in one direction only and stiff when touched from above.

Scale: organism 10 to 20 mm; proposed brick 12 to 25 mm.

Other print evidence (not FDM):
- 3D-printed thin fingertips with one-way passive compliant rotation on the cloth gripper (printing process not stated), Donaire 2020

References:
- A Versatile Gripper for Cloth Manipulation (2020), doi:10.1109/lra.2020.3015172
- Suction Point Selection Algorithm Based on Point Cloud for Plastic Waste Sorting (2021), doi:10.1109/case49439.2021.9551603

Notes. Highest-confidence brick of the seed because it is pure geometry: a monolithic one-way hinge with a hard stop prints in one piece in TPU or PETG. Overlaps existing flexure (compliant-mechanism hinge) but the anisotropy here is in stiffness direction rather than friction, so it is the structural sibling of pad_scales and should likely be a tip-family brick built on a flexure-derived hinge, not a new hinge type. Overlaps the mechanism class reach into narrow spaces. The anatomical reading (a finger joint restrained from over-extension) is my own analogy for the property: Donaire 2020 reports only the robotic one-way passive rotation, so the organism line is a design analogy, not sourced anatomy. bio_scale_mm and print_scale_mm both describe the thin distal tip blade at fingertip scale; no source in this seed reports any size for it.
