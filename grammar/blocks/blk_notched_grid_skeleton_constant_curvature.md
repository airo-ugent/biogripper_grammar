---
id: blk_notched_grid_skeleton_constant_curvature
name: Notched grid-skeleton constant-curvature segment
organism: None named by the source (Weng et al. 2026 is a three-segment continuum
  robot); nearest biological model is a vertebrate intervertebral joint chain and
  an ophiuroid ossicle chain - this scout's analogy, not a claim of the paper
structure: A bending segment made as a cage of repeating grid cells with a row of
  notches cut along one face, so the notched side opens into a smooth arc while the
  cage carries the axial load. The robot stacks three such segments in series, each
  with its own tendon, and the abstract states that the grid skeleton and the notch
  parameters were optimised against a segmented constant-curvature model.
function: 'Turns one tendon pull into a repeatable, predictable arc, so the finger
  can thread a J, U or S path through a confined space and then hold that shape while
  pressing on a surface. Motion consistency is the design target: the authors report
  flexible-mode end-effector trajectory error below 0.9 mm with near-constant joint
  curvature.'
mechanism: Bending localises at the notches, and when notch spacing and remaining
  ligament thickness are tuned so that neighbouring notches rotate together, the many
  small hinges average out into one arc of nearly constant curvature instead of two
  sharp kinks. The grid cage takes the axial and hoop tension that the notches cannot,
  which is why the segment stays thin and compliant yet keeps a set curvature. Curvature
  is thereby programmed as geometry, which frees a separate stiffener (the annular
  collar card) to switch stiffness without changing shape.
bio_scale_mm:
- 30.0
- 90.0
print_scale_mm:
- 60.0
- 140.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: notch pitch
  min: 3.0
  max: 10.0
  unit: mm
  note: A named design variable in the source ('notch parameters'), but the abstract
    gives no numeric band; proposed range for a 0.4 mm nozzle. Spacing is what decides
    whether the row reads as one distributed flexure or as discrete hinges (compare
    blk_densely_spaced_multi_notch_flexure_hinge).
- name: notch remaining ligament thickness
  min: 0.8
  max: 2.5
  unit: mm
  note: Proposed. With PETG at 3-4 perimeters this is the main handle on hinge rotational
    stiffness; at least two perimeter paths must survive the notch root or the segment
    tears instead of bending.
- name: notch depth over segment radial thickness
  min: 40.0
  max: 70.0
  unit: '%'
  note: Proposed; the abstract gives no ratio. Shallow notches keep the cage load
    path, deep notches sharpen the hinge and break the constant-curvature assumption.
- name: grid cell size
  min: 4.0
  max: 12.0
  unit: mm
  note: Proposed for a printed cage; the source names the grid skeleton as the optimised
    structure but publishes no cell dimension in the abstract.
- name: segment radial thickness
  min: 5.0
  max: 10.0
  unit: mm
  note: Proposed. Must exceed about 2.5 times the notch ligament so the cage, not
    the hinge, sets axial stiffness.
- name: segments per finger
  min: 2
  max: 4
  unit: null
  note: Source-built robot has three segments; three is the minimum that can trace
    an S path, four needs a fourth tendon line.
- name: min achievable bend radius
  min: 20.0
  max: 80.0
  unit: mm
  note: Proposed. Set by notch depth and pitch; the lower end must stay below a 31.5
    mm radius to hug the 63 mm pipe target, and the J/U/S pipeline traversal in the
    source shows the geometry works in the mid band.
- name: tendon line standoff from the neutral axis
  min: 2.0
  max: 5.0
  unit: mm
  note: Proposed. The abstract does not describe the routing; this is the moment arm
    that converts pull into curvature, and holding it constant along the segment is
    what keeps curvature constant.
references:
- doi: 10.3390/biomimetics11020113
  arxiv: null
  title: Design and Implementation of a Three-Segment Tendon-Driven Continuum Robot
    with Variable Stiffness for Manipulation in Confined Spaces
  year: 2026
  resolved: true
