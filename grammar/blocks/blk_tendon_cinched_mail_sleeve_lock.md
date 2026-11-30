---
id: blk_tendon_cinched_mail_sleeve_lock
name: Tendon-cinched mail sleeve lock
organism: None in these sources; the biological analogue would be muscle-confined
  dermal armour (Dasypus novemcinctus osteoderms), which our library already carries
  elsewhere and which no source here mentions
structure: A tube of interlocked mail links worn over a finger or wrist, with a cord
  run around its outer ply so the sleeve boundary can be pulled inward mechanically.
  No bag, no seal, no pump - the confinement is a membrane tension applied by a line
  that a tendon or a servo spool can already hold.
function: It would give the two states the vacuum mail bricks give, drapeable while
  positioning and rigid while loading, driven from the same actuator that bends the
  finger, and it would drop the casting and sealing step every chamber-based mail
  brick needs. For a gripper that wipes and scrapes, that means the stiffness switch
  costs no extra module on the arm.
mechanism: Mail folds easily but becomes much stiffer once its boundary is pushed
  in - the compression result reported for the fabric, and the effect both printed
  devices in this seed capture with negative pressure, one over the face and one at
  the edges. A tensioned circumferential cord applies that same inward boundary load
  through link contact force instead of through air, so the rings stop shearing past
  each other and the sleeve turns into a coupler across the joint it wraps. Nothing
  in this seed demonstrates the tendon route; the mechanism claim here is mine, built
  on the confinement physics in the cited abstracts, and the demonstrated vacuum-free
  cousin in our library is the beaded-string jamming joint.
bio_scale_mm:
- 40.0
- 100.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: mail link outer diameter
  min: 4
  max: 12
  unit: mm
  note: no dimension comes from this seed; taken from the grain scale of blk_chain_mail_of_interlocked_truss_grains
    (6-10 mm) and the element scale of blk_beaded_string (4-12 mm)
- name: sleeve band length
  min: 60
  max: 140
  unit: mm
  note: my proposal for a cuff spanning one or two joints, matching the printed scale
    used in blk_vacuum_jammed_mail_wrist_cuff
- name: sleeve bore
  min: 20
  max: 60
  unit: mm
  note: finger-to-wrist range for a cobot brick, my proposal, not source-reported
- name: plies in the sleeve wall
  min: 1
  max: 5
  unit: layers
  note: library range for stacked mail; more plies raised stiffness in the mail-family
    card
- name: circumferential cinch strain
  min: null
  max: null
  unit: '%'
  note: the unknown that replaces the vacuum level; unmeasured anywhere, and the first
    thing to sweep on a coupon
- name: cinch cord diameter
  min: 0.5
  max: 1
  unit: mm
  note: borrowed from the blk_beaded_string tendon size; link edges abrade a round
    line, so a printed flat strap may be the safer tendon
- name: vacuum fallback pressure
  min: 5
  max: 80
  unit: kPa
  note: only if the cinch under-performs; the range used for this fabric family in
    the library
- name: stiffness gain to aim for
  min: 382
  max: 382
  unit: '%'
  note: the mail-interface gain reported by Bermeo 2025, used here as a target, not
    as a measured outcome of cinching
references:
- doi: 10.3390/act14050247
  arxiv: null
  title: A Soft Variable Stiffness Actuator with a Chain Mail Structure as a Particle
    Jamming Interface
  year: 2025
  resolved: true
- doi: 10.1088/2631-8695/ae1888
  arxiv: null
  title: 'Chain mail jamming exosuit for spine rehabilitation: a comprehensive analysis
    and optimization'
  year: 2025
  resolved: true
- doi: 10.1088/2058-7058/34/11/06
  arxiv: null
  title: Chain mail fabric shown to stiffen under pressure
  year: 2021
  resolved: true
