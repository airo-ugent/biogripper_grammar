---
id: blk_directional_stiffness_flexure_module
name: Directional-stiffness flexure module stack
organism: None reported (CRAFT is an engineered module library, not a biological study).
  The nearest animal analogue - orthogonal circular and longitudinal muscle plies
  in an annelid body wall, stiff axially and compliant across - is my own suggestion
  and is not read in any source in this batch.
structure: CRAFT is six interchangeable segment designs (low, medium, high, directional,
  uni-directional and extensible stiffness), each 48 mm tall at 32 mm diameter, all
  built from the same flexure elements and disk-ring assemblies but with different
  numbers and orientations of flexures. Tendons run through the disc stack of whatever
  sequence is assembled, and modules can be pulled, swapped or reordered without disassembling
  the robot.
function: A slender probe reaching into a slot or around a corner must bend in the
  working plane while resisting gravity sag and out-of-plane twist, which is what
  the directional and uni-directional modules provide. Ordering stiff modules proximally
  and compliant ones distally programs a stiffness profile along the reach without
  redesigning or reprinting any part.
mechanism: The uni-directional module shows more than an order-of-magnitude difference
  in bending stiffness between orthogonal axes while having the highest axial rigidity
  in the library (EA = 1150.19 N), so it bends in one plane only and otherwise behaves
  like a column. On the 816 mm wing-inspection probe (12 high-, 2 medium-, 3 low-stiffness
  modules), swapping the tip and middle modules for directional and uni-directional
  ones cut combined self-weight sag from about 55 mm to 33 mm, i.e. 41 %, at zero
  tendon tension and with no change to actuation or control. Across the library bending
  rigidity spans EI = 0.00078-0.028 N m2, so the stiffness gradient of a reaching
  probe is selected by module choice and order rather than by geometry redesign.
bio_scale_mm:
- 32.0
- 48.0
print_scale_mm:
- 16.0
- 48.0
fdm_evidence: []
other_print_evidence:
- Modular tendon-driven continuum segments described only as '3D-printed' - material
  and process not stated in the readable text, Dewi 2026
actuation:
- tendon
- passive
parameters:
- name: module height
  min: 48
  max: 48
  unit: mm
  note: common to the library
- name: module diameter
  min: 32
  max: 32
  unit: mm
  note: common to the library
- name: bending rigidity EI
  min: 0.00078
  max: 0.028
  unit: N m^2
  note: extensible module to high-stiffness module; more than an order of magnitude
    span
- name: axial rigidity EA
  min: 6.8
  max: 1150.19
  unit: N
  note: extensible module to uni-directional module
- name: torsional rigidity GJ
  min: null
  max: 0.38
  unit: N m/rad
  note: upper value is the high-stiffness module; the low-stiffness module is reported
    only as comparable to the extensible module
- name: bending anisotropy ratio (orthogonal axes)
  min: 10
  max: null
  unit: x
  note: '''more than an order of magnitude'' for the uni-directional module; the exact
    ratio is not tabulated in the readable text'
- name: modules per segment
  min: 2
  max: 12
  unit: count
  note: tip / middle / base of the 816 mm probe
- name: self-weight sag of an 816 mm probe
  min: 33
  max: 55
  unit: mm
  note: after vs before directional and uni-directional substitution, zero tendon
    tension
references:
- doi: 10.1038/s44182-026-00107-x
  arxiv: null
  title: 'CRAFT: a 3D-printed modular design library for task-specific continuum robots'
  year: 2026
  resolved: true
tags:
- reach
- stiffen
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: the graded proximal-to-distal stiffness idea is already carried by
  blk_graded_joint_wrap_stiffness_taper, ''Allometric caudal bending-strength gradient'',
  ''Regional neck flexibility gradient'' and the ''flexure'' brick; what is new here
  is the discretised, experimentally tabulated stiffness vocabulary (EI, EA, GJ per
  module) and the anisotropic/uni-planar bending module, which is the corner-and-gap-reach
  content. NO FDM LINE ON PURPOSE: the source says ''3D-printed'' and ''inexpensive
  components'' but never names filament or a fused-filament process in the text available,
  so per the rules it goes to other_print_evidence only. bio_scale_mm [32, 48] mm
  is the printed module envelope, not an organism measurement, because no organism
  is reported; keep it that way or drop the card if the orchestrator requires a real
  animal. print_scale_mm [16, 48] mm keeps the source envelope at the top and a finger/wrist-scale
  segment at the bottom. Paper is an in-press unedited manuscript, so Table 1 values
  may shift.'
provenance:
  query: slender tapered probe 3D printed tendon-driven
  seed: c009
  source: s2
  worker: c009
  batch: 2
---

# Directional-stiffness flexure module stack

Organism: None reported (CRAFT is an engineered module library, not a biological study). The nearest animal analogue - orthogonal circular and longitudinal muscle plies in an annelid body wall, stiff axially and compliant across - is my own suggestion and is not read in any source in this batch..

Structure. CRAFT is six interchangeable segment designs (low, medium, high, directional, uni-directional and extensible stiffness), each 48 mm tall at 32 mm diameter, all built from the same flexure elements and disk-ring assemblies but with different numbers and orientations of flexures. Tendons run through the disc stack of whatever sequence is assembled, and modules can be pulled, swapped or reordered without disassembling the robot.

Function. A slender probe reaching into a slot or around a corner must bend in the working plane while resisting gravity sag and out-of-plane twist, which is what the directional and uni-directional modules provide. Ordering stiff modules proximally and compliant ones distally programs a stiffness profile along the reach without redesigning or reprinting any part.

Mechanism. The uni-directional module shows more than an order-of-magnitude difference in bending stiffness between orthogonal axes while having the highest axial rigidity in the library (EA = 1150.19 N), so it bends in one plane only and otherwise behaves like a column. On the 816 mm wing-inspection probe (12 high-, 2 medium-, 3 low-stiffness modules), swapping the tip and middle modules for directional and uni-directional ones cut combined self-weight sag from about 55 mm to 33 mm, i.e. 41 %, at zero tendon tension and with no change to actuation or control. Across the library bending rigidity spans EI = 0.00078-0.028 N m2, so the stiffness gradient of a reaching probe is selected by module choice and order rather than by geometry redesign.

Scale: organism 32 to 48 mm; proposed brick 16 to 48 mm.

Other print evidence (not FDM):
- Modular tendon-driven continuum segments described only as '3D-printed' - material and process not stated in the readable text, Dewi 2026

References:
- CRAFT: a 3D-printed modular design library for task-specific continuum robots (2026), doi:10.1038/s44182-026-00107-x

Notes. OVERLAP: the graded proximal-to-distal stiffness idea is already carried by blk_graded_joint_wrap_stiffness_taper, 'Allometric caudal bending-strength gradient', 'Regional neck flexibility gradient' and the 'flexure' brick; what is new here is the discretised, experimentally tabulated stiffness vocabulary (EI, EA, GJ per module) and the anisotropic/uni-planar bending module, which is the corner-and-gap-reach content. NO FDM LINE ON PURPOSE: the source says '3D-printed' and 'inexpensive components' but never names filament or a fused-filament process in the text available, so per the rules it goes to other_print_evidence only. bio_scale_mm [32, 48] mm is the printed module envelope, not an organism measurement, because no organism is reported; keep it that way or drop the card if the orchestrator requires a real animal. print_scale_mm [16, 48] mm keeps the source envelope at the top and a finger/wrist-scale segment at the bottom. Paper is an in-press unedited manuscript, so Table 1 values may shift.
