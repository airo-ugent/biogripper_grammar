---
id: blk_smoothed_elastomer_wipe_face_in_water
name: Smoothed elastomer wipe face in water
organism: None reported - FFF surface-finish and wet-loading studies; the bricks they
  bear on are wipe, scrape and brush faces
structure: 'No organism in the sources. The functional unit is the outer face of a
  printed elastomer element, which arrives ribbed: bead-following peak-to-valley roughness
  of 13.17-15.87 um and dimensional deviation of 260-420 um as printed.'
function: A smoother, tighter face lays down on a curved or concave surface without
  ratcheting over it, sheds water and soil instead of holding them in its grooves,
  and can itself be washed clean between jobs.
mechanism: 'Chemical smoothing in tetrahydrofuran after printing cut TPU surface roughness
  to 4.01-7.35 um, a 50-72 percent reduction, tightened dimensional deviation to 160-310
  um, and at the same time raised ultimate tensile strength 10-24 percent to 33.97-47.94
  MPa, so a wipe face gets smoother and stronger together rather than trading one
  for the other (Srinivasan 2026). What smoothing costs in grip friction is not measured
  in any of these hits, and the printed face''s roughness is anisotropic along the
  bead path, so which way the outer skin is laid down is a design knob. Under wet
  load a printed TPU element also gives: an FDM TPU 95A waterjet thruster rose from
  20 N static thrust at 1500 rpm to 170 N at 9000 rpm but fell behind proportionality
  at the top end, which the authors put partly down to elastic deflection of the printed
  impeller vanes under hydrodynamic and centrifugal load, with no abrupt instability
  across the range.'
bio_scale_mm:
- 8.0
- 20.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence:
- Tensile, roughness and dimensional-deviation specimens over a Box-Behnken sweep,
  then THF chemical smoothing, TPU by fused filament fabrication, Srinivasan 2026
- Waterjet thruster body and impeller, TPU 95A by FDM/FFF, static thrust bench test,
  Hasdiansah 2026
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: as-printed surface roughness Ra
  min: 13.17
  max: 15.87
  unit: um
  note: TPU FFF, 13.17 +/- 0.21 to 15.87 +/- 0.23 um (Srinivasan 2026)
- name: smoothed surface roughness Ra
  min: 4.01
  max: 7.35
  unit: um
  note: after THF smoothing, average drop 50-72 percent (Srinivasan 2026)
- name: dimensional deviation
  min: 160
  max: 420
  unit: um
  note: 260-420 um printed, 160-310 um smoothed (Srinivasan 2026); sets the tolerance
    a pad-to-frame interlock must be designed around
- name: ultimate tensile strength
  min: 30.24
  max: 47.94
  unit: MPa
  note: 30.24-40.30 as printed, 33.97-47.94 after smoothing (Srinivasan 2026)
- name: nozzle temperature
  min: 210
  max: 230
  unit: degC
  note: one of the three swept factors (Srinivasan 2026)
- name: layer thickness
  min: 200
  max: 400
  unit: um
  note: swept factor; the thinnest setting is also the hardest print (Lesmana 2025)
- name: print speed
  min: 30
  max: 50
  unit: mm/s
  note: swept factor (Srinivasan 2026)
- name: wet load carried by a printed TPU vane
  min: 20
  max: 170
  unit: N
  note: static thrust 1500-9000 rpm before non-proportional losses appeared, TPU 95A
    FDM (Hasdiansah 2026)
references:
- doi: 10.3390/polym18030391
  arxiv: null
  title: NSGA-II-Based Multi-Objective Optimization of Fused Filament Fabrication
    Process Parameters for TPU Parts with Chemical Smoothing
  year: 2026
  resolved: true
- doi: 10.30811/jpl.v24i4.9048
  arxiv: null
  title: Experimental evaluation of static thrust performance of an FDM-printed TPU
    95A waterjet thruster
  year: 2026
  resolved: true
- doi: 10.21009/jkem.10.1.2
  arxiv: null
  title: Analysis of the Effect of Print Speed and Layer Height on the Hardness of
    TPU-95A Filament 3D-Printed Products
  year: 2025
  resolved: true
- doi: 10.1007/s40964-023-00418-7
  arxiv: null
  title: The influence of printing parameters on the mechanical properties of 3D printed
    TPU-based elastomers
  year: 2023
  resolved: true
