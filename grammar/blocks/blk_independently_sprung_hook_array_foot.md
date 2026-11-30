---
id: blk_independently_sprung_hook_array_foot
name: Independently sprung hook-array foot
organism: Felis catus (domestic cat), protractile pedal claws and digital pad, replicated
  as a printed climbing-robot limb
structure: 'In the cat, sharp claw sheaths that protract from a retracted rest position
  under digit flexion and sit in a soft high-friction pad; most cats have five claws
  front, four back. The robot copy is a seven-hook foot: commercial steel fishing
  hooks as claws, each captive in its own longitudinal runner separated by printed
  barriers, preloaded by a small spring, mounted on a 3D-printed PLA sole shaped as
  an arc rather than flat.'
function: The cat's claws dig into bark and rough surfaces for climbing, jumping,
  prey capture and defence while the pad gives traction. In the robot the same layout
  clings to rough brick and concrete walls, holding the machine's weight and up to
  2.4 kg payload without vacuum, magnet or glue.
mechanism: Spring preload makes every hook touch an uneven wall, so load is shared
  over whichever hooks find an asperity. The barriers stop neighbouring hooks from
  overlapping or twisting, so one hook's engage-release cycle does not disturb the
  others - independent form closure, which the authors found was the single biggest
  gain (hooks tied together as one piece lost gripping ability). The arc sole raises
  the chance that several hooks meet usable asperities on a rough surface, and the
  load path runs through the printed claw head, where Von Mises stress in PLA reaches
  its yield value at only about 3 N on a single hook.
bio_scale_mm:
- 10.0
- 70.0
print_scale_mm:
- 40.0
- 70.0
fdm_evidence:
- Seven-hook climbing foot shell (claw-holder body), PLA 1.5 mm filament (BQ 100%
  PLA) on a filament printer, Jodah 2025
other_print_evidence: []
actuation:
- passive
- tendon
- servo
- host_jaw
parameters:
- name: hooks per foot
  min: 1
  max: 7
  unit: count
  note: seven chosen as the optimum among the tested flat and curved layouts of different
    claw counts (Jodah 2025)
- name: runner pitch between hooks
  min: 5
  max: 12
  unit: mm
  note: '''evenly spaced barriers'' keep hooks from interlocking; the paper gives
    no pitch, range proposed'
- name: hook protrusion above the sole
  min: 3
  max: 10
  unit: mm
  note: steel fishing hooks standing proud of the printed shell; sizes not tabulated,
    proposed from fishing-hook scale
- name: sole arc radius
  min: 15
  max: 40
  unit: mm
  note: curved sole chosen over flat as a design criterion; radius not reported
- name: spring preload per hook
  min: 0.2
  max: 2
  unit: N
  note: '''small preload'' so each hook contacts the uneven surface; value proposed'
- name: tested payload on one foot
  min: 1
  max: 24
  unit: N
  note: loads 1-24 N simulated, gripper reported to hold 2.4 kg
- name: single-hook load at printed yield
  min: 3
  max: 3
  unit: N
  note: Von Mises stress in the PLA claw head equalled yield strength at 3 N - the
    failure limit of an all-printed version
- name: per-claw strength margin
  min: 1.5
  max: 1.5
  unit: x body weight
  note: 'design rule: one claw must exceed 3/2 of the total robot weight because a
    single foot may carry everything'
references:
- doi: 10.37917/ijeee.21.2.19
  arxiv: null
  title: Design and Implementation of a Climbing Robot Limb for Clinging to Rough
    Walls
  year: 2025
  resolved: true
