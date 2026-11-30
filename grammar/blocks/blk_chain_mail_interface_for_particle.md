---
id: blk_chain_mail_interface_for_particle
name: Chain mail interface for particle jamming
organism: None named by the source - medieval chain-armour link topologies (European
  6-in-1), not an organism
structure: A modular variable-stiffness element of three parts - vacuum chamber, silicone-cast
  actuator body, and a sheet of chain-mail fabric acting as the interface the confinement
  loads - built up as a cantilever whose free end carries hung weights. The mail is
  selected by link topology, and the study ranks European 6-in-1 and rounded-square
  links as the most effective of the configurations it tested.
function: Aimed at wearable robots and soft exoskeletons, it goes limp while the limb
  moves and locks to carry load, which is the same switch a cleaning gripper needs
  between approach and a sustained scrape stroke. Its point for this library is that
  the stiffness ceiling is set at design time by choosing the weave, not only by the
  pump level.
mechanism: Evacuating the chamber applies confining pressure through the mail, and
  the interlinked rings cannot shear past one another, so the fabric and whatever
  it confines lock into a single load-bearing layer. Removing the mail from the same
  chamber drops the stiffness sharply, which is where the reported increase of up
  to 382 per cent over the mail-free configuration comes from. Because that gain tracks
  link topology, reconfiguring the weave reconfigures the achievable stiffness - a
  second, pump-independent dial.
bio_scale_mm:
- 80.0
- 200.0
print_scale_mm:
- 50.0
- 130.0
fdm_evidence: []
other_print_evidence:
- silicone actuator body cast in a mould made by 3D FDM printing with an oil release
  film, two-part silicone at 1:1 by weight vibrated to remove bubbles and cured 4
  h; mould filament and mail material not named, Bermeo 2025
actuation:
- vacuum
- pneumatic
- passive
parameters:
- name: link topology
  min: null
  max: null
  unit: null
  note: European 6-in-1 and rounded square ranked best of the configurations tested;
    the abstract names them without any link dimension
- name: link shape
  min: null
  max: null
  unit: null
  note: rounded square is the named high performer; treated here as a template variable
    a printed brick can sweep
- name: stiffness increase over the mail-free chamber
  min: 382
  max: 382
  unit: '%'
  note: abstract wording is up to 382 per cent relative to the chain-mail-free configuration,
    so the absolute multiplier (3.82x or 4.82x) is not resolvable from what I read
- name: confinement vacuum level
  min: null
  max: null
  unit: kPa
  note: pressure is measured in the test but never specified in the abstract; the
    5-80 kPa sweep used for this fabric family in blk_chain_mail_of_interlocked_truss_grains
    is the starting point
- name: silicone mix ratio
  min: 1
  max: 1
  unit: weight ratio
  note: 1:1 by weight, stated as optimising material use in the cast chamber wall
- name: cure time
  min: 4
  max: 4
  unit: h
  note: stated for the cast chamber before demoulding
- name: mail plies in the interface
  min: null
  max: null
  unit: layers
  note: not stated; a second ply multiplied stiffness in the mail-family card, so
    sweep 1-3
- name: end load and free-end deflection
  min: null
  max: null
  unit: N and deg
  note: the source's own measurement pair - pressure and angle of deformation against
    weights at the free end; reuse this rig, it is exactly the finger-load case
references:
- doi: 10.3390/act14050247
  arxiv: null
  title: A Soft Variable Stiffness Actuator with a Chain Mail Structure as a Particle
    Jamming Interface
  year: 2025
  resolved: true
