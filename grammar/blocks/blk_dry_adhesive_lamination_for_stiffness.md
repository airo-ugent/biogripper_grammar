---
id: blk_dry_adhesive_lamination_for_stiffness
name: Dry-adhesive lamination for stiffness states
organism: Gekkonidae (geckos); gecko-inspired dry adhesive reused as a reversible
  structural bond
structure: A beam or hinge built from stiff laminae whose facing surfaces carry gecko-inspired
  dry adhesive, so the lap joints can be opened and closed again by hand instead of
  being glued or fastened. The individual adhesive faces are small overlaps on otherwise
  rigid sheets, and the states differ only by which laps are engaged.
function: Gives a structure several bending-stiffness states that it holds with no
  power at all and that can be reprogrammed after manufacture, without any change
  of shape. For a gripper that means a finger or wrist segment whose stiffness can
  be retuned between tasks and then left latched while the arm is off.
mechanism: Adhesive engagement between laminae is what decides whether they bend as
  one thick section or slip apart as thin ones, so the stiffness is set by which laps
  are stuck rather than by geometry that has to move. A short pulse of about a second,
  electrostatic or magnetic, is enough to open or close a lap, after which the new
  state holds passively, which is why no continuous power is needed to maintain stiffness.
  The authors derive design guidelines for maximising the ratio between the softest
  and stiffest state and report a modulation ratio of 14.4 experimentally, with simulations
  reaching at least 73.
bio_scale_mm:
- 10.0
- 150.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: stiffness_modulation_ratio
  min: 14.4
  max: 73.0
  unit: ratio
  note: 14.4 measured, at least 73 in simulation; the figure to design a printed laminate
    stack against
- name: reprogram_pulse_duration
  min: 1
  max: 1
  unit: s
  note: electrostatic or magnetic pulse to change state; power is off the rest of
    the time
- name: passively_maintained_states
  min: 1
  max: 4
  unit: count
  note: hinges demonstrated with up to four reprogrammable states, decoupled from
    any shape reconfiguration
- name: state_hold_power
  min: 0
  max: 0
  unit: W
  note: every stiffness state is held passively by the adhesive laps
- name: lamina_thickness_and_lap_length
  min: null
  max: null
  unit: null
  note: not in the abstract I read; the full text is needed before any template value
    can be set for the printed stack
references:
- doi: null
  arxiv: '2312.03866'
  title: Dynamically Reprogrammable Stiffness in Gecko-Inspired Laminated Structures
  year: 2023
  resolved: true
tags:
- stiffen
- lock
confidence: 0.45
status: verified
restricted: false
notes: 'Abstract-only card: I did not have a text file for 2312.03866, so it carries
  no geometric numbers and no print evidence, and it should not be promoted without
  reading the full paper. It is kept because it is the only hit here that uses dry
  adhesion as a structural interface rather than as a gripper face, and it looks new
  to the library: I found no adhesion-based stiffness brick among blk_buckling_honeycomb_bimodal_stiffness,
  blk_beaded_string, blk_gear_shifted_stepped_stiffness_spring or the antagonist co-contraction
  family. Nearest neighbours: blk_directional_cut_pattern_electroadhesive (the same
  electrostatic peeling trick, used there for a grasp face) and the stiffness-switching
  class of this batch, since this is a stiffness mechanism that happens to be built
  out of adhesion. Both print-evidence lists are empty because no source in this seed
  names a filament process for it; the laminate stack itself is a trivially printable
  PETG/PLA part and only the adhesive interlayer would have to be cast or bought,
  which is why confidence is held at 0.45 rather than higher. bio_scale_mm [10, 150]
  is not source-reported: the organism''s functional unit here is the gecko pad, whose
  size the abstract does not give, so the range is this scout''s placeholder spanning
  the pad-to-laminate specimen scale and needs replacing. print_scale_mm 40-120 mm
  is my proposal for a printed finger or wrist segment containing such a hinge.'
provenance:
  query: gecko-inspired adhesive
  seed: g002
  source: arxiv
  worker: g002
  batch: 3
---

# Dry-adhesive lamination for stiffness states

Organism: Gekkonidae (geckos); gecko-inspired dry adhesive reused as a reversible structural bond.

Structure. A beam or hinge built from stiff laminae whose facing surfaces carry gecko-inspired dry adhesive, so the lap joints can be opened and closed again by hand instead of being glued or fastened. The individual adhesive faces are small overlaps on otherwise rigid sheets, and the states differ only by which laps are engaged.

Function. Gives a structure several bending-stiffness states that it holds with no power at all and that can be reprogrammed after manufacture, without any change of shape. For a gripper that means a finger or wrist segment whose stiffness can be retuned between tasks and then left latched while the arm is off.

Mechanism. Adhesive engagement between laminae is what decides whether they bend as one thick section or slip apart as thin ones, so the stiffness is set by which laps are stuck rather than by geometry that has to move. A short pulse of about a second, electrostatic or magnetic, is enough to open or close a lap, after which the new state holds passively, which is why no continuous power is needed to maintain stiffness. The authors derive design guidelines for maximising the ratio between the softest and stiffest state and report a modulation ratio of 14.4 experimentally, with simulations reaching at least 73.

Scale: organism 10 to 150 mm; proposed brick 40 to 120 mm.

References:
- Dynamically Reprogrammable Stiffness in Gecko-Inspired Laminated Structures (2023), arXiv:2312.03866

Notes. Abstract-only card: I did not have a text file for 2312.03866, so it carries no geometric numbers and no print evidence, and it should not be promoted without reading the full paper. It is kept because it is the only hit here that uses dry adhesion as a structural interface rather than as a gripper face, and it looks new to the library: I found no adhesion-based stiffness brick among blk_buckling_honeycomb_bimodal_stiffness, blk_beaded_string, blk_gear_shifted_stepped_stiffness_spring or the antagonist co-contraction family. Nearest neighbours: blk_directional_cut_pattern_electroadhesive (the same electrostatic peeling trick, used there for a grasp face) and the stiffness-switching class of this batch, since this is a stiffness mechanism that happens to be built out of adhesion. Both print-evidence lists are empty because no source in this seed names a filament process for it; the laminate stack itself is a trivially printable PETG/PLA part and only the adhesive interlayer would have to be cast or bought, which is why confidence is held at 0.45 rather than higher. bio_scale_mm [10, 150] is not source-reported: the organism's functional unit here is the gecko pad, whose size the abstract does not give, so the range is this scout's placeholder spanning the pad-to-laminate specimen scale and needs replacing. print_scale_mm 40-120 mm is my proposal for a printed finger or wrist segment containing such a hinge.
