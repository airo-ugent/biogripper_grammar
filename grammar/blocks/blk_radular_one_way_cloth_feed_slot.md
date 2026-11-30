---
id: blk_radular_one_way_cloth_feed_slot
name: Radular one-way cloth feed slot
organism: Gastropoda (snail, slug and limpet radula ribbon on the odontophore)
structure: A thin chitinous ribbon bearing rows of recurved backward-facing denticles
  is protracted over a hard cartilaginous plate and retracted underneath it, so the
  ribbon wraps the plate edge and the denticles engage material against that plate.
  The printed analogue is a jaw pad carrying a narrow slot over a stiff internal spine,
  with rake teeth on the incoming side of the slot and a smooth face on the exit side.
function: The animal rasps a layer off a substrate and conveys food and thin sheets
  one way into the gut while holding its anchor. In the gripper it holds a cloth or
  webbing edge and lets the media be fed through the jaws in one direction without
  backing out, which is exactly how a single arm drags fabric through a fixed grip
  to unfold it.
mechanism: 'Each denticle is a compliant hook that lies flat when the sheet moves
  with the rake and stands up to catch against the reverse motion, so the slot is
  a friction ratchet with a built-in transport direction. The stiff spine behind the
  slot gives a reaction surface for the pinch and keeps only one layer between pad
  and target. Two robot systems drive the same behaviour with force rather than teeth:
  one pulls cloth through a stationary gripper under tactile edge control, the other
  modulates normal force per finger to make fabric slip in a controlled way while
  reading the edge.'
bio_scale_mm:
- 1.0
- 10.0
print_scale_mm:
- 25.0
- 55.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
parameters:
- name: denticle rake angle
  min: 25
  max: 45
  unit: deg
  note: from the surface; printable in TPU without supports in this band
- name: denticle height
  min: 0.8
  max: 2.5
  unit: mm
  note: design range; must bite a single microfibre layer without tearing it
- name: row pitch
  min: 1.5
  max: 4
  unit: mm
  note: design range
- name: slot width
  min: 0.4
  max: 2
  unit: mm
  note: wide enough for one cloth layer, narrow enough that a stack of two cannot
    pass freely
- name: slot lip radius
  min: 0.3
  max: 1
  unit: mm
  note: small radius helps the lip enter a cloth edge, like the slanted fingertip
    wedge
- name: pad thickness behind the slot
  min: 2
  max: 5
  unit: mm
  note: stiff spine giving the reaction surface
- name: denticles per row
  min: 3
  max: 9
  unit: count
  note: design range across a 25-40 mm pad
- name: feed travel per stroke
  min: 2
  max: 10
  unit: mm
  note: the arm or a belt-driven carriage pulls the cloth; the source uses a stepper
    per finger on a timing belt
references:
- doi: null
  arxiv: '2603.10609'
  title: Learning Bimanual Cloth Manipulation with Vision-based Tactile Sensing via
    Single Robotic Arm
  year: 2026
  resolved: true
- doi: null
  arxiv: '2212.05108'
  title: Visuotactile Affordances for Cloth Manipulation with Local Control
  year: 2022
  resolved: true
- doi: null
  arxiv: '2409.09849'
  title: Dynamic Layer Detection of Thin Materials using DenseTact Optical Tactile
    Sensors
  year: 2024
  resolved: true
tags:
- brush
- wipe
- capture
- grasp
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: strongest with pad_bristle (insect grooming setae and combs, a template
  with no source card) and secondarily pad_scales (snake ventral scales, same anisotropic-friction
  logic at a coarser scale); this card reads the radula as a media conveyor rather
  than as a rasp, so it may be better merged into pad_bristle than promoted alone.
  Seeds s067 to s069 and s074 target radula biology directly and should supply the
  anatomical references and any measured denticle geometry; the radula description
  here is general malacology, not in this seed''s hits, and no source in this seed
  printed one. Promotion risk: criterion 1 rests on a plain mechanical argument (0.8-2.5
  mm backward-inclined TPU hooks at 25-45 deg print without support), not on a built
  reference.'
provenance:
  query: cloth edge tactile
  seed: s184
  source: arxiv
  worker: s184
  batch: 1
---

# Radular one-way cloth feed slot

Organism: Gastropoda (snail, slug and limpet radula ribbon on the odontophore).

Structure. A thin chitinous ribbon bearing rows of recurved backward-facing denticles is protracted over a hard cartilaginous plate and retracted underneath it, so the ribbon wraps the plate edge and the denticles engage material against that plate. The printed analogue is a jaw pad carrying a narrow slot over a stiff internal spine, with rake teeth on the incoming side of the slot and a smooth face on the exit side.

Function. The animal rasps a layer off a substrate and conveys food and thin sheets one way into the gut while holding its anchor. In the gripper it holds a cloth or webbing edge and lets the media be fed through the jaws in one direction without backing out, which is exactly how a single arm drags fabric through a fixed grip to unfold it.

Mechanism. Each denticle is a compliant hook that lies flat when the sheet moves with the rake and stands up to catch against the reverse motion, so the slot is a friction ratchet with a built-in transport direction. The stiff spine behind the slot gives a reaction surface for the pinch and keeps only one layer between pad and target. Two robot systems drive the same behaviour with force rather than teeth: one pulls cloth through a stationary gripper under tactile edge control, the other modulates normal force per finger to make fabric slip in a controlled way while reading the edge.

Scale: organism 1 to 10 mm; proposed brick 25 to 55 mm.

References:
- Learning Bimanual Cloth Manipulation with Vision-based Tactile Sensing via Single Robotic Arm (2026), arXiv:2603.10609
- Visuotactile Affordances for Cloth Manipulation with Local Control (2022), arXiv:2212.05108
- Dynamic Layer Detection of Thin Materials using DenseTact Optical Tactile Sensors (2024), arXiv:2409.09849

Notes. Overlap: strongest with pad_bristle (insect grooming setae and combs, a template with no source card) and secondarily pad_scales (snake ventral scales, same anisotropic-friction logic at a coarser scale); this card reads the radula as a media conveyor rather than as a rasp, so it may be better merged into pad_bristle than promoted alone. Seeds s067 to s069 and s074 target radula biology directly and should supply the anatomical references and any measured denticle geometry; the radula description here is general malacology, not in this seed's hits, and no source in this seed printed one. Promotion risk: criterion 1 rests on a plain mechanical argument (0.8-2.5 mm backward-inclined TPU hooks at 25-45 deg print without support), not on a built reference.
