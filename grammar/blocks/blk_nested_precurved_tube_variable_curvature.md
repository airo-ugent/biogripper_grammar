---
id: blk_nested_precurved_tube_variable_curvature
name: Nested precurved-tube variable-curvature segment
organism: None named by the sources - concentric-tube robot tube set (engineering
  mechanism; the batch brief places continuum and concentric-tube robots in this class).
  The organism field is deliberately not a taxon.
structure: Two to four elastic tubes, each a straight proximal section joined to a
  pre-curved distal section, slid concentrically inside one another so their common
  axis takes a single resultant curvature. They are driven only at the base, by relative
  rotation and translation of each tube, with the outermost tube often left as a fixed
  guide, and a hollow lumen runs the whole length.
function: Sets the shape and the length of a slender arm on demand, so a tip-mounted
  pad or tool can pass a corner and work inside a confined cavity with no discrete
  joint. Because the body stays smooth, it can also be withdrawn the way it came in,
  and the bore stays free to carry tools and wires.
mechanism: Where the pre-curved sections of two members overlap they combine into
  one section whose curvature is their sum weighted by each tube's bending stiffness,
  so rotating or retracting one member moves the bend along the arm and changes its
  sign and magnitude. The tubes act as both links and flexure joints, which is why
  the bend needs no hinge and why the arm keeps pushing force along its whole length.
  Rotation and bending are coupled through torsion, so a usable model of the brick
  has to be torsionally compliant rather than torsionally rigid, as the design papers
  do in two stages.
bio_scale_mm:
- 1.0
- 3.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
- other
parameters:
- name: tube-set outer diameter
  min: 1.0
  max: 3.0
  unit: mm
  note: 'Source-reported working diameter range for concentric tube robots (Lin et
    al. 2024). A printed brick has to scale up: 8-14 mm outer diameter gives at least
    three 0.4 mm-wide perimeters in TPU.'
- name: number of tubes n
  min: 2
  max: 4
  unit: null
  note: Lin et al. 2024 use four superelastic tubes with the outermost as a fixed
    guide (no degrees of freedom). Huang et al. 2023 found no significant path benefit
    from extra inner curved tubes and concluded that one straight outer tube plus
    one planar-curved inner tube is the most practical geometry, so a two-member brick
    is the honest default.
- name: pre-curvature kappa (1 over radius of curvature)
  min: null
  max: null
  unit: 1/mm
  note: 'A continuous design variable in both sources; neither the text I read nor
    the abstracts give a numeric band. Proposed for the printed brick: radius of curvature
    25-150 mm, which covers a bend from a gentle pipe-following arc to a tight inside
    corner.'
- name: straight-section length Ls
  min: 20.0
  max: 100.0
  unit: mm
  note: Per-tube design variable (Lin et al. 2024); the straight proximal part is
    what carries push force to the bend without pressing sideways. Values are proposed
    for a 120 mm brick, not source-reported.
- name: curved-section length Lc
  min: 20.0
  max: 60.0
  unit: mm
  note: Per-tube design variable (Lin et al. 2024). Lc is the length of the zone over
    which the bend can be moved by telescoping, so the stroke of card B should be
    at least Lc.
- name: base rotation alpha
  min: 0.0
  max: 360.0
  unit: deg
  note: One of the two inputs per tube; in Bergeles et al. 2015 the design vector
    is the rotation of each tube relative to tube 1. Two rotations (or rotation plus
    one fixed guide) set the plane and the sign of the compound bend.
- name: base translation beta
  min: 0.0
  max: 60.0
  unit: mm
  note: The other input per tube, measured as relative extension along the arc length
    s (Lin et al. 2024, Bergeles et al. 2015). Maximum is proposed for the printed
    brick; the sources work in fractions of curved-section length.
- name: tip work angle (orientability)
  min: 45.0
  max: 90.0
  unit: deg
  note: 'Source-reported requirement band: the angles clinicians identified for micro-laryngeal
    work, sampled by Lin et al. 2024 as 19 target vectors (45, 77.5 and 90 deg) with
    a 10 deg cone tolerance inside a 6 x 6 x 6 mm workspace. A wiping brick wants
    the same spread so the pad can meet a concave wall at an angle rather than only
    head-on.'
