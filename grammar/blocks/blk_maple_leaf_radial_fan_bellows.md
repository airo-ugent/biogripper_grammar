---
id: blk_maple_leaf_radial_fan_bellows
name: Maple leaf radial fan bellows
organism: Acer (maple), leaf lamina - primary folds radiating from the leaf base with
  V-shaped cuts at the margin
structure: Instead of parallel folds, the primary folds all radiate from a single
  point at the base of the lamina, so the leaf is a fan of sector-shaped panels that
  opens like a hand bellows. Deep V-cuts at the margin separate the sectors in a lobed
  maple leaf; in the near-circular version the cuts are shallow and the edge is smooth.
function: It lets the lamina deploy outward from its one attachment point at the petiole,
  both halves opening at the same time, so a large area emerges through a narrow base.
  The near-circular fan shape gives more usable area for the same frame than the deeply
  cut lobed form.
mechanism: Because every fold line passes through the common apex, a single opening
  degree of freedom at the base fans the whole surface out; the sectors hinge along
  the radial lines and the pack thickens and thins like bellows. Most of the energy
  needed to unfold it is required at the beginning of the stroke when the pack is
  tightest, and in the last stage only a small amount, less than 10 per cent of the
  maximum, is needed. Smaller margin V-cuts and a less sharp edge (the near-circular
  fan rather than the deeply cut maple) need less energy for full unfolding.
bio_scale_mm:
- 50.0
- 150.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- other
parameters:
- name: margin_cut_depth_ratio
  min: 0
  max: 0.4
  unit: ratio of fan radius
  note: 'Depth of the marginal V-cuts relative to fan radius: 0 is a smooth near-circular
    fan, deep maple lobes at the high end. No value in the sources; the qualitative
    finding is that deeper cuts cost more energy to unfold fully (Potvin 2011, on
    the maple folding study).'
- name: radial_fold_count
  min: 7
  max: 16
  unit: count
  note: Number of folds converging on the basal apex. Not reported; proposed sweep.
    More folds concentrate stress at the apex.
- name: final_stage_energy_pct
  min: 0
  max: 10
  unit: per cent of peak unfolding energy
  note: 'Source-reported: in the last stage of unfolding only less than 10 per cent
    of the maximum energy is required, so the torque needed falls steeply over the
    stroke.'
- name: apex_relief_mm
  min: 1
  max: 5
  unit: mm
  note: Diameter of a reinforced or relieved disc at the convergence point. Not in
    the sources; sized from the reported failure mode (cracks starting at the apex
    of the Kapton model) plus one or two extrusion widths.
- name: fan_outer_radius_mm
  min: 15
  max: 30
  unit: mm
  note: Sets the deployed contact diameter of a 30-60 mm brick. Not in the sources;
    derived from the proposed print scale.
- name: sector_wrap_angle_deg
  min: 90
  max: 360
  unit: deg
  note: Total angle the fan covers when open; the near-circular concept approaches
    360 deg and opens symmetrically from the base. Categorical band, not a source
    value.
references:
- doi: 10.24908/pceea.v0i0.4044
  arxiv: null
  title: INNOVATIONS AND LIMITATIONS INVOLVED IN TREATING DEPLOYING MEMBRANE STRUCTURES
    AS UNFOLDING TREE LEAVES
  year: 2011
  resolved: true
- doi: 10.1098/rspb.1998.0276
  arxiv: null
  title: The geometry of unfolding tree leaves
  year: 1998
  resolved: true
