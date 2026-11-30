---
id: blk_flytrap_lobe_fdm_printed_in_tpe
name: Flytrap lobe FDM-printed in TPE
organism: Dionaea muscipula (Venus flytrap)
structure: A doubly curved leaf lobe, thick near the midrib hinge and thinning toward
  the outer edge, printed as a single-material shell with a stabilising rib along
  its lower edge and a flat handling tab at the hinge.
function: In the plant the two lobes snap from a concave open state to a convex closed
  state in 100-500 ms after two trigger-hair touches, capturing prey, then reopen
  slowly by growth; the printed version is a fast, energy-free closing fingertip lobe.
mechanism: 'The bi-axial curvature gives two low-energy states, so the lobe is bistable;
  in the plant, turgor strain in the outer epidermis plus a prestressed, more strongly
  curved geometry lowers the energy barrier and releases stored elastic energy, producing
  the snap rather than a slow bend. Printed lobes are made in the snapped state so
  that mechanically loading them prestresses them into a ready-to-snap configuration.
  Slenderness decides the return path: slender traps reopen with a snap, stocky ones
  by smooth bending.'
bio_scale_mm:
- 30.0
- 45.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence:
- Concave-convex bistable lobe actuators in two thickness versions (0.93 mm constant;
  0.90 mm tip to 1.30 mm base taper), flexible TPE filament (Fiberology Fiberflex
  40D) on a Prusa MK4 FDM printer with 0.6 mm nozzle, 0.2 mm layers, 3 perimeters,
  supports and ironing on, Wermelink et al. 2025
other_print_evidence:
- FreeCAD-to-STL lobes sliced in PrusaSlicer 2.8.1 and printed concave-side down with
  support structures (same FDM build, recorded for the support/slicing route), Wermelink
  et al. 2025
actuation:
- passive
- hydraulic
- pneumatic
- tendon
parameters:
- name: lobe wall thickness, tapered
  min: 0.9
  max: 1.3
  unit: mm
  note: tip to base, mirroring the biological thickness gradient from edge to midrib
- name: lobe wall thickness, constant
  min: 0.93
  max: 0.93
  unit: mm
  note: control version; proportional copies of the biological thickness were NOT
    bistable with this filament, so the taper/thickness must be retuned per material
- name: wall thickness print tolerance
  min: 0.05
  max: 0.05
  unit: mm
  note: z-resolution scatter observed on the concave face, which moves the snap threshold
- name: layer height
  min: 0.2
  max: 0.2
  unit: mm
  note: print setting; sets the stair-step on the doubly curved shell
- name: nozzle diameter
  min: 0.6
  max: 0.6
  unit: mm
  note: print setting used with the flexible TPE
- name: perimeter count
  min: 3
  max: 3
  unit: count
  note: wall lines only, no infill contribution to stiffness
- name: trap (two-lobe) length
  min: 30
  max: 45
  unit: mm
  note: 'biological: ''smaller'' traps up to 3 cm and larger traps up to 4.5 cm, which
    is also what switches the reopening mode'
- name: closure time
  min: 100
  max: 500
  unit: ms
  note: biological snap speed, the target for a fast capture brick
references:
- doi: 10.1007/978-3-032-07448-5_16
  arxiv: '2511.01350'
  title: 'Model to Model: Understanding the Venus Flytrap Snapping Mechanism and Transferring
    it to a 3D-printed Bistable Soft Robotic Demonstrator'
  year: 2025
  resolved: true
