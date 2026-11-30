---
id: blk_heel_pad_compartmented_lattice
name: Heel-pad compartmented lattice
organism: Mammalia plantar/digital fat pad (heel and footpad cushions)
structure: Load-bearing skin over a cushion of adipose tissue split into many small
  closed chambers by fibre septa oriented along the load path, with the cell size
  and density varying from place to place and a graded trabecular layer underneath.
function: It absorbs and returns energy at every footfall, spreads and tailors pressure
  across the contact patch, and lets the pad bulge outward to grip curved ground without
  permanent flattening.
mechanism: 'Each chamber acts as an independent compliant cell: soft at low load,
  then progressively stiffening as the walls buckle and the cells densify, which gives
  a long plateau and high hysteresis while elastic recovery keeps the pad''s resting
  shape. Grading cell size through the thickness controls where collapse starts and
  stops, and per-site tuning matches local stiffness to the local pressure. A printed
  pad of hexagonal or gyroid TPU lattice reproduces the same chamber behaviour cell
  by cell.'
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence:
- Homogeneous and functionally graded hexagonal TPU 98A lattice specimens (38 x 30
  x 34 mm) printed by FDM and cycled in quasi-static compression to 20 mm, with energy
  absorption and rebound metrics, Wu 2026
- Face-centred-cubic TPU (MM-3520 shape-memory polyurethane) lattice cubes printed
  by fused deposition modeling, with layer thickness, nozzle temperature and print
  speed varied and compressive peak stress measured, Ameen 2024
- Gyroid TPU, foamed eTPU and PEBA cubes printed by material extrusion at 30/40/50/70%
  infill and tested for wear and compression, Li 2026
- Extrusion-printed TPU lattice samples characterised in compression and used to build
  a pressure cushion whose regions are assigned different lattice stiffnesses, de
  la Rosa 2024
other_print_evidence: []
actuation:
- passive
- host_jaw
- pneumatic
parameters:
- name: cell side length
  min: 1.125
  max: 4.04
  unit: mm
  note: five-layer gradient ran 4.04 to 1.73 mm descending; symmetric gradient ran
    1.125-1.875 mm
- name: cell wall thickness
  min: 0.5
  max: 0.5
  unit: mm
  note: constant across all Wu 2026 specimens; printable with a 0.4 mm nozzle
- name: relative density
  min: 30
  max: 70
  unit: '%'
  note: Li 2026 gyroid infill sweep; highest density gave the lowest wear rate (0.33%
    for PEBA at 70%)
- name: gradient layers
  min: 1
  max: 5
  unit: count
  note: homogeneous vs 5-level through-thickness gradient vs centrally symmetric gradient
- name: pad thickness
  min: 10
  max: 34
  unit: mm
  note: 34 mm specimen height compressed 20 mm, i.e. about 60% stroke before densification
- name: layer height
  min: 0.1
  max: 0.3
  unit: mm
  note: 0.1 mm gave best layer adhesion and lowest porosity in TPU lattices (Ameen
    2024); 0.3 mm gave the most elastomer-like curve
- name: nozzle temperature
  min: 210
  max: 230
  unit: C
  note: with 20-40 mm/s speeds; hotter plus thinner layers raised strength, cooler
    plus thicker layers softened the response
- name: print speed
  min: 20
  max: 80
  unit: mm/s
  note: Wu 2026 used 80 mm/s perimeter and 40 mm/s infill at 220 C; slower infill
    improves wall fusion in soft TPU
references:
- doi: 10.1038/s41598-026-36271-1
  arxiv: null
  title: Energy absorption and rebound behavior of 3D-printed TPU lattice structures
  year: 2026
  resolved: true
- doi: 10.1108/rpj-08-2023-0287
  arxiv: null
  title: Design and characterization of 3D-printed TPU-based lattice structures. Application
    to methodology for the design of personalized therapeutic products
  year: 2024
  resolved: true
- doi: 10.29194/njes.27030336
  arxiv: null
  title: Microstructure and Compressive Peak Stress Analyses of 3D Printed TPU MM-3520
  year: 2024
  resolved: true
- doi: 10.1016/j.isci.2026.115868
  arxiv: null
  title: Effects of gyroid lattice relative density on wear and mechanical performance
    of 3D printed TPU and flexible nylon for footwear
  year: 2026
  resolved: true
