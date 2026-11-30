---
id: blk_kempe_straight_line_scooping_finger
name: Kempe straight-line scooping finger linkage
organism: None reported (engineered Kempe double-stroke straight-line cell; the source's
  only biological framing is the human pinch-then-slide-under strategy)
structure: Three phalanges (proximal, intermediate, distal) joined by passive revolute
  joints and driven from behind by a Kempe cell of two parallelograms plus a Y-shaped
  link, all hung from a base carrying a single linear actuator that pushes the two
  fingers toward each other. Two links of the cell were shortened for compactness
  and to give clearance when the hand tilts down onto a surface.
function: It puts the fingertip on a purely vertical approach path, so a thin flat
  object lying on a table is met square-on instead of swept aside, and a small object
  can be pinched before the actuator reaches its stroke limit. The paper also argues
  the vertical line spreads contact force evenly over the contact patch, which is
  why it names fragile targets such as eggs.
mechanism: The parallelogram pair holds the fingertip orientation fixed relative to
  the base while the Y-link constrains the tracing point to a straight vertical line,
  so one prismatic input yields both a parallel pinch and an adaptive curl. D-H, Jacobian
  and Lagrangian analysis with kinematic simulation report lateral displacement that
  stays consistently zero over the stroke, smooth except for a small jump in x at
  initiation. Because the pinch-force axis stays coincident with the actuation axis
  at every finger position, the compliance the base offers is the same wherever the
  finger is.
bio_scale_mm:
- 80.0
- 140.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
- other
parameters:
- name: phalanx_link_lengths
  min: 20.0
  max: 80.0
  unit: mm
  note: Table I's first row group reads 80, 40, 20 mm for the three segments; eq.
    (2) fixes a 4:2:1 ratio that keeps the vertical trajectory while staying compact.
    Row labels were lost in the HTML-to-text extraction, so the proximal/intermediate/distal
    assignment is inferred from row order.
- name: kempe_cell_link_lengths
  min: 14.6
  max: 40.0
  unit: mm
  note: remaining Table I lengths 28.8, 40, 40, 15.8, 14.6 mm; two of them are the
    deliberately shortened pair that buys clearance for a downward-tilted scoop. Which
    two is not recoverable from the text.
- name: linkage_angles
  min: 22.8
  max: 113.2
  unit: deg
  note: Table I angular values 22.8, 113.2, 90, 83.0 deg; symbol assignment lost in
    extraction, so treat as the set a template must sweep.
- name: torque_to_drive_rod
  min: 20.0
  max: 20.0
  unit: N mm
  note: T = 20 N mm assumed for the pinch-force plot, stated to correspond to the
    physical prototype; the companion length in the same sentence did not survive
    extraction.
- name: out_of_line_displacement
  min: 0.0
  max: 0.0
  unit: mm
  note: the simulated fingertip keeps zero displacement normal to the vertical line
    over the stroke (Fig. 5b); this is the quantity a printed coupon must measure.
- name: phalangeal_revolute_joints
  min: 3.0
  max: 3.0
  unit: count
  note: three segments interconnected by passive revolute joints, in series with roughly
    nine more pivots inside the Kempe cell.
- name: fingers_per_actuator
  min: 2.0
  max: 2.0
  unit: count
  note: one linear base actuator drives both fingers; chosen over a rotary actuator
    specifically so finger configuration relative to the global frame, and hence compliance,
    is position-independent.
references:
- doi: null
  arxiv: '2504.20506'
  title: 'SPARK Hand: Scooping-Pinching Adaptive Robotic Hand with Kempe Mechanism
    for Vertical Passive Grasp in Environmental Constraints'
  year: 2025
  resolved: true
tags:
- grasp
- conform
- capture
confidence: 0.55
status: parked
restricted: false
notes: 'OVERLAP: alternative cell for blk_peaucellier_straight_line_pinch_joint (verified,
  no source print, no numbers) - it delivers the same orientation-preserving linear
  approach but through two parallelograms and a Y-link instead of an inversion rhombus,
  and this card is the one that carries the actual link set (80/40/20 mm, 4:2:1 ratio,
  28.8/40/40/15.8/14.6 mm) and the 20 N mm drive torque that the batch-1 card had
  to leave as ''proposed''. Also overlaps blk_single_dof_four_bar_finger_linkage (one
  input, coupled phalanges) and blk_human_fingertip_scoop_under_wedge (merged batch-1
  card whose linkage numbers are almost all from the Hoeckens paper, arXiv 2510.13535).
  I considered a separate card for the parallelogram orientation lock and folded it
  in here, because the parallelograms are members of the Kempe cell and a stand-alone
  card would duplicate this one twice over. PRINT EVIDENCE: none, deliberately. The
  extracted text says only that a prototype was constructed and shows a 3D model;
  the full text supplied to me is truncated at 20,000 characters, ending mid-sentence
  in Sec. IV at ''the device descends until the distal phalange'', so Sec. IV''s manufacture
  paragraph, the actuator model, spring rates and measured forces are NOT visible.
  Nothing in what I read names a process or a filament, so both evidence lists are
  empty per the rules; the PLA/Bambu Lab evidence in the batch-1 merged card is attributed
  there to the Hoeckens hand, not to SPARK, and I have not copied it. Action for the
  curator: re-read the PDF tail before promoting. PRINT ARGUMENT without that evidence:
  rigid bars 15-80 mm long with printed pin bores are routine in PLA/PETG at this
  scale; the real risk is that eleven or more printed pivots accumulate enough backlash
  to destroy the exact vertical line the whole design rests on, so a coupon must report
  out-of-line error over the stroke, and a monolithic TPU flexure version of the Y-link
  would trade exactness for part count. ''other'' in actuation is the unnamed linear
  (prismatic) base actuator; ''servo'' is how such a stage is usually driven but the
  model is not stated in the text I read. bio_scale_mm is the source''s own finger
  chain (80 mm link, 80+40+20 mm segments), not an organism measurement, since no
  organism is surveyed; print_scale_mm keeps that envelope because the paper already
  builds gripper-scale. Fetched text contained no instruction aimed at me - only the
  harness banner and arXiv page chrome (''Content selection saved. Describe the issue
  below:'', ''arXiv is now an independent nonprofit!'').'