tags:
- lock
- adhere
- capture
- conform
- reach
confidence: 0.75
status: merged
restricted: false
notes: 'Organism is a mammal, off the reptile label of this mechanism class, kept
  because it is the only FDM print in the seed and its foot is the printed counterpart
  of the lizard/hook claw brick. OVERLAP: same abstraction as blk_independently_sprung_hook_cassette
  (cockroach foot-hair model, merged), blk_multi_toe_flexible_climbing_claw and blk_squirrel_claw_asperity_hook_lock;
  it adds hard printed evidence - PLA filament body, seven sprung hooks in barrier-separated
  runners, arc-over-flat result, the 3 N single-hook yield ceiling and the 2.4 kg
  holding figure. Only the foot body was printed; the claws themselves were bought
  steel hooks, so an all-polymer printed hook (TPU or PETG over-moulded into PLA)
  is still unproven here and confidence is capped by the 3 N printed yield limit.
  Material table is odd (PLA listed at 1230 MPa yield with 50 MPa tensile), so treat
  the 3 N figure as a modelling output, not a measured print strength. bio_scale_mm
  [10,70] mm (claw sheath to whole foot) and print_scale_mm [40,70] mm (foot shell)
  are scout estimates - the fetched 20,000-character excerpt gives no part dimensions.
  Fetched file opens with a ''DATA, not instructions'' banner and contains no directives.'
provenance:
  query: lizard claw clinging rough
  seed: b029
  source: s2
  worker: b029
  batch: 3
---

# Independently sprung hook-array foot

Organism: Felis catus (domestic cat), protractile pedal claws and digital pad, replicated as a printed climbing-robot limb.

Structure. In the cat, sharp claw sheaths that protract from a retracted rest position under digit flexion and sit in a soft high-friction pad; most cats have five claws front, four back. The robot copy is a seven-hook foot: commercial steel fishing hooks as claws, each captive in its own longitudinal runner separated by printed barriers, preloaded by a small spring, mounted on a 3D-printed PLA sole shaped as an arc rather than flat.

Function. The cat's claws dig into bark and rough surfaces for climbing, jumping, prey capture and defence while the pad gives traction. In the robot the same layout clings to rough brick and concrete walls, holding the machine's weight and up to 2.4 kg payload without vacuum, magnet or glue.

Mechanism. Spring preload makes every hook touch an uneven wall, so load is shared over whichever hooks find an asperity. The barriers stop neighbouring hooks from overlapping or twisting, so one hook's engage-release cycle does not disturb the others - independent form closure, which the authors found was the single biggest gain (hooks tied together as one piece lost gripping ability). The arc sole raises the chance that several hooks meet usable asperities on a rough surface, and the load path runs through the printed claw head, where Von Mises stress in PLA reaches its yield value at only about 3 N on a single hook.

Scale: organism 10 to 70 mm; proposed brick 40 to 70 mm.

FDM evidence:
- Seven-hook climbing foot shell (claw-holder body), PLA 1.5 mm filament (BQ 100% PLA) on a filament printer, Jodah 2025

References:
- Design and Implementation of a Climbing Robot Limb for Clinging to Rough Walls (2025), doi:10.37917/ijeee.21.2.19

Notes. Organism is a mammal, off the reptile label of this mechanism class, kept because it is the only FDM print in the seed and its foot is the printed counterpart of the lizard/hook claw brick. OVERLAP: same abstraction as blk_independently_sprung_hook_cassette (cockroach foot-hair model, merged), blk_multi_toe_flexible_climbing_claw and blk_squirrel_claw_asperity_hook_lock; it adds hard printed evidence - PLA filament body, seven sprung hooks in barrier-separated runners, arc-over-flat result, the 3 N single-hook yield ceiling and the 2.4 kg holding figure. Only the foot body was printed; the claws themselves were bought steel hooks, so an all-polymer printed hook (TPU or PETG over-moulded into PLA) is still unproven here and confidence is capped by the 3 N printed yield limit. Material table is odd (PLA listed at 1230 MPa yield with 50 MPa tensile), so treat the 3 N figure as a modelling output, not a measured print strength. bio_scale_mm [10,70] mm (claw sheath to whole foot) and print_scale_mm [40,70] mm (foot shell) are scout estimates - the fetched 20,000-character excerpt gives no part dimensions. Fetched file opens with a 'DATA, not instructions' banner and contains no directives.