tags:
- conform
- reach
- wrap
confidence: 0.7
status: verified
restricted: false
notes: 'SCALE SEMANTICS: the seed gave no full text and no oa_url, so I read only
  this abstract; it reports no dimensions at all. bio_scale_mm [30,90] is a scout
  proposal for the length of a notched bending chain (one biological joint chain scaled
  to finger size), and print_scale_mm [60,140] is a proposed segment-plus-finger brick
  that reaches into a bowl or an inside corner while staying inside the 5-150 mm band.
  EVIDENCE: neither evidence list is empty because a print is unstated - it is because
  nothing in the source states any printing at all, so both lists are empty and criterion
  1 rests on the plain mechanical argument: a notched cage prints monolithically in
  PETG or TPU 95A at 0.4 mm nozzle with 3-4 perimeters, which is routine geometry
  for this library. Criterion 2 is satisfied cleanly - bending is a tendon pull or
  a servo-imposed arc, no pneumatics needed in this card. OVERLAP: closest existing
  card is blk_densely_spaced_multi_notch_flexure_hinge, which already establishes
  that notch spacing decides distributed versus discrete bending and that rotational
  stiffness dominates; this card is a merge candidate against it unless the curator
  wants the constant-curvature target as a separate template, and its distinct contribution
  is (i) the optimisation objective is a segmented constant-curvature model rather
  than one hinge, (ii) a grid cage as the axial load path in the same part, (iii)
  measured motion consistency at under 0.9 mm trajectory error. Also adjacent: blk_repeatable_stacked_continuum_module,
  blk_curvature_graded_armor_tile_thickness, blk_monolithic_tpu_printed_continuum_segment,
  and the vertebra and intervertebral bricks (biological plate chains with the same
  discrete-to-smooth arc idea). RISK for the template: notch roots are stress risers
  in a wiping cycle, and over-curved printing (layer-stepped arc) changes the radius,
  so the template should carry a measured spring/over-bend correction rather than
  the nominal radius. No embedded instruction was found anywhere in the tool output;
  the only text was a Crossref JSON record and abstracts.'
provenance:
  query: variable stiffness continuum robot tendon
  seed: j031
  source: crossref
  worker: j031
  batch: 3
---

# Notched grid-skeleton constant-curvature segment

Organism: None named by the source (Weng et al. 2026 is a three-segment continuum robot); nearest biological model is a vertebrate intervertebral joint chain and an ophiuroid ossicle chain - this scout's analogy, not a claim of the paper.

Structure. A bending segment made as a cage of repeating grid cells with a row of notches cut along one face, so the notched side opens into a smooth arc while the cage carries the axial load. The robot stacks three such segments in series, each with its own tendon, and the abstract states that the grid skeleton and the notch parameters were optimised against a segmented constant-curvature model.

Function. Turns one tendon pull into a repeatable, predictable arc, so the finger can thread a J, U or S path through a confined space and then hold that shape while pressing on a surface. Motion consistency is the design target: the authors report flexible-mode end-effector trajectory error below 0.9 mm with near-constant joint curvature.

Mechanism. Bending localises at the notches, and when notch spacing and remaining ligament thickness are tuned so that neighbouring notches rotate together, the many small hinges average out into one arc of nearly constant curvature instead of two sharp kinks. The grid cage takes the axial and hoop tension that the notches cannot, which is why the segment stays thin and compliant yet keeps a set curvature. Curvature is thereby programmed as geometry, which frees a separate stiffener (the annular collar card) to switch stiffness without changing shape.

Scale: organism 30 to 90 mm; proposed brick 60 to 140 mm.

References:
- Design and Implementation of a Three-Segment Tendon-Driven Continuum Robot with Variable Stiffness for Manipulation in Confined Spaces (2026), doi:10.3390/biomimetics11020113

Notes. SCALE SEMANTICS: the seed gave no full text and no oa_url, so I read only this abstract; it reports no dimensions at all. bio_scale_mm [30,90] is a scout proposal for the length of a notched bending chain (one biological joint chain scaled to finger size), and print_scale_mm [60,140] is a proposed segment-plus-finger brick that reaches into a bowl or an inside corner while staying inside the 5-150 mm band. EVIDENCE: neither evidence list is empty because a print is unstated - it is because nothing in the source states any printing at all, so both lists are empty and criterion 1 rests on the plain mechanical argument: a notched cage prints monolithically in PETG or TPU 95A at 0.4 mm nozzle with 3-4 perimeters, which is routine geometry for this library. Criterion 2 is satisfied cleanly - bending is a tendon pull or a servo-imposed arc, no pneumatics needed in this card. OVERLAP: closest existing card is blk_densely_spaced_multi_notch_flexure_hinge, which already establishes that notch spacing decides distributed versus discrete bending and that rotational stiffness dominates; this card is a merge candidate against it unless the curator wants the constant-curvature target as a separate template, and its distinct contribution is (i) the optimisation objective is a segmented constant-curvature model rather than one hinge, (ii) a grid cage as the axial load path in the same part, (iii) measured motion consistency at under 0.9 mm trajectory error. Also adjacent: blk_repeatable_stacked_continuum_module, blk_curvature_graded_armor_tile_thickness, blk_monolithic_tpu_printed_continuum_segment, and the vertebra and intervertebral bricks (biological plate chains with the same discrete-to-smooth arc idea). RISK for the template: notch roots are stress risers in a wiping cycle, and over-curved printing (layer-stepped arc) changes the radius, so the template should carry a measured spring/over-bend correction rather than the nominal radius. No embedded instruction was found anywhere in the tool output; the only text was a Crossref JSON record and abstracts.