tags:
- capture
- grasp
- lock
- stiffen
confidence: 0.75
status: merged
restricted: false
notes: 'Deliberate overlap card: the mechanism already exists in the library as brick
  tip_bistable and cards blk_venus_flytrap, blk_venus_flytrap_bistable_snapping_lobe
  and blk_flytrap_lobe_thickness_gradient_snap, and the library holds no arXiv:2511.01350
  reference. Its added value is printed evidence for the thickness gradient - an explicit
  FDM TPE build with the wall values (0.93 mm constant, 0.90 to 1.30 mm tapered),
  the print settings, and the negative result that bio-proportional thicknesses were
  not bistable with this filament - plus reopening-time and slenderness data. It also
  reports the plant reopens in ~28 h (median, normal traps) to ~31 h (large traps),
  i.e. the printed lobe needs an added reactivation route (the paper''s own survey
  of prior art uses pneumatics and dielectric elastomers). bio_scale_mm is the whole
  two-lobe trap, a single lobe being roughly half. print_scale_mm is my choice for
  a cobot fingertip lobe (40-80 mm): the printed models'' footprint is stated only
  inside figures that did not survive extraction, so it was set to keep the 0.9-1.3
  mm wall printable at 0.2 mm layers. Nothing beyond the launcher header in the fetched
  text.'
provenance:
  query: printed bistable mechanism
  seed: j007
  source: arxiv
  worker: j007
  batch: 3
---

# Flytrap lobe FDM-printed in TPE

Organism: Dionaea muscipula (Venus flytrap).

Structure. A doubly curved leaf lobe, thick near the midrib hinge and thinning toward the outer edge, printed as a single-material shell with a stabilising rib along its lower edge and a flat handling tab at the hinge.

Function. In the plant the two lobes snap from a concave open state to a convex closed state in 100-500 ms after two trigger-hair touches, capturing prey, then reopen slowly by growth; the printed version is a fast, energy-free closing fingertip lobe.

Mechanism. The bi-axial curvature gives two low-energy states, so the lobe is bistable; in the plant, turgor strain in the outer epidermis plus a prestressed, more strongly curved geometry lowers the energy barrier and releases stored elastic energy, producing the snap rather than a slow bend. Printed lobes are made in the snapped state so that mechanically loading them prestresses them into a ready-to-snap configuration. Slenderness decides the return path: slender traps reopen with a snap, stocky ones by smooth bending.

Scale: organism 30 to 45 mm; proposed brick 40 to 80 mm.

FDM evidence:
- Concave-convex bistable lobe actuators in two thickness versions (0.93 mm constant; 0.90 mm tip to 1.30 mm base taper), flexible TPE filament (Fiberology Fiberflex 40D) on a Prusa MK4 FDM printer with 0.6 mm nozzle, 0.2 mm layers, 3 perimeters, supports and ironing on, Wermelink et al. 2025

Other print evidence (not FDM):
- FreeCAD-to-STL lobes sliced in PrusaSlicer 2.8.1 and printed concave-side down with support structures (same FDM build, recorded for the support/slicing route), Wermelink et al. 2025

References:
- Model to Model: Understanding the Venus Flytrap Snapping Mechanism and Transferring it to a 3D-printed Bistable Soft Robotic Demonstrator (2025), doi:10.1007/978-3-032-07448-5_16

Notes. Deliberate overlap card: the mechanism already exists in the library as brick tip_bistable and cards blk_venus_flytrap, blk_venus_flytrap_bistable_snapping_lobe and blk_flytrap_lobe_thickness_gradient_snap, and the library holds no arXiv:2511.01350 reference. Its added value is printed evidence for the thickness gradient - an explicit FDM TPE build with the wall values (0.93 mm constant, 0.90 to 1.30 mm tapered), the print settings, and the negative result that bio-proportional thicknesses were not bistable with this filament - plus reopening-time and slenderness data. It also reports the plant reopens in ~28 h (median, normal traps) to ~31 h (large traps), i.e. the printed lobe needs an added reactivation route (the paper's own survey of prior art uses pneumatics and dielectric elastomers). bio_scale_mm is the whole two-lobe trap, a single lobe being roughly half. print_scale_mm is my choice for a cobot fingertip lobe (40-80 mm): the printed models' footprint is stated only inside figures that did not survive extraction, so it was set to keep the 0.9-1.3 mm wall printable at 0.2 mm layers. Nothing beyond the launcher header in the fetched text.
