---
id: blk_foldable_core_joint_for_compact_stowage
name: Foldable CORE joint for compact stowage
organism: None surveyed (engineered fold-out positioning stage; the library's folding-appendage
  bricks are the nearest biological comparison, my analogy, not the paper's)
structure: 'A compliant rolling-contact (CORE) pivot used as the hinge of a foldable
  two-axis XY precision stage: the mechanism folds flat through these pivots to shrink
  its own envelope, then unfolds into a decoupled translation platform. Alongside
  it Xie models the platform''s input stiffness by a matrix method verified against
  a conventional stiffness method, and compares three bridge-type compliant displacement
  amplifiers in FEA to pick one that magnifies the limited output displacement of
  the actuator.'
function: It lets a working tool collapse to a small package and deploy back into
  a usable geometry, which for a gripper is a pad, brush or scraper head that folds
  to pass a narrow gap or to park flat against the palm and then unfolds square to
  the surface it must clean. The good decoupling Xie reports between the two axes
  means one input still moves the tool in one direction after deployment, so a folded-out
  head stays simple to command.
mechanism: The rolling pivot folds without a pin or a single creasing throat, so the
  stowed stack is thin and the same joint carries load once deployed; the symmetric
  four-path layout is what keeps the two translation axes largely independent. Xie
  determines the input stiffness by matrix method, checks decoupling and dynamics
  in ANSYS, fabricates and experimentally tests a prototype, and closes the loop with
  a PID controller that settles in 70 ms without overshoot, reaches 2 µm resolution
  and holds circular-contouring tracking errors inside ±1 µm.
bio_scale_mm:
- 60.0
- 150.0
print_scale_mm:
- 80.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- other
- passive
parameters:
- name: closed_loop_settling_time
  min: 70.0
  max: 70.0
  unit: ms
  note: measured with PID feedback, no overshoot
- name: positioning_resolution
  min: 2.0
  max: 2.0
  unit: µm
  note: closed-loop resolution of the assembled stage; an FDM print will not reach
    this, it is the reference upper bound
- name: contour_tracking_error
  min: 1.0
  max: 1.0
  unit: µm
  note: maximum tracking error in circular-contouring tests, plus or minus
- name: amplifier_variants_compared
  min: 3
  max: 3
  unit: count
  note: three bridge-type compliant displacement amplifiers simulated and compared;
    the abstract does not say which won or by how much
- name: fold_axes
  min: 1
  max: 2
  unit: count
  note: proposed for a printed head that folds and then translates in one or two directions
- name: folded_to_deployed_height_ratio
  min: null
  max: null
  unit: fraction
  note: the source's purpose is compacting the mechanism structure but never numbers
    the collapse ratio; a template should report it
- name: axis_coupling
  min: null
  max: null
  unit: percent
  note: good decoupling is claimed and simulated; no cross-axis figure survives in
    the abstract
- name: hinge_band_thickness
  min: 1.0
  max: 3.0
  unit: mm
  note: proposed for PETG or TPU; sets both folded stack height and the force needed
    to fold
references:
- doi: 10.2139/ssrn.4080324
  arxiv: null
  title: Development of a Compliant Rolling-Contact Element Based Foldable Xy Stage
    for Micro-Positioning System
  year: 2022
  resolved: true
tags:
- reach
- wipe
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: the folding-through-a-gap function is shared with the library cards
  named ''Earwig anal-fan ring fold'', ''Monolithic thickness-tiered origami fold''
  and ''Turtle neck-folding kink joint'' in bricks.json (cited by their displayed
  names; I did not verify their ids), and the rolling pivot itself overlaps brick
  rolling_contact; its own contribution is a rolling-contact joint that survives being
  folded and unfolded, plus the bridge-type amplifier as the partner element for a
  short-stroke actuator - I found no compliant displacement-amplifier brick in the
  index (grepped the names for ridge/amplif/our-bar/arall/old in bricks.json), so
  the amplifier is folded into this card''s structure and parameters rather than carded
  alone, because the abstract names three variants without giving their geometry or
  the winner. Caveat on the source: 10.2139/ssrn.4080324 is an SSRN preprint record
  (year 2022), so it may be a preprint of a later journal paper; the micro-positioning
  accuracies (2 µm resolution, ±1 µm contouring) belong to a machined, actively controlled
  stage and are quoted here only as the reference behaviour - a printed brick cannot
  reproduce them, so confidence sits at 0.5 for the fold-plus-decoupled-translation
  mechanism, not for the precision. Both evidence lists empty: the abstract says a
  prototype is fabricated and assembled but never states the process or material.
  print_scale_mm [80,150] mm and bio_scale_mm [60,150] are proposed envelopes for
  a folding tool head, no organism is involved. Only an abstract was available. No
  embedded instruction found.'
provenance:
  query: compliant rolling contact element flexure bands
  seed: t014
  source: crossref
  worker: t014
  batch: 2
---

# Foldable CORE joint for compact stowage

Organism: None surveyed (engineered fold-out positioning stage; the library's folding-appendage bricks are the nearest biological comparison, my analogy, not the paper's).

Structure. A compliant rolling-contact (CORE) pivot used as the hinge of a foldable two-axis XY precision stage: the mechanism folds flat through these pivots to shrink its own envelope, then unfolds into a decoupled translation platform. Alongside it Xie models the platform's input stiffness by a matrix method verified against a conventional stiffness method, and compares three bridge-type compliant displacement amplifiers in FEA to pick one that magnifies the limited output displacement of the actuator.

Function. It lets a working tool collapse to a small package and deploy back into a usable geometry, which for a gripper is a pad, brush or scraper head that folds to pass a narrow gap or to park flat against the palm and then unfolds square to the surface it must clean. The good decoupling Xie reports between the two axes means one input still moves the tool in one direction after deployment, so a folded-out head stays simple to command.

Mechanism. The rolling pivot folds without a pin or a single creasing throat, so the stowed stack is thin and the same joint carries load once deployed; the symmetric four-path layout is what keeps the two translation axes largely independent. Xie determines the input stiffness by matrix method, checks decoupling and dynamics in ANSYS, fabricates and experimentally tests a prototype, and closes the loop with a PID controller that settles in 70 ms without overshoot, reaches 2 µm resolution and holds circular-contouring tracking errors inside ±1 µm.

Scale: organism 60 to 150 mm; proposed brick 80 to 150 mm.

References:
- Development of a Compliant Rolling-Contact Element Based Foldable Xy Stage for Micro-Positioning System (2022), doi:10.2139/ssrn.4080324

Notes. Overlap: the folding-through-a-gap function is shared with the library cards named 'Earwig anal-fan ring fold', 'Monolithic thickness-tiered origami fold' and 'Turtle neck-folding kink joint' in bricks.json (cited by their displayed names; I did not verify their ids), and the rolling pivot itself overlaps brick rolling_contact; its own contribution is a rolling-contact joint that survives being folded and unfolded, plus the bridge-type amplifier as the partner element for a short-stroke actuator - I found no compliant displacement-amplifier brick in the index (grepped the names for ridge/amplif/our-bar/arall/old in bricks.json), so the amplifier is folded into this card's structure and parameters rather than carded alone, because the abstract names three variants without giving their geometry or the winner. Caveat on the source: 10.2139/ssrn.4080324 is an SSRN preprint record (year 2022), so it may be a preprint of a later journal paper; the micro-positioning accuracies (2 µm resolution, ±1 µm contouring) belong to a machined, actively controlled stage and are quoted here only as the reference behaviour - a printed brick cannot reproduce them, so confidence sits at 0.5 for the fold-plus-decoupled-translation mechanism, not for the precision. Both evidence lists empty: the abstract says a prototype is fabricated and assembled but never states the process or material. print_scale_mm [80,150] mm and bio_scale_mm [60,150] are proposed envelopes for a folding tool head, no organism is involved. Only an abstract was available. No embedded instruction found.