tags:
- wipe
- scrape
- clean
- brush
confidence: 0.7
status: rejected
restricted: false
notes: 'Second of two deliberately process cards from a materials-only seed; it is
  the printed-evidence companion that wipe and scrape faces need, and it overlaps
  blk_damselfly_seta_backed_squeegee_lamina, blk_human_palm_shear_sensing_wipe_pad,
  blk_lotus_leaf_micro_hair_self_cleaning_skin and pad_plain rather than replacing
  any of them. The THF smoothing step is a solvent bath with ventilation and PPE requirements,
  so it is a bench process bolted onto the print, not a slicer setting - worth stating
  before this becomes a template step, and no friction data exists for the smoothed
  face, which is the obvious follow-up measurement. Hasdiansah 2026 is a marine thruster,
  not a gripper; I use it only as evidence that a printed TPU 95A element deforms
  elastically and stays stable under sustained wet loading. Scales are proposals:
  bio_scale_mm is the mammalian pad this face sits on (unsourced), print_scale_mm
  30-80 mm is a wipe/scrape face; the source specimens are bars and coupons, so Ra
  at the pad scale was not directly measured there.'
provenance:
  query: TPU 95A mechanical properties fused filament fabrication
  seed: t024
  source: openalex
  worker: t024
  batch: 2
---

# Smoothed elastomer wipe face in water

Organism: None reported - FFF surface-finish and wet-loading studies; the bricks they bear on are wipe, scrape and brush faces.

Structure. No organism in the sources. The functional unit is the outer face of a printed elastomer element, which arrives ribbed: bead-following peak-to-valley roughness of 13.17-15.87 um and dimensional deviation of 260-420 um as printed.

Function. A smoother, tighter face lays down on a curved or concave surface without ratcheting over it, sheds water and soil instead of holding them in its grooves, and can itself be washed clean between jobs.

Mechanism. Chemical smoothing in tetrahydrofuran after printing cut TPU surface roughness to 4.01-7.35 um, a 50-72 percent reduction, tightened dimensional deviation to 160-310 um, and at the same time raised ultimate tensile strength 10-24 percent to 33.97-47.94 MPa, so a wipe face gets smoother and stronger together rather than trading one for the other (Srinivasan 2026). What smoothing costs in grip friction is not measured in any of these hits, and the printed face's roughness is anisotropic along the bead path, so which way the outer skin is laid down is a design knob. Under wet load a printed TPU element also gives: an FDM TPU 95A waterjet thruster rose from 20 N static thrust at 1500 rpm to 170 N at 9000 rpm but fell behind proportionality at the top end, which the authors put partly down to elastic deflection of the printed impeller vanes under hydrodynamic and centrifugal load, with no abrupt instability across the range.

Scale: organism 8 to 20 mm; proposed brick 30 to 80 mm.

FDM evidence:
- Tensile, roughness and dimensional-deviation specimens over a Box-Behnken sweep, then THF chemical smoothing, TPU by fused filament fabrication, Srinivasan 2026
- Waterjet thruster body and impeller, TPU 95A by FDM/FFF, static thrust bench test, Hasdiansah 2026

References:
- NSGA-II-Based Multi-Objective Optimization of Fused Filament Fabrication Process Parameters for TPU Parts with Chemical Smoothing (2026), doi:10.3390/polym18030391
- Experimental evaluation of static thrust performance of an FDM-printed TPU 95A waterjet thruster (2026), doi:10.30811/jpl.v24i4.9048
- Analysis of the Effect of Print Speed and Layer Height on the Hardness of TPU-95A Filament 3D-Printed Products (2025), doi:10.21009/jkem.10.1.2
- The influence of printing parameters on the mechanical properties of 3D printed TPU-based elastomers (2023), doi:10.1007/s40964-023-00418-7

Notes. Second of two deliberately process cards from a materials-only seed; it is the printed-evidence companion that wipe and scrape faces need, and it overlaps blk_damselfly_seta_backed_squeegee_lamina, blk_human_palm_shear_sensing_wipe_pad, blk_lotus_leaf_micro_hair_self_cleaning_skin and pad_plain rather than replacing any of them. The THF smoothing step is a solvent bath with ventilation and PPE requirements, so it is a bench process bolted onto the print, not a slicer setting - worth stating before this becomes a template step, and no friction data exists for the smoothed face, which is the obvious follow-up measurement. Hasdiansah 2026 is a marine thruster, not a gripper; I use it only as evidence that a printed TPU 95A element deforms elastically and stays stable under sustained wet loading. Scales are proposals: bio_scale_mm is the mammalian pad this face sits on (unsourced), print_scale_mm 30-80 mm is a wipe/scrape face; the source specimens are bars and coupons, so Ra at the pad scale was not directly measured there.
