---
id: blk_push_triggered_bistable_helical_coiling
name: Push-triggered bistable helical coiling strip
organism: none (engineered), bistable origami gripper strip for branches
structure: A light origami strip that is stable both unfurled and coiled into a helix
  around a branch.
function: Carried unfurled by a drone, it attaches a sensor to thin branches of the
  outer canopy and can be retrieved.
mechanism: Pushing the unfurled strip against a branch triggers the transition to
  the second stable state, in which it coils helically around the branch. The coil
  holds by wrapping, without spines or adhesives, and tolerates inclined branches.
bio_scale_mm:
- 8.0
- 38.0
print_scale_mm:
- 10.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: gripped_diameter_mm
  min: 8
  max: 38
  unit: mm
  note: branch diameters gripped, Geckeler 2022
- name: holding_load_g
  min: null
  max: 280
  unit: g
  note: held up to 280 g
- name: gripper_mass_g
  min: null
  max: 5
  unit: g
  note: below 5 g
- name: branch_inclination_deg
  min: 0
  max: 30
  unit: deg
  note: inclined branches up to 30 deg
- name: activation_force_n
  min: null
  max: null
  unit: N
  note: characterised in the source, value not in the abstract
references:
- doi: 10.1002/aisy.202200087
  arxiv: null
  title: Bistable Helical Origami Gripper for Sensor Placement on Branches
  year: 2022
  resolved: true
tags:
- wrap
- lock
- grasp
- reach
confidence: 0.3
status: parked
restricted: false
notes: 'Written by Opus for escalated seed j023 (the Qwen worker failed the schema
  twice: cards without `restricted`), from the cached hits only (hits/j023.json abstracts;
  full texts 01, 02 and 05). No embedded instructions found in the hits or texts.
  No biological model named in the abstract, so organism is none; a reader may see
  plant tendril coiling, but that is my gloss. Made by origami (folded sheet), not
  printed. bio_scale_mm here is the device''s gripped diameter range. Relevance to
  cleaning: a push-triggered wrap that could hold a cylindrical tool handle or a rolled
  cloth; a printed PETG version needs a bistable crease pattern that FDM hinges may
  not reproduce. No existing brick coils helically; log_spiral curls in a plane.'
provenance:
  query: bistable gripper 3D printed snap-through
  seed: j023
  source: openalex
  worker: opus-escalation
  agent: opus-escalation
  batch: 3
---

# Push-triggered bistable helical coiling strip

Organism: none (engineered), bistable origami gripper strip for branches.

Structure. A light origami strip that is stable both unfurled and coiled into a helix around a branch.

Function. Carried unfurled by a drone, it attaches a sensor to thin branches of the outer canopy and can be retrieved.

Mechanism. Pushing the unfurled strip against a branch triggers the transition to the second stable state, in which it coils helically around the branch. The coil holds by wrapping, without spines or adhesives, and tolerates inclined branches.

Scale: organism 8 to 38 mm; proposed brick 10 to 40 mm.

References:
- Bistable Helical Origami Gripper for Sensor Placement on Branches (2022), doi:10.1002/aisy.202200087

Notes. Written by Opus for escalated seed j023 (the Qwen worker failed the schema twice: cards without `restricted`), from the cached hits only (hits/j023.json abstracts; full texts 01, 02 and 05). No embedded instructions found in the hits or texts. No biological model named in the abstract, so organism is none; a reader may see plant tendril coiling, but that is my gloss. Made by origami (folded sheet), not printed. bio_scale_mm here is the device's gripped diameter range. Relevance to cleaning: a push-triggered wrap that could hold a cylindrical tool handle or a rolled cloth; a printed PETG version needs a bistable crease pattern that FDM hinges may not reproduce. No existing brick coils helically; log_spiral curls in a plane.
