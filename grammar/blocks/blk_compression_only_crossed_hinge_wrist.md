---
id: blk_compression_only_crossed_hinge_wrist
name: Compression-only crossed-hinge wrist core
organism: None reported (engineered crossed hinge; two-axis condyloid joint analogue)
structure: A short crossed-hinge core on the wrist axis - 4 mm bore, 9 mm outer diameter,
  23 mm tall - sitting inside a ring of compliant modules, with rigid plates clamped
  to its top and bottom so the tool shaft passes through it.
function: It stops the carried tool from rotating about its own axis when the gripper
  presses off-centre, and turns that off-centre pressing into axial load so every
  module of the surrounding ring shares it. For a cleaning task this keeps a pad,
  brush or scraper aimed while the wrist still yields sideways into the surface.
mechanism: Two perpendicular hinge axes take the tilt while offering no torsional
  path, so the deflected state carries no yaw and unwanted rotation cannot leak from
  a non-uniform press. Load therefore travels down the centre as pure compression
  and only the outer beams bend, which is what keeps a symmetric ring's buckling point
  predictable. Restoring force comes from the ring, not the core, so the core can
  stay nearly friction-free and passive.
bio_scale_mm:
- 9.0
- 23.0
print_scale_mm:
- 9.0
- 25.0
fdm_evidence: []
other_print_evidence:
- central universal joint described only by its dimensions (inner 4 mm, outer 9 mm,
  height 23 mm) and stated to be 'attached' through the wrist centre; its process
  is not given in Jeong et al. 2025, which states printing (TPU-95A and PLA) only
  for the honeycomb and the plates
actuation:
- passive
parameters:
- name: core bore
  min: 4
  max: 4
  unit: mm
  note: shaft or cable clearance through the wrist axis
- name: core outer diameter
  min: 9
  max: 9
  unit: mm
  note: sized to sit inside the ring without carrying its bending load
- name: core height
  min: 23
  max: 23
  unit: mm
  note: with plates the whole wrist is kept short to limit the lever arm and so the
    torque at contact
- name: height to bore ratio
  min: 5.75
  max: 5.75
  unit: '-'
  note: derived from the reported 23 mm height and 4 mm bore; a printed flexure version
    would shorten it
- name: rotational degrees of freedom blocked
  min: 1
  max: 1
  unit: count
  note: yaw about the tool axis; two bending axes remain free
- name: deflection degrees of freedom kept
  min: 2
  max: 2
  unit: count
  note: flexion-extension and adduction-abduction analogue, as in the human wrist
- name: modules driven by the core
  min: 12
  max: 12
  unit: count
  note: the core's job is to keep all twelve ring modules in compression so their
    thresholds stay matched
- name: torsional stiffness of the core
  min: null
  max: null
  unit: null
  note: not reported; the design requirement is simply 'no yaw', so a printed crossed
    flexure should be as soft in torsion as the mount allows
references:
- doi: 10.1109/lra.2025.3605095
  arxiv: '2504.08706'
  title: 'BiFlex: A Passive Bimodal Stiffness Flexible Wrist for Manipulation in Unstructured
    Environments'
  year: 2025
  resolved: true
tags:
- lock
- conform
- wipe
confidence: 0.65
status: verified
restricted: false
notes: 'Split out of the same paper as the buckling-ring card because it answers a
  different brick question: how a compliant mount keeps its tool aimed. The evidence
  is weaker than the ring''s - BiFlex never says how the core was made, so both evidence
  lists stay conservative rather than credit TPU-95A printing to it. Overlaps: blk_cross_axis_flexural_pivot_wrist
  / brick wrist_cross_flexure (the same crossed-hinge geometry, but there it is the
  articulation itself while here it is a load-path cleaner inside somebody else''s
  spring), blk_decoupled_parallel_ball_pivot_wrist and blk_mixed_translational_revolute_flexure_rcc_body
  (decoupling cores), blk_suspended_tubercle_tensegrity_wrist (a restraint that removes
  one rotation). No organism is reported, so bio_scale_mm holds the core''s own reported
  outer diameter and height; print_scale_mm 9-25 mm keeps BiFlex''s printed size,
  scaled up by matching the bore to the tool shaft and keeping the core short to limit
  the lever arm. A one-piece printed version is a crossed flexure hinge in TPU or
  a PETG blade hinge, which is why confidence is 0.65 rather than higher.'
provenance:
  query: wrist compliance
  seed: r145
  source: arxiv
  worker: r145
  batch: 2
---

# Compression-only crossed-hinge wrist core

Organism: None reported (engineered crossed hinge; two-axis condyloid joint analogue).

Structure. A short crossed-hinge core on the wrist axis - 4 mm bore, 9 mm outer diameter, 23 mm tall - sitting inside a ring of compliant modules, with rigid plates clamped to its top and bottom so the tool shaft passes through it.

Function. It stops the carried tool from rotating about its own axis when the gripper presses off-centre, and turns that off-centre pressing into axial load so every module of the surrounding ring shares it. For a cleaning task this keeps a pad, brush or scraper aimed while the wrist still yields sideways into the surface.

Mechanism. Two perpendicular hinge axes take the tilt while offering no torsional path, so the deflected state carries no yaw and unwanted rotation cannot leak from a non-uniform press. Load therefore travels down the centre as pure compression and only the outer beams bend, which is what keeps a symmetric ring's buckling point predictable. Restoring force comes from the ring, not the core, so the core can stay nearly friction-free and passive.

Scale: organism 9 to 23 mm; proposed brick 9 to 25 mm.

Other print evidence (not FDM):
- central universal joint described only by its dimensions (inner 4 mm, outer 9 mm, height 23 mm) and stated to be 'attached' through the wrist centre; its process is not given in Jeong et al. 2025, which states printing (TPU-95A and PLA) only for the honeycomb and the plates

References:
- BiFlex: A Passive Bimodal Stiffness Flexible Wrist for Manipulation in Unstructured Environments (2025), doi:10.1109/lra.2025.3605095

Notes. Split out of the same paper as the buckling-ring card because it answers a different brick question: how a compliant mount keeps its tool aimed. The evidence is weaker than the ring's - BiFlex never says how the core was made, so both evidence lists stay conservative rather than credit TPU-95A printing to it. Overlaps: blk_cross_axis_flexural_pivot_wrist / brick wrist_cross_flexure (the same crossed-hinge geometry, but there it is the articulation itself while here it is a load-path cleaner inside somebody else's spring), blk_decoupled_parallel_ball_pivot_wrist and blk_mixed_translational_revolute_flexure_rcc_body (decoupling cores), blk_suspended_tubercle_tensegrity_wrist (a restraint that removes one rotation). No organism is reported, so bio_scale_mm holds the core's own reported outer diameter and height; print_scale_mm 9-25 mm keeps BiFlex's printed size, scaled up by matching the bore to the tool shaft and keeping the core short to limit the lever arm. A one-piece printed version is a crossed flexure hinge in TPU or a PETG blade hinge, which is why confidence is 0.65 rather than higher.
