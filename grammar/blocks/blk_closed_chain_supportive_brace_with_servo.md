---
id: blk_closed_chain_supportive_brace_with_servo
name: Closed-chain supportive brace with servo stiffness
organism: No organism named (two mechanically coupled tendon-driven continuum arms);
  the biological precedent in our library is an antagonistic biarticular muscle pair
  spanning two limb segments (Mammalia, e.g. the cat gastrocnemius)
structure: A second continuum arm laid alongside the working one and joined to it
  near the tip by a small coupling link, closing a loop from a shared base back to
  the operative tip, with both arms tendon-driven from shared base winches. The printable
  content is that coupling link plus the anchor bosses on the two arms' last segments
  and the range of attachment positions and angles they allow.
function: The supportive arm takes a share of whatever the operative arm carries,
  so the tip deflects less under the same payload while the pair stays flexible, and
  the working arm can still reconfigure freely while the support is slack. Danesh
  et al. add feedback on top so the tip's force-displacement response can be dialled
  online during a pressing task instead of being fixed by the structure.
mechanism: 'Loop closure puts reaction wrenches at the coupling, so the pair''s stiffness
  is set by the connection point, the connection angle and the supportive arm''s tendon
  constraints, i.e. by printed geometry. On top of that, apparent stiffness comes
  from a virtual Cartesian spring: tip position error is turned into a commanded force
  and mapped into tendon tensions through the actuation matrix, with no force sensing
  required, and the achieved directional stiffness rises approximately linearly with
  the commanded gain, so a target stiffness is found from a calibrated slope and intercept.
  Position itself is held by a projected sliding-mode controller whose action stays
  inside the constraint-consistent motion subspace, so the controller never fights
  the closed loop.'
bio_scale_mm:
- 100.0
- 300.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
parameters:
- name: connection point along the operative arm
  min: null
  max: null
  unit: mm from base
  note: named as one of three structural stiffness knobs (from the prior study they
    cite); no value given
- name: connection angle at the coupling
  min: null
  max: null
  unit: deg
  note: second structural knob; the printable version should index this in detents
    rather than fix it
- name: supportive-arm tendon constraints
  min: null
  max: null
  unit: '-'
  note: third structural knob, named without values
- name: commanded apparent-stiffness gain
  min: null
  max: null
  unit: N/mm
  note: commanded, not achieved; achieved directional stiffness is approximately linear
    in it, calibrated slope plus intercept
- name: coupling bore spacing
  min: 20
  max: 40
  unit: mm
  note: my estimate for a printed link that spans two finger backs
- name: anchor boss diameter
  min: 8
  max: 20
  unit: mm
  note: my estimate; sized to a printed finger's wall
- name: gravity orientation tested
  min: 2
  max: 2
  unit: cases
  note: operation validated with gravity both tangential and perpendicular to the
    backbone, which is the cobot's real worst case
references:
- doi: null
  arxiv: '2608.03677'
  title: Active Stiffness Control of a Supportive Continuum Robot
  year: 2026
  resolved: true
tags:
- stiffen
- lock
- wipe
- scrape
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: blk_human_limb_antagonistic_biarticular_stiffness_control, blk_cat_biarticular_gastrocnemius_spring_segment,
  blk_balanced_two_tendon_stiffness_control, blk_antagonistic_tendon_co_contraction,
  blk_servo_current_stiffness_probe_finger and blk_lockable_differential_pose_hold
  all reach for stiffness without jamming. What is new here is structural rather than
  control: brace the continuum with a second continuum, and let servo tension plus
  a position-error spring set how much load the tip shrugs off, with no pump, vacuum,
  heater or lock. Caveats for the librarian: this is a control paper, so a brick can
  only carry the coupling link and its adjustment range while the stiffness range
  lives in calibration; the external loads in their experiments were known in advance
  and the excerpt reports no force sensor. Its 20k-char excerpt ends at section IV,
  before the experimental platform, so although figure 1b shows a tendon-driven SCR
  test article I have no process or material statement and both evidence lists stay
  empty.'
provenance:
  query: variable stiffness continuum
  seed: j009
  source: arxiv
  worker: j009
  batch: 3
---

# Closed-chain supportive brace with servo stiffness

Organism: No organism named (two mechanically coupled tendon-driven continuum arms); the biological precedent in our library is an antagonistic biarticular muscle pair spanning two limb segments (Mammalia, e.g. the cat gastrocnemius).

Structure. A second continuum arm laid alongside the working one and joined to it near the tip by a small coupling link, closing a loop from a shared base back to the operative tip, with both arms tendon-driven from shared base winches. The printable content is that coupling link plus the anchor bosses on the two arms' last segments and the range of attachment positions and angles they allow.

Function. The supportive arm takes a share of whatever the operative arm carries, so the tip deflects less under the same payload while the pair stays flexible, and the working arm can still reconfigure freely while the support is slack. Danesh et al. add feedback on top so the tip's force-displacement response can be dialled online during a pressing task instead of being fixed by the structure.

Mechanism. Loop closure puts reaction wrenches at the coupling, so the pair's stiffness is set by the connection point, the connection angle and the supportive arm's tendon constraints, i.e. by printed geometry. On top of that, apparent stiffness comes from a virtual Cartesian spring: tip position error is turned into a commanded force and mapped into tendon tensions through the actuation matrix, with no force sensing required, and the achieved directional stiffness rises approximately linearly with the commanded gain, so a target stiffness is found from a calibrated slope and intercept. Position itself is held by a projected sliding-mode controller whose action stays inside the constraint-consistent motion subspace, so the controller never fights the closed loop.

Scale: organism 100 to 300 mm; proposed brick 15 to 60 mm.

References:
- Active Stiffness Control of a Supportive Continuum Robot (2026), arXiv:2608.03677

Notes. Overlap: blk_human_limb_antagonistic_biarticular_stiffness_control, blk_cat_biarticular_gastrocnemius_spring_segment, blk_balanced_two_tendon_stiffness_control, blk_antagonistic_tendon_co_contraction, blk_servo_current_stiffness_probe_finger and blk_lockable_differential_pose_hold all reach for stiffness without jamming. What is new here is structural rather than control: brace the continuum with a second continuum, and let servo tension plus a position-error spring set how much load the tip shrugs off, with no pump, vacuum, heater or lock. Caveats for the librarian: this is a control paper, so a brick can only carry the coupling link and its adjustment range while the stiffness range lives in calibration; the external loads in their experiments were known in advance and the excerpt reports no force sensor. Its 20k-char excerpt ends at section IV, before the experimental platform, so although figure 1b shows a tendon-driven SCR test article I have no process or material statement and both evidence lists stay empty.
