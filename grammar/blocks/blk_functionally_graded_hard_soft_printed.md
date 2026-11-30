---
id: blk_functionally_graded_hard_soft_printed
name: Functionally graded hard-soft printed finger
organism: 'None reported in source (FDM finger of intermixed hard and soft thermoplastics).
  My analogy only, not the source''s claim: a vertebrate digit where soft pulp tissue
  grades into a stiff phalanx'
structure: A single-pass printed finger whose shell stiffness varies within the one
  part, because the extruded bead is itself a blend of a rigid and a stretchable thermoplastic
  (moduli differing by nearly three orders of magnitude), so the soft-to-stiff transition
  is continuous rather than a glue line. Two tendon lines run the length of the finger
  as an agonist-antagonist pair; the abstract does not describe tendon lumens, pulleys
  or discrete joint axes, so those would be my design additions.
function: In a digit, grading soft envelope into a stiff axial element lets the finger
  bend and conform around an object while still transmitting tendon tension, and avoids
  the stress concentration of a sharp modulus step. In the printed version the same
  grading lets one finger curl, wrap irregular objects larger than the gripper envelope,
  and skip a separate soft overmould step.
mechanism: Pulling the agonist line shortens the compliant side and curls the finger,
  while the stiffer printed regions carry the tendon load and decide where bending
  concentrates. Co-tensioning both lines raises bending stiffness at roughly constant
  curl, so pose and stiffness sit on separate control axes. Load crosses the graded
  zone through mechanically interlocked hard and soft strands, measured at least 12
  times stronger than side-by-side co-extrusion and with no noticeable interface failure
  after 10,000 actuation cycles.
bio_scale_mm:
- 40.0
- 100.0
print_scale_mm:
- 30.0
- 120.0
fdm_evidence:
- Tendon-driven soft robotic fingers with functionally graded extrudate of hard and
  soft thermoplastics, printed on a multi-input FDM system with a static intermixer
  in the nozzle (specific filament grades not named in the abstract), Abu Hasan Khondoker
  2019
other_print_evidence: []
actuation:
- tendon
- servo
parameters:
- name: Soft-to-hard elastic modulus ratio of the two input polymers
  min: 500
  max: 1000
  unit: '-'
  note: 'source: ''nearly three orders of magnitude'' difference'
- name: Intermixed fibre-to-fibre bond strength relative to side-by-side co-extrusion
  min: 12
  max: 12
  unit: x
  note: 'source: ''at least 12 times higher'''
- name: Cycles without noticeable interface failure
  min: 10000
  max: 10000
  unit: cycles
  note: 'source: intermixed prints survived; side-by-side samples delaminated before
    this count'
- name: Number of tendons per graded finger
  min: 2
  max: 2
  unit: count
  note: 'source: two-tendon agonist-antagonist arrangement'
- name: Printed finger length
  min: 30
  max: 120
  unit: mm
  note: NOT in source (no dimensions in the abstract); my proposal for a cobot gripper
    finger brick
- name: Gradient transition length along the finger
  min: 5
  max: 30
  unit: mm
  note: not in source; proposed as roughly 15-25% of finger length, one brick per
    transition band
- name: Irregular object size the finger can envelop
  min: 1
  max: 2
  unit: x gripper opening
  note: source states objects larger than the gripper but gives no factor; upper bound
    is my guess
references:
- doi: 10.1089/3dp.2018.0102
  arxiv: null
  title: Tendon-Driven Functionally Gradient Soft Robotic Gripper 3D Printed with
    Intermixed Extrudate of Hard and Soft Thermoplastics
  year: 2019
  resolved: true
