---
id: blk_hybrid_finger_that_locks_against_back
name: Hybrid finger that locks against back-bending
organism: Homo sapiens (palm web space and finger; the source's stated model is the
  adaptable human hand)
structure: Three fingers whose bodies are soft but internally coupled to a rigid member,
  seated on three dual-stage spring sets that replace the motors an adaptive gripper
  would otherwise need to spread the fingers. The web space between the finger roots
  opens and closes passively with cable pull.
function: 'One motor covers a huge size range because the hand shape itself changes:
  the fingers spread when the object is wide and close when it is small. For wiping
  it means a pad can be spread across a wide concave surface while each finger still
  pushes hard against cloth drag without folding backwards over the knuckle.'
mechanism: The rigid insert only carries load in the directions the soft body is weak
  in, reported as a 33-fold rise in reverse-bending stiffness and a 3.1-fold rise
  in lateral stiffness against the same finger without the rigid layer, with torsional
  stiffness rising two to four times depending on torsion angle. So the finger is
  compliant toward the object and near-rigid against the drag load, which is exactly
  the asymmetry a cloth-holding finger needs. A mathematical model maps cable length
  to gripper configuration, and the interdigital space is set by the spring stages
  rather than by control, so contact force is shared geometrically; the same single-motor
  scheme is shown on five fingers.
bio_scale_mm:
- 80.0
- 160.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: reverse-bending stiffness ratio
  min: 33
  max: 33
  unit: x soft-only finger
  note: reported for the rigid-soft coupled hybrid finger vs the same finger with
    no rigid layer, Hao 2025
- name: lateral stiffness ratio
  min: 3.1
  max: 3.1
  unit: x soft-only finger
  note: reported, Hao 2025
- name: torsional stiffness ratio
  min: 2
  max: 4
  unit: x
  note: reported as dependent on torsion angle, Hao 2025
- name: object span handled
  min: 35
  max: 160
  unit: mm
  note: reported grasp range, Hao 2025
- name: payload
  min: 3
  max: 3
  unit: kg
  note: lead ball lifted by passively adjusting interdigital space and finger bend,
    Hao 2025
- name: fingers per gripper
  min: 3
  max: 5
  unit: count
  note: three-finger design with a five-finger prototype shown, all on one motor,
    Hao 2025
- name: rigid insert fraction of the section
  min: 0.25
  max: 0.6
  unit: fraction
  note: proposed print knob (PETG or PLA spine inside a TPU shell); the source gives
    no insert dimension in the abstract
- name: spring stages per finger pair
  min: 2
  max: 2
  unit: count
  note: dual-stage spring sets (D3S), three sets in the reported gripper, Hao 2025
references:
- doi: 10.1109/tmech.2025.3549270
  arxiv: null
  title: Adjusting the Interdigital Space and Hybrid Fingers of an Adaptive Gripper
    Utilizing a Single Motor
  year: 2025
  resolved: true
tags:
- stiffen
- conform
- grasp
- wrap
- wipe
confidence: 0.6
status: verified
restricted: false
notes: 'No fabrication statement in the abstract, so both print-evidence lists are
  empty even though the mechanism (rigid spine moulded or bolted inside a soft shell)
  is routine for TPU/PETG prints elsewhere in the library. Overlap: ''TPU fingertip
  cap over rigid link'', ''Rigid-frame soft-skin printed finger body'', ''Rigid-PLA
  body with TPU flexure joints'', ''Hybrid soft-rigid rolling-contact finger'', ''Soft
  printed skin over rigid backbone'' for the coupled finger, and ''Mechanically coupled
  finger spread drive'', ''Lead-screw crank metacarpal spread row'', ''Modular palm
  with adjustable digit bases'' for the web space; also sits in the stiffness-switching
  class of this batch. New content: direction-specific stiffness multipliers (33x
  reverse bend, 3.1x lateral, 2-4x torsion) that a printed template can be measured
  against, and passive spread from a single pull. bio_scale_mm is not anatomical -
  no source measurement is given; 80 mm is the adult palm width the design implies
  and 160 mm the object span it covers.'
provenance:
  query: gripper design textile single layer pinch
  seed: m007
  source: s2
  worker: m007
  batch: 3
---

# Hybrid finger that locks against back-bending

Organism: Homo sapiens (palm web space and finger; the source's stated model is the adaptable human hand).

Structure. Three fingers whose bodies are soft but internally coupled to a rigid member, seated on three dual-stage spring sets that replace the motors an adaptive gripper would otherwise need to spread the fingers. The web space between the finger roots opens and closes passively with cable pull.

Function. One motor covers a huge size range because the hand shape itself changes: the fingers spread when the object is wide and close when it is small. For wiping it means a pad can be spread across a wide concave surface while each finger still pushes hard against cloth drag without folding backwards over the knuckle.

Mechanism. The rigid insert only carries load in the directions the soft body is weak in, reported as a 33-fold rise in reverse-bending stiffness and a 3.1-fold rise in lateral stiffness against the same finger without the rigid layer, with torsional stiffness rising two to four times depending on torsion angle. So the finger is compliant toward the object and near-rigid against the drag load, which is exactly the asymmetry a cloth-holding finger needs. A mathematical model maps cable length to gripper configuration, and the interdigital space is set by the spring stages rather than by control, so contact force is shared geometrically; the same single-motor scheme is shown on five fingers.

Scale: organism 80 to 160 mm; proposed brick 40 to 120 mm.

References:
- Adjusting the Interdigital Space and Hybrid Fingers of an Adaptive Gripper Utilizing a Single Motor (2025), doi:10.1109/tmech.2025.3549270

Notes. No fabrication statement in the abstract, so both print-evidence lists are empty even though the mechanism (rigid spine moulded or bolted inside a soft shell) is routine for TPU/PETG prints elsewhere in the library. Overlap: 'TPU fingertip cap over rigid link', 'Rigid-frame soft-skin printed finger body', 'Rigid-PLA body with TPU flexure joints', 'Hybrid soft-rigid rolling-contact finger', 'Soft printed skin over rigid backbone' for the coupled finger, and 'Mechanically coupled finger spread drive', 'Lead-screw crank metacarpal spread row', 'Modular palm with adjustable digit bases' for the web space; also sits in the stiffness-switching class of this batch. New content: direction-specific stiffness multipliers (33x reverse bend, 3.1x lateral, 2-4x torsion) that a printed template can be measured against, and passive spread from a single pull. bio_scale_mm is not anatomical - no source measurement is given; 80 mm is the adult palm width the design implies and 160 mm the object span it covers.
