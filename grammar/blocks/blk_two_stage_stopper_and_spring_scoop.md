---
id: blk_two_stage_stopper_and_spring_scoop
name: Two-stage stopper and spring scoop switch
organism: None reported (engineered stopper-and-preload sequence; the source presents
  it as the machine copy of switching from a pinch to sliding the fingertip under
  a flat object)
structure: 'Three mechanical stoppers plus a torsion spring at the distal joint and
  a tension spring in the drive chain, fitted to the same three-phalanx finger between
  the Kempe cell and the phalanges, so the distal segment has two stable poses: held
  straight, or rotated inward as an undercut lip.'
function: 'It changes one finger from a precise straight clamp into a scoop without
  a second actuator, a sensor or a controller change: the finger descends, pinches
  if it can, and if it meets the tabletop instead it tips its own last segment inward
  and slides a lip under the card or coin. It also makes the grip adaptive, since
  an object that stops a proximal or intermediate phalanx is held by spring moment
  rather than by a commanded position.'
mechanism: Stopper one keeps the distal segment straight during the first descent
  and pinch; when the base drives on past a set downward displacement, stopper two
  contacts the distal segment, and further travel then works against the torsion spring
  and the tension spring in sequence until the segment rotates inward by a fixed angle.
  The two thresholds are spring preloads, so the switch point is a force the environment
  supplies, not a signal. The paper states the springs provide compliance and restoring
  forces, which is what returns the tip when the downward load is released; no return
  procedure or timing is given.
bio_scale_mm:
- 20.0
- 80.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- other
parameters:
- name: stopper_count
  min: 3.0
  max: 3.0
  unit: count
  note: three stoppers labelled 1, 2, 3 in Fig. 2; the subscripts were lost in extraction,
    and which stopper holds which segment is read from the Sec. II-C prose.
- name: spring_count
  min: 2.0
  max: 2.0
  unit: count
  note: one torsion spring and one tension spring, added as modification 2 of the
    three made to the textbook Kempe linkage.
- name: trigger_displacement_after_contact
  min: null
  max: null
  unit: mm
  note: the switch is armed at a stated downward displacement and completed by a further
    stroke; both are symbols in the text and their numbers sit in Fig. 3, which did
    not extract. Key knob for a template.
- name: distal_inward_rotation
  min: 22.8
  max: 83.0
  unit: deg
  note: the inward rotation angle that creates the scoop is a symbol in Sec. II-C;
    the only angular numbers in the paper are Table I's 22.8, 113.2, 90, 83.0 deg,
    so this range brackets the plausible candidates without claiming the assignment.
- name: spring_stiffness
  min: null
  max: null
  unit: N/mm
  note: Table III defines a 'coefficient of strength of springs' in N/mm and it enters
    the adaptive-stage force equations (11-18), but no value survived extraction.
- name: drive_torque_at_switch
  min: 20.0
  max: 20.0
  unit: N mm
  note: prototype actuator torque used for the parallel-stage moment balance (eq.
    10); the scooping stage adds the limiting-spring counter-moment.
- name: scoop_flap_length
  min: 20.0
  max: 40.0
  unit: mm
  note: the segment that rotates is the distal one; Table I's 80/40/20 mm set puts
    it at 20 mm if row order matches proximal-to-distal, 40 mm if not.
references:
- doi: null
  arxiv: '2504.20506'
  title: 'SPARK Hand: Scooping-Pinching Adaptive Robotic Hand with Kempe Mechanism
    for Vertical Passive Grasp in Environmental Constraints'
  year: 2025
  resolved: true
tags:
- grasp
- lock
- conform
- capture
confidence: 0.6
status: parked
restricted: false
notes: 'OVERLAP: this is SPARK''s half of the merged batch-1 card blk_human_fingertip_scoop_under_wedge,
  which is built almost entirely on the Hoeckens hand (16 mm straight idle stroke,
  55 mm flap, tip tipped OUTWARD). The new content here is that SPARK tips the distal
  segment INWARD, that its thresholds are two spring preloads in series (torsion then
  tension) rather than one push-link take-over, and that three stoppers do the sequencing.
  It also overlaps the brick tip_bistable and blk_thumb_index_snap_pinch_for_limp_sheets
  (two-state tip, but latched by stopper plus preload, not snap-through), and blk_hyperextending_fingertip_on_contact
  (a contact-driven reorientation of the last segment, tendon version, also with no
  numbers). Adjacent to blk_substrate_anvil_wedge_grasp_of_limp, which is the same
  trick of letting the tabletop be the anvil. PRINT ARGUMENT, since both evidence
  lists are empty: a stopper-and-leaf-spring switch module at 20-60 mm is one of the
  easier prints in the library - stoppers and the returning leaf can print monolithically
  in PETG, or the flexer in TPU 95A - so the brick question is whether a printed flexure
  can hold two DISTINCT switch forces the way a torsion spring and a tension spring
  do; a coupon should report both trigger forces and their repeatability over a few
  thousand cycles before promotion. Printed stoppers also ride on the same pivot-backlash
  risk flagged on the linkage card. Residual risk in the source itself: the displacement
  thresholds and rotation angle are symbols, not numbers, in the text I have, and
  the full text is truncated at 20,000 characters before the end of Sec. IV, so no
  measured grasp force, spring rate or material is available. ''other'' in actuation
  = the unnamed linear base actuator whose continuing stroke supplies the switching
  work; ''host_jaw'' because a parallel-jaw host pressing down drives it directly.
  bio_scale_mm is the source''s own segment scale, not an organism measurement; print_scale_mm
  is the distal switch module (flap plus stoppers plus flexure). No instruction embedded
  in the fetched text beyond the harness banner and arXiv page chrome.'
