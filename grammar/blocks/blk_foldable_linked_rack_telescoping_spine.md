---
id: blk_foldable_linked_rack_telescoping_spine
name: Foldable linked-rack telescoping spine
organism: Echinoidea (sea urchins) - the source's own stated bio-inspiration for the
  spine field; the fold-and-lock element is an engineered rack chain
structure: 'A sea urchin is a globular test carrying a field of moveable spines that
  project from it. In the robot each spine is a four-level telescope driven by one
  chain of hinged rack links: every link carries gear teeth on one face, a rectangular
  and a cylindrical slot on each side, a trapped pin with two arms, and a hinge at
  each end, and the base carries a holder with two fixed guide cams.'
function: The animal moves about slowly on its spines, uses them for protection, and
  traps drifting food particles in them. The robotic version pays a spine out to push,
  lift and propel the body over rock, sand, snow and water, then folds the same spine
  inside the sphere so the shell can roll away.
mechanism: Driving the pinion outward walks the chain through the holder, whose first
  guide rotates the pin until one arm drops into the rack slot and blocks that hinge,
  so the whole chain becomes a solid rack able to push, pull and carry a load perpendicular
  to its axis at any point along the extension. Reversing the pinion draws the chain
  back through the second guide, which rotates the arm out of the slot and leaves
  only the hinge, so the links fold and overlap into the contracted stack. The lock
  is engaged by the guide geometry once per link rather than by the applied load,
  so the extended column is stiff at every extension and in both bend directions.
bio_scale_mm:
- 10.0
- 100.0
print_scale_mm:
- 40.0
- 150.0
fdm_evidence: []
other_print_evidence:
- Telescopic spine levels (base level in rigid material, the upper three levels a
  rigid-plus-flexible combination) and the outer shell of 24 parts, printed in RGD450
  (rigid) with TangoBlack (flexible), elongation at break 50-65%; the source says
  only '3D printed' - Mateos 2020 (arXiv 2001.04250)
- 'Articulated rack prototype shown with locked (rigid) and unlocked (foldable) segments:
  3D printed links, pin and pin cover working against a metallic pinion; process unstated
  beyond ''3D printed'' - Mateos 2020 (arXiv 2001.04250)'
actuation:
- servo
- other
parameters:
- name: telescopic levels (nested stages)
  min: 2
  max: 4
  unit: count
  note: the prototype spine uses four levels; each extra level buys reach and adds
    a sliding pair
- name: extension ratio, extended over contracted
  min: 2.0
  max: 3.56
  unit: x
  note: reported as 1:3.56 for the four-level spine; the source notes a conventional
    electric telescopic actuator stays below 2x because a rigid piston can be neither
    folded nor bent
- name: gear teeth per rack link
  min: 1
  max: 2
  unit: count
  note: one tooth per link folds to the minimum stack; the prototype uses two because
    they are easier to construct and arrange and still give a good compression ratio
- name: lock arms per link pin
  min: 2
  max: 2
  unit: count
  note: one arm parallel to the extension axis and one perpendicular to it and pointing
    out of the gear, on a pin trapped by a cover
- name: angle between the two pin arms
  min: 90
  max: 90
  unit: deg
  note: the arms are 90 deg apart, so whichever way the chain arrives one arm is presented
    to a guide cam
- name: translation axes locked while extended
  min: 2
  max: 3
  unit: count
  note: 'source comparison table: a single rigid chain locks 2 axes and bends under
    a sideload; the articulated rack and the zip chain lock 3'
- name: reach as a fraction of host body diameter
  min: 0.3
  max: 0.5
  unit: fraction
  note: 'the design target the source sets for the sphere: extend about half the body
    diameter to lift the robot clear of the ground'
- name: spines per host body
  min: 8
  max: 14
  unit: count
  note: 14 actuators placed 8 at the centre of each sphere octave and 6 at the octave
    joins; the robot stands on 3, 4 or 5 of them, so a hub brick needs at least three
    out at a time
references:
- doi: null
  arxiv: '2001.04250'
  title: Bionic Sea Urchin Robot with Foldable Telescopic Actuator
  year: 2020
  resolved: true
