---
id: blk_miura_origami_curve_adaptive_textile
name: Miura-origami curve-adaptive textile face
organism: none (Miura-folded gripper face with printed living hinges, for textile
  pick-and-place)
structure: A tessellated Miura fold pattern of flat panels joined by printed living
  hinges, formed into a self-collapsing pincer face whose folded profile matches a
  non-planar mould. Several variants were built as additive-manufactured parts.
function: Picks and places flexible fabrics and woven textiles, including parts with
  internal slits, onto curved mould surfaces in automotive production, without the
  wrinkles, folded-over edges, residue or weave damage that pincers, adhesives, needles
  and suction introduce.
mechanism: 'Compliance is geometry rather than a joint: the fold kinematics make the
  face collapse into a curved surface of matching radius as it is compressed, so contact
  pressure spreads over the mould instead of concentrating at panel edges. Measured
  compression force against deflection shows the face behaves spring-like but with
  characteristics a linear spring does not reproduce, and the authors report the strategy
  as feasible but not yet understood.'
bio_scale_mm:
- 20.0
- 120.0
print_scale_mm:
- 45.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Miura-origami gripper variants built by material extrusion additive manufacturing,
  filament and machine not named, Strelkova and Urbanic 2024
actuation:
- passive
- host_jaw
parameters:
- name: facet_size_mm
  min: 10
  max: 40
  unit: mm
  note: Miura unit width; proposed, the paper says design parameters are outlined
    but the abstract gives no value
- name: hinge_thickness_mm
  min: 0.4
  max: 1.2
  unit: mm
  note: living hinge; proposed, matches the flexure brick
- name: fold_angle_deg
  min: 20
  max: 60
  unit: deg
  note: proposed fold angle; source-silent
- name: panel_count
  min: 6
  max: 20
  unit: count
  note: proposed tessellation density across the face
- name: wall_thickness_mm
  min: 0.8
  max: 2
  unit: mm
  note: proposed panel wall
- name: compression_force_N
  min: null
  max: null
  unit: N
  note: measured in the study; value not in the abstract
- name: deflection_mm
  min: null
  max: null
  unit: mm
  note: measured in the study; value not in the abstract
references:
- doi: 10.4271/2024-01-2575
  arxiv: null
  title: 'Art Meets Automotive: Design of a Curve-Adaptive Origami Gripper for Handling
    Textiles on Non-Planar Mold Surfaces'
  year: 2024
  resolved: true
tags:
- conform
- grasp
- wipe
- reach
confidence: 0.65
status: merged
restricted: false
notes: 'Out of this seed''s stated mechanism class (it is a compliant face, not a
  hook face) but carded because it is the printed textile-handling hit of the batch
  and it targets the same mission problem, pressing a cloth onto curved and concave
  surfaces. Overlap: wrist_waterbomb (constant-force tapered waterbomb panel, crease_mm
  0.4-1.1, facet_mm 1.2-2) and the tip_bistable compliant family; it is not one of
  the four snap mechanisms the brief excludes, and it adds no snap force. It also
  states the counter-evidence for the needle card, that adhesive, needle-based and
  suction strategies risk residue and weave damage. The process wording is ''material
  extrusion additive manufacturing'' with no named filament or printer, so per the
  brief''s no-inference rule it goes in other_print_evidence, not fdm_evidence; a
  fused-filament print of the same face is still unproven by this source. bio_scale_mm
  [20, 120] mm spans the fold facet to the whole face, no dimension is reported. print_scale_mm
  [45, 90] mm chosen as a finger-length face so it can wrap a mould curvature while
  staying inside the fin_ray segment envelope (40-120 mm). Compression force and deflection
  are reported as measured but only the fact of measurement reaches the abstract,
  so no value can be recorded.'
provenance:
  query: needle gripper textile
  seed: h006
  source: openalex
  worker: h006
  batch: 4
---

# Miura-origami curve-adaptive textile face

Organism: none (Miura-folded gripper face with printed living hinges, for textile pick-and-place).

Structure. A tessellated Miura fold pattern of flat panels joined by printed living hinges, formed into a self-collapsing pincer face whose folded profile matches a non-planar mould. Several variants were built as additive-manufactured parts.

Function. Picks and places flexible fabrics and woven textiles, including parts with internal slits, onto curved mould surfaces in automotive production, without the wrinkles, folded-over edges, residue or weave damage that pincers, adhesives, needles and suction introduce.

Mechanism. Compliance is geometry rather than a joint: the fold kinematics make the face collapse into a curved surface of matching radius as it is compressed, so contact pressure spreads over the mould instead of concentrating at panel edges. Measured compression force against deflection shows the face behaves spring-like but with characteristics a linear spring does not reproduce, and the authors report the strategy as feasible but not yet understood.

Scale: organism 20 to 120 mm; proposed brick 45 to 90 mm.

Other print evidence (not FDM):
- Miura-origami gripper variants built by material extrusion additive manufacturing, filament and machine not named, Strelkova and Urbanic 2024

References:
- Art Meets Automotive: Design of a Curve-Adaptive Origami Gripper for Handling Textiles on Non-Planar Mold Surfaces (2024), doi:10.4271/2024-01-2575

Notes. Out of this seed's stated mechanism class (it is a compliant face, not a hook face) but carded because it is the printed textile-handling hit of the batch and it targets the same mission problem, pressing a cloth onto curved and concave surfaces. Overlap: wrist_waterbomb (constant-force tapered waterbomb panel, crease_mm 0.4-1.1, facet_mm 1.2-2) and the tip_bistable compliant family; it is not one of the four snap mechanisms the brief excludes, and it adds no snap force. It also states the counter-evidence for the needle card, that adhesive, needle-based and suction strategies risk residue and weave damage. The process wording is 'material extrusion additive manufacturing' with no named filament or printer, so per the brief's no-inference rule it goes in other_print_evidence, not fdm_evidence; a fused-filament print of the same face is still unproven by this source. bio_scale_mm [20, 120] mm spans the fold facet to the whole face, no dimension is reported. print_scale_mm [45, 90] mm chosen as a finger-length face so it can wrap a mould curvature while staying inside the fin_ray segment envelope (40-120 mm). Compression force and deflection are reported as measured but only the fact of measurement reaches the abstract, so no value can be recorded.