tags:
- conform
- grasp
- wipe
- stiffen
confidence: 0.85
status: merged
restricted: false
notes: 'Overlap: gives pad_plain a parameterised interior (graded cellular cushion)
  rather than a new shape; distinct from pad_scales (friction) and from tip_bistable
  (snap-through). This is the strongest printed-evidence card of the seed: four independent
  FDM studies of TPU lattices in compression. Weakness: all four papers are pure engineering
  studies and none names the heel-pad biology; the match is architectural (independent
  cells, graded stiffness, high recovery), so the anatomy is my framing and needs
  a zoology citation before promotion. Note also that Wu 2026 cites a bio-inspired
  fibre-reinforced cellular structure (Ghorbani et al.) that I did not retrieve -
  a lead, not a reference. Geometry detail not listed above: the hexagonal cells use
  a 120 degree interior angle and transverse beams between layers, and the one specimen
  printed without those beams failed in irregular diagonal shear, so internal beams
  are a strength feature worth keeping in a template. de la Rosa 2024 is the clearest
  design recipe: assign each lattice cell an independent stiffness to hit a measured
  pressure map, which transfers directly to pressing a wiping pad evenly against a
  concave surface. print_scale_mm 20-45 mm chosen from the 38 x 30 mm printed footprints
  scaled down to a gripper pad.'
provenance:
  query: soft fingertip lattice 3D printed TPU
  seed: s051
  source: s2
  worker: s051
  batch: 1
---

# Heel-pad compartmented lattice

Organism: Mammalia plantar/digital fat pad (heel and footpad cushions).

Structure. Load-bearing skin over a cushion of adipose tissue split into many small closed chambers by fibre septa oriented along the load path, with the cell size and density varying from place to place and a graded trabecular layer underneath.

Function. It absorbs and returns energy at every footfall, spreads and tailors pressure across the contact patch, and lets the pad bulge outward to grip curved ground without permanent flattening.

Mechanism. Each chamber acts as an independent compliant cell: soft at low load, then progressively stiffening as the walls buckle and the cells densify, which gives a long plateau and high hysteresis while elastic recovery keeps the pad's resting shape. Grading cell size through the thickness controls where collapse starts and stops, and per-site tuning matches local stiffness to the local pressure. A printed pad of hexagonal or gyroid TPU lattice reproduces the same chamber behaviour cell by cell.

Scale: organism 10 to 60 mm; proposed brick 20 to 45 mm.

FDM evidence:
- Homogeneous and functionally graded hexagonal TPU 98A lattice specimens (38 x 30 x 34 mm) printed by FDM and cycled in quasi-static compression to 20 mm, with energy absorption and rebound metrics, Wu 2026
- Face-centred-cubic TPU (MM-3520 shape-memory polyurethane) lattice cubes printed by fused deposition modeling, with layer thickness, nozzle temperature and print speed varied and compressive peak stress measured, Ameen 2024
- Gyroid TPU, foamed eTPU and PEBA cubes printed by material extrusion at 30/40/50/70% infill and tested for wear and compression, Li 2026
- Extrusion-printed TPU lattice samples characterised in compression and used to build a pressure cushion whose regions are assigned different lattice stiffnesses, de la Rosa 2024

References:
- Energy absorption and rebound behavior of 3D-printed TPU lattice structures (2026), doi:10.1038/s41598-026-36271-1
- Design and characterization of 3D-printed TPU-based lattice structures. Application to methodology for the design of personalized therapeutic products (2024), doi:10.1108/rpj-08-2023-0287
- Microstructure and Compressive Peak Stress Analyses of 3D Printed TPU MM-3520 (2024), doi:10.29194/njes.27030336
- Effects of gyroid lattice relative density on wear and mechanical performance of 3D printed TPU and flexible nylon for footwear (2026), doi:10.1016/j.isci.2026.115868

Notes. Overlap: gives pad_plain a parameterised interior (graded cellular cushion) rather than a new shape; distinct from pad_scales (friction) and from tip_bistable (snap-through). This is the strongest printed-evidence card of the seed: four independent FDM studies of TPU lattices in compression. Weakness: all four papers are pure engineering studies and none names the heel-pad biology; the match is architectural (independent cells, graded stiffness, high recovery), so the anatomy is my framing and needs a zoology citation before promotion. Note also that Wu 2026 cites a bio-inspired fibre-reinforced cellular structure (Ghorbani et al.) that I did not retrieve - a lead, not a reference. Geometry detail not listed above: the hexagonal cells use a 120 degree interior angle and transverse beams between layers, and the one specimen printed without those beams failed in irregular diagonal shear, so internal beams are a strength feature worth keeping in a template. de la Rosa 2024 is the clearest design recipe: assign each lattice cell an independent stiffness to hit a measured pressure map, which transfers directly to pressing a wiping pad evenly against a concave surface. print_scale_mm 20-45 mm chosen from the 38 x 30 mm printed footprints scaled down to a gripper pad.