tags:
- reach
- lock
- stiffen
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: does the same job as the batch-1 card ''Hyper-Yoshimura self-packed
  deployable segment'' (stow compact, then carry load) and is a merge candidate for
  that deployable family, but its states come from discrete hinges and a positive
  pin-in-slot instead of thin-shell buckling - which answers that card''s own recorded
  doubt that a thick printed crease may not hold the packed state. Distinct from ''Hollow
  telescoping shaft for tool delivery'' and ''Nested precurved-tube variable-curvature
  segment'' (smooth nested tubes that slide but neither take a sideload nor fold away)
  and from ''Retractable anti-buckling sheath'' (buckling resisted by a sheath, not
  by inter-link locks). Different from the jamming family (''Beaded-string jamming
  joint'', ''Granular-jamming growing spine'', ''Compliant-bead jamming hinge'') in
  that stiffness here is load-independent: it does not need tension, vacuum or granular
  pressure. The sea-urchin biology cards already in the library (''Sea urchin spine
  field'', ''Urchin spine joint postural lock'', ''Urchin spine catch apparatus ligament'',
  ''Agitation-set spine ligament catch'') cover the animal''s muscular and ligamentary
  spine steering; none carries a fold-and-lock telescope or a printed prototype, so
  this is the engineering end of the same organism - cross-link rather than merge.
  SCALE: the source''s sentence giving urchin size range had its numbers dropped by
  the HTML extraction, so bio_scale_mm [10,100] is an unverified echinoid-spine placeholder,
  not a reported value; print_scale_mm [40,150] is derived from the source''s own
  1:3.56 ratio (40 mm contracted x 3.56 = 142 mm) at the top of the 5-150 mm envelope,
  not from a measured printed part. EVIDENCE: the paper never says FDM or filament,
  so fdm_evidence is empty; RGD450 and TangoBlack are a rigid/flexible photopolymer
  pair, which is why the prints sit in other_print_evidence - treat the process as
  unstated, not as confirmed resin jetting. NUMBERS LOST: the extraction stripped
  every inline length (extended and contracted lengths, sphere diameter, cam-guide
  widths, actuation speeds in mm/s, the tensile strength), the same failure the brief
  lists for its five full-text seeds; only counts, the 1:3.56 ratio, the locked-axes
  column of the comparison table and the 50-65% elongation survived, which is why
  the parameter set is counts and ratios. ACTUATION: the source uses a geared DC motor
  as the pinion (DRV8835 drivers, ATmega328 controllers), so ''servo''/''other'';
  a tendon pull from the wrist is my proposal for gripper integration and is not in
  the source. PRINT RISK: the lock needs a stiff arm seating in a stiff slot, so links,
  pins and the holder cam want PETG or PLA with tight hinge clearances while TPU belongs
  only in the outer levels, where the source itself used a flexible skin to survive
  impacts; the coupon test is a link that folds before its pin has been cam-rotated,
  i.e. the guide must act on every link before load reaches it, and printed tooth
  flanks are the weakest surface in the chain. INSTRUCTIONS IN FETCHED TEXT: none
  - the file opens with harness wrapper text and carries arXiv page chrome (banner,
  nonprofit notice, license line, ''arXiv:2001.04250v1''); all treated as data.'
provenance:
  query: telescoping robot
  seed: r141
  source: arxiv
  worker: r141
  batch: 2
---

# Foldable linked-rack telescoping spine

Organism: Echinoidea (sea urchins) - the source's own stated bio-inspiration for the spine field; the fold-and-lock element is an engineered rack chain.

Structure. A sea urchin is a globular test carrying a field of moveable spines that project from it. In the robot each spine is a four-level telescope driven by one chain of hinged rack links: every link carries gear teeth on one face, a rectangular and a cylindrical slot on each side, a trapped pin with two arms, and a hinge at each end, and the base carries a holder with two fixed guide cams.

Function. The animal moves about slowly on its spines, uses them for protection, and traps drifting food particles in them. The robotic version pays a spine out to push, lift and propel the body over rock, sand, snow and water, then folds the same spine inside the sphere so the shell can roll away.

