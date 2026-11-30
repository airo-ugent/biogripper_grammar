---
id: blk_pivoting_sheet_clamp_grid_for_draping
name: Pivoting sheet-clamp grid for draping
organism: none stated (woven-fabric ply draping; no organism in the source)
structure: A grid of discrete sheet clamps, each on a ball joint so it can rotate
  freely, carried by one robot tool. The cloth is held only at those points and hangs
  as a lattice of catenary segments between them.
function: Carries a limp woven sheet and lays it onto a doubly curved surface without
  misplacing it or trapping out-of-plane wrinkles.
mechanism: Each clamp self-aligns tangent to the local surface, so the sheet is never
  twisted about its own tow directions; the weave then shears in plane, the tows rotating
  about their cross-over points, which is what lets a flat sheet lie on a concave
  surface. Sag between clamps is a catenary with bending stiffness, and contact is
  captured by freezing a segment the moment it touches the surface under effectively
  infinite friction, after which slack trapped beyond that line becomes a permanent
  wrinkle.
bio_scale_mm:
- 98.0
- 100.0
print_scale_mm:
- 12.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: clamp grid pitch
  min: 98
  max: 100
  unit: mm
  note: FlexDraper initial rectangular grid; slack appears when the target unit cell
    is longer than the pitch
- name: pivot rotation limit per clamp
  min: 40
  max: 40
  unit: deg
  note: the ball joints bound the catenary end slopes in the optimisation
- name: in-plane weave shear
  min: 20
  max: 30
  unit: deg
  note: shear strains up to 30 deg are common in draping; the model uses one shearing
    diagonal per cell
- name: sag-to-span ratio
  min: 0.1
  max: 0.25
  unit: '-'
  note: the small-sag catenary stays accurate to 1/4; past that the clamp line mis-predicts
    where the sheet lands
- name: woven medium unit cell
  min: 5
  max: 5
  unit: mm^2
  note: tow crossover cell of the prepreg; sets the finest clamp pitch at which the
    medium still shears instead of tearing
- name: contact tolerance
  min: null
  max: null
  unit: mm
  note: distance at which a segment is declared in contact and frozen; not numeric
    in the text
references:
- doi: 10.1007/978-3-319-97773-7_96
  arxiv: '1810.07619'
  title: Development of a Computationally Efficient Fabric Model for Optimization
    of Gripper Trajectories in Automated Composite Draping
  year: 2018
  resolved: true
tags:
- conform
- wrap
- grasp
- wipe
confidence: 0.85
status: verified
restricted: false
notes: 'This is a control/model paper, not a gripper build, but it is the only hit
  that gives quantitative rules for CARRYING a loose sheet medium over a concave surface,
  which is the wiping case. Proposed brick: a small FDM frame of print-in-place ball-and-socket
  cloth clamps (a universal-joint fingertip ring with a pinch bar) that grips a wet-wipe
  or cloth at several points and lets each grip rotate; 12-30 mm pitch keeps several
  clamps per gripper and stays in the shear-friendly regime. OVERLAP: the pivot duplicates
  wrist and dxl_wrist (self-aligning mount) and the clamp duplicates host_jaw; what
  is new is a MULTI-pivot sheet-tensioning array, a media-handling family the library
  does not have yet. bio_scale_mm 98-100 mm is machine scale, not organism scale,
  flagged because the source gives no organism. No print evidence at all, so both
  evidence lists are empty; the risk is entirely in printing a small self-aligning
  socket that does not bind, and in the medium slipping out of a rigid clamp (the
  paper assumes infinite friction at contact).'
provenance:
  query: fabric gripper
  seed: s178
  source: arxiv
  worker: s178
  batch: 1
---

# Pivoting sheet-clamp grid for draping

Organism: none stated (woven-fabric ply draping; no organism in the source).

Structure. A grid of discrete sheet clamps, each on a ball joint so it can rotate freely, carried by one robot tool. The cloth is held only at those points and hangs as a lattice of catenary segments between them.

Function. Carries a limp woven sheet and lays it onto a doubly curved surface without misplacing it or trapping out-of-plane wrinkles.

Mechanism. Each clamp self-aligns tangent to the local surface, so the sheet is never twisted about its own tow directions; the weave then shears in plane, the tows rotating about their cross-over points, which is what lets a flat sheet lie on a concave surface. Sag between clamps is a catenary with bending stiffness, and contact is captured by freezing a segment the moment it touches the surface under effectively infinite friction, after which slack trapped beyond that line becomes a permanent wrinkle.

Scale: organism 98 to 100 mm; proposed brick 12 to 30 mm.

References:
- Development of a Computationally Efficient Fabric Model for Optimization of Gripper Trajectories in Automated Composite Draping (2018), doi:10.1007/978-3-319-97773-7_96

Notes. This is a control/model paper, not a gripper build, but it is the only hit that gives quantitative rules for CARRYING a loose sheet medium over a concave surface, which is the wiping case. Proposed brick: a small FDM frame of print-in-place ball-and-socket cloth clamps (a universal-joint fingertip ring with a pinch bar) that grips a wet-wipe or cloth at several points and lets each grip rotate; 12-30 mm pitch keeps several clamps per gripper and stays in the shear-friendly regime. OVERLAP: the pivot duplicates wrist and dxl_wrist (self-aligning mount) and the clamp duplicates host_jaw; what is new is a MULTI-pivot sheet-tensioning array, a media-handling family the library does not have yet. bio_scale_mm 98-100 mm is machine scale, not organism scale, flagged because the source gives no organism. No print evidence at all, so both evidence lists are empty; the risk is entirely in printing a small self-aligning socket that does not bind, and in the medium slipping out of a rigid clamp (the paper assumes infinite friction at contact).
