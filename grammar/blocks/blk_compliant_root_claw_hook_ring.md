---
id: blk_compliant_root_claw_hook_ring
name: Compliant-root claw hook ring
organism: 'Unspecified climbing animals (the source abstract names no species or family),
  foreleg claws: six claws on one compliant root'
structure: Six claws radiate from a single compliant root so each claw is free to
  bend at its base, and the claw tips carry sharp hooks.
function: The end effector grasps objects and also attaches itself to rough surfaces,
  adapting passively rather than joint by joint. Hook engagement gives form closure
  on structured or unstructured rough shapes.
mechanism: Root compliance lets every claw find its own angle against the object,
  so the array conforms with no sensing or per-claw actuation. The resulting grasp
  is an under-actuated force system with many solutions, which the authors solve by
  Monte Carlo sampling and score with an in-hull rate that measures how hard the solution
  was to find.
bio_scale_mm:
- 5.0
- 40.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: claw_count
  min: 6
  max: 6
  unit: claws
  note: the source device has six claws; 5-8 is the practical printable range
- name: ring_diameter_mm
  min: 30
  max: 70
  unit: mm
  note: proposed for a cobot gripper palm
- name: claw_length_mm
  min: 8
  max: 20
  unit: mm
  note: proposed
- name: root_hinge_thickness_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: proposed; this is the compliance at the claw root the source relies on
- name: claw_outward_angle_deg
  min: 20
  max: 60
  unit: deg
  note: proposed splay before loading
- name: hook_tip_radius_mm
  min: 0.2
  max: 0.8
  unit: mm
  note: proposed; sharp enough to dig into structured surfaces, below FDM feature
    resolution in TPU
references:
- doi: 10.1088/1748-3190/ac07f7
  arxiv: null
  title: Modeling and analysis of a passively adaptive soft gripper with the bio-inspired
    compliant mechanism
  year: 2021
  resolved: true
tags:
- grasp
- lock
- capture
- reach
- conform
confidence: 0.55
status: verified
restricted: false
notes: 'WEAK CARD, FLAGGED: only the abstract was available (no text_file in the hits),
  it names no taxon and no fabrication process, so nothing goes in fdm_evidence or
  other_print_evidence and both scale ranges are my assumptions for the claw ring,
  not source values. It is included because it is the only gripper-level compliant
  mechanism in the seed and because root-per-claw passive adaptation is not in the
  library; OVERLAP with pad_microspine (hinged microspine array in soft pad, and the
  squirrel-claw hook lock under it) - the new content is the analytical side (form
  closure at each claw root, under-actuated Monte Carlo grasp solution, in-hull rate
  as a grasp-difficulty metric) rather than a new geometry. Also off this class''s
  taxon list (climbing animals, likely vertebrate). Reported quantities other than
  the six claws: none (no force, no adhesion pressure, no friction coefficient in
  the abstract).'
provenance:
  query: Aldrovanda inspired compliant mechanism
  seed: c002
  source: s2
  worker: c002
  batch: 4
---

# Compliant-root claw hook ring

Organism: Unspecified climbing animals (the source abstract names no species or family), foreleg claws: six claws on one compliant root.

Structure. Six claws radiate from a single compliant root so each claw is free to bend at its base, and the claw tips carry sharp hooks.

Function. The end effector grasps objects and also attaches itself to rough surfaces, adapting passively rather than joint by joint. Hook engagement gives form closure on structured or unstructured rough shapes.

Mechanism. Root compliance lets every claw find its own angle against the object, so the array conforms with no sensing or per-claw actuation. The resulting grasp is an under-actuated force system with many solutions, which the authors solve by Monte Carlo sampling and score with an in-hull rate that measures how hard the solution was to find.

Scale: organism 5 to 40 mm; proposed brick 30 to 70 mm.

References:
- Modeling and analysis of a passively adaptive soft gripper with the bio-inspired compliant mechanism (2021), doi:10.1088/1748-3190/ac07f7

Notes. WEAK CARD, FLAGGED: only the abstract was available (no text_file in the hits), it names no taxon and no fabrication process, so nothing goes in fdm_evidence or other_print_evidence and both scale ranges are my assumptions for the claw ring, not source values. It is included because it is the only gripper-level compliant mechanism in the seed and because root-per-claw passive adaptation is not in the library; OVERLAP with pad_microspine (hinged microspine array in soft pad, and the squirrel-claw hook lock under it) - the new content is the analytical side (form closure at each claw root, under-actuated Monte Carlo grasp solution, in-hull rate as a grasp-difficulty metric) rather than a new geometry. Also off this class's taxon list (climbing animals, likely vertebrate). Reported quantities other than the six claws: none (no force, no adhesion pressure, no friction coefficient in the abstract).
