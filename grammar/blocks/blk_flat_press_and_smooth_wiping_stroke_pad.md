---
id: blk_flat_press_and_smooth_wiping_stroke_pad
name: Flat press-and-smooth wiping stroke pad
organism: None reported (single-arm RL towel flattening; no organism surveyed)
structure: A broad slightly compliant flat face for pressing cloth against a table,
  with a chamfered or bevelled leading edge and a firmer trailing lip, mounted so
  the face stays close to parallel with the surface under drag.
function: Flattens and smooths a towel before each fold, which the folding systems
  treat as a distinct operation from grasping. In the cleaning task this is the stroke
  that holds a wipe sheet flat against a curved surface and pulls wrinkles out ahead
  of the contact.
mechanism: Wrinkles move ahead of a pressing contact rather than under it, so a bevelled
  leading edge lets the cloth climb into the contact instead of bunching at it, while
  the trailing face keeps the smoothed region under normal load. The flat face distributes
  load over many cloth asperities (looped pile), so the sheet is squeezed rather than
  cut - which is why the same pad can carry a sponge block. Directional smoothing
  is my inference; the sources only establish that flattening is a required primitive
  and that a single arm learns it with reinforcement.
bio_scale_mm:
- 40.0
- 120.0
print_scale_mm:
- 45.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- pneumatic
parameters:
- name: pad face width
  min: 25
  max: 90
  unit: mm
  note: proposed; comparable to a hand-sized wipe stroke, no dimension in source
- name: leading edge bevel
  min: 10
  max: 40
  unit: deg
  note: proposed; keeps the cloth from piling at the front of the stroke
- name: soft face thickness
  min: 3
  max: 12
  unit: mm
  note: TPU face over a rigid carrier, proposed so the pad conforms to a curved surface
- name: infill fraction of the face
  min: 20
  max: 100
  unit: '%'
  note: graded stiffness knob; my proposal, no source value
- name: trailing lip height
  min: 0.5
  max: 3
  unit: mm
  note: proposed; small step that maintains load behind the smoothed line
- name: face camber (curvature across stroke)
  min: 0
  max: 8
  unit: mm
  note: proposed; lets one flat pad ride a convex surface
references:
- doi: 10.1016/j.robot.2023.104506
  arxiv: null
  title: Flattening and folding towels with a single-arm robot based on reinforcement
    learning
  year: 2023
  resolved: true
- doi: 10.1126/scirobotics.adm8151
  arxiv: null
  title: Teaching a single-arm robot to fold towels
  year: 2023
  resolved: true
- doi: 10.48550/arxiv.2205.06714
  arxiv: null
  title: Learning Keypoints from Synthetic Data for Robotic Cloth Folding
  year: 2022
  resolved: true
tags:
- wipe
- conform
- clean
- grasp
confidence: 0.52
status: verified
restricted: false
notes: 'Weakly referenced card - flagging that honestly. Shehawy 2023 came back with
  an EMPTY abstract, so the only thing I took from it is its title (flattening named
  as an operation alongside folding); Yashinski 2023 is a one-sentence Science Robotics
  note confirming a single arm was taught to flatten and fold a towel. Lips 2022 supports
  the split between holding (77%) and deforming (53%) success, i.e. the press stroke
  is the hard part. OVERLAP: blk_passive_self_aligning_wiper_wrist_pad, blk_foamed_tpu_stable_friction_wiping_skin,
  blk_corner_steered_taxel_array_wipe_pad, blk_human_palm_shear_sensing_wipe_pad,
  blk_printed_foam_tpu_pad_with_taped_friction; the anisotropic drag idea is already
  blk_snake_scale, so keep this card as the flat-faced press pad and not a new friction
  texture. No print evidence at all. Kept at confidence 0.52 because the mechanism
  section mixes source evidence with my own inference; trim the bevel/trailing-lip
  claims if the curator wants only source-backed geometry.'
provenance:
  query: towel folding robot
  seed: m030
  source: openalex
  worker: m030
  batch: 3
---

# Flat press-and-smooth wiping stroke pad

Organism: None reported (single-arm RL towel flattening; no organism surveyed).

Structure. A broad slightly compliant flat face for pressing cloth against a table, with a chamfered or bevelled leading edge and a firmer trailing lip, mounted so the face stays close to parallel with the surface under drag.

Function. Flattens and smooths a towel before each fold, which the folding systems treat as a distinct operation from grasping. In the cleaning task this is the stroke that holds a wipe sheet flat against a curved surface and pulls wrinkles out ahead of the contact.

Mechanism. Wrinkles move ahead of a pressing contact rather than under it, so a bevelled leading edge lets the cloth climb into the contact instead of bunching at it, while the trailing face keeps the smoothed region under normal load. The flat face distributes load over many cloth asperities (looped pile), so the sheet is squeezed rather than cut - which is why the same pad can carry a sponge block. Directional smoothing is my inference; the sources only establish that flattening is a required primitive and that a single arm learns it with reinforcement.

Scale: organism 40 to 120 mm; proposed brick 45 to 120 mm.

References:
- Flattening and folding towels with a single-arm robot based on reinforcement learning (2023), doi:10.1016/j.robot.2023.104506
- Teaching a single-arm robot to fold towels (2023), doi:10.1126/scirobotics.adm8151
- Learning Keypoints from Synthetic Data for Robotic Cloth Folding (2022), doi:10.48550/arxiv.2205.06714

Notes. Weakly referenced card - flagging that honestly. Shehawy 2023 came back with an EMPTY abstract, so the only thing I took from it is its title (flattening named as an operation alongside folding); Yashinski 2023 is a one-sentence Science Robotics note confirming a single arm was taught to flatten and fold a towel. Lips 2022 supports the split between holding (77%) and deforming (53%) success, i.e. the press stroke is the hard part. OVERLAP: blk_passive_self_aligning_wiper_wrist_pad, blk_foamed_tpu_stable_friction_wiping_skin, blk_corner_steered_taxel_array_wipe_pad, blk_human_palm_shear_sensing_wipe_pad, blk_printed_foam_tpu_pad_with_taped_friction; the anisotropic drag idea is already blk_snake_scale, so keep this card as the flat-faced press pad and not a new friction texture. No print evidence at all. Kept at confidence 0.52 because the mechanism section mixes source evidence with my own inference; trim the bevel/trailing-lip claims if the curator wants only source-backed geometry.
