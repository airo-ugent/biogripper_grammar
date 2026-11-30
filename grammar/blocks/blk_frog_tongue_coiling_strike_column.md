---
id: blk_frog_tongue_coiling_strike_column
name: Frog tongue coiling strike column
organism: Rana (water frog) and Periophthalmus (mudskipper), as characterised by the
  source robot
structure: 'A hunting frog''s tongue is a thin soft muscular sheet hinged at the front
  of the jaw, flipped out ahead of the mouth rather than extended from the back. Yang
  2024 replaces it with a monolithic 3D-printed origami actuator: Z-shaped and twist-tower
  cell columns, one variant of the Z-stack built specifically to coil and uncoil as
  a tongue-hunting motion.'
function: The animal projects the tongue to take prey it cannot reach with its jaws,
  then peels it back as the retractor loads. In the robot the coiling/uncoiling variant
  gives a multi-animal amphibious machine a reaching and curling motion alongside
  its pelvic-fin and twist-tower leg actuators.
mechanism: 'In the animal the everted, compliant tongue reaches forward and conforms
  on impact instead of pushing the prey away, which is what makes a soft strike work.
  The printed column supplies the same geometry with no assembly: stacked patterned
  cells shorten along one axis and curl about another from a single actuation input,
  so one print spans extension, bending and coiling. The source demonstrates the motion
  but the abstract reports no projection speed, reach or force, and does not name
  the actuation medium.'
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 40.0
- 110.0
fdm_evidence: []
other_print_evidence:
- 3D-printed origami actuators (Z-shaped, twist tower, pelvic-fin and coiling/uncoiling
  variants) and soft robot prototype, printing process unstated in the abstract, Yang
  2024
actuation:
- other
parameters:
- name: column length
  min: 40.0
  max: 110.0
  unit: mm
  note: not in source; proposed reach of a gripper-mounted probe tongue
- name: coiled tip diameter
  min: 12.0
  max: 45.0
  unit: mm
  note: not in source; sets the gap or tube bore the tip can hook around
- name: origami cell count per column
  min: 4.0
  max: 12.0
  unit: count
  note: not in source; more cells give a tighter coil at the cost of wall count
- name: twist-tower rotation
  min: 0.0
  max: 90.0
  unit: deg
  note: not in source; source names a twist-tower actuator for rotary joints without
    numbers
- name: single-wall thickness
  min: 0.8
  max: 2.4
  unit: mm
  note: not in source; practical FDM range for a monolithic folded wall
references:
- doi: 10.1089/soro.2023.0079
  arxiv: null
  title: 3D-Printed Origami Actuators for a Multianimal-Inspired Soft Robot with Amphibious
    Locomotion and Tongue Hunting
  year: 2024
  resolved: true
tags:
- reach
- wrap
- grasp
- wipe
confidence: 0.5
status: verified
restricted: false
notes: 'Weakest of the three: abstract only, no open-access text in this seed. The
  source is a locomotion paper and its ''tongue hunting'' is a demonstrated motion
  with no performance figures, so the biological anatomy in structure/mechanism is
  my general framing, not the paper''s content - a verifier should treat the biology
  as thin and the brick value as the coiling/uncoiling printed column itself. No duplicate
  in the existing library: blk_log_spiral and taper are continuum bending, not a coiling
  tip, and there is no tendril-coiling brick yet, so this is a placeholder for the
  ''wanted: tendril coiling'' line under grasp and wrap and for reach into narrow
  spaces. Actuation is recorded as ''other'' rather than pneumatic because the abstract
  does not state the driving medium; if the full text shows pressure-driven origami
  the card fails the no-pneumatics promotion criterion unless the coil is retendon-ed.
  Every parameter value is my proposal and is labelled as such; bio_scale_mm [10,
  40] mm is a whole frog tongue estimated, not source-reported. No instruction text
  was found in the fetched material.'
provenance:
  query: tongue inspired soft robot surface cleaning
  seed: s077
  source: s2
  worker: s077
  batch: 1
---

# Frog tongue coiling strike column

Organism: Rana (water frog) and Periophthalmus (mudskipper), as characterised by the source robot.

Structure. A hunting frog's tongue is a thin soft muscular sheet hinged at the front of the jaw, flipped out ahead of the mouth rather than extended from the back. Yang 2024 replaces it with a monolithic 3D-printed origami actuator: Z-shaped and twist-tower cell columns, one variant of the Z-stack built specifically to coil and uncoil as a tongue-hunting motion.

Function. The animal projects the tongue to take prey it cannot reach with its jaws, then peels it back as the retractor loads. In the robot the coiling/uncoiling variant gives a multi-animal amphibious machine a reaching and curling motion alongside its pelvic-fin and twist-tower leg actuators.

Mechanism. In the animal the everted, compliant tongue reaches forward and conforms on impact instead of pushing the prey away, which is what makes a soft strike work. The printed column supplies the same geometry with no assembly: stacked patterned cells shorten along one axis and curl about another from a single actuation input, so one print spans extension, bending and coiling. The source demonstrates the motion but the abstract reports no projection speed, reach or force, and does not name the actuation medium.

Scale: organism 10 to 40 mm; proposed brick 40 to 110 mm.

Other print evidence (not FDM):
- 3D-printed origami actuators (Z-shaped, twist tower, pelvic-fin and coiling/uncoiling variants) and soft robot prototype, printing process unstated in the abstract, Yang 2024

References:
- 3D-Printed Origami Actuators for a Multianimal-Inspired Soft Robot with Amphibious Locomotion and Tongue Hunting (2024), doi:10.1089/soro.2023.0079

Notes. Weakest of the three: abstract only, no open-access text in this seed. The source is a locomotion paper and its 'tongue hunting' is a demonstrated motion with no performance figures, so the biological anatomy in structure/mechanism is my general framing, not the paper's content - a verifier should treat the biology as thin and the brick value as the coiling/uncoiling printed column itself. No duplicate in the existing library: blk_log_spiral and taper are continuum bending, not a coiling tip, and there is no tendril-coiling brick yet, so this is a placeholder for the 'wanted: tendril coiling' line under grasp and wrap and for reach into narrow spaces. Actuation is recorded as 'other' rather than pneumatic because the abstract does not state the driving medium; if the full text shows pressure-driven origami the card fails the no-pneumatics promotion criterion unless the coil is retendon-ed. Every parameter value is my proposal and is labelled as such; bio_scale_mm [10, 40] mm is a whole frog tongue estimated, not source-reported. No instruction text was found in the fetched material.