tags:
- grasp
- wrap
- conform
- stiffen
confidence: 0.78
status: verified
restricted: false
notes: 'Overlaps blk_graded_multi_material_compliant_finger (bricks.json:2013, same
  ''soft tissue grades into rigid phalanx'' framing), blk_graded_density_printed_joint_carrier
  (:1995, single-material density grading) and blk_human_finger_tri_layer_stiffness
  (:2223). What this card adds is the printed evidence: a graded finger that is FDM-printed
  in one pass and survives 10,000 cycles, and the failure mode it removes (delamination
  of side-by-side co-extrusion). Caveats: bricks.json lists only id/name/organism/status,
  so I could not read the existing cards'' sources or numbers to check them; the hit
  record had no abstract-level dimensions, so bio_scale_mm (40-100 mm) is my estimate
  of a human digit as the biological analogue and print_scale_mm (30-120 mm) is my
  proposal for a cobot finger, neither reported by the source; ''servo'' in actuation
  is the driver implied by a tendon-pulled gripper, not named in the abstract. Reproducing
  the true gradient needs a multi-input FDM head plus the static intermixer, hence
  confidence below 0.8; on a stock single-extruder the fallback is infill-density
  grading.'
provenance:
  query: tendon-driven robotic hand servo motor 3D printing
  seed: v037
  source: crossref
  worker: v037
  batch: 2
---

# Functionally graded hard-soft printed finger

Organism: None reported in source (FDM finger of intermixed hard and soft thermoplastics). My analogy only, not the source's claim: a vertebrate digit where soft pulp tissue grades into a stiff phalanx.

Structure. A single-pass printed finger whose shell stiffness varies within the one part, because the extruded bead is itself a blend of a rigid and a stretchable thermoplastic (moduli differing by nearly three orders of magnitude), so the soft-to-stiff transition is continuous rather than a glue line. Two tendon lines run the length of the finger as an agonist-antagonist pair; the abstract does not describe tendon lumens, pulleys or discrete joint axes, so those would be my design additions.

Function. In a digit, grading soft envelope into a stiff axial element lets the finger bend and conform around an object while still transmitting tendon tension, and avoids the stress concentration of a sharp modulus step. In the printed version the same grading lets one finger curl, wrap irregular objects larger than the gripper envelope, and skip a separate soft overmould step.

Mechanism. Pulling the agonist line shortens the compliant side and curls the finger, while the stiffer printed regions carry the tendon load and decide where bending concentrates. Co-tensioning both lines raises bending stiffness at roughly constant curl, so pose and stiffness sit on separate control axes. Load crosses the graded zone through mechanically interlocked hard and soft strands, measured at least 12 times stronger than side-by-side co-extrusion and with no noticeable interface failure after 10,000 actuation cycles.

Scale: organism 40 to 100 mm; proposed brick 30 to 120 mm.

FDM evidence:
- Tendon-driven soft robotic fingers with functionally graded extrudate of hard and soft thermoplastics, printed on a multi-input FDM system with a static intermixer in the nozzle (specific filament grades not named in the abstract), Abu Hasan Khondoker 2019

References:
- Tendon-Driven Functionally Gradient Soft Robotic Gripper 3D Printed with Intermixed Extrudate of Hard and Soft Thermoplastics (2019), doi:10.1089/3dp.2018.0102

Notes. Overlaps blk_graded_multi_material_compliant_finger (bricks.json:2013, same 'soft tissue grades into rigid phalanx' framing), blk_graded_density_printed_joint_carrier (:1995, single-material density grading) and blk_human_finger_tri_layer_stiffness (:2223). What this card adds is the printed evidence: a graded finger that is FDM-printed in one pass and survives 10,000 cycles, and the failure mode it removes (delamination of side-by-side co-extrusion). Caveats: bricks.json lists only id/name/organism/status, so I could not read the existing cards' sources or numbers to check them; the hit record had no abstract-level dimensions, so bio_scale_mm (40-100 mm) is my estimate of a human digit as the biological analogue and print_scale_mm (30-120 mm) is my proposal for a cobot finger, neither reported by the source; 'servo' in actuation is the driver implied by a tendon-pulled gripper, not named in the abstract. Reproducing the true gradient needs a multi-input FDM head plus the static intermixer, hence confidence below 0.8; on a stock single-extruder the fallback is infill-density grading.