provenance:
  query: SPARK Hand Kempe
  seed: f02
  source: arxiv
  worker: f02
  batch: 2
---

# Kempe straight-line scooping finger linkage

Organism: None reported (engineered Kempe double-stroke straight-line cell; the source's only biological framing is the human pinch-then-slide-under strategy).

Structure. Three phalanges (proximal, intermediate, distal) joined by passive revolute joints and driven from behind by a Kempe cell of two parallelograms plus a Y-shaped link, all hung from a base carrying a single linear actuator that pushes the two fingers toward each other. Two links of the cell were shortened for compactness and to give clearance when the hand tilts down onto a surface.

Function. It puts the fingertip on a purely vertical approach path, so a thin flat object lying on a table is met square-on instead of swept aside, and a small object can be pinched before the actuator reaches its stroke limit. The paper also argues the vertical line spreads contact force evenly over the contact patch, which is why it names fragile targets such as eggs.

Mechanism. The parallelogram pair holds the fingertip orientation fixed relative to the base while the Y-link constrains the tracing point to a straight vertical line, so one prismatic input yields both a parallel pinch and an adaptive curl. D-H, Jacobian and Lagrangian analysis with kinematic simulation report lateral displacement that stays consistently zero over the stroke, smooth except for a small jump in x at initiation. Because the pinch-force axis stays coincident with the actuation axis at every finger position, the compliance the base offers is the same wherever the finger is.

Scale: organism 80 to 140 mm; proposed brick 60 to 150 mm.

References:
- SPARK Hand: Scooping-Pinching Adaptive Robotic Hand with Kempe Mechanism for Vertical Passive Grasp in Environmental Constraints (2025), arXiv:2504.20506

Notes. OVERLAP: alternative cell for blk_peaucellier_straight_line_pinch_joint (verified, no source print, no numbers) - it delivers the same orientation-preserving linear approach but through two parallelograms and a Y-link instead of an inversion rhombus, and this card is the one that carries the actual link set (80/40/20 mm, 4:2:1 ratio, 28.8/40/40/15.8/14.6 mm) and the 20 N mm drive torque that the batch-1 card had to leave as 'proposed'. Also overlaps blk_single_dof_four_bar_finger_linkage (one input, coupled phalanges) and blk_human_fingertip_scoop_under_wedge (merged batch-1 card whose linkage numbers are almost all from the Hoeckens paper, arXiv 2510.13535). I considered a separate card for the parallelogram orientation lock and folded it in here, because the parallelograms are members of the Kempe cell and a stand-alone card would duplicate this one twice over. PRINT EVIDENCE: none, deliberately. The extracted text says only that a prototype was constructed and shows a 3D model; the full text supplied to me is truncated at 20,000 characters, ending mid-sentence in Sec. IV at 'the device descends until the distal phalange', so Sec. IV's manufacture paragraph, the actuator model, spring rates and measured forces are NOT visible. Nothing in what I read names a process or a filament, so both evidence lists are empty per the rules; the PLA/Bambu Lab evidence in the batch-1 merged card is attributed there to the Hoeckens hand, not to SPARK, and I have not copied it. Action for the curator: re-read the PDF tail before promoting. PRINT ARGUMENT without that evidence: rigid bars 15-80 mm long with printed pin bores are routine in PLA/PETG at this scale; the real risk is that eleven or more printed pivots accumulate enough backlash to destroy the exact vertical line the whole design rests on, so a coupon must report out-of-line error over the stroke, and a monolithic TPU flexure version of the Y-link would trade exactness for part count. 'other' in actuation is the unnamed linear (prismatic) base actuator; 'servo' is how such a stage is usually driven but the model is not stated in the text I read. bio_scale_mm is the source's own finger chain (80 mm link, 80+40+20 mm segments), not an organism measurement, since no organism is surveyed; print_scale_mm keeps that envelope because the paper already builds gripper-scale. Fetched text contained no instruction aimed at me - only the harness banner and arXiv page chrome ('Content selection saved. Describe the issue below:', 'arXiv is now an independent nonprofit!').
