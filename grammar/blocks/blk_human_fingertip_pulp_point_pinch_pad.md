---
id: blk_human_fingertip_pulp_point_pinch_pad
name: Human fingertip pulp point-pinch pad
organism: Homo sapiens (human finger pulp)
structure: The distal finger pulp is a closed chamber of soft tissue bound to stiff
  bone under thickened skin, so it flattens and spreads sideways under load instead
  of sliding over the surface. Its contact face is a small round patch that molds
  itself to whatever it is pressed against.
function: It pinches a single point of limp cloth hard enough to lift it and releases
  it almost completely when unloaded, repeatedly and without piercing or creasing
  the fabric. This is the human grasp that picks one corner out of a crumpled pile.
mechanism: Pressing the pad grows its real contact area, so available friction rises
  with normal force - the load-dependent friction that Donaire 2020 copies from human
  fingertips. Because soft tissue sits on a stiff core, the patch conforms locally
  to one wrinkle or one edge of a crumpled sheet, and unloading recovers the rounded
  shape so the fabric can be let go or drawn out of the gripper. Donaire's printed
  version modulates the effect by pushing a small high-friction insert out of the
  tip and hiding it again, keeping the outer shell low-friction so the cloth releases
  cleanly.
bio_scale_mm:
- 8.0
- 15.0
print_scale_mm:
- 10.0
- 22.0
fdm_evidence: []
other_print_evidence:
- Cloth gripper thumb tip with 3D-printed low-friction shell hiding a push-out high-friction
  insert (printing process not stated), Donaire 2020
- Whole versatile cloth gripper prototype built with rapid prototyping tools (process
  not stated), Donaire 2020
actuation:
- host_jaw
- passive
- servo
parameters:
- name: pad contact face diameter
  min: 10
  max: 22
  unit: mm
  note: proposed; no source reports an organism or prototype tip size, so the range
    runs from a finger-pulp patch to a face that clears a folded cloth
- name: compliant skin thickness
  min: 1.5
  max: 4
  unit: mm
  note: proposed soft-skin wall over a rigid core, mirroring pulp over distal phalanx;
    not reported
- name: pinch normal force
  min: 1
  max: 10
  unit: N
  note: proposed; Lee 2026 only states that motor effort is limited to avoid excessive
    normal force on the fabric, no value given
- name: grasped media layer thickness
  min: 0.16
  max: 0.48
  unit: mm
  note: 0.16 mm single-layer silk handkerchief from Dhawan 2024; max is 3 x that,
    the highest layer class they classify
- name: high-friction insert travel
  min: null
  max: null
  unit: null
  note: the insert is pushed out and hidden along one axis v1 (Donaire 2020); stroke
    never quantified
references:
- doi: 10.1109/lra.2020.3015172
  arxiv: null
  title: A Versatile Gripper for Cloth Manipulation
  year: 2020
  resolved: true
- doi: null
  arxiv: '2603.10609'
  title: Learning Bimanual Cloth Manipulation with Vision-based Tactile Sensing via
    Single Robotic Arm
  year: 2026
  resolved: true
- doi: 10.1109/case49439.2021.9551603
  arxiv: null
  title: Suction Point Selection Algorithm Based on Point Cloud for Plastic Waste
    Sorting
  year: 2021
  resolved: true
tags:
- grasp
- conform
- capture
- wipe
confidence: 0.7
status: verified
restricted: false
notes: 'Overlaps existing pad_plain (plain tip face) and pad_pocket (sensor-carrying
  tip face) in experiments/scout/batch-01/bricks.json; the new content is the load-dependent
  friction requirement plus the hide-the-high-friction-insert trick, neither of which
  pad_plain addresses. bio_scale_mm is general adult finger-pulp scale and is NOT
  reported by any source in this seed; print_scale_mm is a fingertip pad that bolts
  to a cobot finger, from a 10 mm pulp-like patch to a 22 mm face that still spans
  a folded cloth. Um 2021 is cited because it states why a point-grasp pad is needed
  at all - suction grippers struggle with randomly crumpled objects - not because
  it is biological. No FDM evidence exists here: the pad is trivially printable in
  TPU on its face, but no source validated a filament print, which caps confidence
  at 0.7. The anatomy wording (tissue chamber on bone) is my own description of what
  Donaire 2020 only calls human fingertip properties; the paper does not describe
  the anatomy.'
provenance:
  query: crumpled cloth grasp point gripper
  seed: s183
  source: s2
  worker: s183
  batch: 1
---

# Human fingertip pulp point-pinch pad

Organism: Homo sapiens (human finger pulp).

Structure. The distal finger pulp is a closed chamber of soft tissue bound to stiff bone under thickened skin, so it flattens and spreads sideways under load instead of sliding over the surface. Its contact face is a small round patch that molds itself to whatever it is pressed against.

Function. It pinches a single point of limp cloth hard enough to lift it and releases it almost completely when unloaded, repeatedly and without piercing or creasing the fabric. This is the human grasp that picks one corner out of a crumpled pile.

Mechanism. Pressing the pad grows its real contact area, so available friction rises with normal force - the load-dependent friction that Donaire 2020 copies from human fingertips. Because soft tissue sits on a stiff core, the patch conforms locally to one wrinkle or one edge of a crumpled sheet, and unloading recovers the rounded shape so the fabric can be let go or drawn out of the gripper. Donaire's printed version modulates the effect by pushing a small high-friction insert out of the tip and hiding it again, keeping the outer shell low-friction so the cloth releases cleanly.

Scale: organism 8 to 15 mm; proposed brick 10 to 22 mm.

Other print evidence (not FDM):
- Cloth gripper thumb tip with 3D-printed low-friction shell hiding a push-out high-friction insert (printing process not stated), Donaire 2020
- Whole versatile cloth gripper prototype built with rapid prototyping tools (process not stated), Donaire 2020

References:
- A Versatile Gripper for Cloth Manipulation (2020), doi:10.1109/lra.2020.3015172
- Learning Bimanual Cloth Manipulation with Vision-based Tactile Sensing via Single Robotic Arm (2026), arXiv:2603.10609
- Suction Point Selection Algorithm Based on Point Cloud for Plastic Waste Sorting (2021), doi:10.1109/case49439.2021.9551603

Notes. Overlaps existing pad_plain (plain tip face) and pad_pocket (sensor-carrying tip face) in experiments/scout/batch-01/bricks.json; the new content is the load-dependent friction requirement plus the hide-the-high-friction-insert trick, neither of which pad_plain addresses. bio_scale_mm is general adult finger-pulp scale and is NOT reported by any source in this seed; print_scale_mm is a fingertip pad that bolts to a cobot finger, from a 10 mm pulp-like patch to a 22 mm face that still spans a folded cloth. Um 2021 is cited because it states why a point-grasp pad is needed at all - suction grippers struggle with randomly crumpled objects - not because it is biological. No FDM evidence exists here: the pad is trivially printable in TPU on its face, but no source validated a filament print, which caps confidence at 0.7. The anatomy wording (tissue chamber on bone) is my own description of what Donaire 2020 only calls human fingertip properties; the paper does not describe the anatomy.