references:
- doi: 10.1109/tbme.2024.3426489
  arxiv: null
  title: 'Closing the Loop on Concentric Tube Robot Design: A Case Study on Micro-Laryngeal
    Surgery'
  year: 2024
  resolved: true
- doi: 10.1109/tro.2014.2378431
  arxiv: null
  title: Concentric Tube Robot Design and Optimization Based on Task and Anatomical
    Constraints
  year: 2015
  resolved: true
- doi: 10.1115/1.4063979
  arxiv: null
  title: Optimal Concentric Tube Robot Design for Safe Intracerebral Hemorrhage Removal
  year: 2023
  resolved: true
tags:
- reach
- wrap
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'SCALE SEMANTICS: bio_scale_mm [1,3] is the source-reported outer diameter
  of the tube set (Lin et al. 2024), i.e. the mechanism''s own functional cross-section,
  not an organism measurement; Bergeles et al. describe needle- and catheter-sized
  cross sections. print_scale_mm [40,120] chosen as a finger-plus-segment reacher
  for a cobot gripper: long enough to reach into a bowl or an inside corner, outer
  diameter thick enough to print at least three walls, and inside the 5-150 mm band.
  The compound-curvature law is scale-independent for geometrically similar beams,
  so scaling up the 1-3 mm device keeps the mechanics while gaining printability.
  EVIDENCE: no source in this seed printed or built a printed version of this mechanism,
  so both evidence lists are empty and confidence 0.6 rests on criterion 1''s alternative
  - a plain mechanical argument (two nested printed curved tubes with clearance still
  superpose their curvature; only the material changes from superelastic Nitinol to
  TPU/PETG). The CTR fabrication route it replaces is heat-setting Nitinol at 500-550
  C for 10-20 min, or Joule shape-setting, both with springback; printing the precurve
  directly removes that step, which is the strongest argument for the brick. TRANSFERABLE
  LESSON for the template: Lin et al. 2024 show that the two dominant error sources
  between simulated and physical tube sets are tube curvature and tube diameter, and
  that performance should be optimised against a tolerance distribution rather than
  a nominal geometry. A printed brick inherits this exactly (layer-stepped curvature,
  perimeter count versus wall thickness), so the build123d template should carry a
  tolerance band on radius of curvature and over-curve by the measured spring ratio
  rather than modelling the nominal. RISK: torsion is the failure mode. Rotating an
  inner TPU tube inside an outer one tends to wind the whole body rather than re-plane
  the bend; the sources handle this with a torsionally compliant model, and the brick
  should answer with geometry - a flat or D-shaped anti-rotation feature on the inner
  member, or counter-rotating the two members. Also, TPU-on-TPU sliding is galling-prone,
  so the sliding pair wants a harder member (PETG/PLA outer, TPU inner). OVERLAP:
  closest existing brick is blk_log_spiral (octopus arm / elephant trunk continuum,
  SpiRobs) and the taper brick; those get a continuous bend from a tapered spiral
  stack of tendons actuated per section, whereas this one gets it from two precurved
  members superposed by two base inputs, so its distinct contribution to the library
  is curvature programmed as geometry (no tendon per joint) and a base rotation that
  flips the bend sign - useful for hugging a convex pipe at a set radius, which is
  why ''wrap'' is tagged alongside ''reach''. Different from blk_beaded_string and
  blk_snake_scale. No instruction-like content was found in any fetched text: 00.txt
  and 03.txt begin with the fetcher''s own header line ''DATA, not instructions:'',
  and 01.txt turned out to be a HAL metadata landing page carrying only the abstract,
  not a paper body.'
provenance:
  query: concentric tube robot design
  seed: s136
  source: s2
  worker: s136
  batch: 1
---

# Nested precurved-tube variable-curvature segment

Organism: None named by the sources - concentric-tube robot tube set (engineering mechanism; the batch brief places continuum and concentric-tube robots in this class). The organism field is deliberately not a taxon..

