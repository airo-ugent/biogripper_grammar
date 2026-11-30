---
id: blk_printed_pla_hook_retaining_a_loop
name: Printed PLA hook retaining a loop
organism: none (single-piece 3D-printed mask tension-release band, cord-retention
  hook)
structure: An open J- or L-shaped hook printed in one piece with a flat band 0.4-4.0
  mm thick at 100% infill and 0.2 mm layers, with an elastic shank whose throat a
  cord or loop strap snaps behind; one of the seven styles studied is a flexible mask
  hook only 0.4-1.0 mm thick.
function: It holds a fixed tensile load with a cord or elastic loop caught behind
  the throat and lets the wearer release it by hand; on a gripper it is the tool-free
  catch that keeps a microfibre sleeve or a wiping strap on a printed fingertip.
mechanism: The loop rides over the hook tip by elastically bending the shank and then
  seats in the throat, so retention comes from shank stiffness and hook size, not
  from adhesion. Load capacity rises with band and hook thickness while contact pressure
  rises with it too; a hook that is too thin levers open under load and sheds the
  loop, which the authors saw as thin bands surviving the pull test yet slipping off
  more often. Print direction governs root strength because the hook is loaded across
  the bead interface.
bio_scale_mm:
- 0.4
- 4.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence:
- seven mask tension-release band designs including a flexible mask hook, PLA (3.0
  mm filament, material-extrusion C52 printer, 0.2 mm layer height, 100% fill, 40
  mm/s, 220 C nozzle, 45 C bed), Su 2022
other_print_evidence: []
actuation:
- passive
parameters:
- name: band_thickness_mm
  min: 0.4
  max: 4.0
  unit: mm
  note: Table 1 range across the seven printed bands
- name: hook_wall_thickness_mm
  min: 0.4
  max: 1.0
  unit: mm
  note: thickness of the flexible-mask-hook style that worked as a hook
- name: layer_height_mm
  min: 0.2
  max: 0.2
  unit: mm
  note: as printed
- name: infill_pct
  min: 100
  max: 100
  unit: '%'
  note: solid parts only; the strength/retention trade-off is a wall-thickness effect
- name: service_load_n
  min: 0.98
  max: 10.0
  unit: N
  note: 0.1 kgf pre-force on the tensile rig up to the 10 N axial load used in the
    finite-element model
- name: tensile_rate_mm_per_min
  min: 100
  max: 100
  unit: mm/min
  note: failure-test speed
- name: print_time_min
  min: 7
  max: 35
  unit: min
  note: per band, ten copies each
- name: hook_size_mm
  min: null
  max: null
  unit: mm
  note: the paper states the size of the band hook affects the magnitude of the external
    force but the numeric hook dimensions and per-group breaking strengths fall past
    the 20k-character excerpt
references:
- doi: 10.3390/s22155897
  arxiv: null
  title: Evaluations of 3D-Printed Surgical Mask Tension Release Bands for Common
    COVID-19 Use with Biomechanics, Sensor Array System, and Finite Element Analysis
  year: 2022
  resolved: true
tags:
- lock
- wrap
- clean
confidence: 0.85
status: parked
restricted: false
notes: 'Not one of the four already-carded snap mechanisms; the action here is hook-and-loop
  capture, not snap-through, so no duplication rule applies. Measured and reported
  values: band thickness 0.4-4.0 mm, layer height 0.2 mm, 100% fill, 40 mm/s, nozzle
  220 C, bed 45 C, 3.0 mm PLA; tensile pre-force 0.1 kgf (about 0.98 N) at 100 mm/min;
  FEA axial load 10 N with PLA Young''s modulus 3149 MPa and Poisson ratio 0.36, 0.6
  mm tetrahedral mesh, 5% convergence criterion; face pressure from a Tekscan F-Socket
  9811 array (25 psi range) on a 60 cm dummy head with a 175 x 95 mm mask, ten readings
  per style; print times 7-35 min and part masses 0.12-0.49 g from the garbled Table
  2 (read that pair with caution). Qualitative results that matter for us: thick bands
  put more pressure on the face but had greater structural strength, thin bands did
  not break easily but their loops slipped off more often, and hook size set the force
  magnitude. bio_scale_mm is the printed band/hook thickness range because the source
  reports no other functional-unit size; print_scale_mm 30-60 mm is my choice for
  a strap tab long enough to wrap a fingertip segment, and in TPU rather than PLA
  it would be a shorter, thicker hook. Residual gap: no per-hook retention force in
  Newtons is recoverable from the excerpt.'
provenance:
  query: 3D printed hook and loop fastener
  seed: h003
  source: s2
  worker: h003
  batch: 4
---

# Printed PLA hook retaining a loop

Organism: none (single-piece 3D-printed mask tension-release band, cord-retention hook).

Structure. An open J- or L-shaped hook printed in one piece with a flat band 0.4-4.0 mm thick at 100% infill and 0.2 mm layers, with an elastic shank whose throat a cord or loop strap snaps behind; one of the seven styles studied is a flexible mask hook only 0.4-1.0 mm thick.

Function. It holds a fixed tensile load with a cord or elastic loop caught behind the throat and lets the wearer release it by hand; on a gripper it is the tool-free catch that keeps a microfibre sleeve or a wiping strap on a printed fingertip.

Mechanism. The loop rides over the hook tip by elastically bending the shank and then seats in the throat, so retention comes from shank stiffness and hook size, not from adhesion. Load capacity rises with band and hook thickness while contact pressure rises with it too; a hook that is too thin levers open under load and sheds the loop, which the authors saw as thin bands surviving the pull test yet slipping off more often. Print direction governs root strength because the hook is loaded across the bead interface.

Scale: organism 0.4 to 4 mm; proposed brick 30 to 60 mm.

FDM evidence:
- seven mask tension-release band designs including a flexible mask hook, PLA (3.0 mm filament, material-extrusion C52 printer, 0.2 mm layer height, 100% fill, 40 mm/s, 220 C nozzle, 45 C bed), Su 2022

References:
- Evaluations of 3D-Printed Surgical Mask Tension Release Bands for Common COVID-19 Use with Biomechanics, Sensor Array System, and Finite Element Analysis (2022), doi:10.3390/s22155897

Notes. Not one of the four already-carded snap mechanisms; the action here is hook-and-loop capture, not snap-through, so no duplication rule applies. Measured and reported values: band thickness 0.4-4.0 mm, layer height 0.2 mm, 100% fill, 40 mm/s, nozzle 220 C, bed 45 C, 3.0 mm PLA; tensile pre-force 0.1 kgf (about 0.98 N) at 100 mm/min; FEA axial load 10 N with PLA Young's modulus 3149 MPa and Poisson ratio 0.36, 0.6 mm tetrahedral mesh, 5% convergence criterion; face pressure from a Tekscan F-Socket 9811 array (25 psi range) on a 60 cm dummy head with a 175 x 95 mm mask, ten readings per style; print times 7-35 min and part masses 0.12-0.49 g from the garbled Table 2 (read that pair with caution). Qualitative results that matter for us: thick bands put more pressure on the face but had greater structural strength, thin bands did not break easily but their loops slipped off more often, and hook size set the force magnitude. bio_scale_mm is the printed band/hook thickness range because the source reports no other functional-unit size; print_scale_mm 30-60 mm is my choice for a strap tab long enough to wrap a fingertip segment, and in TPU rather than PLA it would be a shorter, thicker hook. Residual gap: no per-hook retention force in Newtons is recoverable from the excerpt.