provenance:
  query: SPARK Hand Kempe
  seed: f02
  source: arxiv
  worker: f02
  batch: 2
---

# Two-stage stopper and spring scoop switch

Organism: None reported (engineered stopper-and-preload sequence; the source presents it as the machine copy of switching from a pinch to sliding the fingertip under a flat object).

Structure. Three mechanical stoppers plus a torsion spring at the distal joint and a tension spring in the drive chain, fitted to the same three-phalanx finger between the Kempe cell and the phalanges, so the distal segment has two stable poses: held straight, or rotated inward as an undercut lip.

Function. It changes one finger from a precise straight clamp into a scoop without a second actuator, a sensor or a controller change: the finger descends, pinches if it can, and if it meets the tabletop instead it tips its own last segment inward and slides a lip under the card or coin. It also makes the grip adaptive, since an object that stops a proximal or intermediate phalanx is held by spring moment rather than by a commanded position.

Mechanism. Stopper one keeps the distal segment straight during the first descent and pinch; when the base drives on past a set downward displacement, stopper two contacts the distal segment, and further travel then works against the torsion spring and the tension spring in sequence until the segment rotates inward by a fixed angle. The two thresholds are spring preloads, so the switch point is a force the environment supplies, not a signal. The paper states the springs provide compliance and restoring forces, which is what returns the tip when the downward load is released; no return procedure or timing is given.

Scale: organism 20 to 80 mm; proposed brick 20 to 60 mm.

References:
- SPARK Hand: Scooping-Pinching Adaptive Robotic Hand with Kempe Mechanism for Vertical Passive Grasp in Environmental Constraints (2025), arXiv:2504.20506

Notes. OVERLAP: this is SPARK's half of the merged batch-1 card blk_human_fingertip_scoop_under_wedge, which is built almost entirely on the Hoeckens hand (16 mm straight idle stroke, 55 mm flap, tip tipped OUTWARD). The new content here is that SPARK tips the distal segment INWARD, that its thresholds are two spring preloads in series (torsion then tension) rather than one push-link take-over, and that three stoppers do the sequencing. It also overlaps the brick tip_bistable and blk_thumb_index_snap_pinch_for_limp_sheets (two-state tip, but latched by stopper plus preload, not snap-through), and blk_hyperextending_fingertip_on_contact (a contact-driven reorientation of the last segment, tendon version, also with no numbers). Adjacent to blk_substrate_anvil_wedge_grasp_of_limp, which is the same trick of letting the tabletop be the anvil. PRINT ARGUMENT, since both evidence lists are empty: a stopper-and-leaf-spring switch module at 20-60 mm is one of the easier prints in the library - stoppers and the returning leaf can print monolithically in PETG, or the flexer in TPU 95A - so the brick question is whether a printed flexure can hold two DISTINCT switch forces the way a torsion spring and a tension spring do; a coupon should report both trigger forces and their repeatability over a few thousand cycles before promotion. Printed stoppers also ride on the same pivot-backlash risk flagged on the linkage card. Residual risk in the source itself: the displacement thresholds and rotation angle are symbols, not numbers, in the text I have, and the full text is truncated at 20,000 characters before the end of Sec. IV, so no measured grasp force, spring rate or material is available. 'other' in actuation = the unnamed linear base actuator whose continuing stroke supplies the switching work; 'host_jaw' because a parallel-jaw host pressing down drives it directly. bio_scale_mm is the source's own segment scale, not an organism measurement; print_scale_mm is the distal switch module (flap plus stoppers plus flexure). No instruction embedded in the fetched text beyond the harness banner and arXiv page chrome.