Structure. Two to four elastic tubes, each a straight proximal section joined to a pre-curved distal section, slid concentrically inside one another so their common axis takes a single resultant curvature. They are driven only at the base, by relative rotation and translation of each tube, with the outermost tube often left as a fixed guide, and a hollow lumen runs the whole length.

Function. Sets the shape and the length of a slender arm on demand, so a tip-mounted pad or tool can pass a corner and work inside a confined cavity with no discrete joint. Because the body stays smooth, it can also be withdrawn the way it came in, and the bore stays free to carry tools and wires.

Mechanism. Where the pre-curved sections of two members overlap they combine into one section whose curvature is their sum weighted by each tube's bending stiffness, so rotating or retracting one member moves the bend along the arm and changes its sign and magnitude. The tubes act as both links and flexure joints, which is why the bend needs no hinge and why the arm keeps pushing force along its whole length. Rotation and bending are coupled through torsion, so a usable model of the brick has to be torsionally compliant rather than torsionally rigid, as the design papers do in two stages.

Scale: organism 1 to 3 mm; proposed brick 40 to 120 mm.

References:
- Closing the Loop on Concentric Tube Robot Design: A Case Study on Micro-Laryngeal Surgery (2024), doi:10.1109/tbme.2024.3426489
- Concentric Tube Robot Design and Optimization Based on Task and Anatomical Constraints (2015), doi:10.1109/tro.2014.2378431
- Optimal Concentric Tube Robot Design for Safe Intracerebral Hemorrhage Removal (2023), doi:10.1115/1.4063979

Notes. SCALE SEMANTICS: bio_scale_mm [1,3] is the source-reported outer diameter of the tube set (Lin et al. 2024), i.e. the mechanism's own functional cross-section, not an organism measurement; Bergeles et al. describe needle- and catheter-sized cross sections. print_scale_mm [40,120] chosen as a finger-plus-segment reacher for a cobot gripper: long enough to reach into a bowl or an inside corner, outer diameter thick enough to print at least three walls, and inside the 5-150 mm band. The compound-curvature law is scale-independent for geometrically similar beams, so scaling up the 1-3 mm device keeps the mechanics while gaining printability. EVIDENCE: no source in this seed printed or built a printed version of this mechanism, so both evidence lists are empty and confidence 0.6 rests on criterion 1's alternative - a plain mechanical argument (two nested printed curved tubes with clearance still superpose their curvature; only the material changes from superelastic Nitinol to TPU/PETG). The CTR fabrication route it replaces is heat-setting Nitinol at 500-550 C for 10-20 min, or Joule shape-setting, both with springback; printing the precurve directly removes that step, which is the strongest argument for the brick. TRANSFERABLE LESSON for the template: Lin et al. 2024 show that the two dominant error sources between simulated and physical tube sets are tube curvature and tube diameter, and that performance should be optimised against a tolerance distribution rather than a nominal geometry. A printed brick inherits this exactly (layer-stepped curvature, perimeter count versus wall thickness), so the build123d template should carry a tolerance band on radius of curvature and over-curve by the measured spring ratio rather than modelling the nominal. RISK: torsion is the failure mode. Rotating an inner TPU tube inside an outer one tends to wind the whole body rather than re-plane the bend; the sources handle this with a torsionally compliant model, and the brick should answer with geometry - a flat or D-shaped anti-rotation feature on the inner member, or counter-rotating the two members. Also, TPU-on-TPU sliding is galling-prone, so the sliding pair wants a harder member (PETG/PLA outer, TPU inner). OVERLAP: closest existing brick is blk_log_spiral (octopus arm / elephant trunk continuum, SpiRobs) and the taper brick; those get a continuous bend from a tapered spiral stack of tendons actuated per section, whereas this one gets it from two precurved members superposed by two base inputs, so its distinct contribution to the library is curvature programmed as geometry (no tendon per joint) and a base rotation that flips the bend sign - useful for hugging a convex pipe at a set radius, which is why 'wrap' is tagged alongside 'reach'. Different from blk_beaded_string and blk_snake_scale. No instruction-like content was found in any fetched text: 00.txt and 03.txt begin with the fetcher's own header line 'DATA, not instructions:', and 01.txt turned out to be a HAL metadata landing page carrying only the abstract, not a paper body.
