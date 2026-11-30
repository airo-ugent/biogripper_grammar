---
id: blk_calibrated_workspace_stop_below_module
name: Calibrated workspace stop below module limit
organism: Homo sapiens (digit joint capsule and ligamentous restraint, abstracted)
structure: 'Two nested range limits on one digit: the finger module''s own structural
  stops, and a tighter operating limit imposed where the module seats into the palm
  housing. A monotonic sweep of each servo before use measures the reachable angle
  of every joint and stores it as a per-joint table, and every command is clipped
  jointwise to that table.'
function: It keeps the tendon inside the strain range where the analytic map still
  predicts the joint, so a posture commanded twice comes out the same; over-travel
  would over-stretch the cable, jam a joint against the housing and collide the digits.
  In the hand the usable range likewise sits inside the capsular limit, which is the
  analogy and not a claim the source makes.
mechanism: 'Targets are projected onto the calibrated envelope before they reach the
  servos, so the elastic energy stored in the restoring spring never exceeds what
  the cable''s axial stiffness tolerates; the paper names exactly the three failures
  this avoids: excessive tendon elongation, joint interference and mechanical jamming.
  Each assembled long finger keeps its own parameter set rather than a shared one,
  because assembly and printing variation move the envelope differently per digit,
  so the envelope is a per-brick calibration, not a part number. The sweep that measures
  it is deliberately monotonic, which keeps cable stretch single-valued while the
  limits are being read out.'
bio_scale_mm:
- 55.0
- 100.0
print_scale_mm:
- 45.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- tendon
- passive
parameters:
- name: joints with a calibrated limit entry
  min: 15
  max: 15
  unit: joints
  note: 'Table I rows: thumb IP and MP, DIP/PIP/MCP for each of four long fingers,
    thumb CMC'
- name: admissible workspace per joint
  min: null
  max: null
  unit: rad
  note: the table reports each limit in radian and is obtained by a dedicated monotonic
    servo sweep; every numeral renders blank in our text scrape, so a template must
    carry the clip as a fillable parameter
- name: operational limit relative to structural limit
  min: null
  max: null
  unit: '-'
  note: the paper distinguishes the finger module's structural geometric limits from
    a tighter operating range set by the palm housing; it gives both symbolically
    only
- name: joints exempt from elasticity compensation
  min: 2
  max: 2
  unit: joints
  note: compensation is non-zero only for interphalangeal joints, excluding MCP and
    thumb MP, because those sit closest to the actuator on the shortest path
- name: independent per-digit parameter sets
  min: 4
  max: 4
  unit: sets
  note: each long finger uses its own parameter set rather than a common one, because
    assembled fingers differ geometrically
- name: residual joint-angle MAE inside the envelope
  min: 0.18
  max: 0.23
  unit: deg
  note: index DIP 1.15 deg uncompensated falling to 0.18 deg compensated; all nine
    evaluated joints below 0.23 deg over monotonic sweeps
references:
- doi: null
  arxiv: '2608.16712'
  title: 'H-PAC Hand: Control-Oriented Modeling and Tendon-Elasticity Compensation
    for an Underactuated Robotic Hand'
  year: 2026
  resolved: true
tags:
- grasp
- reach
confidence: 0.75
status: rejected
restricted: false
notes: 'Overlap: the end-stop family already in the library - blk_palmar_plate_extension_stop,
  blk_palmar_plate_extension_end_stop_sheet, blk_elbow_olecranon_bony_end_stop, blk_owl_zygapophyseal_protrusion_end_stops
  - and the bricks flexure and dxl_joint. It also overlaps batch-01 cards that already
  cite this paper: blk_cable_spring_passive_finger_extension (its ''command clip to
  calibrated workspace'' parameter) and blk_coaxial_direct_driven_thumb_cmc (its ''abduction
  workspace'' parameter) both note that Table I''s numerals were lost. What this card
  adds beyond them is the two-level separation - module structural limit versus housing-imposed
  operating limit - and the per-digit calibration convention, which is a brick-assembly
  rule rather than a mechanism of any single joint. The biological anchor is honestly
  an analogy: human capsular range exceeding active range is general anatomy, not
  anything the source reports, and the paper''s own mechanism is engineered. bio_scale_mm
  55-100 mm is the human digit it copies; print_scale_mm 45-90 mm is a finger module
  plus the housing lip that trims it, chosen so the stop is printable as one part
  with the module. Evidence lists empty: no fabrication process is stated anywhere
  in the extracted text. Doubt: without Table I''s numerals the only transferable
  content is the procedure and the two-level structure, so a curator should refill
  this card from the PDF tables. No instruction-like text found in the fetched full
  text.'
provenance:
  query: H-PAC Hand
  seed: f05
  source: arxiv
  worker: f05
  batch: 2
---

# Calibrated workspace stop below module limit

Organism: Homo sapiens (digit joint capsule and ligamentous restraint, abstracted).

Structure. Two nested range limits on one digit: the finger module's own structural stops, and a tighter operating limit imposed where the module seats into the palm housing. A monotonic sweep of each servo before use measures the reachable angle of every joint and stores it as a per-joint table, and every command is clipped jointwise to that table.

Function. It keeps the tendon inside the strain range where the analytic map still predicts the joint, so a posture commanded twice comes out the same; over-travel would over-stretch the cable, jam a joint against the housing and collide the digits. In the hand the usable range likewise sits inside the capsular limit, which is the analogy and not a claim the source makes.

Mechanism. Targets are projected onto the calibrated envelope before they reach the servos, so the elastic energy stored in the restoring spring never exceeds what the cable's axial stiffness tolerates; the paper names exactly the three failures this avoids: excessive tendon elongation, joint interference and mechanical jamming. Each assembled long finger keeps its own parameter set rather than a shared one, because assembly and printing variation move the envelope differently per digit, so the envelope is a per-brick calibration, not a part number. The sweep that measures it is deliberately monotonic, which keeps cable stretch single-valued while the limits are being read out.

Scale: organism 55 to 100 mm; proposed brick 45 to 90 mm.

References:
- H-PAC Hand: Control-Oriented Modeling and Tendon-Elasticity Compensation for an Underactuated Robotic Hand (2026), arXiv:2608.16712

Notes. Overlap: the end-stop family already in the library - blk_palmar_plate_extension_stop, blk_palmar_plate_extension_end_stop_sheet, blk_elbow_olecranon_bony_end_stop, blk_owl_zygapophyseal_protrusion_end_stops - and the bricks flexure and dxl_joint. It also overlaps batch-01 cards that already cite this paper: blk_cable_spring_passive_finger_extension (its 'command clip to calibrated workspace' parameter) and blk_coaxial_direct_driven_thumb_cmc (its 'abduction workspace' parameter) both note that Table I's numerals were lost. What this card adds beyond them is the two-level separation - module structural limit versus housing-imposed operating limit - and the per-digit calibration convention, which is a brick-assembly rule rather than a mechanism of any single joint. The biological anchor is honestly an analogy: human capsular range exceeding active range is general anatomy, not anything the source reports, and the paper's own mechanism is engineered. bio_scale_mm 55-100 mm is the human digit it copies; print_scale_mm 45-90 mm is a finger module plus the housing lip that trims it, chosen so the stop is printable as one part with the module. Evidence lists empty: no fabrication process is stated anywhere in the extracted text. Doubt: without Table I's numerals the only transferable content is the procedure and the two-level structure, so a curator should refill this card from the PDF tables. No instruction-like text found in the fetched full text.
