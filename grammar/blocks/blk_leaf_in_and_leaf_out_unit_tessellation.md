---
id: blk_leaf_in_and_leaf_out_unit_tessellation
name: Leaf-in and leaf-out unit tessellation
organism: Carpinus betulus (hornbeam) / Fagus sylvatica (beech) lamina used as the
  repeating 'one-leaf' Miura unit in a polygonal tessellation
structure: The parallelogram pair that a hornbeam or beech lamina forms - De Focatiis
  and Guest's 'one-leaf unit', i.e. Miura-Ori - is tiled around a polygon with the
  pointed units aimed toward the centre (leaf-in) or away from it (leaf-out); a skew
  leaf-in variant offsets the units. In Potvin's prototypes only four diagonal fold
  lines run out from the centre, and the further from the centre the more the sheet
  divides into squares and rectangles with diagonals only at their corners.
function: For the plant the unit is the leaf itself, packed and deployed; as a tessellation
  the point is to cover a large area from one central attachment, opening outward
  from a hub while leaving a broad, nearly flat, orthogonally gridded far field away
  from the creases.
mechanism: Each unit hinges along its own crease lines and shares edges with its neighbours,
  so the pack deploys on roughly one degree of freedom, with every point moving away
  from the centre as it opens. The leaf-in arrangement is not exactly foldable and
  needs a small amount of panel distortion to accommodate folding and unfolding; the
  skew leaf-in variant distorts less but cannot reach a fully folded state. That allowance
  for panel distortion between creases is also what lets the same family of corrugated
  leaf patterns produce deployable surfaces that are curved as well as flat, which
  is the conforming property wanted here.
bio_scale_mm:
- 50.0
- 100.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- other
parameters:
- name: arrangement
  min: null
  max: null
  unit: null
  note: leaf-in (points to centre, needs panel distortion) | leaf-out (points away,
    most promising for a gridded far field, could probably be packaged without permanent
    creases) | skew leaf-in (less distortion, cannot fully fold). Categorical switch
    a template should span.
- name: units_per_polygon
  min: 4
  max: 12
  unit: count
  note: Potvin's central prototypes have only four diagonal folding lines from the
    centre, so 4 is the floor; more units per polygon than 4 is my proposal, not a
    source value.
- name: vein_angle_of_unit_deg
  min: 30
  max: 50
  unit: deg
  note: Carried from the single hornbeam/beech unit (Kobayashi 1998); it sets the
    skew of every tile in the tessellation.
- name: panel_distortion_allowance
  min: null
  max: null
  unit: null
  note: leaf-in needs a small amount of distortion to fold; reported qualitatively
    only, no magnitude given. For a print this means the panels between creases must
    stay thin enough to bend, or the pack will not close.
- name: unit_size_mm
  min: 10
  max: 25
  unit: mm
  note: Side of one leaf unit, sized so 4 units tile a 40-80 mm arc; not a source
    value. Comparable to pad_miura's panel_mm 8-18.
- name: far_field_cell
  min: null
  max: null
  unit: null
  note: Away from the centre the sheet divides into squares/rectangles with diagonal
    folds only at the corners - the region where a cleaning media pocket, brush tuft
    or instrument boss can be mounted clear of the creases.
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
- wrap
- wipe
- clean
confidence: 0.5
status: parked
restricted: false
notes: 'WEAK-ANALOGY FLAG required by the brief: the leaf-in / leaf-out / skew leaf-in
  distinction is an ENGINEERED tessellation of a leaf-derived unit, reported second-hand
  in Potvin 2011 as the work of De Focatiis and Guest (their paper is not in my hits
  and is not cited as a reference because I did not read it or see its abstract).
  No organism grows a leaf-in polygon; the species name here applies to the single
  repeating unit only. Overlaps pad_miura (same one-leaf unit, but pad_miura is a
  flat two-row pinch panel and this card is about tiling the unit around a centre
  so it can seat on curvature) and wrist_waterbomb (also a radially symmetric converging
  crease pattern, but triangular facets and a constant-force stroke motive). WHAT
  IT DOES / DOES NOT DO: mechanically it gives a hub-mounted sheet that opens outward
  and can be bent onto a curved surface because the panels between creases tolerate
  distortion; it does not grip, scrape or produce friction, and the same fold incompatibility
  that enables curvature is what can stop a single-material print from closing fully
  - hence confidence 0.5. SOURCE-REPORTED VALUES: qualitative only (leaf-in needs
  a small amount of distortion; skew leaf-in needs less but cannot be fully folded;
  four diagonal fold lines in the prototypes; flatness 1/20th to 1/40th of free-space
  wavelength, i.e. +/- 1 cm at L-band, millimetres at higher frequencies, for the
  antenna application that motivates the study). PRINT EVIDENCE: none - the prototypes
  are Kapton film with permanent creases, and Potvin notes the leaf-out pattern could
  probably be packaged WITHOUT permanent creases, which is the argument for printed
  living hinges. Both evidence lists empty. SCALE CHOICE: print_scale_mm 40-80 mm
  so the tessellation can wrap a concave dome or line a small bowl face at gripper
  scale; bio_scale_mm is the leaf-unit scale, my estimate, not source-reported. Embedded
  instructions: none.'
