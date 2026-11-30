---
id: blk_fdm_re_entrant_auxetic_crushing_core
name: FDM re-entrant auxetic crushing core
organism: None named (the review cites cork and sponge only as general natural inspiration)
structure: 'A re-entrant honeycomb: straight ligaments of height h joined to inclined
  ligaments of length l and thickness t at an internal angle above 180 degrees, repeated
  as a unit cell and extruded as a prism by FDM. Variants split ligaments to lower
  node connectivity, add ligaments parallel or perpendicular to the straight ones,
  hybridise with ordinary cells, or grade cell size through the part.'
function: Mechanically the cell narrows sideways under axial compression and widens
  under tension, and its row-by-row collapse gives the long flat plateau where impact
  energy is absorbed. For a gripper that is a crushable, conforming backing inside
  a fingertip or finger segment rather than a biological function; the review's applications
  are implants, automotive and sport goods.
mechanism: Compression first bends the inclined struts elastically; at their critical
  stress the cell collapses near the joint by plastic-hinge formation, and where the
  Euler buckling load is exceeded the walls buckle instead, so failure is bending-dominated.
  Rows then collapse in travelling deformation waves (double-horizontal-V shifting
  to Z when loaded perpendicular to the straight strut), which makes the peak-valley
  oscillation of the plateau until cell contact starts densification. Loading parallel
  to the straight ligaments gives higher stiffness and yield stress but a shorter,
  less stable plateau, and thicker walls raise yield stress while causing early densification
  and lower total energy absorption, so thin walls are preferred.
bio_scale_mm:
- 2.0
- 100.0
print_scale_mm:
- 25.0
- 90.0
fdm_evidence:
- Re-entrant auxetic honeycombs and their hybrid, graded and sandwich-core variants,
  FDM extruded polymer, quasi-static energy absorption, Choudhry 2023
- Cuboidal body-centred-cubic lattices at 5%, 10% and 15% relative density, ABS filament,
  Parodo 2025
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: re-entrant internal angle
  min: 180
  max: null
  unit: deg
  note: above 180 deg is what makes a cell re-entrant; the angle's pull on normalized
    modulus is strongest at small re-entrant angle for parallel loading and fades
    at large angle (Choudhry 2023). Numeric sweep values are not in the text I read.
- name: aspect ratio alpha = h/l
  min: null
  max: null
  unit: ratio
  note: straight-ligament height over inclined-ligament length; one of the two key
    tailoring parameters (Choudhry 2023)
- name: ligament thickness t
  min: null
  max: null
  unit: mm
  note: raises stiffness and yield sharply and shortens the useful stroke; keep walls
    thin (Choudhry 2023)
- name: straight ligament height h
  min: null
  max: null
  unit: mm
  note: sets cell height and plateau length; absolute values not reported in the text
    I read
- name: inclined ligament length l
  min: null
  max: null
  unit: mm
  note: paired with h through alpha (Choudhry 2023)
- name: loading direction
  min: null
  max: null
  unit: deg
  note: perpendicular to the straight ligament gives a wider elastic regime and lower
    yield stress, desirable for a soft contact; parallel gives higher stiffness and
    a bumpier plateau
- name: node connectivity
  min: null
  max: null
  unit: count
  note: lowered by splitting ligaments; a lever for plateau stress without adding
    mass
- name: relative density
  min: 10
  max: null
  unit: '%'
  note: grows mainly through wall thickness at fixed geometry (Choudhry 2023); 5%
    printed with strut waviness and layer misalignment in ABS, so keep a gripper brick
    at about 10% or above (Parodo 2025)
references:
- doi: 10.1007/s11665-023-08243-3
  arxiv: null
  title: 'Energy Absorption Characteristics of Fused Deposition Modeling 3D Printed
    Auxetic Re-entrant Structures: A Review'
  year: 2023
  resolved: true
- doi: 10.3390/ma18071679
  arxiv: null
  title: Evaluation of the Accuracy of a Fused Deposition Modeling Process in the
    Production of Low-Density ABS Lattice Structures
  year: 2025
  resolved: true
