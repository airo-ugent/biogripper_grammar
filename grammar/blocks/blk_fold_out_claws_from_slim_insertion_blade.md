---
id: blk_fold_out_claws_from_slim_insertion_blade
name: Fold-out claws from slim insertion blade
organism: None named by the sources - single-finger folding grasper (engineering mechanism);
  biological fold-flat analogues (earwig forceps, beetle elytra) are separate bricks
structure: Four rigid links (upper, middle, lower, fingertip) are pinned in series
  to a slide base that a single motor advances through a rack and pinion. Flat, the
  stack is a blade about 10 mm thick whose tip link is only 1.0 mm thick; folded,
  it presents two claws that stand proud of the blade, one raised by the upper and
  middle links and one swung up by the fingertip link.
function: Lets one finger slip through a slit only a few millimetres wide and capture
  the object from inside the confined space, with no second actuator and no two-finger
  wrist envelope. It is the reach-and-capture move a gripper needs for picking a part
  out of a box or a gap it cannot open its jaws inside.
mechanism: One direction of motor rotation first drags a slide pin along a slotted
  guide rail, which squares the middle link to the rail; a spring clip then snaps
  onto a clip pin and latches the upper claw before a connect pin can climb a protrusion
  in the lower link's slot. The fingertip link swings 90 degrees to become the opposing
  claw, and continued travel walks the pin over the protrusion so the latched claw
  drops below it, giving an antipodal grasp. The resulting loop (guide rail, middle,
  lower, fingertip link) behaves as a parallel-link mechanism whose effective link
  lengths change with pin position, while stoppers between link pairs keep it out
  of the singular postures that would jam mode switching; reversing the slide unwinds
  the same sequence.
bio_scale_mm:
- 1.0
- 10.0
print_scale_mm:
- 8.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: insertion-mode fingertip link thickness
  min: 1.0
  max: 1.0
  unit: mm
  note: 'stated directly: the fingertip link is 1.0 mm thick so it can enter a narrow
    space'
- name: insertion-mode finger thickness, design ceiling
  min: null
  max: 10
  unit: mm
  note: requirement is 'less than 10 mm', thinner than a human finger; no lower bound
    given
- name: minimum insertion space width to grasp
  min: 1.0
  max: 4.0
  unit: mm
  note: 4 mm with fully active switching, 1 mm using the partial-passive scoop strategy
- name: fingertip claw swing angle
  min: 90
  max: 90
  unit: deg
  note: fingertip link rotates 90 degrees as the lower claw emerges
- name: series links per finger
  min: 4
  max: 4
  unit: count
  note: upper, middle, lower, fingertip
- name: connect pins
  min: 5
  max: 5
  unit: count
  note: plus one slide pin; the joints a printed template must reproduce
- name: actuators per finger
  min: 1
  max: 1
  unit: count
  note: the same motor does mode switching and then claw open/close
references:
- doi: 10.1109/lra.2022.3192653
  arxiv: '2211.05257'
  title: Single-fingered reconfigurable robotic gripper with a folding mechanism for
    narrow working spaces
  year: 2022
  resolved: true
tags:
- reach
- grasp
- capture
- lock
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: adjacent to blk_single_dof_four_bar_finger_linkage and blk_single_servo_linkage_coupled_finger
  (single-motor linkage fingers) and to the gap-entry bricks blk_follow_the_leader_telescoping_gap_entry,
  blk_reciprocating_segmented_insertion_probe, blk_root_tip_penetration_of_gaps, blk_crevice_wedging_tapered_probe_tip
  - those penetrate a gap but do not capture inside it; this brick''s contribution
  is capture-by-fold-deployment after a thin insertion, plus the fold-flat lineage
  of blk_monolithic_thickness_tiered_origami_fold and blk_hyper_yoshimura_self_packed_deployable
  in a rigid-link form. NEW PARAMETER: 1 mm minimum working gap and 1.0 mm tip thickness,
  the hardest reach numbers in the batch so far. EVIDENCE: the fetched full text stops
  mid Section III (20k-char cap) and never states a fabrication process, so both evidence
  lists are empty - do not read this as ''not printable'', it is unreported. SCALE
  CHOICE: bio_scale_mm holds the source''s own robot (1.0 mm tip link up to the <10
  mm insertion-mode thickness) because no organism is named; print_scale_mm proposes
  a 150 mm long finger blade at 8 mm thick, i.e. a real cobot reach length that keeps
  slots, pins and a printed clip above roughly 4 FDM wall widths, and reports the
  4 mm gap as achievable and the 1 mm gap as not. DOUBT: pins, springs and a rack-and-pinion
  are not monolithic - a first print should replace the rack drive with a printed
  slider-crank and the steel clip with a printed PETG latch (see the sequencing card).'
