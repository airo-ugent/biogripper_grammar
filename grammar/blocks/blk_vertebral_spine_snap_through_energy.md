---
id: blk_vertebral_spine_snap_through_energy
name: Vertebral spine snap-through energy amplifier
organism: Vertebrata (spinal column; the hit is spine-inspired rather than anchored
  to one species)
structure: 'A soft structure deliberately designed to post-buckle - tunable snap-through
  bistability rather than the single stable rest state that ordinary soft robots are
  built around - instantiated in three machines: a cheetah-like galloping crawler,
  an underwater swimmer, and a soft gripper whose effective stiffness is set by its
  pre-buckled geometry.'
function: 'Lets a soft machine store energy slowly and give it back in tens of milliseconds,
  which is the combination soft materials normally cannot deliver: high locomotion
  speed (2.68 body lengths/s galloping, 0.78 body lengths/s swimming) and high manipulation
  force together.'
mechanism: 'Snap-through between two minima lets the design use the whole strain-energy
  range instead of the small linear basin around one rest state, so the release is
  limited by the material''s wave speed rather than by the actuator''s flow rate.
  In the gripper, the same instability is used as a stiffness switch: over 1 to 10^3
  stiffness modulation with a maximum load capacity of 11.4 kg while the material
  stays soft. The authors present it as a generic principle applicable across actuation
  methods, materials and scales.'
bio_scale_mm:
- 100.0
- 250.0
print_scale_mm:
- 80.0
- 160.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- pneumatic
- tendon
parameters:
- name: stiffness modulation ratio
  min: 1
  max: 1000
  unit: dimensionless
  note: tunable low-to-high over three orders of magnitude in the reported gripper
    - the headline number for a stiffness-switching brick.
- name: maximum held load
  min: null
  max: 11.4
  unit: kg
  note: maximum load capacity stated in the abstract; no geometric set is given for
    it.
- name: energy release time
  min: 0.01
  max: 0.05
  unit: s
  note: stated as 'within tens of milliseconds'; treat as an order-of-magnitude target,
    not a measured pair.
- name: pre-buckle arc rise
  min: null
  max: null
  unit: mm
  note: the knob that tunes where the second minimum sits; not quantified in the abstract
    available to me.
- name: bistable segment count in series
  min: null
  max: null
  unit: count
  note: spine-like repetition of the same snapping unit is implied by the design principle;
    no count stated.
- name: locomotion speed in body lengths per second
  min: 0.78
  max: 2.68
  unit: BL/s
  note: swimmer and galloping crawler respectively - a per-length normalisation our
    print templates inherit directly.
references:
- doi: 10.1126/sciadv.aaz6912
  arxiv: '1810.08571'
  title: 'Leveraging Elastic instabilities for Amplified Performance: spine-inspired
    high-speed and high-force soft robots'
  year: 2018
  resolved: true
tags:
- grasp
- stiffen
- lock
- capture
confidence: 0.65
status: verified
restricted: false
notes: 'Overlap: same negative-stiffness family as blk_series_bistable_arches_with_negative,
  and blk_stag_beetle_localized_snap_through for localised snap as a functional event.
  It adds the quantitative envelope this batch otherwise lacks - three orders of magnitude
  of stiffness modulation and an 11.4 kg held load from one passive element - which
  is the number I would attach to a stiffness-switching wrist or finger brick. Read
  at abstract level only: this hit has no full-text file, so both evidence lists are
  empty because nothing in what I read states a printing process; I have deliberately
  not recorded the fabrication route. Scales: bio_scale_mm is a bookkeeper''s device
  scale (no organism dimensions and no gripper dimensions in the abstract); print_scale_mm
  80-160 mm is a snapping spine-segment chain used as a gripper finger or a stiffness-switching
  wrist shell. Tags do not include a cleaning word because nothing in the source addresses
  wiping or scraping.'
provenance:
  query: bistable gripper
  seed: t004
  source: arxiv
  worker: t004
  batch: 2
---

# Vertebral spine snap-through energy amplifier

Organism: Vertebrata (spinal column; the hit is spine-inspired rather than anchored to one species).

Structure. A soft structure deliberately designed to post-buckle - tunable snap-through bistability rather than the single stable rest state that ordinary soft robots are built around - instantiated in three machines: a cheetah-like galloping crawler, an underwater swimmer, and a soft gripper whose effective stiffness is set by its pre-buckled geometry.

Function. Lets a soft machine store energy slowly and give it back in tens of milliseconds, which is the combination soft materials normally cannot deliver: high locomotion speed (2.68 body lengths/s galloping, 0.78 body lengths/s swimming) and high manipulation force together.

Mechanism. Snap-through between two minima lets the design use the whole strain-energy range instead of the small linear basin around one rest state, so the release is limited by the material's wave speed rather than by the actuator's flow rate. In the gripper, the same instability is used as a stiffness switch: over 1 to 10^3 stiffness modulation with a maximum load capacity of 11.4 kg while the material stays soft. The authors present it as a generic principle applicable across actuation methods, materials and scales.

Scale: organism 100 to 250 mm; proposed brick 80 to 160 mm.

References:
- Leveraging Elastic instabilities for Amplified Performance: spine-inspired high-speed and high-force soft robots (2018), doi:10.1126/sciadv.aaz6912

Notes. Overlap: same negative-stiffness family as blk_series_bistable_arches_with_negative, and blk_stag_beetle_localized_snap_through for localised snap as a functional event. It adds the quantitative envelope this batch otherwise lacks - three orders of magnitude of stiffness modulation and an 11.4 kg held load from one passive element - which is the number I would attach to a stiffness-switching wrist or finger brick. Read at abstract level only: this hit has no full-text file, so both evidence lists are empty because nothing in what I read states a printing process; I have deliberately not recorded the fabrication route. Scales: bio_scale_mm is a bookkeeper's device scale (no organism dimensions and no gripper dimensions in the abstract); print_scale_mm 80-160 mm is a snapping spine-segment chain used as a gripper finger or a stiffness-switching wrist shell. Tags do not include a cleaning word because nothing in the source addresses wiping or scraping.