tags:
- stiffen
- conform
- lock
- wrap
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: same vacuum-jammed mail physics as blk_chain_mail_of_interlocked_truss_grains
  and blk_vacuum_jammed_interlocked_printed_fabric, but the mail is used there as
  the jamming medium and here as an INTERFACE layer between the chamber and what it
  confines, which is a different stack-up for a brick; it also touches blk_patterned_skin_for_a_jamming_palm
  and blk_conform_then_lock_dual_layer_jamming. What it adds that those lack is the
  link topology as a named, reconfigurable stiffness variable with a stated figure
  (382 per cent) and an explicit build recipe. fdm_evidence is empty deliberately:
  the only FDM statement in the source is the mould, the mail links were not printed
  by this author group, and by the rule against inferring process a mould is not a
  printed version of the mechanism - the mould goes under other_print_evidence as
  a cast-in-printed-mould route, which is still the practical recipe for our brick
  (print the mandrel in PETG, skin the chamber). bio_scale_mm 80-200 mm is my own
  estimate of the forearm-to-wrist span this wearable class braces; the source reports
  no organism and no dimension at all. print_scale_mm 50-130 mm is one mail-lined
  finger or a chambered segment, inside the 5-150 mm window and long enough to carry
  many links across its width. DOUBTS: abstract only - this seed returned no text_file
  and no oa_url for any of its ten hits, so nothing below the abstract is known; whether
  the mail is commercial metal or polymer fabric, and whether the 382 per cent is
  bending or end-deflection stiffness, are the first two questions for a full-text
  pull.'
provenance:
  query: chain mail jamming structured fabric
  seed: j035
  source: crossref
  worker: j035
  batch: 3
---

# Chain mail interface for particle jamming

Organism: None named by the source - medieval chain-armour link topologies (European 6-in-1), not an organism.

Structure. A modular variable-stiffness element of three parts - vacuum chamber, silicone-cast actuator body, and a sheet of chain-mail fabric acting as the interface the confinement loads - built up as a cantilever whose free end carries hung weights. The mail is selected by link topology, and the study ranks European 6-in-1 and rounded-square links as the most effective of the configurations it tested.

Function. Aimed at wearable robots and soft exoskeletons, it goes limp while the limb moves and locks to carry load, which is the same switch a cleaning gripper needs between approach and a sustained scrape stroke. Its point for this library is that the stiffness ceiling is set at design time by choosing the weave, not only by the pump level.

Mechanism. Evacuating the chamber applies confining pressure through the mail, and the interlinked rings cannot shear past one another, so the fabric and whatever it confines lock into a single load-bearing layer. Removing the mail from the same chamber drops the stiffness sharply, which is where the reported increase of up to 382 per cent over the mail-free configuration comes from. Because that gain tracks link topology, reconfiguring the weave reconfigures the achievable stiffness - a second, pump-independent dial.

Scale: organism 80 to 200 mm; proposed brick 50 to 130 mm.

Other print evidence (not FDM):
- silicone actuator body cast in a mould made by 3D FDM printing with an oil release film, two-part silicone at 1:1 by weight vibrated to remove bubbles and cured 4 h; mould filament and mail material not named, Bermeo 2025

References:
- A Soft Variable Stiffness Actuator with a Chain Mail Structure as a Particle Jamming Interface (2025), doi:10.3390/act14050247

Notes. OVERLAP: same vacuum-jammed mail physics as blk_chain_mail_of_interlocked_truss_grains and blk_vacuum_jammed_interlocked_printed_fabric, but the mail is used there as the jamming medium and here as an INTERFACE layer between the chamber and what it confines, which is a different stack-up for a brick; it also touches blk_patterned_skin_for_a_jamming_palm and blk_conform_then_lock_dual_layer_jamming. What it adds that those lack is the link topology as a named, reconfigurable stiffness variable with a stated figure (382 per cent) and an explicit build recipe. fdm_evidence is empty deliberately: the only FDM statement in the source is the mould, the mail links were not printed by this author group, and by the rule against inferring process a mould is not a printed version of the mechanism - the mould goes under other_print_evidence as a cast-in-printed-mould route, which is still the practical recipe for our brick (print the mandrel in PETG, skin the chamber). bio_scale_mm 80-200 mm is my own estimate of the forearm-to-wrist span this wearable class braces; the source reports no organism and no dimension at all. print_scale_mm 50-130 mm is one mail-lined finger or a chambered segment, inside the 5-150 mm window and long enough to carry many links across its width. DOUBTS: abstract only - this seed returned no text_file and no oa_url for any of its ten hits, so nothing below the abstract is known; whether the mail is commercial metal or polymer fabric, and whether the 382 per cent is bending or end-deflection stiffness, are the first two questions for a full-text pull.