provenance:
  query: narrow space gripper
  seed: c001
  source: arxiv
  worker: c001
  batch: 2
---

# Fold-out claws from slim insertion blade

Organism: None named by the sources - single-finger folding grasper (engineering mechanism); biological fold-flat analogues (earwig forceps, beetle elytra) are separate bricks.

Structure. Four rigid links (upper, middle, lower, fingertip) are pinned in series to a slide base that a single motor advances through a rack and pinion. Flat, the stack is a blade about 10 mm thick whose tip link is only 1.0 mm thick; folded, it presents two claws that stand proud of the blade, one raised by the upper and middle links and one swung up by the fingertip link.

Function. Lets one finger slip through a slit only a few millimetres wide and capture the object from inside the confined space, with no second actuator and no two-finger wrist envelope. It is the reach-and-capture move a gripper needs for picking a part out of a box or a gap it cannot open its jaws inside.

Mechanism. One direction of motor rotation first drags a slide pin along a slotted guide rail, which squares the middle link to the rail; a spring clip then snaps onto a clip pin and latches the upper claw before a connect pin can climb a protrusion in the lower link's slot. The fingertip link swings 90 degrees to become the opposing claw, and continued travel walks the pin over the protrusion so the latched claw drops below it, giving an antipodal grasp. The resulting loop (guide rail, middle, lower, fingertip link) behaves as a parallel-link mechanism whose effective link lengths change with pin position, while stoppers between link pairs keep it out of the singular postures that would jam mode switching; reversing the slide unwinds the same sequence.

Scale: organism 1 to 10 mm; proposed brick 8 to 150 mm.

References:
- Single-fingered reconfigurable robotic gripper with a folding mechanism for narrow working spaces (2022), doi:10.1109/lra.2022.3192653

Notes. OVERLAP: adjacent to blk_single_dof_four_bar_finger_linkage and blk_single_servo_linkage_coupled_finger (single-motor linkage fingers) and to the gap-entry bricks blk_follow_the_leader_telescoping_gap_entry, blk_reciprocating_segmented_insertion_probe, blk_root_tip_penetration_of_gaps, blk_crevice_wedging_tapered_probe_tip - those penetrate a gap but do not capture inside it; this brick's contribution is capture-by-fold-deployment after a thin insertion, plus the fold-flat lineage of blk_monolithic_thickness_tiered_origami_fold and blk_hyper_yoshimura_self_packed_deployable in a rigid-link form. NEW PARAMETER: 1 mm minimum working gap and 1.0 mm tip thickness, the hardest reach numbers in the batch so far. EVIDENCE: the fetched full text stops mid Section III (20k-char cap) and never states a fabrication process, so both evidence lists are empty - do not read this as 'not printable', it is unreported. SCALE CHOICE: bio_scale_mm holds the source's own robot (1.0 mm tip link up to the <10 mm insertion-mode thickness) because no organism is named; print_scale_mm proposes a 150 mm long finger blade at 8 mm thick, i.e. a real cobot reach length that keeps slots, pins and a printed clip above roughly 4 FDM wall widths, and reports the 4 mm gap as achievable and the 1 mm gap as not. DOUBT: pins, springs and a rack-and-pinion are not monolithic - a first print should replace the rack drive with a printed slider-crank and the steel clip with a printed PETG latch (see the sequencing card).