tags:
- stiffen
- lock
- conform
- grasp
confidence: 0.4
status: verified
restricted: false
notes: 'THIS CARD IS A PROPOSAL, NOT A SOURCED MECHANISM, and is flagged as such in
  both the mechanism field and here: no source in this seed drives a confinement by
  line, all three cited abstracts confine by pressure. It earns a card only because
  the seed''s mechanism class demands tendon or servo switching while every printed
  mail device found so far in the library is vacuum-driven, and the curator may prefer
  to merge it into jamming_string rather than keep it. OVERLAP: geometry overlaps
  blk_vacuum_jammed_mail_wrist_cuff (a mail cuff over a two-axis joint), physics overlaps
  blk_chain_mail_of_interlocked_truss_grains and blk_vacuum_jammed_interlocked_printed_fabric,
  actuation overlaps the jamming_string brick / blk_beaded_string and blk_tendon_driven_finger_with_jamming_sheath.
  Both evidence lists are empty: the only FDM evidence that is relevant to this idea
  is recorded in other cards, not sourced here (blk_beaded_string cites Filaflex TPU
  83A beads with PLA rigid parts on an Ender 3 S1 Plus via arXiv 2502.04190, and blk_print_in_place_interlocked_hand_skeleton
  cites a Markforged FDM print-in-place interlocked skeleton, both read through the
  library cards, not through the papers, so I cite neither). MAIN PRINT RISK: blk_chain_mail_of_interlocked_truss_grains
  records that powder-bed MJF was chosen for this mail because interconnected geometries
  are a problem for FDM and SLA, so a filament version needs open-section or two-part
  links and a clearance sweep; TPU 83A is the likelier cinch line than our default
  95A. Physics World 2021 is a one-line news abstract and is cited only for the folded-easily-but-stiff-when-compressed
  claim; the underlying study it reports was not returned by this seed with an abstract
  and is not cited.'
provenance:
  query: chain mail jamming structured fabric
  seed: j035
  source: crossref
  worker: j035
  batch: 3
---

# Tendon-cinched mail sleeve lock

Organism: None in these sources; the biological analogue would be muscle-confined dermal armour (Dasypus novemcinctus osteoderms), which our library already carries elsewhere and which no source here mentions.

Structure. A tube of interlocked mail links worn over a finger or wrist, with a cord run around its outer ply so the sleeve boundary can be pulled inward mechanically. No bag, no seal, no pump - the confinement is a membrane tension applied by a line that a tendon or a servo spool can already hold.

Function. It would give the two states the vacuum mail bricks give, drapeable while positioning and rigid while loading, driven from the same actuator that bends the finger, and it would drop the casting and sealing step every chamber-based mail brick needs. For a gripper that wipes and scrapes, that means the stiffness switch costs no extra module on the arm.

Mechanism. Mail folds easily but becomes much stiffer once its boundary is pushed in - the compression result reported for the fabric, and the effect both printed devices in this seed capture with negative pressure, one over the face and one at the edges. A tensioned circumferential cord applies that same inward boundary load through link contact force instead of through air, so the rings stop shearing past each other and the sleeve turns into a coupler across the joint it wraps. Nothing in this seed demonstrates the tendon route; the mechanism claim here is mine, built on the confinement physics in the cited abstracts, and the demonstrated vacuum-free cousin in our library is the beaded-string jamming joint.

Scale: organism 40 to 100 mm; proposed brick 30 to 90 mm.

References:
- A Soft Variable Stiffness Actuator with a Chain Mail Structure as a Particle Jamming Interface (2025), doi:10.3390/act14050247
- Chain mail jamming exosuit for spine rehabilitation: a comprehensive analysis and optimization (2025), doi:10.1088/2631-8695/ae1888
- Chain mail fabric shown to stiffen under pressure (2021), doi:10.1088/2058-7058/34/11/06

Notes. THIS CARD IS A PROPOSAL, NOT A SOURCED MECHANISM, and is flagged as such in both the mechanism field and here: no source in this seed drives a confinement by line, all three cited abstracts confine by pressure. It earns a card only because the seed's mechanism class demands tendon or servo switching while every printed mail device found so far in the library is vacuum-driven, and the curator may prefer to merge it into jamming_string rather than keep it. OVERLAP: geometry overlaps blk_vacuum_jammed_mail_wrist_cuff (a mail cuff over a two-axis joint), physics overlaps blk_chain_mail_of_interlocked_truss_grains and blk_vacuum_jammed_interlocked_printed_fabric, actuation overlaps the jamming_string brick / blk_beaded_string and blk_tendon_driven_finger_with_jamming_sheath. Both evidence lists are empty: the only FDM evidence that is relevant to this idea is recorded in other cards, not sourced here (blk_beaded_string cites Filaflex TPU 83A beads with PLA rigid parts on an Ender 3 S1 Plus via arXiv 2502.04190, and blk_print_in_place_interlocked_hand_skeleton cites a Markforged FDM print-in-place interlocked skeleton, both read through the library cards, not through the papers, so I cite neither). MAIN PRINT RISK: blk_chain_mail_of_interlocked_truss_grains records that powder-bed MJF was chosen for this mail because interconnected geometries are a problem for FDM and SLA, so a filament version needs open-section or two-part links and a clearance sweep; TPU 83A is the likelier cinch line than our default 95A. Physics World 2021 is a one-line news abstract and is cited only for the folded-easily-but-stiff-when-compressed claim; the underlying study it reports was not returned by this seed with an abstract and is not cited.
