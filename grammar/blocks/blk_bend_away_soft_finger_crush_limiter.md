---
id: blk_bend_away_soft_finger_crush_limiter
name: Bend-away soft finger crush limiter
organism: None in source (engineered soft finger); the handled surrogate is Punica
  granatum (pomegranate seed) standing in for Xenopus oocytes
structure: A plain rectangular finger 40 mm long, 10 mm wide and 3 mm thick, printed
  in flexible TPU and fitted to a rigid parallel-jaw end effector in place of the
  hard jaws.
function: It lets the jaw close fully on a delicate item without crushing it, so aperture
  no longer has to be metered to the millimetre for soft objects of varying size.
  Across the trials no seed was crushed whether it was picked from the edge or the
  middle.
mechanism: 'When the jaw meets the object, the finger yields and deflects outward
  around it, so contact force is set by the finger''s bending compliance rather than
  by motor position. Thickness is the tuning variable: the authors report that PLA
  and aluminium fingers of the same job destroyed the surrogate outright. The size
  sweep of soft items runs roughly 5 to 15 mm, so the finger''s deflection has to
  accommodate that spread while still gripping.'
bio_scale_mm:
- 5.42
- 14.42
print_scale_mm:
- 10.0
- 40.0
fdm_evidence: []
other_print_evidence:
- soft gripper fingers 40 x 10 x 3 mm printed in flexible TPU material, process not
  named in the text (materials and geometry are filament-typical), Uriguen Eljuri
  et al. 2025
actuation:
- host_jaw
- passive
parameters:
- name: finger length
  min: 40.0
  max: 40.0
  unit: mm
  note: source value
- name: finger width
  min: 10.0
  max: 10.0
  unit: mm
  note: source value
- name: finger thickness
  min: 1.5
  max: 3.0
  unit: mm
  note: source value 3 mm; thinner yields sooner, so this is the crush threshold knob
- name: surrogate object size
  min: 5.42
  max: 14.42
  unit: mm
  note: reported L x W x H extents of the soft test items, from pomegranate seed to
    coffee bean
- name: jaw closure command
  min: null
  max: null
  unit: mm
  note: full closure is permitted by design, so the finger replaces aperture accuracy
- name: TPU durometer
  min: null
  max: null
  unit: Shore A
  note: not reported in the text I read
references:
- doi: null
  arxiv: '2506.18212'
  title: Haptic-Informed ACT with a Soft Gripper and Recovery-Informed Training for
    Pseudo Oocyte Manipulation
  year: 2025
  resolved: true
tags:
- grasp
- conform
confidence: 0.9
status: verified
restricted: false
notes: 'Overlaps blk_monolithic_compliant_jointed_soft_finger, ''Slip-on soft fingertip
  sleeve'' and the pad_plain brick; the addition is a quantified negative control
  (PLA and aluminium fingers destroyed the items, so the compliant finger is the whole
  enabler) plus explicit finger dimensions for a host-jaw mount. Cheapest brick in
  the seed to reproduce: one rectangular TPU print, no assembly, no pneumatics, so
  confidence is high even though the mechanism is trivially simple. The haptic failure
  detection and recovery training around it are policy, not a brick, and I left them
  out. bio_scale_mm is the reported surrogate-object extents rather than an organism,
  and print_scale_mm is the source''s own finger (width to length); the 3 mm thickness
  is the third axis.'
provenance:
  query: TPU printed gripper
  seed: t001
  source: arxiv
  worker: t001
  batch: 2
---

# Bend-away soft finger crush limiter

Organism: None in source (engineered soft finger); the handled surrogate is Punica granatum (pomegranate seed) standing in for Xenopus oocytes.

Structure. A plain rectangular finger 40 mm long, 10 mm wide and 3 mm thick, printed in flexible TPU and fitted to a rigid parallel-jaw end effector in place of the hard jaws.

Function. It lets the jaw close fully on a delicate item without crushing it, so aperture no longer has to be metered to the millimetre for soft objects of varying size. Across the trials no seed was crushed whether it was picked from the edge or the middle.

Mechanism. When the jaw meets the object, the finger yields and deflects outward around it, so contact force is set by the finger's bending compliance rather than by motor position. Thickness is the tuning variable: the authors report that PLA and aluminium fingers of the same job destroyed the surrogate outright. The size sweep of soft items runs roughly 5 to 15 mm, so the finger's deflection has to accommodate that spread while still gripping.

Scale: organism 5.42 to 14.42 mm; proposed brick 10 to 40 mm.

Other print evidence (not FDM):
- soft gripper fingers 40 x 10 x 3 mm printed in flexible TPU material, process not named in the text (materials and geometry are filament-typical), Uriguen Eljuri et al. 2025

References:
- Haptic-Informed ACT with a Soft Gripper and Recovery-Informed Training for Pseudo Oocyte Manipulation (2025), arXiv:2506.18212

Notes. Overlaps blk_monolithic_compliant_jointed_soft_finger, 'Slip-on soft fingertip sleeve' and the pad_plain brick; the addition is a quantified negative control (PLA and aluminium fingers destroyed the items, so the compliant finger is the whole enabler) plus explicit finger dimensions for a host-jaw mount. Cheapest brick in the seed to reproduce: one rectangular TPU print, no assembly, no pneumatics, so confidence is high even though the mechanism is trivially simple. The haptic failure detection and recovery training around it are policy, not a brick, and I left them out. bio_scale_mm is the reported surrogate-object extents rather than an organism, and print_scale_mm is the source's own finger (width to length); the 3 mm thickness is the third axis.
