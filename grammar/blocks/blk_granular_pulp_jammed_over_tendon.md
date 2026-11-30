---
id: blk_granular_pulp_jammed_over_tendon
name: Granular pulp jammed over tendon skeleton
organism: 'Homo sapiens finger (the source''s own mapping: granular material as digital
  pulp, tendon skeleton, skin)'
structure: A finger whose core is an articulated skeleton pulled by one tendon, wrapped
  in a stretchable skin, with the space between filled by loose granules standing
  in for the digital pulp; each fingertip is itself a small sealed granule bag.
function: In the loose state the finger flows around a deformable or fragile object
  and forms a posture without denting it; once locked it carries the load firmly and
  resists disturbance. The fingertips can also pick things smaller than the fingertip
  by acting as miniature jamming grippers.
mechanism: Tendon pull bends the skeleton and presses the granule pack onto the object;
  evacuating the air from the envelope removes the free volume between grains, so
  grain-grain contact, friction and geometric interlocking freeze the posture that
  was just shaped. Bending and stiffening are therefore two separate channels, and
  Jiang 2019 does the same with a differential two-chamber layout, one side bending,
  the other side jamming, so angle and stiffness are set independently.
bio_scale_mm:
- 10.0
- 30.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- vacuum
- passive
parameters:
- name: grain diameter
  min: 2
  max: 6
  unit: mm
  note: proposed; no source in this seed gives a size, and Kremer 2023 reports that
    the optimal granular material is application-dependent
- name: fill ratio (particle volume fraction)
  min: null
  max: null
  unit: fraction
  note: Kremer 2023 measured holding force against fill ratio; the numbers fall past
    the 20k-character text available
- name: vacuum differential
  min: 28
  max: 80
  unit: kPa
  note: 28 kPa from lightweight 2x7 W diaphragm pumps versus beyond 80 kPa from a
    bench vacuum pump (Kremer 2023)
- name: envelope wall thickness
  min: 0.5
  max: 2
  unit: mm
  note: proposed for a printed TPU skin; the sources use silicone envelopes
- name: press-on activation force
  min: 2.5
  max: 15
  unit: N
  note: 'Kremer 2023: 2.5 N activation against the payload yields 15 N holding force
    once jammed'
- name: finger segments per tendon
  min: 2
  max: 4
  unit: segments
  note: proposed; skeleton length that still bends on a single cable
references:
- doi: 10.1109/robosoft.2018.8404948
  arxiv: null
  title: Multi-fingered robotic hand based on hybrid mechanism of tendon-driven and
    jamming transition
  year: 2018
  resolved: true
- doi: 10.1088/1748-3190/ab04d1
  arxiv: null
  title: A variable stiffness gripper based on differential drive particle jamming
  year: 2019
  resolved: true
- doi: 10.1109/access.2023.3276486
  arxiv: null
  title: 'TRIGGER: A Lightweight Universal Jamming Gripper for Aerial Grasping'
  year: 2023
  resolved: true
tags:
- grasp
- wrap
- conform
- stiffen
- lock
- capture
confidence: 0.55
status: verified
restricted: false
notes: 'Overlaps existing bricks ''Soft-particle bed wraps then jams'' and ''Particle-fibre
  jamming self-lock'' and the fingertip-pulp family (pad_plain); what this card adds
  is the pairing of a tendon skeleton that sculpts the pack before the lock, and the
  fingertip acting as its own small jamming gripper. No organism measurement is reported
  anywhere in the seed: bio_scale_mm is the human fingertip-pulp scale the source
  alludes to, not a source number; print_scale_mm is a cobot finger chosen so grains
  are at least one tenth of the pocket thickness. Risk for our duty cycle: Terrile
  2021 tested a jamming gripper against tendon and passive grippers in humid and dusty
  conditions and found the purely mechanical passive structure the most robust, and
  an airtight printed TPU envelope is the weak link here. No FDM evidence in this
  source.'
provenance:
  query: tendon-driven jamming gripper
  seed: j022
  source: openalex
  worker: j022
  batch: 3
---

# Granular pulp jammed over tendon skeleton

Organism: Homo sapiens finger (the source's own mapping: granular material as digital pulp, tendon skeleton, skin).

Structure. A finger whose core is an articulated skeleton pulled by one tendon, wrapped in a stretchable skin, with the space between filled by loose granules standing in for the digital pulp; each fingertip is itself a small sealed granule bag.

Function. In the loose state the finger flows around a deformable or fragile object and forms a posture without denting it; once locked it carries the load firmly and resists disturbance. The fingertips can also pick things smaller than the fingertip by acting as miniature jamming grippers.

Mechanism. Tendon pull bends the skeleton and presses the granule pack onto the object; evacuating the air from the envelope removes the free volume between grains, so grain-grain contact, friction and geometric interlocking freeze the posture that was just shaped. Bending and stiffening are therefore two separate channels, and Jiang 2019 does the same with a differential two-chamber layout, one side bending, the other side jamming, so angle and stiffness are set independently.

Scale: organism 10 to 30 mm; proposed brick 40 to 120 mm.

References:
- Multi-fingered robotic hand based on hybrid mechanism of tendon-driven and jamming transition (2018), doi:10.1109/robosoft.2018.8404948
- A variable stiffness gripper based on differential drive particle jamming (2019), doi:10.1088/1748-3190/ab04d1
- TRIGGER: A Lightweight Universal Jamming Gripper for Aerial Grasping (2023), doi:10.1109/access.2023.3276486

Notes. Overlaps existing bricks 'Soft-particle bed wraps then jams' and 'Particle-fibre jamming self-lock' and the fingertip-pulp family (pad_plain); what this card adds is the pairing of a tendon skeleton that sculpts the pack before the lock, and the fingertip acting as its own small jamming gripper. No organism measurement is reported anywhere in the seed: bio_scale_mm is the human fingertip-pulp scale the source alludes to, not a source number; print_scale_mm is a cobot finger chosen so grains are at least one tenth of the pocket thickness. Risk for our duty cycle: Terrile 2021 tested a jamming gripper against tendon and passive grippers in humid and dusty conditions and found the purely mechanical passive structure the most robust, and an airtight printed TPU envelope is the weak link here. No FDM evidence in this source.
