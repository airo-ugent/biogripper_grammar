---
id: blk_balanced_two_tendon_stiffness_control
name: Balanced two-tendon stiffness control
organism: Homo sapiens finger flexor-extensor tendon pair (abstracted); the source
  describes only the robotic two-tendon arrangement and names no organism
structure: Two independent tendon lines run a compliant printed finger on opposing
  sides, so either one alone curls the finger and both together squeeze it between
  them. The finger body between the lines is a graded print, stiff enough to carry
  that axial pre-load without buckling.
function: Vertebrates co-contract antagonist muscles to stiffen a joint without moving
  it, which is how a hand braces to press, wipe or pry while keeping its shape. The
  printed version uses the same arrangement to switch one finger between a soft wrap
  that conforms to an object and a rigid post that resists scraping and wiping loads.
mechanism: Differential lengths of the two lines set curl, while equal tension on
  both keeps net joint torque near zero and stretches the finger between them, so
  bending stiffness rises at roughly constant pose - this is the source's 'agonist-antagonist
  balanced structure to control its stiffness during operation'. The graded hard/soft
  print is what makes the pre-load survivable, and the authors saw no noticeable interface
  failure after 10,000 cycles where side-by-side prints delaminated. I could not verify
  from the abstract whether both lines are driven from one spool pair or from separate
  servos, or whether return to rest shape is passive.
bio_scale_mm:
- 40.0
- 100.0
print_scale_mm:
- 30.0
- 120.0
fdm_evidence:
- Tendon-driven graded soft robotic fingers with a two-tendon agonist-antagonist pair,
  hard/soft intermixed thermoplastic extrudate on a multi-input FDM printer (tendon
  material, spool and driver not named in the abstract), Abu Hasan Khondoker 2019
other_print_evidence: []
actuation:
- tendon
- servo
parameters:
- name: Tendons per finger
  min: 2
  max: 2
  unit: count
  note: 'source: two-tendon agonist-antagonist system'
- name: Agonist:antagonist tension ratio at neutral pose
  min: 0.5
  max: 2
  unit: '-'
  note: source says only 'balanced' (1:1); the 0.5-2 sweep is my proposal for the
    template range
- name: Modulus ratio of the graded finger body
  min: 500
  max: 1000
  unit: '-'
  note: 'source: nearly three orders of magnitude between the printed polymers'
- name: Co-tensioning cycles without interface failure
  min: 10000
  max: 10000
  unit: cycles
  note: 'source: intermixed prints only'
- name: Tendon line offset from the bending neutral axis (moment arm)
  min: 2
  max: 8
  unit: mm
  note: not in source; proposed for a 30-120 mm finger
- name: Tendon lumen or sheath inner diameter
  min: 1.5
  max: 3
  unit: mm
  note: not in source; proposed to pass a 1-2 mm braided line
- name: Stiffness ratio between co-tensioned and slack states
  min: null
  max: null
  unit: '-'
  note: source claims stiffness control but the abstract gives no measured stiffness
    or range; must come from the full text
references:
- doi: 10.1089/3dp.2018.0102
  arxiv: null
  title: Tendon-Driven Functionally Gradient Soft Robotic Gripper 3D Printed with
    Intermixed Extrudate of Hard and Soft Thermoplastics
  year: 2019
  resolved: true
tags:
- stiffen
- grasp
- wrap
- scrape
confidence: 0.85
status: merged
restricted: false
notes: 'Deliberate repeat: overlaps blk_antagonistic_dual_tendon_underactuated (bricks.json:459),
  blk_antagonistic_flexor_extensor_tendon (:471), blk_antagonistic_tendon_co_contraction
  (:489), blk_antagonist_muscle_co_contraction (:441) and blk_antagonistic_co_contraction_finger
  (:453). It is kept because it attaches rare FDM evidence to that already-promoted
  mechanism - a printed agonist-antagonist finger characterised over 10,000 cycles,
  plus the modulus ratio of the body the tendons squeeze. Also overlaps card 1 of
  this same file (same paper, seen from the tendon side rather than the material side);
  the orchestrator may merge them. Doubt: the abstract quantifies no stiffness change,
  so ''switch between soft wrap and rigid post'' is a design expectation, not a measured
  result. bio_scale_mm and print_scale_mm are my estimates as noted on card 1 - the
  source gives no dimensions.'
provenance:
  query: tendon-driven robotic hand servo motor 3D printing
  seed: v037
  source: crossref
  worker: v037
  batch: 2
---

# Balanced two-tendon stiffness control

Organism: Homo sapiens finger flexor-extensor tendon pair (abstracted); the source describes only the robotic two-tendon arrangement and names no organism.

Structure. Two independent tendon lines run a compliant printed finger on opposing sides, so either one alone curls the finger and both together squeeze it between them. The finger body between the lines is a graded print, stiff enough to carry that axial pre-load without buckling.

Function. Vertebrates co-contract antagonist muscles to stiffen a joint without moving it, which is how a hand braces to press, wipe or pry while keeping its shape. The printed version uses the same arrangement to switch one finger between a soft wrap that conforms to an object and a rigid post that resists scraping and wiping loads.

Mechanism. Differential lengths of the two lines set curl, while equal tension on both keeps net joint torque near zero and stretches the finger between them, so bending stiffness rises at roughly constant pose - this is the source's 'agonist-antagonist balanced structure to control its stiffness during operation'. The graded hard/soft print is what makes the pre-load survivable, and the authors saw no noticeable interface failure after 10,000 cycles where side-by-side prints delaminated. I could not verify from the abstract whether both lines are driven from one spool pair or from separate servos, or whether return to rest shape is passive.

Scale: organism 40 to 100 mm; proposed brick 30 to 120 mm.

FDM evidence:
- Tendon-driven graded soft robotic fingers with a two-tendon agonist-antagonist pair, hard/soft intermixed thermoplastic extrudate on a multi-input FDM printer (tendon material, spool and driver not named in the abstract), Abu Hasan Khondoker 2019

References:
- Tendon-Driven Functionally Gradient Soft Robotic Gripper 3D Printed with Intermixed Extrudate of Hard and Soft Thermoplastics (2019), doi:10.1089/3dp.2018.0102

Notes. Deliberate repeat: overlaps blk_antagonistic_dual_tendon_underactuated (bricks.json:459), blk_antagonistic_flexor_extensor_tendon (:471), blk_antagonistic_tendon_co_contraction (:489), blk_antagonist_muscle_co_contraction (:441) and blk_antagonistic_co_contraction_finger (:453). It is kept because it attaches rare FDM evidence to that already-promoted mechanism - a printed agonist-antagonist finger characterised over 10,000 cycles, plus the modulus ratio of the body the tendons squeeze. Also overlaps card 1 of this same file (same paper, seen from the tendon side rather than the material side); the orchestrator may merge them. Doubt: the abstract quantifies no stiffness change, so 'switch between soft wrap and rigid post' is a design expectation, not a measured result. bio_scale_mm and print_scale_mm are my estimates as noted on card 1 - the source gives no dimensions.
