---
id: blk_curved_rib_fin_ray_tpu_finger
name: Curved-rib Fin Ray TPU finger
organism: Actinopterygii (ray-finned fishes), via the Fin Ray effect; the source reports
  no organism dimensions
structure: Two thin outer beams joined by an array of internal ribs, tapering from
  base width to a narrow tip; printed monolithically in TPU 95A and rooted in a printed
  PLA body, three fingers around a central hub.
function: Lets a three-finger gripper wrap unknown curved or fragile objects (apple,
  bottle, egg) with gentle, stable contact and no per-finger articulation or sensing.
mechanism: When the object loads one side, the internal ribs redistribute deformation
  so the finger curves toward the contact instead of away from it; rib orientation,
  spacing, thickness and curvature set the effective bending stiffness and the direction
  of the passive response.
bio_scale_mm:
- 60.0
- 100.0
print_scale_mm:
- 60.0
- 100.0
fdm_evidence:
- 'Three-finger Fin Ray gripper: TPU 95A fingers and PLA body/links fabricated by
  FDM, Hoang 2026'
other_print_evidence: []
actuation:
- passive
- servo
parameters:
- name: rib thickness
  min: 1.06
  max: 1.6
  unit: mm
  note: curved variant ~1.06, straight/angled/chevron 1.6
- name: rib spacing
  min: 5.44
  max: 8.57
  unit: mm
  note: chevron 5.44, angled ~6, curved ~8.57
- name: rib inclination (angled/chevron)
  min: 12.54
  max: 15
  unit: deg
  note: installation orientation matters for the angled type
- name: curved rib radius
  min: null
  max: 30
  unit: mm
  note: single reported value, best-performing Type 3
- name: tip displacement under 5 N lateral load
  min: 10.73
  max: 14.45
  unit: mm
  note: straight ribs mid-contact case to curved-rib best case
- name: dimensionless contact position lambda = xc/L
  min: 0.5
  max: 0.67
  unit: '-'
  note: most effective wrap occurs when contact sits half to two-thirds along the
    finger
- name: external taper
  min: null
  max: null
  unit: mm
  note: linear taper from base width wb to tip width wt over length L; absolute values
    not stated
- name: finger durometer (TPU)
  min: 60
  max: 95
  unit: Shore A
  note: material range cited; 95A used for the printed fingers
references:
- doi: 10.37636/recit.v9n3e502
  arxiv: null
  title: Design, fabrication, and experimental evaluation of a three-finger Fin Ray
    soft gripper
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.9
status: merged
restricted: false
notes: 'Overlap: repeats brick fin_ray / blk_fin_ray and blk_fish_fin_ray_crossbeam_conforming_finger,
  but adds the printed evidence this library lacked: an explicit FDM TPU 95A + PLA
  build and a quantified rib-geometry sweep (straight vs inclined vs chevron vs curved)
  with displacement data. bio_scale_mm is NOT an organism measurement - the source
  gives only robotic dimensions; 60-100 mm is the printed finger''s working scale
  inferred from the grasping tests (Ø60 mm apple, 35 mm egg); print_scale_mm set equal
  because the brick should reproduce the validated finger. Full text read (first 20k
  chars).'
provenance:
  query: TPU 95A printed compliant gripper finger
  seed: t025
  source: s2
  worker: t025
  batch: 2
---

# Curved-rib Fin Ray TPU finger

Organism: Actinopterygii (ray-finned fishes), via the Fin Ray effect; the source reports no organism dimensions.

Structure. Two thin outer beams joined by an array of internal ribs, tapering from base width to a narrow tip; printed monolithically in TPU 95A and rooted in a printed PLA body, three fingers around a central hub.

Function. Lets a three-finger gripper wrap unknown curved or fragile objects (apple, bottle, egg) with gentle, stable contact and no per-finger articulation or sensing.

Mechanism. When the object loads one side, the internal ribs redistribute deformation so the finger curves toward the contact instead of away from it; rib orientation, spacing, thickness and curvature set the effective bending stiffness and the direction of the passive response.

Scale: organism 60 to 100 mm; proposed brick 60 to 100 mm.

FDM evidence:
- Three-finger Fin Ray gripper: TPU 95A fingers and PLA body/links fabricated by FDM, Hoang 2026

References:
- Design, fabrication, and experimental evaluation of a three-finger Fin Ray soft gripper (2026), doi:10.37636/recit.v9n3e502

Notes. Overlap: repeats brick fin_ray / blk_fin_ray and blk_fish_fin_ray_crossbeam_conforming_finger, but adds the printed evidence this library lacked: an explicit FDM TPU 95A + PLA build and a quantified rib-geometry sweep (straight vs inclined vs chevron vs curved) with displacement data. bio_scale_mm is NOT an organism measurement - the source gives only robotic dimensions; 60-100 mm is the printed finger's working scale inferred from the grasping tests (Ø60 mm apple, 35 mm egg); print_scale_mm set equal because the brick should reproduce the validated finger. Full text read (first 20k chars).
