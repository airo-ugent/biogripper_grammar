---
id: blk_tension_jammed_compliant_tpu_knuckle
name: Tension-jammed compliant TPU knuckle joint
organism: Homo sapiens (interphalangeal joint used as the dimensional template; the
  jamming mechanism itself is engineered)
structure: Each phalanx is a rigid printed body carrying two compliant TPU collars,
  tip and base, that mesh with the neighbouring phalanx; a notch across the top of
  the bead widens the hinge. A 1 mm steel tendon runs through a central bore in every
  phalanx and is blocked at the fingertip by a ferrule.
function: It gives an anthropomorphic finger a floppy conforming state and a stiff
  load-bearing state without losing elastic give when locked. The joint keeps behaving
  as an elastic beam rather than a two-state hinge, so it tolerates misalignment and
  impact while holding torque.
mechanism: Jamming tension becomes compression across the meshing knuckle faces, so
  static friction suppresses slip and the pair bends as one beam. The same tension
  squeezes the compliant collars shorter and wider, raising their bending stiffness,
  which gives continuous non-linear modulation from 0.48 to 1.95 Nm/rad (4x). Printing
  the beads upright adds layer-ridge friction at the mating faces, raising holding
  torque per unit tension.
bio_scale_mm:
- 10.0
- 20.0
print_scale_mm:
- 20.0
- 70.0
fdm_evidence:
- Compliant beaded-string jamming phalanges, PolyTerra PLA rigid core plus Filaflex
  TPU Shore 83A compliant collars, printed upright at 100 percent infill on a Creality
  Ender 3 Plus S1, Westermann 2025
other_print_evidence: []
actuation:
- tendon
- servo
parameters:
- name: bead (phalanx) length
  min: 20
  max: 20
  unit: mm
  note: single-joint bead, dimensions scaled from human anatomy
- name: bead height and width
  min: 10
  max: 10
  unit: mm
  note: cross-section of the meshing knuckle
- name: joint contact radius R
  min: 5
  max: 5
  unit: mm
  note: in rigid beads R sets holding torque; here it also shifts with tension
- name: jamming tendon diameter
  min: 1
  max: 1
  unit: mm
  note: steel cable that also holds the finger together; affects base stiffness and
    minimum bend radius
- name: jamming tension
  min: 1
  max: 80
  unit: N
  note: 0.01-1 Nm motor torque gave 1-71.4 N; 80 N was the safe ceiling
- name: rotational stiffness range
  min: 0.48
  max: 1.95
  unit: Nm/rad
  note: 4x modulation, statistically significant at each step; SD 0.067 Nm/rad over
    three samples
- name: per-joint range of motion
  min: 72
  max: 72
  unit: deg
  note: with the top notch; single-DOF hinge, not ball-and-socket
- name: compliant-collar hardness
  min: 60
  max: 95
  unit: Shore A
  note: 60A printed badly and saturated at low tension, 95A needed large forces; 83A
    chosen
references:
- doi: null
  arxiv: '2502.04190'
  title: Compliant Beaded-String Jamming For Variable Stiffness Anthropomorphic Fingers
  year: 2025
  resolved: true
tags:
- stiffen
- grasp
- wrap
- lock
- conform
confidence: 0.8
status: merged
restricted: false
notes: 'Overlaps blk_beaded_string (family jamming_string, promoted from this same
  arXiv id) and blk_human_interphalangeal_beaded_string. New here: the compliant TPU
  knuckle that keeps residual compliance while jammed, the 60A/83A/95A durometer trade-off,
  and print settings (PLA/TPU mix, upright, 100 percent infill). Related to blk_print_layer_ridge_friction_and_sealing,
  which this paper quantifies as higher holding torque per tension. Load arm 48 mm;
  residual deformation fell from 0.37 deg at 1 N to 0.07 deg at 80 N, so a brick needs
  roughly 20 N or more of pretension to avoid drift, and low-tension hysteresis is
  joint slip. Peg-in-hole success was 60 percent above a rigid joint. print_scale_mm:
  20 mm is one printed bead, 70 mm a three-phalanx finger at the human scale targeted;
  bio_scale_mm is the human IP segment the beads were dimensioned from, cited by the
  source not measured.'
provenance:
  query: variable stiffness finger
  seed: j002
  source: arxiv
  worker: j002
  batch: 3
---

# Tension-jammed compliant TPU knuckle joint

Organism: Homo sapiens (interphalangeal joint used as the dimensional template; the jamming mechanism itself is engineered).

Structure. Each phalanx is a rigid printed body carrying two compliant TPU collars, tip and base, that mesh with the neighbouring phalanx; a notch across the top of the bead widens the hinge. A 1 mm steel tendon runs through a central bore in every phalanx and is blocked at the fingertip by a ferrule.

Function. It gives an anthropomorphic finger a floppy conforming state and a stiff load-bearing state without losing elastic give when locked. The joint keeps behaving as an elastic beam rather than a two-state hinge, so it tolerates misalignment and impact while holding torque.

Mechanism. Jamming tension becomes compression across the meshing knuckle faces, so static friction suppresses slip and the pair bends as one beam. The same tension squeezes the compliant collars shorter and wider, raising their bending stiffness, which gives continuous non-linear modulation from 0.48 to 1.95 Nm/rad (4x). Printing the beads upright adds layer-ridge friction at the mating faces, raising holding torque per unit tension.

Scale: organism 10 to 20 mm; proposed brick 20 to 70 mm.

FDM evidence:
- Compliant beaded-string jamming phalanges, PolyTerra PLA rigid core plus Filaflex TPU Shore 83A compliant collars, printed upright at 100 percent infill on a Creality Ender 3 Plus S1, Westermann 2025

References:
- Compliant Beaded-String Jamming For Variable Stiffness Anthropomorphic Fingers (2025), arXiv:2502.04190

Notes. Overlaps blk_beaded_string (family jamming_string, promoted from this same arXiv id) and blk_human_interphalangeal_beaded_string. New here: the compliant TPU knuckle that keeps residual compliance while jammed, the 60A/83A/95A durometer trade-off, and print settings (PLA/TPU mix, upright, 100 percent infill). Related to blk_print_layer_ridge_friction_and_sealing, which this paper quantifies as higher holding torque per tension. Load arm 48 mm; residual deformation fell from 0.37 deg at 1 N to 0.07 deg at 80 N, so a brick needs roughly 20 N or more of pretension to avoid drift, and low-tension hysteresis is joint slip. Peg-in-hole success was 60 percent above a rigid joint. print_scale_mm: 20 mm is one printed bead, 70 mm a three-phalanx finger at the human scale targeted; bio_scale_mm is the human IP segment the beads were dimensioned from, cited by the source not measured.
