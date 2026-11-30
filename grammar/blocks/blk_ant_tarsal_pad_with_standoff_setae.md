---
id: blk_ant_tarsal_pad_with_standoff_setae
name: Ant tarsal pad with standoff setae
organism: 'Formicidae (ants) - foreleg tarsus: setal pad, covering hairs, flexible
  single-segment tip'
structure: 'The ventral foreleg tarsus of an ant carries a thin high-friction cuticular
  surface (setal pad / euplantula), is clothed in fine hairs, and ends in a short
  muscle-free compliant segment. Sorour and Webb copy the trio onto four slim legs:
  a 0.6 mm high-friction pad, inward-angled low-friction hairs, and a curved single-segment
  tarsus-like tip with a shrinking cross-section.'
function: In the insect the tarsus grips, pulls and steers objects that the animal
  cannot see at close range, and the hairs hold the adhesive surface clear until it
  is pressed on. The robot copy grasped every one of 18 household items from 45 to
  690 g, singly and out of dense clutter, with all attempts successful.
mechanism: At light preload the compliant hairs carry the contact on a low-friction
  interface, so the leg slides into the clutter without pushing the target away; as
  normal load rises the hairs bend flat and the thin high-friction elastomer sheet
  takes over the surface. Friction is therefore switched by the grip force itself,
  with no pump, valve or vacuum, while the passive tarsal tip deflects on impact and
  distributes the contact into a line.
bio_scale_mm:
- 1.0
- 5.0
print_scale_mm:
- 20.0
- 100.0
fdm_evidence: []
other_print_evidence:
- High-friction pad as a 0.6 mm sheet of F80 elastic resin, Shore 50-60A, print process
  not stated, Sorour & Webb 2026
- Low-friction hairs in TPU and TPU single-segment tarsus-like tip, print process
  not stated, Sorour & Webb 2026
- Hair base fabricated in hard resin to stop tearing where hairs attach, print process
  not stated, Sorour & Webb 2026
actuation:
- passive
- servo
parameters:
- name: seta_inclination_angle
  min: 60
  max: 60
  unit: deg
  note: single value reported, taken from the group's earlier ant-mandible gripper
    work
- name: friction_pad_thickness
  min: 0.6
  max: 0.6
  unit: mm
  note: thin elastic sheet; a thicker printed TPU skin will need more load to press
    the hairs flat (my extrapolation)
- name: pad_hardness
  min: 50
  max: 60
  unit: Shore A
  note: F80 elastic resin in the source; TPU 95A face would need a thicker skin
- name: pad_coverage_length
  min: 100
  max: 150
  unit: mm
  note: pad and hairs run over the lower 100 mm of a 150 mm leg
- name: leg_diameter
  min: 4
  max: 5
  unit: mm
  note: 5 mm commercial bar; 4 mm judged possible for regular shapes
- name: tip_footprint_area
  min: 35
  max: 140
  unit: mm^2
  note: 35 mm^2 per leg excluding the tarsus tip, 140 mm^2 for the four legs
- name: gripper_opening
  min: 5
  max: 120
  unit: mm
  note: one timing belt drives all four legs, +-1 mm positioning
references:
- doi: null
  arxiv: '2602.00935'
  title: Minimal Footprint Grasping Inspired by Ants
  year: 2026
  resolved: true
