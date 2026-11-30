---
id: blk_tape_spring_ladybird_hindwing_veins
name: Tape-spring ladybird hindwing veins
organism: Coccinella septempunctata (seven-spot ladybird)
structure: The front edge of the hindwing is carried by two thick supporting veins
  (SV1 and SV2) together with the radiomedial loop, and the base by an arc-shaped
  mediocubital loop. Their wall thickness is no greater than the surrounding membrane;
  what makes them heavy-duty is a curved, open-arch cross-section that Saito compares
  to a tape spring.
function: It holds a large soft membrane flat and load-bearing in flight, then lets
  the same margin pack away under closed elytra without any hinge. The beetle gets
  flight stiffness and compact stowage out of one continuous elastic strip.
mechanism: 'Straightness comes from section curvature: bending along the vein''s own
  line is stiff and the stored strain energy snaps it back when the load is released.
  Past a limit moment the open shell yields a pair of opposite flat-fold lines and
  rolls into a smooth constant-curvature cylinder, which is the shape micro-CT shows
  in the folded anterior margin - a cylindrical roll, not a sharp kink. Saito found
  no articulation, thinner zone or inner cavity where crease lines cross these veins,
  so foldability is a property of the cross-section, not of a joint or of graded soft
  material.'
bio_scale_mm:
- 8.0
- 15.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
- host_jaw
parameters:
- name: vein wall thickness relative to membrane
  min: 1
  max: 1
  unit: ratio
  note: 'Saito 2017: the main veins show no thickness difference from the rest of
    the wing; all of the stiffness contrast is sectional'
- name: arch included angle of the printed section
  min: 90
  max: 180
  unit: deg
  note: my proposed sweep, not a source value. 180 deg is a flat strip; a shallower
    arch raises the limit moment and the snap-back force
- name: fold radius of the rolled margin
  min: 3
  max: 15
  unit: mm
  note: Saito reports a constant-curvature cylindrical roll but gives no radius; this
    is a proposed sweep for 1.5-3 mm walls
- name: deployed-to-stowed length ratio
  min: 2
  max: 3.44
  unit: '-'
  note: 3.44 is the folding ratio Wang 2026 reached with a beetle-inspired multi-stage
    wing; the ladybird Z-pack is of the same order
- name: deployment time from fully folded
  min: 0.1
  max: 0.1
  unit: s
  note: 'Saito 2017: take-off deployment completes within 0.1 s, driven by the intrinsic
    elasticity of the veins'
- name: folding time
  min: 2.0
  max: 2.0
  unit: s
  note: 'Saito 2017: folding takes within 2.0 s, about 20x slower than deployment
    because the same elasticity resists being folded'
- name: first corrugation groove position along chord
  min: 0
  max: 1
  unit: fraction of chord
  note: 'Liu 2024: the first groove''s position relative to the chordal cross-section
    moves progressively backward along the wing and changes aerodynamic behaviour;
    numeric positions are in the paper, not the abstract'
- name: elastic deformation under working load
  min: null
  max: 5.7
  unit: '% of span'
  note: 'Wang 2026: maximum elastic deformation about 5.7% of wingspan, which justified
    a quasi-rigid treatment of a stiff folded panel'
references:
- doi: 10.1073/pnas.1620612114
  arxiv: null
  title: Investigation of hindwing folding in ladybird beetles by artificial elytron
    transplantation and microcomputed tomography
  year: 2017
  resolved: true
- doi: 10.1002/jemt.24562
  arxiv: null
  title: A study on the aerodynamic behaviors learned from microscopy imaging of beetle
    corrugated hindwing
  year: 2024
  resolved: true
- doi: 10.1088/1748-3190/ae8593
  arxiv: null
  title: Design, kinematic modeling and aerodynamic performance evaluation of a beetle-inspired
    folding wing with high folding ratio
  year: 2026
  resolved: true
