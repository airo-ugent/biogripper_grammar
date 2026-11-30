---
id: blk_drawn_interlocking_multi_lumen_tendon
name: Drawn interlocking multi-lumen tendon fiber
organism: None named by the source (thermally drawn polymer fibers for steerable catheters)
structure: Continuous polymer fibers with arbitrary cross-sections - hollow cores
  and side lumens that carry a 100 um tendon wire - drawn down from macroscale FDM-printed
  preforms of polycarbonate, polypropylene or iron-filled PLA. Variants include mating
  profiles that interlock and fibers whose wall thickness varies periodically along
  their length.
function: One fiber can be pulled off-axis to steer, joined to its neighbours to resist
  bending, and given a built-in stiffness gradient along its length without a second
  fabrication run.
mechanism: Drawing shrinks the preform while preserving the section, so the lumen
  offset sets the bending axis when the internal tendon tensions. Interlocking profiles
  let separate fibers engage so load is shared across the assembly instead of each
  fiber bending alone, and periodic wall thickness in the preform becomes a programmed
  stiffness gradient in the fiber. Semi-crystalline polypropylene gave about five
  times the tendon-driven bending response of polycarbonate fibers of the same section.
bio_scale_mm:
- 0.1
- 2.53
print_scale_mm:
- 25.0
- 150.0
fdm_evidence:
- FDM-printed preforms (Ultimaker 3+, 0.4 mm core, 100% triangular infill, 80 um layers)
  in polycarbonate, polypropylene and iron-filled PLA, subsequently thermally drawn,
  Demircali 2025
other_print_evidence:
- Thermally drawn fibers of 100 um to 2.53 mm diameter, including tapered, gradient
  and interlocking-section designs, drawn from the FDM preforms, Demircali 2025
actuation:
- tendon
- other
parameters:
- name: preform outer diameter
  min: 20
  max: 25
  unit: mm
  note: 25 mm for the design demonstrations, 20 mm OD in the layer-thickness study
- name: preform length
  min: 100
  max: 150
  unit: mm
  note: ''
- name: print layer thickness
  min: 50
  max: 250
  unit: um
  note: 'dimensional scatter rises exponentially: +/-19 um std dev at 50 um layers,
    +/-400 um at 250 um; 80 um chosen for +/-50 um'
- name: fiber diameter
  min: 0.1
  max: 2.53
  unit: mm
  note: rabbit-shaped fiber drawn from 2.53 mm down to 0.19 mm
- name: draw ratio
  min: 12.6
  max: 240
  unit: ratio
  note: features preserved down to a few microns
- name: tendon wire diameter
  min: 0.1
  max: 0.1
  unit: mm
  note: molybdenum wire in the side lumen
- name: tested fiber length
  min: 60
  max: 100
  unit: mm
  note: tendon-driven bending characterisation
- name: material response multiplier
  min: null
  max: 5
  unit: ratio
  note: polypropylene vs polycarbonate tendon-driven bending response for identical
    sections
references:
- doi: 10.1002/admt.71150
  arxiv: '2502.00741'
  title: Fabrication of Fibers With Complex Features Using Thermal Drawing of 3D‐Printed
    Preforms
  year: 2025
  resolved: true
tags:
- stiffen
- reach
- grasp
- conform
confidence: 0.45
status: rejected
restricted: false
notes: 'Overlap: blk_constant_rate_caudal_segment_taper and blk_elephant_trunk_graded_stiffness_sections
  (programmed stiffness gradient), blk_overlapping_laminate_layer_jamming and blk_ovipositor_tongue_and_groove_valve_interlock
  (mating interlocking sections), and the route/spool bricks for the internal tendon.
  A brick would not reproduce the drawn fiber (0.1-2.5 mm is under FDM resolution);
  it would print the mating profiles directly at preform scale, which is why print_scale_mm
  is the preform''s own reported 25 x 150 mm envelope and bio_scale_mm is the drawn-fiber
  range. Main doubt: the excerpt stops at about 20k characters, before the interlocking-fiber
  results, so the seam geometry, pitch and the stiffness gain when interlocked are
  only claimed in the abstract and introduction and are unverified - a template has
  to define them. The transferable, fully evidenced findings are the print-tolerance
  table (layer thickness vs dimensional scatter) and the filament choice lesson: semi-crystalline
  PP gave five times PC''s tendon response, so expect big stiffness swings between
  PETG/PP-class and PLA/PC-class filaments at identical geometry. No embedded instructions
  in the fetched text.'
provenance:
  query: 3D printed interlocking scales variable stiffness tendon tension
  seed: j012
  source: s2
  worker: j012
  batch: 3
---

# Drawn interlocking multi-lumen tendon fiber

Organism: None named by the source (thermally drawn polymer fibers for steerable catheters).

Structure. Continuous polymer fibers with arbitrary cross-sections - hollow cores and side lumens that carry a 100 um tendon wire - drawn down from macroscale FDM-printed preforms of polycarbonate, polypropylene or iron-filled PLA. Variants include mating profiles that interlock and fibers whose wall thickness varies periodically along their length.

Function. One fiber can be pulled off-axis to steer, joined to its neighbours to resist bending, and given a built-in stiffness gradient along its length without a second fabrication run.

Mechanism. Drawing shrinks the preform while preserving the section, so the lumen offset sets the bending axis when the internal tendon tensions. Interlocking profiles let separate fibers engage so load is shared across the assembly instead of each fiber bending alone, and periodic wall thickness in the preform becomes a programmed stiffness gradient in the fiber. Semi-crystalline polypropylene gave about five times the tendon-driven bending response of polycarbonate fibers of the same section.

Scale: organism 0.1 to 2.53 mm; proposed brick 25 to 150 mm.

FDM evidence:
- FDM-printed preforms (Ultimaker 3+, 0.4 mm core, 100% triangular infill, 80 um layers) in polycarbonate, polypropylene and iron-filled PLA, subsequently thermally drawn, Demircali 2025

Other print evidence (not FDM):
- Thermally drawn fibers of 100 um to 2.53 mm diameter, including tapered, gradient and interlocking-section designs, drawn from the FDM preforms, Demircali 2025

References:
- Fabrication of Fibers With Complex Features Using Thermal Drawing of 3D‐Printed Preforms (2025), doi:10.1002/admt.71150

Notes. Overlap: blk_constant_rate_caudal_segment_taper and blk_elephant_trunk_graded_stiffness_sections (programmed stiffness gradient), blk_overlapping_laminate_layer_jamming and blk_ovipositor_tongue_and_groove_valve_interlock (mating interlocking sections), and the route/spool bricks for the internal tendon. A brick would not reproduce the drawn fiber (0.1-2.5 mm is under FDM resolution); it would print the mating profiles directly at preform scale, which is why print_scale_mm is the preform's own reported 25 x 150 mm envelope and bio_scale_mm is the drawn-fiber range. Main doubt: the excerpt stops at about 20k characters, before the interlocking-fiber results, so the seam geometry, pitch and the stiffness gain when interlocked are only claimed in the abstract and introduction and are unverified - a template has to define them. The transferable, fully evidenced findings are the print-tolerance table (layer thickness vs dimensional scatter) and the filament choice lesson: semi-crystalline PP gave five times PC's tendon response, so expect big stiffness swings between PETG/PP-class and PLA/PC-class filaments at identical geometry. No embedded instructions in the fetched text.