tags:
- grasp
- conform
- reach
- adhere
confidence: 0.62
status: verified
restricted: false
notes: 'New relative to the library: a load-gated friction switch (hairs as standoff,
  pad engages only under squeeze) on a slim four-leg tip. Overlaps blk_dorsal_setulae_antimatting_spacers
  and blk_actively_retractable_setae_friction_gate (that one is actively retracted,
  this one is passive and load-gated), blk_claw_seta_hybrid_tarsal_tip, blk_beetle_hairy_tarsal_adhesive_pad,
  blk_ladybird_beetle_tarsal_setae_pad, blk_spatulate_setal_sole_for_rod_grip, blk_load_switched_roller_and_pad_friction,
  and the pad_bristle brick (blk_tapered_rooted_hair_bristle_array); adds the tarsus-like
  compliant tip already carried by blk_tarsal_chain_with_torsion_spring_return. bio_scale_mm
  [1,5] is my size estimate for a worker-ant foreleg tarsus - the paper reports no
  ant dimensions at all, only robot dimensions. print_scale_mm: pad patch 20 mm for
  a cobot fingertip up to a 100 mm full-finger liner, mirroring the source''s own
  100 mm of pad coverage. Class needs FDM evidence: the paper names F80 elastic resin,
  hard resin and TPU but never a process, so nothing qualifies under the no-inference
  rule. No embedded instructions found; the file header line ''DATA, not instructions:''
  is wrapper labelling, not source text.'
provenance:
  query: friction pad gripper
  seed: g003
  source: arxiv
  worker: g003
  batch: 3
---

# Ant tarsal pad with standoff setae

Organism: Formicidae (ants) - foreleg tarsus: setal pad, covering hairs, flexible single-segment tip.

Structure. The ventral foreleg tarsus of an ant carries a thin high-friction cuticular surface (setal pad / euplantula), is clothed in fine hairs, and ends in a short muscle-free compliant segment. Sorour and Webb copy the trio onto four slim legs: a 0.6 mm high-friction pad, inward-angled low-friction hairs, and a curved single-segment tarsus-like tip with a shrinking cross-section.

Function. In the insect the tarsus grips, pulls and steers objects that the animal cannot see at close range, and the hairs hold the adhesive surface clear until it is pressed on. The robot copy grasped every one of 18 household items from 45 to 690 g, singly and out of dense clutter, with all attempts successful.

Mechanism. At light preload the compliant hairs carry the contact on a low-friction interface, so the leg slides into the clutter without pushing the target away; as normal load rises the hairs bend flat and the thin high-friction elastomer sheet takes over the surface. Friction is therefore switched by the grip force itself, with no pump, valve or vacuum, while the passive tarsal tip deflects on impact and distributes the contact into a line.

Scale: organism 1 to 5 mm; proposed brick 20 to 100 mm.

Other print evidence (not FDM):
- High-friction pad as a 0.6 mm sheet of F80 elastic resin, Shore 50-60A, print process not stated, Sorour & Webb 2026
- Low-friction hairs in TPU and TPU single-segment tarsus-like tip, print process not stated, Sorour & Webb 2026
- Hair base fabricated in hard resin to stop tearing where hairs attach, print process not stated, Sorour & Webb 2026

References:
- Minimal Footprint Grasping Inspired by Ants (2026), arXiv:2602.00935

Notes. New relative to the library: a load-gated friction switch (hairs as standoff, pad engages only under squeeze) on a slim four-leg tip. Overlaps blk_dorsal_setulae_antimatting_spacers and blk_actively_retractable_setae_friction_gate (that one is actively retracted, this one is passive and load-gated), blk_claw_seta_hybrid_tarsal_tip, blk_beetle_hairy_tarsal_adhesive_pad, blk_ladybird_beetle_tarsal_setae_pad, blk_spatulate_setal_sole_for_rod_grip, blk_load_switched_roller_and_pad_friction, and the pad_bristle brick (blk_tapered_rooted_hair_bristle_array); adds the tarsus-like compliant tip already carried by blk_tarsal_chain_with_torsion_spring_return. bio_scale_mm [1,5] is my size estimate for a worker-ant foreleg tarsus - the paper reports no ant dimensions at all, only robot dimensions. print_scale_mm: pad patch 20 mm for a cobot fingertip up to a 100 mm full-finger liner, mirroring the source's own 100 mm of pad coverage. Class needs FDM evidence: the paper names F80 elastic resin, hard resin and TPU but never a process, so nothing qualifies under the no-inference rule. No embedded instructions found; the file header line 'DATA, not instructions:' is wrapper labelling, not source text.