tags:
- conform
- stiffen
- grasp
confidence: 0.8
status: verified
restricted: false
notes: 'Overlap: repeats the mechanism of library bricks ''Re-entrant auxetic bending
  shell'' and ''Auxetic lattice orientation-tuned caging finger''. Its value is printed
  evidence and design levers those cards do not carry: loading-direction asymmetry,
  wall-thickness penalty, node connectivity via split ligaments, and the alpha = h/l
  tailoring pair, all from a 2023 FDM-specific review. No organism is reported, so
  bio_scale_mm [2, 100] is my assumed unit-cell-to-coupon span; the readable portion
  of the review gives dimensionless and geometric definitions but no absolute cell
  sizes, so treat those numbers as proposal, not measurement. Parodo 2025 used ABS,
  not TPU or PETG, and is cited only for the low-relative-density printing floor.
  Full text read was truncated at 20,000 characters (roughly through section 2.2.1),
  so hybrid, graded and sandwich details come from headings and the introduction only.'
provenance:
  query: printed hair structures fused deposition modeling TPU
  seed: t011
  source: s2
  worker: t011
  batch: 2
---

# FDM re-entrant auxetic crushing core

Organism: None named (the review cites cork and sponge only as general natural inspiration).

Structure. A re-entrant honeycomb: straight ligaments of height h joined to inclined ligaments of length l and thickness t at an internal angle above 180 degrees, repeated as a unit cell and extruded as a prism by FDM. Variants split ligaments to lower node connectivity, add ligaments parallel or perpendicular to the straight ones, hybridise with ordinary cells, or grade cell size through the part.

Function. Mechanically the cell narrows sideways under axial compression and widens under tension, and its row-by-row collapse gives the long flat plateau where impact energy is absorbed. For a gripper that is a crushable, conforming backing inside a fingertip or finger segment rather than a biological function; the review's applications are implants, automotive and sport goods.

Mechanism. Compression first bends the inclined struts elastically; at their critical stress the cell collapses near the joint by plastic-hinge formation, and where the Euler buckling load is exceeded the walls buckle instead, so failure is bending-dominated. Rows then collapse in travelling deformation waves (double-horizontal-V shifting to Z when loaded perpendicular to the straight strut), which makes the peak-valley oscillation of the plateau until cell contact starts densification. Loading parallel to the straight ligaments gives higher stiffness and yield stress but a shorter, less stable plateau, and thicker walls raise yield stress while causing early densification and lower total energy absorption, so thin walls are preferred.

Scale: organism 2 to 100 mm; proposed brick 25 to 90 mm.

FDM evidence:
- Re-entrant auxetic honeycombs and their hybrid, graded and sandwich-core variants, FDM extruded polymer, quasi-static energy absorption, Choudhry 2023
- Cuboidal body-centred-cubic lattices at 5%, 10% and 15% relative density, ABS filament, Parodo 2025

References:
- Energy Absorption Characteristics of Fused Deposition Modeling 3D Printed Auxetic Re-entrant Structures: A Review (2023), doi:10.1007/s11665-023-08243-3
- Evaluation of the Accuracy of a Fused Deposition Modeling Process in the Production of Low-Density ABS Lattice Structures (2025), doi:10.3390/ma18071679

Notes. Overlap: repeats the mechanism of library bricks 'Re-entrant auxetic bending shell' and 'Auxetic lattice orientation-tuned caging finger'. Its value is printed evidence and design levers those cards do not carry: loading-direction asymmetry, wall-thickness penalty, node connectivity via split ligaments, and the alpha = h/l tailoring pair, all from a 2023 FDM-specific review. No organism is reported, so bio_scale_mm [2, 100] is my assumed unit-cell-to-coupon span; the readable portion of the review gives dimensionless and geometric definitions but no absolute cell sizes, so treat those numbers as proposal, not measurement. Parodo 2025 used ABS, not TPU or PETG, and is cited only for the low-relative-density printing floor. Full text read was truncated at 20,000 characters (roughly through section 2.2.1), so hybrid, graded and sandwich details come from headings and the introduction only.
