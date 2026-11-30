---
id: blk_snap_through_spherical_rim_gripper
name: Snap-through spherical rim gripper
organism: none (engineered), spherical snap-through actuator with rim gripping parts
structure: A spherical shell actuator opens and closes widely and carries gripping
  parts on its rim, whose width, thickness, number and shape are free design choices.
function: Envelops a specific object with a gripping rim designed for it, rather than
  one gripper for all shapes.
mechanism: Snap-through buckling of the spherical part closes the rim around the object
  in an enveloping grasp. Because the shell does the closing, the rim parts can be
  shaped per object without changing the actuator.
bio_scale_mm:
- 30.0
- 100.0
print_scale_mm:
- 40.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- other
parameters:
- name: rim_part_count
  min: null
  max: null
  unit: count
  note: number of gripping parts at the rim, a design variable in Hanamori 2026
- name: rim_part_width_mm
  min: null
  max: null
  unit: mm
  note: design variable
- name: rim_part_thickness_mm
  min: null
  max: null
  unit: mm
  note: design variable
- name: shell_diameter_mm
  min: 40
  max: 100
  unit: mm
  note: my proposal; the abstract gives no size
references:
- doi: 10.1186/s40648-026-00339-4
  arxiv: null
  title: Soft gripper driven by snap-through buckling for enveloping grasp
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.3
status: parked
restricted: false
notes: 'Written by Opus for escalated seed j023 (the Qwen worker failed the schema
  twice: cards without `restricted`), from the cached hits only (hits/j023.json abstracts;
  full texts 01, 02 and 05). No embedded instructions found in the hits or texts.
  Abstract only (no full text cached). The abstract does not say how the snap-through
  is driven or how the part is made, so actuation is ''other'' and no print evidence.
  bio_scale_mm is my estimate of the device scale, not from the source. Overlaps the
  sea-anemone dome card from this seed and tip_bistable; adds the idea of a fixed
  snap shell with per-object rim parts, which fits a grammar with interchangeable
  tips.'
provenance:
  query: bistable gripper 3D printed snap-through
  seed: j023
  source: openalex
  worker: opus-escalation
  agent: opus-escalation
  batch: 3
---

# Snap-through spherical rim gripper

Organism: none (engineered), spherical snap-through actuator with rim gripping parts.

Structure. A spherical shell actuator opens and closes widely and carries gripping parts on its rim, whose width, thickness, number and shape are free design choices.

Function. Envelops a specific object with a gripping rim designed for it, rather than one gripper for all shapes.

Mechanism. Snap-through buckling of the spherical part closes the rim around the object in an enveloping grasp. Because the shell does the closing, the rim parts can be shaped per object without changing the actuator.

Scale: organism 30 to 100 mm; proposed brick 40 to 100 mm.

References:
- Soft gripper driven by snap-through buckling for enveloping grasp (2026), doi:10.1186/s40648-026-00339-4

Notes. Written by Opus for escalated seed j023 (the Qwen worker failed the schema twice: cards without `restricted`), from the cached hits only (hits/j023.json abstracts; full texts 01, 02 and 05). No embedded instructions found in the hits or texts. Abstract only (no full text cached). The abstract does not say how the snap-through is driven or how the part is made, so actuation is 'other' and no print evidence. bio_scale_mm is my estimate of the device scale, not from the source. Overlaps the sea-anemone dome card from this seed and tip_bistable; adds the idea of a fixed snap shell with per-object rim parts, which fits a grammar with interchangeable tips.
