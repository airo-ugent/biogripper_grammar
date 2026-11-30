---
id: blk_pre_stressed_hair_clip_snap_strip
name: Pre-stressed hair-clip snap strip
organism: none (the source's model is the snap of a hair clip; it names no organism)
structure: 'A thin-wall strip array assembled from a flat (2D) printed pattern into
  a 3D in-plane prestressed actuator: beams held in lateral-torsional buckling plus
  pre-buckled dome-like thin-wall sections, so the part is manufactured flat and lives
  pre-stressed.'
function: It gives an abrupt, repeatable in-plane-to-out-of-plane snap that the authors
  use to boost an underwater fish robot's swimming and that they say also inspires
  a finger-like soft gripper.
mechanism: 'Two instabilities are combined: the lateral-torsional buckling of a beam
  and the snap-through of a pre-buckled dome-like thin wall, so the pre-stress is
  built into the geometry rather than applied by an external load. The resulting post-buckling
  energy landscape is bistable, and the analysis shows how the 2D-to-3D assembly of
  the in-plane prestressed actuator reaches that landscape. Added to a soft body,
  the element stores and then releases energy on demand instead of deforming progressively.'
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 30.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: strip span
  min: 30
  max: 120
  unit: mm
  note: proposed; no dimension in the abstract
- name: strip width
  min: 5
  max: 25
  unit: mm
  note: proposed; sets the torsional side of the lateral-torsional mode
- name: wall thickness
  min: 0.8
  max: 3
  unit: mm
  note: proposed; thin-wall buckling is the mechanism, so this is the primary stiffness
    knob
- name: pre-buckle rise (dome height)
  min: 2
  max: 20
  unit: mm
  note: proposed; the pre-buckled dome-like section's rise sets the snap barrier
- name: end shortening (imposed pre-stress)
  min: 1
  max: 10
  unit: mm
  note: proposed; the 2D-to-3D assembly distance that puts the strip into pre-buckling
- name: parallel strip count
  min: 1
  max: 4
  unit: count
  note: proposed; strips in parallel scale the snap force without changing the trigger
    travel
references:
- doi: null
  arxiv: '2206.14867'
  title: Pre-stressed Bi-stable Hair Clip Mechanism for Faster Swimming Robots
  year: 2022
  resolved: true
tags:
- grasp
- lock
- stiffen
- wrap
confidence: 0.6
status: verified
restricted: false
notes: 'Abstract-only card, and the abstract gives no dimensions, no forces and no
  fabrication route, so both evidence lists are empty and every parameter is marked
  proposed. The reason to keep it: it is the one hit here whose element is printed
  flat and made bistable by assembly-induced pre-stress, which is exactly the PETG
  bistable strip the brief''s gap 5 and seeds t018-t020 are hunting (2D-3D assembly
  means the pre-stress comes from the print layout, not from a mould). That also makes
  it a candidate for a printable finger that snaps into a curl when the host jaw closes.
  Overlap: shares its energy landscape with blk_bistable_snap_through_wrist_orientation
  (a worn engineered bistable wrist latch) and blk_bistable_snap_through_dome_foot;
  it adds the pre-stress-from-flat-print construction route and the lateral-torsional
  buckling mode, which the existing arch and dome bricks do not use. The gripper claim
  is the authors'' own word ''inspire'', not a built gripper, so do not read it as
  a demonstrated grasp. bio_scale_mm [0,0] flags ''no size in source''.'
provenance:
  query: snap-through gripper
  seed: t005
  source: arxiv
  worker: t005
  batch: 2
---

# Pre-stressed hair-clip snap strip

Organism: none (the source's model is the snap of a hair clip; it names no organism).

Structure. A thin-wall strip array assembled from a flat (2D) printed pattern into a 3D in-plane prestressed actuator: beams held in lateral-torsional buckling plus pre-buckled dome-like thin-wall sections, so the part is manufactured flat and lives pre-stressed.

Function. It gives an abrupt, repeatable in-plane-to-out-of-plane snap that the authors use to boost an underwater fish robot's swimming and that they say also inspires a finger-like soft gripper.

Mechanism. Two instabilities are combined: the lateral-torsional buckling of a beam and the snap-through of a pre-buckled dome-like thin wall, so the pre-stress is built into the geometry rather than applied by an external load. The resulting post-buckling energy landscape is bistable, and the analysis shows how the 2D-to-3D assembly of the in-plane prestressed actuator reaches that landscape. Added to a soft body, the element stores and then releases energy on demand instead of deforming progressively.

Scale: organism 0 to 0 mm; proposed brick 30 to 100 mm.

References:
- Pre-stressed Bi-stable Hair Clip Mechanism for Faster Swimming Robots (2022), arXiv:2206.14867

Notes. Abstract-only card, and the abstract gives no dimensions, no forces and no fabrication route, so both evidence lists are empty and every parameter is marked proposed. The reason to keep it: it is the one hit here whose element is printed flat and made bistable by assembly-induced pre-stress, which is exactly the PETG bistable strip the brief's gap 5 and seeds t018-t020 are hunting (2D-3D assembly means the pre-stress comes from the print layout, not from a mould). That also makes it a candidate for a printable finger that snaps into a curl when the host jaw closes. Overlap: shares its energy landscape with blk_bistable_snap_through_wrist_orientation (a worn engineered bistable wrist latch) and blk_bistable_snap_through_dome_foot; it adds the pre-stress-from-flat-print construction route and the lateral-torsional buckling mode, which the existing arch and dome bricks do not use. The gripper claim is the authors' own word 'inspire', not a built gripper, so do not read it as a demonstrated grasp. bio_scale_mm [0,0] flags 'no size in source'.