Mechanism. Driving the pinion outward walks the chain through the holder, whose first guide rotates the pin until one arm drops into the rack slot and blocks that hinge, so the whole chain becomes a solid rack able to push, pull and carry a load perpendicular to its axis at any point along the extension. Reversing the pinion draws the chain back through the second guide, which rotates the arm out of the slot and leaves only the hinge, so the links fold and overlap into the contracted stack. The lock is engaged by the guide geometry once per link rather than by the applied load, so the extended column is stiff at every extension and in both bend directions.

Scale: organism 10 to 100 mm; proposed brick 40 to 150 mm.

Other print evidence (not FDM):
- Telescopic spine levels (base level in rigid material, the upper three levels a rigid-plus-flexible combination) and the outer shell of 24 parts, printed in RGD450 (rigid) with TangoBlack (flexible), elongation at break 50-65%; the source says only '3D printed' - Mateos 2020 (arXiv 2001.04250)
- Articulated rack prototype shown with locked (rigid) and unlocked (foldable) segments: 3D printed links, pin and pin cover working against a metallic pinion; process unstated beyond '3D printed' - Mateos 2020 (arXiv 2001.04250)

References:
- Bionic Sea Urchin Robot with Foldable Telescopic Actuator (2020), arXiv:2001.04250

Notes. OVERLAP: does the same job as the batch-1 card 'Hyper-Yoshimura self-packed deployable segment' (stow compact, then carry load) and is a merge candidate for that deployable family, but its states come from discrete hinges and a positive pin-in-slot instead of thin-shell buckling - which answers that card's own recorded doubt that a thick printed crease may not hold the packed state. Distinct from 'Hollow telescoping shaft for tool delivery' and 'Nested precurved-tube variable-curvature segment' (smooth nested tubes that slide but neither take a sideload nor fold away) and from 'Retractable anti-buckling sheath' (buckling resisted by a sheath, not by inter-link locks). Different from the jamming family ('Beaded-string jamming joint', 'Granular-jamming growing spine', 'Compliant-bead jamming hinge') in that stiffness here is load-independent: it does not need tension, vacuum or granular pressure. The sea-urchin biology cards already in the library ('Sea urchin spine field', 'Urchin spine joint postural lock', 'Urchin spine catch apparatus ligament', 'Agitation-set spine ligament catch') cover the animal's muscular and ligamentary spine steering; none carries a fold-and-lock telescope or a printed prototype, so this is the engineering end of the same organism - cross-link rather than merge. SCALE: the source's sentence giving urchin size range had its numbers dropped by the HTML extraction, so bio_scale_mm [10,100] is an unverified echinoid-spine placeholder, not a reported value; print_scale_mm [40,150] is derived from the source's own 1:3.56 ratio (40 mm contracted x 3.56 = 142 mm) at the top of the 5-150 mm envelope, not from a measured printed part. EVIDENCE: the paper never says FDM or filament, so fdm_evidence is empty; RGD450 and TangoBlack are a rigid/flexible photopolymer pair, which is why the prints sit in other_print_evidence - treat the process as unstated, not as confirmed resin jetting. NUMBERS LOST: the extraction stripped every inline length (extended and contracted lengths, sphere diameter, cam-guide widths, actuation speeds in mm/s, the tensile strength), the same failure the brief lists for its five full-text seeds; only counts, the 1:3.56 ratio, the locked-axes column of the comparison table and the 50-65% elongation survived, which is why the parameter set is counts and ratios. ACTUATION: the source uses a geared DC motor as the pinion (DRV8835 drivers, ATmega328 controllers), so 'servo'/'other'; a tendon pull from the wrist is my proposal for gripper integration and is not in the source. PRINT RISK: the lock needs a stiff arm seating in a stiff slot, so links, pins and the holder cam want PETG or PLA with tight hinge clearances while TPU belongs only in the outer levels, where the source itself used a flexible skin to survive impacts; the coupon test is a link that folds before its pin has been cam-rotated, i.e. the guide must act on every link before load reaches it, and printed tooth flanks are the weakest surface in the chain. INSTRUCTIONS IN FETCHED TEXT: none - the file opens with harness wrapper text and carries arXiv page chrome (banner, nonprofit notice, license line, 'arXiv:2001.04250v1'); all treated as data.
