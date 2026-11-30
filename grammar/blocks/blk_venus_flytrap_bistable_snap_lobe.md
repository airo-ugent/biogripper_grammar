---
id: blk_venus_flytrap_bistable_snap_lobe
name: Venus flytrap bistable snap lobe
organism: Dionaea muscipula (Venus flytrap), the pair of doubly curved trap lobes
  joined at the midrib
structure: Two hinge-connected leaf lobes, each biaxially curved (concave open, convex
  closed) and thicker near the midrib than at the free edge. The printed analogue
  is a single-material double-curved shell, from simulated lobe curvature or from
  a lobe contour projected onto an ellipsoid with a rib on the lower edge.
function: Snaps shut in 100-500 ms after the trigger hairs are touched twice within
  about 20 s, capturing prey, and then holds in the second stable state with no further
  energy input.
mechanism: Slow turgor strain in the outer epidermis loads a shell already prestressed
  into a ready-to-snap configuration; once a low energy barrier is crossed the lobe
  inverts its biaxial curvature and released elastic energy carries the rest of the
  motion, far faster than water movement alone. Double curvature plus the midrib-to-edge
  thickness taper set the two stable states and the barrier height.
bio_scale_mm:
- 15.0
- 45.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence:
- Bistable snap lobe demonstrator, constant and tapered wall versions, flexible TPE
  filament (Fiberology Fiberflex 40D) on a Prusa MK4 Input Shaper FDM printer, Wermelink
  2025
other_print_evidence: []
actuation:
- passive
- pneumatic
- host_jaw
parameters:
- name: lobe_wall_mm
  min: 0.9
  max: 1.3
  unit: mm
  note: tapered version 0.90 mm tip to 1.30 mm base; constant version 0.93 mm
- name: wall_scatter_mm
  min: 0.05
  max: 0.05
  unit: mm
  note: thickness variation from printer z-resolution over a concave shell
- name: layer_height_mm
  min: 0.2
  max: 0.2
  unit: mm
  note: limits achievable wall thinness
- name: nozzle_diameter_mm
  min: 0.6
  max: 0.6
  unit: mm
  note: coarse nozzle used for the soft filament
- name: perimeter_count
  min: 3
  max: 3
  unit: count
  note: 3 perimeters, extrusion multiplier 1.1, ironing on
- name: print_orientation
  min: null
  max: null
  unit: null
  note: concave side down with supports; printed in the snapped state, then mechanically
    loaded to prestress
- name: lobe_planform
  min: null
  max: null
  unit: null
  note: simplified simulated curvature, or contour projected onto an ellipsoid
- name: lower_edge_rib
  min: null
  max: null
  unit: null
  note: stabilising rib on the CAD lobe; the biological lobe is restrained at the
    hinge
references:
- doi: 10.1007/978-3-032-07448-5_16
  arxiv: null
  title: 'Model to Model: Understanding the Venus Flytrap Snapping Mechanism and Transferring
    It to a 3D-Printed Bistable Soft Robotic Demonstrator'
  year: 2025
  resolved: true
- doi: 10.3389/frobt.2020.00075
  arxiv: null
  title: 'Artificial Venus Flytraps: A Research Review and Outlook on Their Importance
    for Novel Bioinspired Materials Systems'
  year: 2020
  resolved: true
tags:
- grasp
- capture
- lock
confidence: 0.75
status: merged
restricted: false
notes: 'OVERLAP: restates tip_bistable (flytrap snap) but adds the FDM build and a
  printable wall taper that brick does not carry. Measured values: closure 100-500
  ms; trigger window ~20 s; trap lengths up to 30 mm and up to 45 mm; filament stress
  at 5% strain 2 MPa, 10% 4 MPa, 50% 9 MPa, break 28 MPa, elongation at break 700%,
  tear strength 115 kN/m, density 1.16 g/cm3, melting temperature 160 C; printed at
  220 C nozzle / 60 C bed, 0.2 mm layers, 0.6 mm nozzle, 3 perimeters, extrusion multiplier
  1.1, 30 mm/s, fans 20-60%, supports and ironing on. KEY NEGATIVE RESULT: models
  scaled in proportion to biological lobe thickness were NOT bistable with this filament;
  bistability only appeared at 0.90-1.30 mm walls, so a template must tune wall per
  material, not per organism. print_scale_mm 40-80 chosen as fingertip-lobe size on
  a cobot gripper; the source''s own lobe dimensions sit in Fig. 2 and section 3.3
  (characterisation), both past the 20,000-character excerpt supplied, so no snap
  force (N) or energy barrier (J) exists in this seed for the only true FDM build.'
provenance:
  query: Venus flytrap inspired 3D printed gripper
  seed: c029
  source: openalex
  worker: c029
  batch: 4
---

# Venus flytrap bistable snap lobe

Organism: Dionaea muscipula (Venus flytrap), the pair of doubly curved trap lobes joined at the midrib.

Structure. Two hinge-connected leaf lobes, each biaxially curved (concave open, convex closed) and thicker near the midrib than at the free edge. The printed analogue is a single-material double-curved shell, from simulated lobe curvature or from a lobe contour projected onto an ellipsoid with a rib on the lower edge.

Function. Snaps shut in 100-500 ms after the trigger hairs are touched twice within about 20 s, capturing prey, and then holds in the second stable state with no further energy input.

Mechanism. Slow turgor strain in the outer epidermis loads a shell already prestressed into a ready-to-snap configuration; once a low energy barrier is crossed the lobe inverts its biaxial curvature and released elastic energy carries the rest of the motion, far faster than water movement alone. Double curvature plus the midrib-to-edge thickness taper set the two stable states and the barrier height.

Scale: organism 15 to 45 mm; proposed brick 40 to 80 mm.

FDM evidence:
- Bistable snap lobe demonstrator, constant and tapered wall versions, flexible TPE filament (Fiberology Fiberflex 40D) on a Prusa MK4 Input Shaper FDM printer, Wermelink 2025

References:
- Model to Model: Understanding the Venus Flytrap Snapping Mechanism and Transferring It to a 3D-Printed Bistable Soft Robotic Demonstrator (2025), doi:10.1007/978-3-032-07448-5_16
- Artificial Venus Flytraps: A Research Review and Outlook on Their Importance for Novel Bioinspired Materials Systems (2020), doi:10.3389/frobt.2020.00075

Notes. OVERLAP: restates tip_bistable (flytrap snap) but adds the FDM build and a printable wall taper that brick does not carry. Measured values: closure 100-500 ms; trigger window ~20 s; trap lengths up to 30 mm and up to 45 mm; filament stress at 5% strain 2 MPa, 10% 4 MPa, 50% 9 MPa, break 28 MPa, elongation at break 700%, tear strength 115 kN/m, density 1.16 g/cm3, melting temperature 160 C; printed at 220 C nozzle / 60 C bed, 0.2 mm layers, 0.6 mm nozzle, 3 perimeters, extrusion multiplier 1.1, 30 mm/s, fans 20-60%, supports and ironing on. KEY NEGATIVE RESULT: models scaled in proportion to biological lobe thickness were NOT bistable with this filament; bistability only appeared at 0.90-1.30 mm walls, so a template must tune wall per material, not per organism. print_scale_mm 40-80 chosen as fingertip-lobe size on a cobot gripper; the source's own lobe dimensions sit in Fig. 2 and section 3.3 (characterisation), both past the 20,000-character excerpt supplied, so no snap force (N) or energy barrier (J) exists in this seed for the only true FDM build.
