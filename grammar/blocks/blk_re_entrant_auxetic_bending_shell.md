---
id: blk_re_entrant_auxetic_bending_shell
name: Re-entrant auxetic bending shell
organism: None in source — engineered negative-Poisson-ratio (auxetic) re-entrant
  honeycomb
structure: Two curved half-shells that button together over a limb (forearm and upper-arm
  halves, so the elbow joint stays free) printed with inward-pointing bow-tie cell
  walls instead of a solid sheet. Wall thickness was varied at 1, 2 and 4 mm against
  a solid-pattern control.
function: No animal function (not a biological structure). In the machine it is an
  outer skin that bends easily around a moving joint while still carrying compression
  and impact, and is lighter and quicker to print than a solid cover.
mechanism: The re-entrant cells have inward-facing hinge angles, so axial stretch
  rotates them open and the wall thickens laterally (negative Poisson's ratio); in
  three-point bending the cells unfold toward the bend, needing less stress than a
  solid wall at the same thickness. Under compression the cells close and the wall
  bulks elastically before collapse, which is where it beat the solid pattern in load-bearing.
  The auxetic effect strengthens as the inward cell angle gets smaller, and the cell
  is not symmetric, so its response differs by direction.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence:
- Forearm and upper-arm exterior shells with re-entrant and solid patterns, Shore
  95A eTPU filament, 0.4 mm nozzle with 20% zigzag infill, Chowdhury 2024
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: shell wall thickness
  min: 1
  max: 4
  unit: mm
  note: 2 mm re-entrant was best across bending, tension and compression; 1 mm left
    no room for infill (only inner and outer skins, 8 layers), 4 mm = 32 layers
- name: cell pattern
  min: null
  max: null
  unit: null
  note: re-entrant bow-tie vs solid; re-entrant bent with less stress and needed less
    force to reach maximum strain
- name: re-entrant inward angle
  min: null
  max: null
  unit: deg
  note: source states smaller inward angles give stronger auxetic behaviour but reports
    no value
- name: panel length
  min: 130
  max: 190
  unit: mm
  note: forearm 165 x 130 mm, upper arm 190 x 155 mm on a 1360 mm humanoid
- name: infill density
  min: 20
  max: 20
  unit: '%'
  note: zigzag pattern; nozzle 225 C, bed 65 C, 60 mm/s
- name: bending test span
  min: 75
  max: 75
  unit: mm
  note: three-point bending at 2 mm/min; tensile at 25 mm/min, compression at 10 mm/min
    with a 40 mm gauge
references:
- doi: 10.3390/polym16070988
  arxiv: null
  title: Characterization of Exterior Parts for 3D-Printed Humanoid Robot Arm with
    Various Patterns and Thicknesses
  year: 2024
  resolved: true
tags:
- conform
confidence: 0.8
status: verified
restricted: false
notes: 'Second non-biological card, flagged: the source names no organism, so treat
  it as FDM print evidence for a distributed-flexure wall rather than a bio-block.
  bio_scale_mm [0,0] because there is no organism. print_scale_mm [40,120]: the paper
  printed 130-190 mm humanoid limb covers; I scaled to finger/wrist-brick size but
  kept the load-bearing finding (2 mm re-entrant wall) unchanged since it is a wall-thickness
  result, not a panel-size result. Overlap: pad_plain and flexure both cover compliant
  bending walls — this adds the reference that a re-entrant lattice printed in 95A
  TPU bends with less stress than a solid wall at 1-4 mm, plus a new printable wall-thickness
  datum. The same paper cites a 3D-printed finger comparison (cap vs re-entrant) where
  re-entrant fingers were easier to bend and better for grabbing, which is the gripper-relevant
  claim, but that cited source was not read.'
provenance:
  query: telescoping mechanism 3D printed robot arm
  seed: s140
  source: s2
  worker: s140
  batch: 1
---

# Re-entrant auxetic bending shell

Organism: None in source — engineered negative-Poisson-ratio (auxetic) re-entrant honeycomb.

Structure. Two curved half-shells that button together over a limb (forearm and upper-arm halves, so the elbow joint stays free) printed with inward-pointing bow-tie cell walls instead of a solid sheet. Wall thickness was varied at 1, 2 and 4 mm against a solid-pattern control.

Function. No animal function (not a biological structure). In the machine it is an outer skin that bends easily around a moving joint while still carrying compression and impact, and is lighter and quicker to print than a solid cover.

Mechanism. The re-entrant cells have inward-facing hinge angles, so axial stretch rotates them open and the wall thickens laterally (negative Poisson's ratio); in three-point bending the cells unfold toward the bend, needing less stress than a solid wall at the same thickness. Under compression the cells close and the wall bulks elastically before collapse, which is where it beat the solid pattern in load-bearing. The auxetic effect strengthens as the inward cell angle gets smaller, and the cell is not symmetric, so its response differs by direction.

Scale: organism 0 to 0 mm; proposed brick 40 to 120 mm.

FDM evidence:
- Forearm and upper-arm exterior shells with re-entrant and solid patterns, Shore 95A eTPU filament, 0.4 mm nozzle with 20% zigzag infill, Chowdhury 2024

References:
- Characterization of Exterior Parts for 3D-Printed Humanoid Robot Arm with Various Patterns and Thicknesses (2024), doi:10.3390/polym16070988

Notes. Second non-biological card, flagged: the source names no organism, so treat it as FDM print evidence for a distributed-flexure wall rather than a bio-block. bio_scale_mm [0,0] because there is no organism. print_scale_mm [40,120]: the paper printed 130-190 mm humanoid limb covers; I scaled to finger/wrist-brick size but kept the load-bearing finding (2 mm re-entrant wall) unchanged since it is a wall-thickness result, not a panel-size result. Overlap: pad_plain and flexure both cover compliant bending walls — this adds the reference that a re-entrant lattice printed in 95A TPU bends with less stress than a solid wall at 1-4 mm, plus a new printable wall-thickness datum. The same paper cites a 3D-printed finger comparison (cap vs re-entrant) where re-entrant fingers were easier to bend and better for grabbing, which is the gripper-relevant claim, but that cited source was not read.
