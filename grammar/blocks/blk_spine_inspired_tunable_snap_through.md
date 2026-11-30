---
id: blk_spine_inspired_tunable_snap_through
name: Spine-inspired tunable snap-through gripper
organism: Vertebrata (spine) - the source's only biological anchor is 'spine-inspired'
  in its title; it names no species
structure: 'A soft actuator body built on a tunable snap-through bistable element:
  two stable shapes separated by an energy barrier that can be set by geometry, so
  the same part can be biased to snap early or late.'
function: It lets a soft machine store and release energy within tens of milliseconds,
  giving fast and strong motion that soft material alone cannot produce; in the gripper
  form it moves between a low-force and a high-force grasp.
mechanism: 'Unlike an inherently, unimodally stable design, the element is driven
  through a snap-through instability so it fully uses the post-buckling energy landscape,
  jumping between the two minima instead of deforming progressively. That instability
  is what buys speed and force: the release happens in tens of milliseconds. In the
  gripper the barrier is tuned so stiffness can be switched over more than three orders
  of magnitude, from 1 to 10^3, with a maximum load capacity of 11.4 kg.'
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: stiffness modulation ratio
  min: 10
  max: 1000
  unit: ratio
  note: 'source: ''over 1 to 10^3 stiffness modulation'' in the tunable low-to-high-force
    gripper'
- name: maximum held load
  min: 1
  max: 11.4
  unit: kg
  note: 'source: maximum load capacity 11.4 kg for the gripper'
- name: energy release time
  min: 10
  max: 90
  unit: ms
  note: 'source: stores and releases energy ''within tens of milliseconds'''
- name: snap-through arch rise
  min: 2
  max: 15
  unit: mm
  note: proposed; the pre-buckled rise is what sets the barrier height and so the
    trigger force
- name: wall thickness
  min: 1.2
  max: 4
  unit: mm
  note: proposed; the second knob on the barrier, alongside the rise
- name: element span
  min: 20
  max: 100
  unit: mm
  note: proposed; the source's principle is stated as working at multiscales
references:
- doi: 10.1126/sciadv.aaz6912
  arxiv: '1810.08571'
  title: 'Leveraging Elastic instabilities for Amplified Performance: spine-inspired
    high-speed and high-force soft robots'
  year: 2018
  resolved: true
- doi: null
  arxiv: '2405.10961'
  title: Simplified discrete model for axisymmetric dielectric elastomer membranes
    with robotic applications
  year: 2024
  resolved: true
tags:
- grasp
- stiffen
- lock
confidence: 0.55
status: verified
restricted: false
notes: 'Abstract-only card: I read no full text for this hit, so both print-evidence
  lists are empty on purpose - the abstract never says how anything was manufactured,
  and I will not infer a process from a well-known paper. arXiv 2405.10961 is carried
  as a second reference because it independently supports the one claim this card
  needs (the functional range of a soft gripper is amplified by snap-through of a
  membrane), but its dielectric-elastomer actuation is out of scope for the library;
  do not promote an EAP actuator from it. Overlap: this is the stiffness-switching
  framing of tip_bistable / blk_venus_flytrap and of blk_series_bistable_arches_with_negative
  and blk_impact_latched_bistable_arch_gripper - a merge candidate that contributes
  the quantified stiffness ratio (1 to 10^3) and the 11.4 kg load, numbers batch 1
  did not carry. For a cleaning gripper the valuable half is passive: a post-snap
  brick that is soft to load and stiff to carry, which is how a sponge or cloth is
  held against a concave surface without continuous power. The 11.4 kg figure is unlikely
  to be reproduced in a 120 mm TPU print, so treat it as an upper bound from a larger
  rig. bio_scale_mm [0,0]: no organism measurement exists in the abstract.'
provenance:
  query: snap-through gripper
  seed: t005
  source: arxiv
  worker: t005
  batch: 2
---

# Spine-inspired tunable snap-through gripper

Organism: Vertebrata (spine) - the source's only biological anchor is 'spine-inspired' in its title; it names no species.

Structure. A soft actuator body built on a tunable snap-through bistable element: two stable shapes separated by an energy barrier that can be set by geometry, so the same part can be biased to snap early or late.

Function. It lets a soft machine store and release energy within tens of milliseconds, giving fast and strong motion that soft material alone cannot produce; in the gripper form it moves between a low-force and a high-force grasp.

Mechanism. Unlike an inherently, unimodally stable design, the element is driven through a snap-through instability so it fully uses the post-buckling energy landscape, jumping between the two minima instead of deforming progressively. That instability is what buys speed and force: the release happens in tens of milliseconds. In the gripper the barrier is tuned so stiffness can be switched over more than three orders of magnitude, from 1 to 10^3, with a maximum load capacity of 11.4 kg.

Scale: organism 0 to 0 mm; proposed brick 40 to 120 mm.

References:
- Leveraging Elastic instabilities for Amplified Performance: spine-inspired high-speed and high-force soft robots (2018), doi:10.1126/sciadv.aaz6912
- Simplified discrete model for axisymmetric dielectric elastomer membranes with robotic applications (2024), arXiv:2405.10961

Notes. Abstract-only card: I read no full text for this hit, so both print-evidence lists are empty on purpose - the abstract never says how anything was manufactured, and I will not infer a process from a well-known paper. arXiv 2405.10961 is carried as a second reference because it independently supports the one claim this card needs (the functional range of a soft gripper is amplified by snap-through of a membrane), but its dielectric-elastomer actuation is out of scope for the library; do not promote an EAP actuator from it. Overlap: this is the stiffness-switching framing of tip_bistable / blk_venus_flytrap and of blk_series_bistable_arches_with_negative and blk_impact_latched_bistable_arch_gripper - a merge candidate that contributes the quantified stiffness ratio (1 to 10^3) and the 11.4 kg load, numbers batch 1 did not carry. For a cleaning gripper the valuable half is passive: a post-snap brick that is soft to load and stiff to carry, which is how a sponge or cloth is held against a concave surface without continuous power. The 11.4 kg figure is unlikely to be reproduced in a 120 mm TPU print, so treat it as an upper bound from a larger rig. bio_scale_mm [0,0]: no organism measurement exists in the abstract.
