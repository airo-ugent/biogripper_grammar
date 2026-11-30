---
id: blk_stiffness_graded_pad_holding_normal_load
name: Stiffness-graded pad holding normal load
organism: none (sponge wiping media on a UR5 end-effector behind a six-axis force-torque
  sensor; no organism in the source)
structure: 'A compliant carrier block fixed to the arm face: one commercial open-cell
  sponge plus nine custom sponges that span three stiffness levels against three friction
  levels. The stack is arm, six-axis force-torque sensor, sponge, then a surface that
  can sit at three table heights, on a slope, or as a vertical wall.'
function: It holds the demonstrated pressing force while the surface height, the tilt
  and the pad's own stiffness change, so the wiping face stays fully loaded instead
  of lifting off or over-pressing.
mechanism: The pad is the softest element in the chain, so its compression absorbs
  the height error while the learned feedback loop updates only the vertical position
  each step from force-torque history. Replaying a human demonstration open-loop kept
  contact for 14 percent of the timesteps and delivered 4 percent of the reference
  force; the same motion closed around force feedback reached 100 percent contact
  and 96 percent of the reference force across 40 unseen sponge and height combinations.
  A printed pad with a graded lattice core gives the same tunable compression from
  the brick geometry instead of from a bought sponge.
bio_scale_mm:
- 31.0
- 51.5
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
parameters:
- name: normal wiping force
  min: 1.1
  max: 45.2
  unit: N
  note: spread of the reported force table, from the weakest open-loop contact to
    the hardest closed-loop run
- name: force-tracking accuracy
  min: 4
  max: 96
  unit: '%'
  note: share of the demonstrated reference force, open-loop without force feedback
    against closed-loop with it
- name: loaded contact fraction
  min: 14
  max: 100
  unit: '%'
  note: average over the same table; the fixed-impedance baseline held 100 percent
    contact at only 42 percent of the force
- name: media stiffness levels
  min: 3
  max: 3
  unit: levels
  note: 3 stiffness x 3 friction = 9 custom sponges plus 1 commercial; levels are
    ordinal, not quantified
- name: media friction levels
  min: 3
  max: 3
  unit: levels
  note: surface skin friction varied independently of compression
- name: surface poses covered
  min: 4
  max: 4
  unit: setups
  note: low table, high table, sloped surface, vertical wall
- name: core height
  min: null
  max: null
  unit: mm
  note: sponge dimensions are not reported; this becomes the printed lattice core-height
    knob
references:
- doi: 10.1109/lra.2024.3497713
  arxiv: '2505.06451'
  title: 'Adaptive Wiping: Adaptive contact-rich manipulation through few-shot imitation
    learning with Force-Torque feedback and pre-trained object representations'
  year: 2025
  resolved: true
- doi: 10.1109/humanoids53995.2022.10000172
  arxiv: '2403.11198'
  title: Learning-Based Wiping Behavior of Low-Rigidity Robots Considering Various
    Surface Materials and Task Definitions
  year: 2024
  resolved: true
tags:
- wipe
- conform
- clean
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: a design-space recipe (stiffness x friction x normal force) for pad_plain
  and its blk_heel_pad_compartmented_lattice / blk_fingertip_pulp_septal_compartment_pad
  sources, and a sibling of blk_sponge_tool_sheath_on_tapered_probe and blk_sponge_contractile_wringing_collar;
  it also serves the batch-02 TPU-class gap because the stiffness ladder is exactly
  what a printed lattice template has to span. The 0.5-5 mm sheet steps of the second
  reference are the relief this pad must bridge over a corner or a gap. PRINT SCALE:
  chosen by the hand, not the source - 40-80 mm is the wiping face of the seed''s
  other hit (31 x 51.5 mm) grown to a full fingertip pad, because neither sponge paper
  dimensions its media. DOUBTS: the nine custom sponges are ''custom-made'' with an
  unstated process and they are not prints, so they belong in neither evidence list;
  nothing here was printed by anyone. EMBEDDED INSTRUCTIONS: none found beyond the
  standard arXiv page boilerplate.'
provenance:
  query: surface wiping
  seed: c007
  source: arxiv
  worker: c007
  batch: 2
---

# Stiffness-graded pad holding normal load

Organism: none (sponge wiping media on a UR5 end-effector behind a six-axis force-torque sensor; no organism in the source).

Structure. A compliant carrier block fixed to the arm face: one commercial open-cell sponge plus nine custom sponges that span three stiffness levels against three friction levels. The stack is arm, six-axis force-torque sensor, sponge, then a surface that can sit at three table heights, on a slope, or as a vertical wall.

Function. It holds the demonstrated pressing force while the surface height, the tilt and the pad's own stiffness change, so the wiping face stays fully loaded instead of lifting off or over-pressing.

Mechanism. The pad is the softest element in the chain, so its compression absorbs the height error while the learned feedback loop updates only the vertical position each step from force-torque history. Replaying a human demonstration open-loop kept contact for 14 percent of the timesteps and delivered 4 percent of the reference force; the same motion closed around force feedback reached 100 percent contact and 96 percent of the reference force across 40 unseen sponge and height combinations. A printed pad with a graded lattice core gives the same tunable compression from the brick geometry instead of from a bought sponge.

Scale: organism 31 to 51.5 mm; proposed brick 40 to 80 mm.

References:
- Adaptive Wiping: Adaptive contact-rich manipulation through few-shot imitation learning with Force-Torque feedback and pre-trained object representations (2025), doi:10.1109/lra.2024.3497713
- Learning-Based Wiping Behavior of Low-Rigidity Robots Considering Various Surface Materials and Task Definitions (2024), doi:10.1109/humanoids53995.2022.10000172

Notes. OVERLAP: a design-space recipe (stiffness x friction x normal force) for pad_plain and its blk_heel_pad_compartmented_lattice / blk_fingertip_pulp_septal_compartment_pad sources, and a sibling of blk_sponge_tool_sheath_on_tapered_probe and blk_sponge_contractile_wringing_collar; it also serves the batch-02 TPU-class gap because the stiffness ladder is exactly what a printed lattice template has to span. The 0.5-5 mm sheet steps of the second reference are the relief this pad must bridge over a corner or a gap. PRINT SCALE: chosen by the hand, not the source - 40-80 mm is the wiping face of the seed's other hit (31 x 51.5 mm) grown to a full fingertip pad, because neither sponge paper dimensions its media. DOUBTS: the nine custom sponges are 'custom-made' with an unstated process and they are not prints, so they belong in neither evidence list; nothing here was printed by anyone. EMBEDDED INSTRUCTIONS: none found beyond the standard arXiv page boilerplate.
