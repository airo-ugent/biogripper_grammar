---
id: blk_antagonistic_bowden_cable_stiffness_co
name: Antagonistic Bowden-cable stiffness co-contraction
organism: Vertebrata (abstracted agonist-antagonist muscle pairs across a limb joint)
structure: Two elastic elements anchored on opposite faces of the joint, each pulled
  by its own Bowden cable running back to a servomotor mounted away from the finger.
function: Co-tensioning both sides raises the bending stiffness of the joint and holds
  its pose against contact disturbance, while a difference in the two tensions drives
  the motion, the way vertebrate antagonist pairs set limb impedance.
mechanism: The cables load the elastic elements in series with the joint, so stiffness
  becomes an independent control variable set by the co-contraction level and contact
  torque can be held precisely. Because the elastic elements touch the motors only
  through the cables, actuators sit remotely and the joint stays compliant to impacts.
bio_scale_mm:
- 40.0
- 150.0
print_scale_mm:
- 20.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
parameters:
- name: cable run length, motor to joint
  min: 100
  max: 600
  unit: mm
  note: not in the source; proposed range for placing servos away from the finger
- name: minimum cable-guide bend radius
  min: 15
  max: 80
  unit: mm
  note: proposed; sets how far the actuator module may sit from the joint
- name: elastic elements per joint
  min: 2
  max: 4
  unit: count
  note: source describes antagonistic pairs; 4 covers a two-axis joint
- name: elastic element stiffness
  min: null
  max: null
  unit: N*mm/rad
  note: source gives no figure; the template should span soft to stiff to show the
    controllable range
- name: joint brick length
  min: 20
  max: 80
  unit: mm
  note: proposed printed segment carrying the two cable terminations
references:
- doi: 10.1109/icra55743.2025.11127353
  arxiv: null
  title: 'VSB - Variable Stiffness Based on Bowden Cables: A Simple Mechanism for
    Soft Robotic Hands'
  year: 2025
  resolved: true
tags:
- stiffen
- lock
confidence: 0.6
status: verified
restricted: false
notes: 'Abstract-only, and a class mismatch: this belongs to stiffness switching (seeds
  s033-s048), so it should be deduped there against blk_beaded_string (brick `jamming_string`)
  rather than counted as lock-and-hold yield. No dimension or number appears in the
  abstract, so bio_scale_mm and print_scale_mm are estimates anchored on a finger-to-forearm-scale
  joint, not source values. No print evidence: the abstract claims low-cost manufacture
  from readily available materials without naming a process. Only the cable guides,
  end fittings and spool would print in PETG or PLA; the elastic elements are stock
  bands, so the confidence score reflects an assembly, not a printed mechanism. Overlaps
  `route` (tendon routing) and the antagonistic routing card in this file.'
provenance:
  query: tendon locking mechanism robotic hand passive hold
  seed: s019
  source: s2
  worker: s019
  batch: 1
---

# Antagonistic Bowden-cable stiffness co-contraction

Organism: Vertebrata (abstracted agonist-antagonist muscle pairs across a limb joint).

Structure. Two elastic elements anchored on opposite faces of the joint, each pulled by its own Bowden cable running back to a servomotor mounted away from the finger.

Function. Co-tensioning both sides raises the bending stiffness of the joint and holds its pose against contact disturbance, while a difference in the two tensions drives the motion, the way vertebrate antagonist pairs set limb impedance.

Mechanism. The cables load the elastic elements in series with the joint, so stiffness becomes an independent control variable set by the co-contraction level and contact torque can be held precisely. Because the elastic elements touch the motors only through the cables, actuators sit remotely and the joint stays compliant to impacts.

Scale: organism 40 to 150 mm; proposed brick 20 to 80 mm.

References:
- VSB - Variable Stiffness Based on Bowden Cables: A Simple Mechanism for Soft Robotic Hands (2025), doi:10.1109/icra55743.2025.11127353

Notes. Abstract-only, and a class mismatch: this belongs to stiffness switching (seeds s033-s048), so it should be deduped there against blk_beaded_string (brick `jamming_string`) rather than counted as lock-and-hold yield. No dimension or number appears in the abstract, so bio_scale_mm and print_scale_mm are estimates anchored on a finger-to-forearm-scale joint, not source values. No print evidence: the abstract claims low-cost manufacture from readily available materials without naming a process. Only the cable guides, end fittings and spool would print in PETG or PLA; the elastic elements are stock bands, so the confidence score reflects an assembly, not a printed mechanism. Overlaps `route` (tendon routing) and the antagonistic routing card in this file.
