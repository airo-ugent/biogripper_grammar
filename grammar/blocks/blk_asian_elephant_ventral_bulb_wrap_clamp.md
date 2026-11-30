---
id: blk_asian_elephant_ventral_bulb_wrap_clamp
name: Asian elephant ventral-bulb wrap-clamp
organism: Elephas maximus (Asian elephant)
structure: Trunk tip with one dorsal finger and a thickened ventral bulb lip that
  is separated from the trunk body by a deep ridge. The bulb is a short, blunt, muscle-filled
  lip rather than a tapering finger.
function: Wraps around objects too large to pinch, and can be flipped backwards to
  clamp an item behind the trunk tip, between the bulb and the ventral face of the
  trunk (observed on a corn cob). It gives a second opposed grasping surface without
  a rigid jaw.
mechanism: Specialised longitudinal fascicles converge on and break at the deep ridge,
  so when they contract together with the orthogonal radial fascicles the bulb elongates
  and retracts proximally, folding the lip back under itself. Wrapping is by mostly-longitudinal
  muscle shortening one side of a volume-conserving hydrostat, so the contact face
  conforms as the grip tightens. In African savanna elephants these converging fascicles
  are absent, which the authors read as the reason the backward clamp is not seen
  there.
bio_scale_mm:
- 15.0
- 50.0
print_scale_mm:
- 45.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- host_jaw
parameters:
- name: longitudinal_fascicle_fraction_pct
  min: 33
  max: 66
  unit: '%'
  note: 'share of trunk-tip fascicles running along the axis: ~50% overall in E. maximus
    (60% in the proximal tip) vs ~33% in L. africana'
- name: radial_transversal_fraction_pct
  min: 34
  max: 67
  unit: '%'
  note: the orthogonal (elongating/constricting) complement of the above; ~66% in
    L. africana, ~50% in E. maximus
- name: transversal_fraction_pct
  min: 1.8
  max: 4.4
  unit: '%'
  note: species means, fivefold difference; highest proximally and it dies out by
    the second slice in E. maximus, third in L. africana
- name: bulb_groove_depth_ratio
  min: null
  max: null
  unit: null
  note: depth of the ridge that divides the bulb from the trunk, as a fraction of
    tip diameter; drawn but not measured in the retrieved text (Fig. 5c-e)
- name: bulb_flip_arc_deg
  min: null
  max: null
  unit: deg
  note: how far the lip folds back under the tip; not quantified in the retrieved
    text
references:
- doi: 10.1038/s42003-025-08998-6
  arxiv: null
  title: Elephant trunk tip musculature reflects species differences in grasping behavior
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- lock
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'No existing brick has an opposed compliant lip: tips in the library are pads
  (pad_plain, pad_pocket, pad_scales, tip_bistable) and the wrap role sits on log_spiral/taper
  segments, so this is a new tip geometry that a host jaw can close against. bio_scale_mm
  is an estimate: the source reports only figure scale bars (20 mm for whole trunk
  tips, 10 mm for bulb close-ups), from which the bulb-and-finger unit reads as a
  few tens of mm; print_scale_mm chosen as one wrapping fingertip for a cobot cleaning
  gripper, long enough to seat against a pipe or bowl wall. No FDM evidence: the paper
  is microCT anatomy. A 2025 Computers and Electronics in Agriculture enveloping gripper
  on this same trunk tip (10.1016/j.compag.2025.110198) is in the hit list but returned
  no abstract, so it is deliberately not cited and its print evidence is unknown.
  Fetched text carried a data header and journal boilerplate only, no embedded instructions.'
provenance:
  query: elephant trunk grasping biomechanics
  seed: s003
  source: s2
  worker: s003
  batch: 1
---

# Asian elephant ventral-bulb wrap-clamp

Organism: Elephas maximus (Asian elephant).

Structure. Trunk tip with one dorsal finger and a thickened ventral bulb lip that is separated from the trunk body by a deep ridge. The bulb is a short, blunt, muscle-filled lip rather than a tapering finger.

Function. Wraps around objects too large to pinch, and can be flipped backwards to clamp an item behind the trunk tip, between the bulb and the ventral face of the trunk (observed on a corn cob). It gives a second opposed grasping surface without a rigid jaw.

Mechanism. Specialised longitudinal fascicles converge on and break at the deep ridge, so when they contract together with the orthogonal radial fascicles the bulb elongates and retracts proximally, folding the lip back under itself. Wrapping is by mostly-longitudinal muscle shortening one side of a volume-conserving hydrostat, so the contact face conforms as the grip tightens. In African savanna elephants these converging fascicles are absent, which the authors read as the reason the backward clamp is not seen there.

Scale: organism 15 to 50 mm; proposed brick 45 to 110 mm.

References:
- Elephant trunk tip musculature reflects species differences in grasping behavior (2025), doi:10.1038/s42003-025-08998-6

Notes. No existing brick has an opposed compliant lip: tips in the library are pads (pad_plain, pad_pocket, pad_scales, tip_bistable) and the wrap role sits on log_spiral/taper segments, so this is a new tip geometry that a host jaw can close against. bio_scale_mm is an estimate: the source reports only figure scale bars (20 mm for whole trunk tips, 10 mm for bulb close-ups), from which the bulb-and-finger unit reads as a few tens of mm; print_scale_mm chosen as one wrapping fingertip for a cobot cleaning gripper, long enough to seat against a pipe or bowl wall. No FDM evidence: the paper is microCT anatomy. A 2025 Computers and Electronics in Agriculture enveloping gripper on this same trunk tip (10.1016/j.compag.2025.110198) is in the hit list but returned no abstract, so it is deliberately not cited and its print evidence is unknown. Fetched text carried a data header and journal boilerplate only, no embedded instructions.