tags:
- conform
- reach
- wipe
- wrap
confidence: 0.55
status: parked
restricted: false
notes: 'OVERLAP: overlaps pad_miura - Vincent''s statement, quoted by Potvin, is that
  this radial arrangement is a class of Miura-Ori whose primary folds are radially
  arranged rather than parallel, so it is the same brick family with the folds fanned
  out; it is also the closest thing in this seed to wrist_waterbomb, which likewise
  converges its creases around an axis, though waterbomb facets are triangular. WHAT
  IT DOES / DOES NOT DO: mechanically it converts one base rotation or pull into a
  wide two-sided opening and gives a soft, front-loaded resistance over the stroke;
  it does not conform locally to a small concave pocket, and its energy profile is
  a falling torque rather than the flat plateau wanted for the constant-force class,
  so I report that link as a weak analogy only. SOURCE-REPORTED VALUES: less than
  10 per cent of the maximum unfolding energy needed in the last stage; most of the
  energy needed at the start of unfolding; shallower margin V-cuts need less energy
  for full unfolding. Nothing is given in mm or degrees for the maple leaf itself.
  PRINT EVIDENCE: none; Potvin''s radial Miura-Ori model is Kapton film, and the fold
  lines in that small model created a stress concentration at the central point with
  cracks propagating from it, which he says needs a stress-relief strategy or reinforcement
  - the reason confidence is capped at 0.55 and why apex_relief_mm is in the parameter
  list. Both evidence lists are empty because no source printed a version. SCALE CHOICE:
  print_scale_mm 30-60 mm outer span so the fan can sit on a fingertip-to-first-joint
  segment and the apex boss stays printable at 12-15 mm; bio_scale_mm 50-150 mm is
  my estimate for a maple lamina, not a source value. Embedded instructions: none.'
provenance:
  query: geometry of unfolding tree leaves
  seed: a07
  source: openalex
  worker: a07
  batch: 5
---

# Maple leaf radial fan bellows

Organism: Acer (maple), leaf lamina - primary folds radiating from the leaf base with V-shaped cuts at the margin.

Structure. Instead of parallel folds, the primary folds all radiate from a single point at the base of the lamina, so the leaf is a fan of sector-shaped panels that opens like a hand bellows. Deep V-cuts at the margin separate the sectors in a lobed maple leaf; in the near-circular version the cuts are shallow and the edge is smooth.

Function. It lets the lamina deploy outward from its one attachment point at the petiole, both halves opening at the same time, so a large area emerges through a narrow base. The near-circular fan shape gives more usable area for the same frame than the deeply cut lobed form.

Mechanism. Because every fold line passes through the common apex, a single opening degree of freedom at the base fans the whole surface out; the sectors hinge along the radial lines and the pack thickens and thins like bellows. Most of the energy needed to unfold it is required at the beginning of the stroke when the pack is tightest, and in the last stage only a small amount, less than 10 per cent of the maximum, is needed. Smaller margin V-cuts and a less sharp edge (the near-circular fan rather than the deeply cut maple) need less energy for full unfolding.

Scale: organism 50 to 150 mm; proposed brick 30 to 60 mm.

References:
- INNOVATIONS AND LIMITATIONS INVOLVED IN TREATING DEPLOYING MEMBRANE STRUCTURES AS UNFOLDING TREE LEAVES (2011), doi:10.24908/pceea.v0i0.4044
- The geometry of unfolding tree leaves (1998), doi:10.1098/rspb.1998.0276

Notes. OVERLAP: overlaps pad_miura - Vincent's statement, quoted by Potvin, is that this radial arrangement is a class of Miura-Ori whose primary folds are radially arranged rather than parallel, so it is the same brick family with the folds fanned out; it is also the closest thing in this seed to wrist_waterbomb, which likewise converges its creases around an axis, though waterbomb facets are triangular. WHAT IT DOES / DOES NOT DO: mechanically it converts one base rotation or pull into a wide two-sided opening and gives a soft, front-loaded resistance over the stroke; it does not conform locally to a small concave pocket, and its energy profile is a falling torque rather than the flat plateau wanted for the constant-force class, so I report that link as a weak analogy only. SOURCE-REPORTED VALUES: less than 10 per cent of the maximum unfolding energy needed in the last stage; most of the energy needed at the start of unfolding; shallower margin V-cuts need less energy for full unfolding. Nothing is given in mm or degrees for the maple leaf itself. PRINT EVIDENCE: none; Potvin's radial Miura-Ori model is Kapton film, and the fold lines in that small model created a stress concentration at the central point with cracks propagating from it, which he says needs a stress-relief strategy or reinforcement - the reason confidence is capped at 0.55 and why apex_relief_mm is in the parameter list. Both evidence lists are empty because no source printed a version. SCALE CHOICE: print_scale_mm 30-60 mm outer span so the fan can sit on a fingertip-to-first-joint segment and the apex boss stays printable at 12-15 mm; bio_scale_mm 50-150 mm is my estimate for a maple lamina, not a source value. Embedded instructions: none.
