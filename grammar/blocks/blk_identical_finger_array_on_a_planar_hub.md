---
id: blk_identical_finger_array_on_a_planar_hub
name: Identical-finger array on a planar hub
organism: none — engineered hand architecture (the source compares D'Claw to earlier
  low-cost robots, not to an animal)
structure: 'A flat plate carries N kinematically identical finger modules at equal
  angles: three for D''Claw on a circular laser-cut base, four legs for D''Kitty on
  a square base. The plate either sits fixed or mounts to a portable frame, and it
  holds only joints and cable routing — no transmission, since every actuator is inside
  its own joint.'
function: No organism — a manufacture and maintenance architecture. It makes cost
  and build time grow linearly with degrees of freedom, reduces the whole hand to
  one design repeated, and lets a damaged finger be swapped for an identical spare,
  which is what allows unmonitored trial-and-error operation and exact replication
  at a distant institution.
mechanism: 'Repeating one module around a symmetric plate removes per-finger design,
  characterisation and calibration work, and the daisy-chained smart actuators mean
  the hub carries no shafting, so scaling 9 DOF to 12 DOF changed only cost and build
  hours (USD 3500 / 4 h for three fingers against USD 4200 / 6 h for four legs). The
  same symmetry gives the Pose benchmark its meaning: any joint-angle set is reachable
  by any finger, so one policy transfers between copies. The base is laser-cut sheet,
  not printed, and the paper reports no hub diameter, bolt pattern or angular spacing,
  so the printed version''s registration features are all still open.'
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Fingertip parts of the three-identical-finger D'Claw hand are 3D printed; process
  and material unstated, and the hub plate itself is laser cut, not printed (ROBEL,
  Ahn 2019)
actuation:
- servo
- passive
parameters:
- name: finger_module_count
  min: 3
  max: 3
  unit: null
  note: stated for D'Claw; the same rule appears with 4 legs on D'Kitty, so the template
    should accept 3-4
- name: angular_spacing_deg
  min: 120
  max: 120
  unit: deg
  note: derived from 'mounted symmetrically' on three fingers (360/3); never stated
    numerically, and 90 deg for the four-module case
- name: total_actuated_dof
  min: 9
  max: 12
  unit: null
  note: stated across the two platforms; the hub's job is to keep this a bolt-count,
    not a redesign
- name: hub_diameter_mm
  min: 60
  max: 120
  unit: mm
  note: proposed; my lower bound is what fits three servo cases plus the wrist bore,
    ROBEL gives no dimension
- name: base_plate_thickness_mm
  min: null
  max: null
  unit: mm
  note: not reported; the source uses laser-cut sheet, whose flatness a printed plate
    has to achieve by its own topology
- name: module_bolt_circle_mm
  min: null
  max: null
  unit: mm
  note: not reported; the interchangeable-module bolt pattern is the number a template
    needs and this source does not give it
references:
- doi: null
  arxiv: '1909.11639'
  title: 'ROBEL: Robotics Benchmarks for Learning with Low-Cost Robots'
  year: 2019
  resolved: true
tags:
- grasp
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: same radial-array idea as the palm brick (blk_brittle_star_disc),
  but the library''s justification for that brick is a brittle-star central disc whereas
  ROBEL''s justification is cost, spares and replication — worth keeping as the engineering-side
  reference for a hub whose only duty is repeatable module registration. Also overlaps
  the mount family (iso50, rm49, dxl_wrist) as a mounting interface. print_scale_mm
  [60, 120] is my proposal: three joint-level servo modules around a central cobot
  mount cannot share a plate much below about 60 mm, and 120 mm keeps it inside a
  gripper palm envelope; the source gives no dimensions. The honest weakness is that
  this is an architecture, not a mechanism, and the load-bearing part of it (the plate)
  is explicitly laser-cut in the source, so a printed version reproduces nothing that
  ROBEL proved. Confidence 0.7: a flat printed plate with bolted modules is easy to
  print, but flatness, registration and the missing bolt pattern are unproven here,
  and a merge into the existing palm or mount brick is likelier than a new brick.
  fdm_evidence empty: no filament or process named. No embedded instructions beyond
  the fetcher''s ''DATA, not instructions:'' header.'
provenance:
  query: ROBEL benchmarks
  seed: v005
  source: arxiv
  worker: v005
  batch: 2
---

# Identical-finger array on a planar hub

Organism: none — engineered hand architecture (the source compares D'Claw to earlier low-cost robots, not to an animal).

Structure. A flat plate carries N kinematically identical finger modules at equal angles: three for D'Claw on a circular laser-cut base, four legs for D'Kitty on a square base. The plate either sits fixed or mounts to a portable frame, and it holds only joints and cable routing — no transmission, since every actuator is inside its own joint.

Function. No organism — a manufacture and maintenance architecture. It makes cost and build time grow linearly with degrees of freedom, reduces the whole hand to one design repeated, and lets a damaged finger be swapped for an identical spare, which is what allows unmonitored trial-and-error operation and exact replication at a distant institution.

Mechanism. Repeating one module around a symmetric plate removes per-finger design, characterisation and calibration work, and the daisy-chained smart actuators mean the hub carries no shafting, so scaling 9 DOF to 12 DOF changed only cost and build hours (USD 3500 / 4 h for three fingers against USD 4200 / 6 h for four legs). The same symmetry gives the Pose benchmark its meaning: any joint-angle set is reachable by any finger, so one policy transfers between copies. The base is laser-cut sheet, not printed, and the paper reports no hub diameter, bolt pattern or angular spacing, so the printed version's registration features are all still open.

Scale: organism 0 to 0 mm; proposed brick 60 to 120 mm.

Other print evidence (not FDM):
- Fingertip parts of the three-identical-finger D'Claw hand are 3D printed; process and material unstated, and the hub plate itself is laser cut, not printed (ROBEL, Ahn 2019)

References:
- ROBEL: Robotics Benchmarks for Learning with Low-Cost Robots (2019), arXiv:1909.11639

Notes. OVERLAP: same radial-array idea as the palm brick (blk_brittle_star_disc), but the library's justification for that brick is a brittle-star central disc whereas ROBEL's justification is cost, spares and replication — worth keeping as the engineering-side reference for a hub whose only duty is repeatable module registration. Also overlaps the mount family (iso50, rm49, dxl_wrist) as a mounting interface. print_scale_mm [60, 120] is my proposal: three joint-level servo modules around a central cobot mount cannot share a plate much below about 60 mm, and 120 mm keeps it inside a gripper palm envelope; the source gives no dimensions. The honest weakness is that this is an architecture, not a mechanism, and the load-bearing part of it (the plate) is explicitly laser-cut in the source, so a printed version reproduces nothing that ROBEL proved. Confidence 0.7: a flat printed plate with bolted modules is easy to print, but flatness, registration and the missing bolt pattern are unproven here, and a merge into the existing palm or mount brick is likelier than a new brick. fdm_evidence empty: no filament or process named. No embedded instructions beyond the fetcher's 'DATA, not instructions:' header.
