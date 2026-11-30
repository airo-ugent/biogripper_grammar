---
id: blk_tarsal_chain_peel_on_pull_off_asymmetry
name: Tarsal chain peel-on pull-off asymmetry
organism: Gastrophysa viridula (green dock leaf beetle, Chrysomelidae), the five-segment
  tarsal chain and its hairy pads
structure: An articulated chain of tarsomeres, each with hairy adhesive pads on its
  ventral face, hinged to the next and ending in claws, imaged at body scale and at
  single-tarsus scale at the same time.
function: Cycles the adhesive pads on and off a smooth upside-down sheet many times
  a second while the beetle carries its whole weight on them, so attachment is built
  up gently and released fast without peeling by accident.
mechanism: 'Attachment and detachment are not mirror images: they differ systematically
  in both timing and direction. The chain is laid down progressively, segment after
  segment under small load, and it is taken up as a concentrated peel front driven
  from one end in a specific direction, which needs far less force than pulling the
  whole pad off uniformly. The asymmetry was observed in every recording and then
  physically modelled, so it is a kinematic rule the leg follows, not noise.'
bio_scale_mm:
- 0.423
- 4.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- servo
parameters:
- name: links per chain
  min: 3
  max: 6
  unit: count
  note: beetle tarsus is five visible segments plus a hidden fourth (Voigt 2017) plus
    the pretarsus
- name: link length
  min: 6
  max: 18
  unit: mm
  note: scale up of the 0.77-1.26 mm insect tarsomeres
- name: inter-link flexure travel
  min: 20
  max: 90
  unit: deg
  note: how far each hinge curls; sets the peel geometry
- name: peel angle at the last contact line
  min: 10
  max: 45
  unit: deg
  note: small peel angles give easy release; the directional asymmetry is the qualitative
    finding, the number is a template range to test
- name: attach time to detach time ratio
  min: 1.5
  max: 4
  unit: ratio
  note: the source reports the timing asymmetry but not its magnitude in the abstract
    - flag as unverified
- name: normal preload per link
  min: 1
  max: 5
  unit: N
  note: engineering value for a TPU chain pressed onto a surface, not from the biology
- name: sole bristle height
  min: 1
  max: 4
  unit: mm
  note: the printable stand-in for the hairy pads
references:
- doi: 10.1098/rsif.2017.0493
  arxiv: null
  title: Multi-scale tarsal adhesion kinematics of freely-walking dock beetles
  year: 2017
  resolved: true
- doi: 10.1186/s40851-017-0076-5
  arxiv: null
  title: 'Strongest grip on the rod: tarsal morphology and attachment of Japanese
    pine sawyer beetles'
  year: 2017
  resolved: true
tags:
- adhere
- conform
- wipe
- lock
confidence: 0.45
status: verified
restricted: false
notes: 'Overlaps blk_self_cleaning_beetle_hairy_pad (same species, Gastrophysa viridula),
  blk_gecko_toe_pad_self_peeling_release, blk_branched_setae_double_peel_release and
  blk_tarsal_chain_with_torsion_spring_return. What is new: a measured, modelled statement
  that a multi-segment foot with only adhesive pads on its underside still releases
  cleanly because the peel is directional and time-asymmetric - which is the control
  spec for a sticky wiping fingertip that must let go on command without a vacuum
  or a second actuator, and it is an argument for a monolithic TPU link chain rather
  than a single hinge. Only the abstract was available (OA pdf at orbi.uliege.be was
  not fetched for this seed), so no angles, speeds or forces come from the paper itself;
  every numeric in parameters is either an insect surrogate from Voigt 2017 (chain
  length 0.423-4.0 mm) or an engineering placeholder, marked as such. bio_scale_mm
  is the same surrogate range and the dock beetle is much smaller than the 20 mm longhorn
  it is borrowed from. No FDM or other print evidence in this seed.'
provenance:
  query: beetle tarsal claw attachment
  seed: b001
  source: openalex
  worker: b001
  batch: 3
---

# Tarsal chain peel-on pull-off asymmetry

Organism: Gastrophysa viridula (green dock leaf beetle, Chrysomelidae), the five-segment tarsal chain and its hairy pads.

Structure. An articulated chain of tarsomeres, each with hairy adhesive pads on its ventral face, hinged to the next and ending in claws, imaged at body scale and at single-tarsus scale at the same time.

Function. Cycles the adhesive pads on and off a smooth upside-down sheet many times a second while the beetle carries its whole weight on them, so attachment is built up gently and released fast without peeling by accident.

Mechanism. Attachment and detachment are not mirror images: they differ systematically in both timing and direction. The chain is laid down progressively, segment after segment under small load, and it is taken up as a concentrated peel front driven from one end in a specific direction, which needs far less force than pulling the whole pad off uniformly. The asymmetry was observed in every recording and then physically modelled, so it is a kinematic rule the leg follows, not noise.

Scale: organism 0.423 to 4 mm; proposed brick 30 to 70 mm.

References:
- Multi-scale tarsal adhesion kinematics of freely-walking dock beetles (2017), doi:10.1098/rsif.2017.0493
- Strongest grip on the rod: tarsal morphology and attachment of Japanese pine sawyer beetles (2017), doi:10.1186/s40851-017-0076-5

Notes. Overlaps blk_self_cleaning_beetle_hairy_pad (same species, Gastrophysa viridula), blk_gecko_toe_pad_self_peeling_release, blk_branched_setae_double_peel_release and blk_tarsal_chain_with_torsion_spring_return. What is new: a measured, modelled statement that a multi-segment foot with only adhesive pads on its underside still releases cleanly because the peel is directional and time-asymmetric - which is the control spec for a sticky wiping fingertip that must let go on command without a vacuum or a second actuator, and it is an argument for a monolithic TPU link chain rather than a single hinge. Only the abstract was available (OA pdf at orbi.uliege.be was not fetched for this seed), so no angles, speeds or forces come from the paper itself; every numeric in parameters is either an insect surrogate from Voigt 2017 (chain length 0.423-4.0 mm) or an engineering placeholder, marked as such. bio_scale_mm is the same surrogate range and the dock beetle is much smaller than the 20 mm longhorn it is borrowed from. No FDM or other print evidence in this seed.