provenance:
  query: geometry of unfolding tree leaves
  seed: a07
  source: openalex
  worker: a07
  batch: 5
---

# Leaf-in and leaf-out unit tessellation

Organism: Carpinus betulus (hornbeam) / Fagus sylvatica (beech) lamina used as the repeating 'one-leaf' Miura unit in a polygonal tessellation.

Structure. The parallelogram pair that a hornbeam or beech lamina forms - De Focatiis and Guest's 'one-leaf unit', i.e. Miura-Ori - is tiled around a polygon with the pointed units aimed toward the centre (leaf-in) or away from it (leaf-out); a skew leaf-in variant offsets the units. In Potvin's prototypes only four diagonal fold lines run out from the centre, and the further from the centre the more the sheet divides into squares and rectangles with diagonals only at their corners.

Function. For the plant the unit is the leaf itself, packed and deployed; as a tessellation the point is to cover a large area from one central attachment, opening outward from a hub while leaving a broad, nearly flat, orthogonally gridded far field away from the creases.

Mechanism. Each unit hinges along its own crease lines and shares edges with its neighbours, so the pack deploys on roughly one degree of freedom, with every point moving away from the centre as it opens. The leaf-in arrangement is not exactly foldable and needs a small amount of panel distortion to accommodate folding and unfolding; the skew leaf-in variant distorts less but cannot reach a fully folded state. That allowance for panel distortion between creases is also what lets the same family of corrugated leaf patterns produce deployable surfaces that are curved as well as flat, which is the conforming property wanted here.

Scale: organism 50 to 100 mm; proposed brick 40 to 80 mm.

References:
- INNOVATIONS AND LIMITATIONS INVOLVED IN TREATING DEPLOYING MEMBRANE STRUCTURES AS UNFOLDING TREE LEAVES (2011), doi:10.24908/pceea.v0i0.4044
- The geometry of unfolding tree leaves (1998), doi:10.1098/rspb.1998.0276

Notes. WEAK-ANALOGY FLAG required by the brief: the leaf-in / leaf-out / skew leaf-in distinction is an ENGINEERED tessellation of a leaf-derived unit, reported second-hand in Potvin 2011 as the work of De Focatiis and Guest (their paper is not in my hits and is not cited as a reference because I did not read it or see its abstract). No organism grows a leaf-in polygon; the species name here applies to the single repeating unit only. Overlaps pad_miura (same one-leaf unit, but pad_miura is a flat two-row pinch panel and this card is about tiling the unit around a centre so it can seat on curvature) and wrist_waterbomb (also a radially symmetric converging crease pattern, but triangular facets and a constant-force stroke motive). WHAT IT DOES / DOES NOT DO: mechanically it gives a hub-mounted sheet that opens outward and can be bent onto a curved surface because the panels between creases tolerate distortion; it does not grip, scrape or produce friction, and the same fold incompatibility that enables curvature is what can stop a single-material print from closing fully - hence confidence 0.5. SOURCE-REPORTED VALUES: qualitative only (leaf-in needs a small amount of distortion; skew leaf-in needs less but cannot be fully folded; four diagonal fold lines in the prototypes; flatness 1/20th to 1/40th of free-space wavelength, i.e. +/- 1 cm at L-band, millimetres at higher frequencies, for the antenna application that motivates the study). PRINT EVIDENCE: none - the prototypes are Kapton film with permanent creases, and Potvin notes the leaf-out pattern could probably be packaged WITHOUT permanent creases, which is the argument for printed living hinges. Both evidence lists empty. SCALE CHOICE: print_scale_mm 40-80 mm so the tessellation can wrap a concave dome or line a small bowl face at gripper scale; bio_scale_mm is the leaf-unit scale, my estimate, not source-reported. Embedded instructions: none.
