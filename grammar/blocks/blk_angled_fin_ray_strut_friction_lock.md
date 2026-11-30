---
id: blk_angled_fin_ray_strut_friction_lock
name: Angled Fin Ray strut friction-lock
organism: Actinopterygii (ray-finned fishes, median-fin ray bundle)
structure: Two flexible sidewalls that converge to a rounded tip and are held apart
  by a row of short transverse struts, with the struts set at an angle to the walls
  instead of square across them.
function: In the fin, the ray-and-membrane lattice keeps the web broad while letting
  it bend smoothly under load. In the printed finger the same lattice curves toward
  whatever it touches, so the finger wraps an unknown shape with no sensing.
mechanism: 'Load on the tip shears the struts, and because they are angled, compression
  on one wall is transferred into bending toward the contact. The 45-degree strut
  layout is the most compliant in FEA (22.26 mm under 3 N) and its geometry makes
  the beams rub one another at higher load, so the finger self-stiffens instead of
  only going soft. Crossbeam count trades peak pressure against pressure spread: 14
  to 16 beams in TPU 60A gave the flattest contact pressure.'
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 60.0
- 100.0
fdm_evidence:
- Fin Ray fingers with 45-degree transversal struts, TPU 95A filament on an Ender
  3 V2 (100 percent infill, 0.2 mm layer, 0.4 mm nozzle, 20 mm/s), Velasquez 2026
other_print_evidence:
- Three-finger gripper with curved-rib TPU 95A fingers and a PLA support structure,
  process named only as 3D printing, Hoang 2026
- Topology-optimised Fin Ray fingers in TPU 95A on an Ultimaker S3, process not named
  as FDM, Lakshmi Srinivas 2024
- Parametric crossbeam-count study finger in TPU 60A, print process not stated, Antunes
  2025
- Single-material TPU 95A Fin Ray legs driven by DC motors, print process not stated,
  Nie 2025
actuation:
- servo
- passive
parameters:
- name: sidewall length
  min: 60
  max: 100
  unit: mm
  note: Velasquez 2026 printed finger uses two 100 mm walls
- name: finger apex angle
  min: 40
  max: 83.3
  unit: deg
  note: 83.3 deg isosceles triangle in Velasquez 2026; the low end is my slimmer-brick
    proposal
- name: strut angle to sidewall
  min: 0
  max: 60
  unit: deg
  note: FEA sweep 0/15/30/45/60 deg; 45 deg most compliant, 22.26 mm at 3 N (Velasquez
    2026)
- name: strut width
  min: 1
  max: 1
  unit: mm
  note: value used in the Velasquez 2026 FEA model
- name: strut pitch
  min: 5
  max: 5
  unit: mm
  note: value used in the Velasquez 2026 FEA model
- name: number of crossbeams
  min: 1
  max: 16
  unit: count
  note: Antunes 2025 parametric study; 14 to 16 best for a gentle grip with low pressure
    concentration
- name: rib profile
  min: null
  max: null
  unit: null
  note: straight versus curved rib; the curved rib gave the largest displacement,
    about 14.45 mm under 5 N, with deformation errors below 10 percent against FEA
    (Hoang 2026)
- name: contact zone along finger
  min: 50
  max: 67
  unit: percent of finger length
  note: most effective deformation region (Hoang 2026); the Velasquez 2026 load point
    sat at 52.5 mm of a 100 mm wall
references:
- doi: 10.1016/j.ohx.2026.e00806
  arxiv: null
  title: Fin-Ray soft gripper for object manipulation with multi-robot systems
  year: 2026
  resolved: true
- doi: 10.5220/0013944900003982
  arxiv: null
  title: Automated Computational Workflow for the Parametric Design and Optimization
    of a 3D-Printed Fin Ray Effect Soft Robotic Finger
  year: 2025
  resolved: true
- doi: 10.37636/recit.v9n3e502
  arxiv: null
  title: Design, fabrication, and experimental evaluation of a three-finger Fin Ray
    soft gripper
  year: 2026
  resolved: true
- doi: 10.1109/icc-robins60238.2024.10534011
  arxiv: null
  title: Design and Development of Fin-Ray Finger using Topology Optimization with
    Multiple Load Cases
  year: 2024
  resolved: true
- doi: 10.1109/robio66223.2025.11376299
  arxiv: null
  title: Bioinspired Soft Robotic Leg Design for Asymmetric Trajectory Generation
    Based on Fin Ray Effect Mechanics
  year: 2025
  resolved: true