tags:
- stiffen
- conform
- lock
- reach
confidence: 0.75
status: verified
restricted: false
notes: 'Overlap: ''Ladybird resilin wing-fold hinge'' and ''Resilin-biased one-way
  vein hinge'' both make the fold zone from soft graded material; this card is the
  opposite claim (uniform wall, foldability from an open curved section), so it is
  a distinct brick that should cross-reference them. Softer overlaps: ''Printed TPU
  arch-spring contact array'', ''Series bistable arches with negative stiffness'',
  ''Engage-disengage bistable arch lock'' (arch elasticity, but those are bistable
  latches rather than roll-up tape springs), and ''Arthropod arthrodial membrane hinge''.
  The Saito DOI is absent from bricks.json, so this reference is new to the library.
  No print evidence anywhere in the hit set: Saito''s artificial elytra were UV-cured
  resin formed on a silicone impression of a real elytron - a replica of the cover,
  not of the folding frame, and not a print - so both evidence lists are left empty.
  bio_scale_mm is inferred (the paper gives no wing dimensions; adults are roughly
  5-8 mm and the hindwing overhangs the closed elytra). print_scale_mm 40-120 mm is
  a finger-segment-length spine with a 1.5-3 mm wall, thick enough to spring back
  and thin enough to roll at a few-mm radius; no source built one, so the whole span
  is my proposal.'
provenance:
  query: ladybird beetle hindwing folding
  seed: b009
  source: s2
  worker: b009
  batch: 3
---

# Tape-spring ladybird hindwing veins

Organism: Coccinella septempunctata (seven-spot ladybird).

Structure. The front edge of the hindwing is carried by two thick supporting veins (SV1 and SV2) together with the radiomedial loop, and the base by an arc-shaped mediocubital loop. Their wall thickness is no greater than the surrounding membrane; what makes them heavy-duty is a curved, open-arch cross-section that Saito compares to a tape spring.

Function. It holds a large soft membrane flat and load-bearing in flight, then lets the same margin pack away under closed elytra without any hinge. The beetle gets flight stiffness and compact stowage out of one continuous elastic strip.

Mechanism. Straightness comes from section curvature: bending along the vein's own line is stiff and the stored strain energy snaps it back when the load is released. Past a limit moment the open shell yields a pair of opposite flat-fold lines and rolls into a smooth constant-curvature cylinder, which is the shape micro-CT shows in the folded anterior margin - a cylindrical roll, not a sharp kink. Saito found no articulation, thinner zone or inner cavity where crease lines cross these veins, so foldability is a property of the cross-section, not of a joint or of graded soft material.

Scale: organism 8 to 15 mm; proposed brick 40 to 120 mm.

References:
- Investigation of hindwing folding in ladybird beetles by artificial elytron transplantation and microcomputed tomography (2017), doi:10.1073/pnas.1620612114
- A study on the aerodynamic behaviors learned from microscopy imaging of beetle corrugated hindwing (2024), doi:10.1002/jemt.24562
- Design, kinematic modeling and aerodynamic performance evaluation of a beetle-inspired folding wing with high folding ratio (2026), doi:10.1088/1748-3190/ae8593

Notes. Overlap: 'Ladybird resilin wing-fold hinge' and 'Resilin-biased one-way vein hinge' both make the fold zone from soft graded material; this card is the opposite claim (uniform wall, foldability from an open curved section), so it is a distinct brick that should cross-reference them. Softer overlaps: 'Printed TPU arch-spring contact array', 'Series bistable arches with negative stiffness', 'Engage-disengage bistable arch lock' (arch elasticity, but those are bistable latches rather than roll-up tape springs), and 'Arthropod arthrodial membrane hinge'. The Saito DOI is absent from bricks.json, so this reference is new to the library. No print evidence anywhere in the hit set: Saito's artificial elytra were UV-cured resin formed on a silicone impression of a real elytron - a replica of the cover, not of the folding frame, and not a print - so both evidence lists are left empty. bio_scale_mm is inferred (the paper gives no wing dimensions; adults are roughly 5-8 mm and the hindwing overhangs the closed elytra). print_scale_mm 40-120 mm is a finger-segment-length spine with a 1.5-3 mm wall, thick enough to spring back and thin enough to roll at a few-mm radius; no source built one, so the whole span is my proposal.
