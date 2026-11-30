---
id: blk_terry_face_tolerant_compliant_hook_pad
name: Terry-face tolerant compliant hook pad
organism: None reported (towel-handling robot cell). Loop-on-hook fastening is separately
  bricked from burdock and bird plumulaceous barbs; this card is the engineering version
structure: A replaceable pad face carrying an array of short pitched compliant hooks,
  set near-vertically so either face of a looped-pile cloth engages them, over a backing
  that keeps the hook array from being swamped by the pile.
function: Lets one pad hold a towel whichever way up it is gripped, and lets it hold
  a wet or damp terry face that a plain friction pad slips on. For a wiping tool the
  same face carries a loop-faced cloth or a hook-faced sponge block through repeated
  strokes.
mechanism: 'Looped pile is a hook-capture surface, so pull-out resistance comes from
  how deep a compliant nub enters the loop field and from the loop''s own bending,
  not from adhesion; near-vertical nubs engage both faces at the cost of some one-way
  sliding. Face-to-face difference matters: a terry towel presents pile on one side
  and a flatter ground on the other, and the industrial cell must classify which face
  is up before folding, so grip behaviour differs by side too. My inference, from
  that asymmetry - the papers give no friction or pull-out measurement.'
bio_scale_mm:
- 10.0
- 30.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: hook nub height
  min: 0.8
  max: 3
  unit: mm
  note: must exceed terry loop height to catch; no value in source, proposed
- name: nub pitch
  min: 1.5
  max: 5
  unit: mm
  note: proposed; FDM-mouldable spacing for a 0.4 mm nozzle
- name: nub tip radius
  min: 0.2
  max: 0.8
  unit: mm
  note: sharp enough to enter a loop, blunt enough to survive a wipe stroke; proposed
- name: nub cant angle from pad normal
  min: 0
  max: 30
  unit: deg
  note: 0 deg = bidirectional hold, 30 deg = one-way drag like a comb; my knob
- name: nub areal density
  min: 4
  max: 30
  unit: nubs/cm^2
  note: proposed; raised with pile depth so the backing does not bottom out
- name: backing land height above nub roots
  min: 0.3
  max: 1.5
  unit: mm
  note: proposed; keeps the cloth from flattening the nubs
references:
- doi: 10.5220/0012297500003660
  arxiv: null
  title: Classification of Towels in a Robotic Workcell Using Deep Neural Networks
  year: 2024
  resolved: true
- doi: 10.1109/robot.2010.5509439
  arxiv: null
  title: Cloth grasp point detection based on multiple-view geometric cues with application
    to robotic towel folding
  year: 2010
  resolved: true
tags:
- adhere
- wipe
- grasp
- lock
- clean
confidence: 0.45
status: verified
restricted: false
notes: 'Lowest-confidence card in this set and the most inferential: the only new
  fact is that three towel types have non-identical faces and a production cell must
  classify face and type (94.5-98.5% face, 99.1% type accuracy) before folding consistently
  - Rossen 2024, and I only had its abstract plus landing page. Nothing there measures
  grip, so the pile-capture mechanism and all parameters are mine. OVERLAP with well-covered
  existing bricks: blk_hook_patch_carrier_for_loop_faced_pads, blk_knit_loop_pitched_compliant_hook_array,
  blk_burdock_burr_hook_on_a_fibre_loop, blk_hook_and_loop_cinch_strap_joint, blk_hooklets_on_compliant_barbule_arms,
  blk_hook_puncture_anchor_in_foam. Its real value to the library is the bidirectional
  (cant angle 0 deg) variant for either-face cloth, which those bricks do not separate
  out. Suggest the curator treat it as a parameter note on the existing hook bricks
  rather than a new brick.'
provenance:
  query: towel folding robot
  seed: m030
  source: openalex
  worker: m030
  batch: 3
---

# Terry-face tolerant compliant hook pad

Organism: None reported (towel-handling robot cell). Loop-on-hook fastening is separately bricked from burdock and bird plumulaceous barbs; this card is the engineering version.

Structure. A replaceable pad face carrying an array of short pitched compliant hooks, set near-vertically so either face of a looped-pile cloth engages them, over a backing that keeps the hook array from being swamped by the pile.

Function. Lets one pad hold a towel whichever way up it is gripped, and lets it hold a wet or damp terry face that a plain friction pad slips on. For a wiping tool the same face carries a loop-faced cloth or a hook-faced sponge block through repeated strokes.

Mechanism. Looped pile is a hook-capture surface, so pull-out resistance comes from how deep a compliant nub enters the loop field and from the loop's own bending, not from adhesion; near-vertical nubs engage both faces at the cost of some one-way sliding. Face-to-face difference matters: a terry towel presents pile on one side and a flatter ground on the other, and the industrial cell must classify which face is up before folding, so grip behaviour differs by side too. My inference, from that asymmetry - the papers give no friction or pull-out measurement.

Scale: organism 10 to 30 mm; proposed brick 25 to 60 mm.

References:
- Classification of Towels in a Robotic Workcell Using Deep Neural Networks (2024), doi:10.5220/0012297500003660
- Cloth grasp point detection based on multiple-view geometric cues with application to robotic towel folding (2010), doi:10.1109/robot.2010.5509439

Notes. Lowest-confidence card in this set and the most inferential: the only new fact is that three towel types have non-identical faces and a production cell must classify face and type (94.5-98.5% face, 99.1% type accuracy) before folding consistently - Rossen 2024, and I only had its abstract plus landing page. Nothing there measures grip, so the pile-capture mechanism and all parameters are mine. OVERLAP with well-covered existing bricks: blk_hook_patch_carrier_for_loop_faced_pads, blk_knit_loop_pitched_compliant_hook_array, blk_burdock_burr_hook_on_a_fibre_loop, blk_hook_and_loop_cinch_strap_joint, blk_hooklets_on_compliant_barbule_arms, blk_hook_puncture_anchor_in_foam. Its real value to the library is the bidirectional (cant angle 0 deg) variant for either-face cloth, which those bricks do not separate out. Suggest the curator treat it as a parameter note on the existing hook bricks rather than a new brick.
