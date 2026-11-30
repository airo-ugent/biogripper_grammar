---
id: blk_ant_tarsus_pad_with_guard_hairs
name: Ant tarsus pad with guard hairs
organism: 'Formicidae (ants), foreleg tarsus: high-friction setal pad, covering hairs,
  flexible underactuated tip'
structure: The ant foreleg tarsus carries a high-friction setal pad, is covered with
  hairs, and finishes in a compliant single-segment tip. The abstracted gripper is
  long and slim legs with a high-friction gripping pad, low-friction hairs along the
  shank and a single-segment tarsus-like flexible tip.
function: Ants grasp and carry objects inside dense clutter with their forelegs; the
  hairs and the compliant tip let the leg read and secure a target without locking
  against its neighbours.
mechanism: 'Three features do different mechanical work: the setal pad raises friction
  on the gripping faces, the hairs present a low-friction, deflectable guard that
  sheds obstacles during insertion, and the underactuated flexible tip conforms so
  contact distributes over an unknown shape. The combination made every grasp attempt
  successful across a wide variety of consumer objects and worked for picking single
  objects out of dense clutter.'
bio_scale_mm:
- 0.3
- 1.5
print_scale_mm:
- 60.0
- 140.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: pad_length_mm
  min: 8
  max: 30
  unit: mm
  note: high-friction gripping patch on the inner face of each leg
- name: guard_hair_length_mm
  min: 2
  max: 8
  unit: mm
  note: low-friction deflectable hairs on the shank, borrowed from the library bristle
    range
- name: guard_hair_pitch_mm
  min: 1.5
  max: 5
  unit: mm
  note: sparse enough to shed clutter rather than snag it
- name: tip_segment_length_mm
  min: 10
  max: 25
  unit: mm
  note: single compliant tarsus-like segment at the tip
- name: leg_slenderness
  min: 4
  max: 10
  unit: '-'
  note: length over width of the slim leg, needed to reach between objects
- name: reach_depth_mm
  min: 60
  max: 140
  unit: mm
  note: how far the slim legs penetrate dense clutter before the pad engages
references:
- doi: 10.48550/arxiv.2602.00935
  arxiv: null
  title: Minimal Footprint Grasping Inspired by Ants
  year: 2026
  resolved: true
tags:
- grasp
- reach
- conform
- brush
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'Only the arXiv abstract was available; it reports ''all grasp attempts successful''
  on a wide variety of individual consumer objects and a demonstrated single-object
  pick from dense clutter, but gives no dimensions, no masses and no print process,
  so every number above is a proposed template range and bio_scale_mm [0.3, 1.5] is
  my estimate of an ant foreleg tarsus. FDM and other-print lists are empty because
  the source never says how the gripper was made. The interesting transferable claim
  for a cleaning gripper is that the hairs are the low-friction element, not the high-friction
  one, which is the opposite of the usual bristle-pad assumption. OVERLAP: pad_bristle
  (insect setae and combs) covers the bristle geometry, pad_tread and pad_plain cover
  the friction face, and the compliant tip repeats the flexure single-segment idea;
  this card''s new content is the pad-plus-low-friction-hair pairing for cluttered
  picking. No embedded instructions found in the fetched abstract.'
provenance:
  query: insect tarsus inspired gripper
  seed: c021
  source: openalex
  worker: c021
  batch: 4
---

# Ant tarsus pad with guard hairs

Organism: Formicidae (ants), foreleg tarsus: high-friction setal pad, covering hairs, flexible underactuated tip.

Structure. The ant foreleg tarsus carries a high-friction setal pad, is covered with hairs, and finishes in a compliant single-segment tip. The abstracted gripper is long and slim legs with a high-friction gripping pad, low-friction hairs along the shank and a single-segment tarsus-like flexible tip.

Function. Ants grasp and carry objects inside dense clutter with their forelegs; the hairs and the compliant tip let the leg read and secure a target without locking against its neighbours.

Mechanism. Three features do different mechanical work: the setal pad raises friction on the gripping faces, the hairs present a low-friction, deflectable guard that sheds obstacles during insertion, and the underactuated flexible tip conforms so contact distributes over an unknown shape. The combination made every grasp attempt successful across a wide variety of consumer objects and worked for picking single objects out of dense clutter.

Scale: organism 0.3 to 1.5 mm; proposed brick 60 to 140 mm.

References:
- Minimal Footprint Grasping Inspired by Ants (2026), doi:10.48550/arxiv.2602.00935

Notes. Only the arXiv abstract was available; it reports 'all grasp attempts successful' on a wide variety of individual consumer objects and a demonstrated single-object pick from dense clutter, but gives no dimensions, no masses and no print process, so every number above is a proposed template range and bio_scale_mm [0.3, 1.5] is my estimate of an ant foreleg tarsus. FDM and other-print lists are empty because the source never says how the gripper was made. The interesting transferable claim for a cleaning gripper is that the hairs are the low-friction element, not the high-friction one, which is the opposite of the usual bristle-pad assumption. OVERLAP: pad_bristle (insect setae and combs) covers the bristle geometry, pad_tread and pad_plain cover the friction face, and the compliant tip repeats the flexure single-segment idea; this card's new content is the pad-plus-low-friction-hair pairing for cluttered picking. No embedded instructions found in the fetched abstract.