tags:
- conform
- wrap
- grasp
- stiffen
confidence: 0.92
status: merged
restricted: false
notes: 'Overlap: repeats the mechanism of blk_fish_fin_ray_crossbeam_conforming_finger
  (brick fin_ray) but adds the full printed parameter set and one FDM-verified build.
  The friction-stiffening claim (angled beams rubbing each other under load) is the
  new content and links to blk_cross_layer_jamming_finger_body and blk_rotational_layer_jamming_printed_finger.
  print_scale_mm: 100 mm is the printed wall length from Velasquez 2026; 60 mm is
  the lower end I would keep inside a two-finger cobot envelope. Drive details for
  the mount brick: one HK15138 servo (4.3 kg*cm at 6 V) pulls both fingers through
  a 1:1 pair of 20-tooth geared arms (20 deg pressure angle, 2.25 mm module), so the
  fingers mirror and self-centre, and a custom printed PLA bracket carries it. bio_scale_mm
  is my estimate: no source in this seed reports any fish-fin dimension, only robotic
  ones. Nie 2025 is a motor-driven Fin Ray leg, not a gripper, cited only for which
  geometric knobs matter (internal joint angle, cross-link thickness, joint placement,
  rotation radius); it also shows the same geometry can turn a rotary drive into a
  repeatable elliptical path, which is worth revisiting for a wiping pad. Data quality:
  the HardwareX text is truncated mid Section 2.2 and one sentence there is incomplete
  in the source itself (intended operating range of cubic objects is left blank),
  so no object-size envelope is usable; the Antunes text file is a publisher landing
  page carrying only the abstract. The closed-loop thin-film force control (0.1 to
  5 N, 0.981 N setpoint) is instrumentation rather than a brick and is not carded
  here; it relates to blk_sensorised_soft_fingertip_dome.'
provenance:
  query: fin ray gripper servo actuated 3D printed TPU
  seed: v027
  source: s2
  worker: v027
  batch: 2
---

# Angled Fin Ray strut friction-lock

Organism: Actinopterygii (ray-finned fishes, median-fin ray bundle).

Structure. Two flexible sidewalls that converge to a rounded tip and are held apart by a row of short transverse struts, with the struts set at an angle to the walls instead of square across them.

Function. In the fin, the ray-and-membrane lattice keeps the web broad while letting it bend smoothly under load. In the printed finger the same lattice curves toward whatever it touches, so the finger wraps an unknown shape with no sensing.

Mechanism. Load on the tip shears the struts, and because they are angled, compression on one wall is transferred into bending toward the contact. The 45-degree strut layout is the most compliant in FEA (22.26 mm under 3 N) and its geometry makes the beams rub one another at higher load, so the finger self-stiffens instead of only going soft. Crossbeam count trades peak pressure against pressure spread: 14 to 16 beams in TPU 60A gave the flattest contact pressure.

Scale: organism 10 to 60 mm; proposed brick 60 to 100 mm.

FDM evidence:
- Fin Ray fingers with 45-degree transversal struts, TPU 95A filament on an Ender 3 V2 (100 percent infill, 0.2 mm layer, 0.4 mm nozzle, 20 mm/s), Velasquez 2026

Other print evidence (not FDM):
- Three-finger gripper with curved-rib TPU 95A fingers and a PLA support structure, process named only as 3D printing, Hoang 2026
- Topology-optimised Fin Ray fingers in TPU 95A on an Ultimaker S3, process not named as FDM, Lakshmi Srinivas 2024
- Parametric crossbeam-count study finger in TPU 60A, print process not stated, Antunes 2025
- Single-material TPU 95A Fin Ray legs driven by DC motors, print process not stated, Nie 2025

References:
- Fin-Ray soft gripper for object manipulation with multi-robot systems (2026), doi:10.1016/j.ohx.2026.e00806
- Automated Computational Workflow for the Parametric Design and Optimization of a 3D-Printed Fin Ray Effect Soft Robotic Finger (2025), doi:10.5220/0013944900003982
- Design, fabrication, and experimental evaluation of a three-finger Fin Ray soft gripper (2026), doi:10.37636/recit.v9n3e502
- Design and Development of Fin-Ray Finger using Topology Optimization with Multiple Load Cases (2024), doi:10.1109/icc-robins60238.2024.10534011
- Bioinspired Soft Robotic Leg Design for Asymmetric Trajectory Generation Based on Fin Ray Effect Mechanics (2025), doi:10.1109/robio66223.2025.11376299

Notes. Overlap: repeats the mechanism of blk_fish_fin_ray_crossbeam_conforming_finger (brick fin_ray) but adds the full printed parameter set and one FDM-verified build. The friction-stiffening claim (angled beams rubbing each other under load) is the new content and links to blk_cross_layer_jamming_finger_body and blk_rotational_layer_jamming_printed_finger. print_scale_mm: 100 mm is the printed wall length from Velasquez 2026; 60 mm is the lower end I would keep inside a two-finger cobot envelope. Drive details for the mount brick: one HK15138 servo (4.3 kg*cm at 6 V) pulls both fingers through a 1:1 pair of 20-tooth geared arms (20 deg pressure angle, 2.25 mm module), so the fingers mirror and self-centre, and a custom printed PLA bracket carries it. bio_scale_mm is my estimate: no source in this seed reports any fish-fin dimension, only robotic ones. Nie 2025 is a motor-driven Fin Ray leg, not a gripper, cited only for which geometric knobs matter (internal joint angle, cross-link thickness, joint placement, rotation radius); it also shows the same geometry can turn a rotary drive into a repeatable elliptical path, which is worth revisiting for a wiping pad. Data quality: the HardwareX text is truncated mid Section 2.2 and one sentence there is incomplete in the source itself (intended operating range of cubic objects is left blank), so no object-size envelope is usable; the Antunes text file is a publisher landing page carrying only the abstract. The closed-loop thin-film force control (0.1 to 5 N, 0.981 N setpoint) is instrumentation rather than a brick and is not carded here; it relates to blk_sensorised_soft_fingertip_dome.
