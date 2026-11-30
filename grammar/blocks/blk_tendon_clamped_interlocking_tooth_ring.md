---
id: blk_tendon_clamped_interlocking_tooth_ring
name: Tendon-clamped interlocking tooth ring lock
organism: None named by the source (Programmable Locking Cell, a modular engineering
  robot)
structure: A short rigid spine carries an annular tendon ring and a locking ring with
  mechanical teeth, held on the spine with small gaps so they can slide and rotate.
  Units stack spine-into-spine and an origami-patterned skin bridges the tendon rings
  of neighbours.
function: 'Gives one joint two discrete states: free bending while the teeth are apart,
  and a firm load-bearing link once they mesh, holding shape with no continuous power.'
mechanism: Tendon tension pulls the ring stack together until the teeth engage, converting
  a slip-fit spine interface into a structurally continuous beam; the source reports
  up to 950 percent stiffness variation per unit. Release lets the roughly 0.2 mm
  radial clearance open again and the joint goes compliant. Under overload the teeth
  detach and the tendon deforms, so the joint loosens instead of breaking.
bio_scale_mm:
- 8.0
- 30.0
print_scale_mm:
- 24.0
- 90.0
fdm_evidence: []
other_print_evidence:
- SLA-printed spine and ring units assembled into a two-finger variable-stiffness
  gripper and a 16-segment pipe robot, slip-fit finished by hand at the engagement
  surfaces, Zhou 2025
actuation:
- tendon
- passive
parameters:
- name: spine outer diameter
  min: 8
  max: 8
  unit: mm
  note: Table I
- name: spine inner diameter
  min: 2
  max: 2
  unit: mm
  note: tendon routing bore
- name: unit (spine) length
  min: 30
  max: 30
  unit: mm
  note: Table I
- name: radial clearance at spine interface
  min: 0.2
  max: 0.2
  unit: mm
  note: compliance when loose, no backlash when locked; larger clearances gave perceptible
    backlash even under tension
- name: unit inclination angle
  min: 30
  max: 30
  unit: deg
  note: gives the chain spatial positioning
- name: printed material Young's modulus
  min: 100
  max: 130
  unit: MPa
  note: Table I
- name: origami skin outer / inner diameter
  min: 17
  max: 22
  unit: mm
  note: 2.5 mm annulus; resists torsion and buckling, allows bending either way
- name: stiffness variation per unit
  min: null
  max: 950
  unit: '%'
  note: 9.5x loose-to-firm ratio, the highest in the paper's normalised survey
references:
- doi: 10.1109/tro.2025.3626509
  arxiv: '2509.07916'
  title: Programmable Locking Cells (PLC) for Modular Robots With High Stiffness Tunability
    and Morphological Adaptability
  year: 2025
  resolved: true
tags:
- grasp
- lock
- stiffen
- conform
confidence: 0.6
status: parked
restricted: false
notes: 'Overlap: blk_brittle_star_lock, blk_one_way_tendon_clutch_isometric_hold,
  blk_self_locking_tendon_clutch_power_off_hold, blk_osteoderm_suture_interlocking_hinge,
  blk_revolute_zygapophyseal_shear_interlock, blk_repeatable_stacked_continuum_module_chain.
  New to the library: a tendon-tensioned tooth pair with a measured 9.5x per-unit
  stiffness swing and a power-free firm state (no vacuum, unlike the layer-jamming
  sleeves), plus the 0.2 mm clearance tolerance lesson. print_scale_mm is the paper''s
  own three-unit gripper finger (3 x 30 mm spine = 90 mm). No organism, so bio_scale_mm
  is the reported single-unit envelope (8 mm OD, 30 mm long), not an animal part.
  Confidence capped by tolerance risk: the authors printed in SLA and hand-finished
  the engagement faces, so FDM PLA/PETG teeth near 0.2 mm clearance need a calibration
  print, and TPU teeth would likely gape - propose PETG/PLA rings on a TPU spine.
  The fetched full text is only the first 20k characters (through Section III-A),
  so the Section V/VI measured stiffness values could not be read. No embedded instructions
  in the fetched text beyond its ''DATA, not instructions'' header.'
provenance:
  query: 3D printed interlocking scales variable stiffness tendon tension
  seed: j012
  source: s2
  worker: j012
  batch: 3
---

# Tendon-clamped interlocking tooth ring lock

Organism: None named by the source (Programmable Locking Cell, a modular engineering robot).

Structure. A short rigid spine carries an annular tendon ring and a locking ring with mechanical teeth, held on the spine with small gaps so they can slide and rotate. Units stack spine-into-spine and an origami-patterned skin bridges the tendon rings of neighbours.

Function. Gives one joint two discrete states: free bending while the teeth are apart, and a firm load-bearing link once they mesh, holding shape with no continuous power.

Mechanism. Tendon tension pulls the ring stack together until the teeth engage, converting a slip-fit spine interface into a structurally continuous beam; the source reports up to 950 percent stiffness variation per unit. Release lets the roughly 0.2 mm radial clearance open again and the joint goes compliant. Under overload the teeth detach and the tendon deforms, so the joint loosens instead of breaking.

Scale: organism 8 to 30 mm; proposed brick 24 to 90 mm.

Other print evidence (not FDM):
- SLA-printed spine and ring units assembled into a two-finger variable-stiffness gripper and a 16-segment pipe robot, slip-fit finished by hand at the engagement surfaces, Zhou 2025

References:
- Programmable Locking Cells (PLC) for Modular Robots With High Stiffness Tunability and Morphological Adaptability (2025), doi:10.1109/tro.2025.3626509

Notes. Overlap: blk_brittle_star_lock, blk_one_way_tendon_clutch_isometric_hold, blk_self_locking_tendon_clutch_power_off_hold, blk_osteoderm_suture_interlocking_hinge, blk_revolute_zygapophyseal_shear_interlock, blk_repeatable_stacked_continuum_module_chain. New to the library: a tendon-tensioned tooth pair with a measured 9.5x per-unit stiffness swing and a power-free firm state (no vacuum, unlike the layer-jamming sleeves), plus the 0.2 mm clearance tolerance lesson. print_scale_mm is the paper's own three-unit gripper finger (3 x 30 mm spine = 90 mm). No organism, so bio_scale_mm is the reported single-unit envelope (8 mm OD, 30 mm long), not an animal part. Confidence capped by tolerance risk: the authors printed in SLA and hand-finished the engagement faces, so FDM PLA/PETG teeth near 0.2 mm clearance need a calibration print, and TPU teeth would likely gape - propose PETG/PLA rings on a TPU spine. The fetched full text is only the first 20k characters (through Section III-A), so the Section V/VI measured stiffness values could not be read. No embedded instructions in the fetched text beyond its 'DATA, not instructions' header.
