---
id: blk_two_stage_flexure_hinge_with_end_stop
name: Two-stage flexure hinge with end stop
organism: 'None - engineered bilinear leaf flexure (my analogy only, not the source''s:
  a ligament-limited joint that yields then hardens at end of range)'
structure: A flat printed leaf flexure bolted between the driven nut on one side and
  the moving tool adapter plate on the other, shaped so an initial set of thin notches
  carries small deflections and a thicker second section lands on a mechanical stop
  once a set travel is reached. Only a linear bearing is added to block motion in
  unwanted directions.
function: Gives an assembly end-effector soft, quick compliance for search and for
  detecting the boundary of a part, then a much stiffer response so the robot can
  build up real insertion or pressing force without the tip deflecting away. Because
  the hinge is flat and stacks, several modules cover several degrees of freedom.
mechanism: 'Bilinear force-travel instead of one linear spring rate: about 7.06 N/mm
  up to 1.41 mm where the hinge meets the stop at roughly 11 N, then about 26.68 N/mm
  for the rest of the near-6 mm travel, and the two rates are set independently by
  geometry in a parameterized model. The authors pick flexures over coil springs for
  compactness and because there is no hysteresis or stick-slip from a spring bearing,
  and scale the hinge to the workpiece mass.'
bio_scale_mm:
- 1.41
- 6.0
print_scale_mm:
- 50.0
- 120.0
fdm_evidence:
- Two-stage flexure hinge leaf spring for the Active Remote Center of Compliance,
  generated from a parameterizable design model and made by additive manufacturing
  from a filament (filament material not named; the paper refers to 'the filament
  used' and to the structure obtained in additive manufacturing), Friedrich et al.
  2024
other_print_evidence: []
actuation:
- passive
- servo
parameters:
- name: first-stage spring rate
  min: 7.06
  max: 7.06
  unit: N/mm
  note: 'Source: 5 N over 0.6439 mm'
- name: second-stage spring rate
  min: 26.68
  max: 26.68
  unit: N/mm
  note: 'Source: 40 N over 1.499 mm, about 3.8x the first stage'
- name: transition travel to the stop
  min: 1.41
  max: 1.41
  unit: mm
  note: Point where the hinge locks against the mechanical stop
- name: transition force
  min: 11
  max: 11
  unit: N
  note: Approximate force at the stage change
- name: total usable travel
  min: 6
  max: 6
  unit: mm
  note: Maximum travel of the module the hinge serves
- name: design positioning displacement
  min: 2.5
  max: 2.5
  unit: mm
  note: Plus or minus 2.5 mm chosen from the target industrial assembly process
- name: design interaction force
  min: 60
  max: 60
  unit: N
  note: Maximum assembly force in the design parameter set
- name: added mass budget
  min: 0.6
  max: 0.6
  unit: kg
  note: Module must not add more than 0.6 kg to a 3 kg handled load; printed PETG/TPU
    hinges help here
references:
- doi: null
  arxiv: '2409.10024'
  title: 'Highly dynamic physical interaction for robotics: design and control of
    an active remote center of compliance'
  year: 2024
  resolved: true
tags:
- stiffen
- conform
- lock
confidence: 0.85
status: verified
restricted: false
notes: 'OVERLAP: blk_joint_capsule_ligament_yield_mount (ligament end-range yield)
  and return_strip / blk_graded_restoring_stiffness_along_the (graded restoring stiffness)
  - this is the engineered, measurable version of the same idea, and it also serves
  the batch''s stiffness-switching class. What it adds: two explicit spring rates,
  the stop force and stop travel, and FDM evidence for a printed hinge that changes
  rate by hitting its own printed stop. The bilinear stop is the interesting brick
  for a cleaning gripper: soft when a brush meets a wall, hard when you want to scrape.
  Risk the source flags itself: durability and drift of the spring characteristic
  over time are left to future work, which matters more for TPU (creep) than for the
  filament they used - pair it with the 14% force relaxation measured in arXiv 2203.07130''s
  Tough PLA flexure when sizing a TPU version. bio_scale_mm is the source-reported
  functional travel (1.41 mm stop to 6 mm travel), not an organism; print_scale_mm
  50-120 mm is my proposal for a wrist/pad adapter plate carrying the hinge. The motor,
  screw, bearing and sensor of the parent module are not printed and are the subject
  of the next card.'
provenance:
  query: remote center compliance
  seed: t006
  source: arxiv
  worker: t006
  batch: 2
---

# Two-stage flexure hinge with end stop

Organism: None - engineered bilinear leaf flexure (my analogy only, not the source's: a ligament-limited joint that yields then hardens at end of range).

Structure. A flat printed leaf flexure bolted between the driven nut on one side and the moving tool adapter plate on the other, shaped so an initial set of thin notches carries small deflections and a thicker second section lands on a mechanical stop once a set travel is reached. Only a linear bearing is added to block motion in unwanted directions.

Function. Gives an assembly end-effector soft, quick compliance for search and for detecting the boundary of a part, then a much stiffer response so the robot can build up real insertion or pressing force without the tip deflecting away. Because the hinge is flat and stacks, several modules cover several degrees of freedom.

Mechanism. Bilinear force-travel instead of one linear spring rate: about 7.06 N/mm up to 1.41 mm where the hinge meets the stop at roughly 11 N, then about 26.68 N/mm for the rest of the near-6 mm travel, and the two rates are set independently by geometry in a parameterized model. The authors pick flexures over coil springs for compactness and because there is no hysteresis or stick-slip from a spring bearing, and scale the hinge to the workpiece mass.

Scale: organism 1.41 to 6 mm; proposed brick 50 to 120 mm.

FDM evidence:
- Two-stage flexure hinge leaf spring for the Active Remote Center of Compliance, generated from a parameterizable design model and made by additive manufacturing from a filament (filament material not named; the paper refers to 'the filament used' and to the structure obtained in additive manufacturing), Friedrich et al. 2024

References:
- Highly dynamic physical interaction for robotics: design and control of an active remote center of compliance (2024), arXiv:2409.10024

Notes. OVERLAP: blk_joint_capsule_ligament_yield_mount (ligament end-range yield) and return_strip / blk_graded_restoring_stiffness_along_the (graded restoring stiffness) - this is the engineered, measurable version of the same idea, and it also serves the batch's stiffness-switching class. What it adds: two explicit spring rates, the stop force and stop travel, and FDM evidence for a printed hinge that changes rate by hitting its own printed stop. The bilinear stop is the interesting brick for a cleaning gripper: soft when a brush meets a wall, hard when you want to scrape. Risk the source flags itself: durability and drift of the spring characteristic over time are left to future work, which matters more for TPU (creep) than for the filament they used - pair it with the 14% force relaxation measured in arXiv 2203.07130's Tough PLA flexure when sizing a TPU version. bio_scale_mm is the source-reported functional travel (1.41 mm stop to 6 mm travel), not an organism; print_scale_mm 50-120 mm is my proposal for a wrist/pad adapter plate carrying the hinge. The motor, screw, bearing and sensor of the parent module are not printed and are the subject of the next card.
