---
id: blk_dual_elastic_arch_grip_release_coupler
name: Dual elastic arch grip-release coupler
organism: Lepidoptera larvae (caterpillar), a body segment with its paired prolegs
  and the body-wall arch spanning them
structure: Two elastic arches sit between the axial contraction drive and a pair of
  opposable legs that are spring-loaded closed onto the substrate.
function: Couples segment shortening to leg opening, so grip is free and only release
  costs energy; the source reports the robot holding an unstable stick substrate with
  no energy consumption.
mechanism: Axial shortening pulls the arch feet together and the arches straighten,
  prying the legs open. When the pull stops, stored elastic energy re-closes them.
  A phase lag between front and rear legs is needed but the system is insensitive
  to it because the body is soft.
bio_scale_mm:
- 2.0
- 10.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence:
- whole soft body printed in one build from hard and rubber-like materials with no
  assembly labour, process not named, Umedachi & Kawahara 2018
- body and fingers molded in silicone rubber driven by remote motor-tendons on Bowden
  cables, Rozen-Levy et al. 2019
actuation:
- sma
- tendon
- passive
parameters:
- name: arch_span_mm
  min: 30
  max: 70
  unit: mm
  note: mine; distance between arch feet on one segment
- name: arch_rise_mm
  min: 6
  max: 20
  unit: mm
  note: mine; sets pry stroke and stored energy
- name: arch_thickness_mm
  min: 1
  max: 4
  unit: mm
  note: mine; the only stiffness knob
- name: contraction_pct
  min: 5
  max: 25
  unit: '%'
  note: mine; axial shortening converted into leg opening
- name: leg_open_angle_deg
  min: 20
  max: 60
  unit: deg
  note: mine; release stroke per leg pair
- name: material
  min: null
  max: null
  unit: null
  note: tpu95a|petg|pla; TPU arches, hard legs, echoing the source's single hard+rubber
    build
references:
- doi: 10.1109/robosoft.2018.8405369
  arxiv: null
  title: Caterpillar-inspired crawling robot on a stick using active-release and passive-grip
    elastic legs
  year: 2018
  resolved: true
- doi: 10.1177/0278364919846358
  arxiv: null
  title: 'The design and development of Branch Bot: a branch-crawling, caterpillar-inspired,
    soft robot'
  year: 2019
  resolved: true
- doi: 10.1126/sciadv.adf8014
  arxiv: null
  title: Caterpillar-inspired soft crawling robot with distributed programmable thermal
    actuation
  year: 2023
  resolved: true
tags:
- grasp
- lock
- conform
- reach
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: coupler (shared flexor drive, whiffletree differential) already covers
  one-input-to-many-outputs and return_strip covers a printed TPU hinge return; new
  content is storing the grip stroke in an elastic arch so grip costs nothing and
  only release is powered, driven by an axial SMA coil. The 2023 record is cited only
  as the opposite strategy (direction set by friction competition between front and
  rear contacts, LCE thermal bimorph with patterned AgNW heaters) - not a filament
  print, abstract only, so not carded. Only number in the 2018 abstract is cost (<30
  USD); no force (N) or stroke (mm) in any retrieved text. Scales are my estimates;
  print 40-80 mm = a segment brick between two dxl_joint links.'
provenance:
  query: caterpillar inspired gripper
  seed: c027
  source: openalex
  worker: c027
  batch: 4
---

# Dual elastic arch grip-release coupler

Organism: Lepidoptera larvae (caterpillar), a body segment with its paired prolegs and the body-wall arch spanning them.

Structure. Two elastic arches sit between the axial contraction drive and a pair of opposable legs that are spring-loaded closed onto the substrate.

Function. Couples segment shortening to leg opening, so grip is free and only release costs energy; the source reports the robot holding an unstable stick substrate with no energy consumption.

Mechanism. Axial shortening pulls the arch feet together and the arches straighten, prying the legs open. When the pull stops, stored elastic energy re-closes them. A phase lag between front and rear legs is needed but the system is insensitive to it because the body is soft.

Scale: organism 2 to 10 mm; proposed brick 40 to 80 mm.

Other print evidence (not FDM):
- whole soft body printed in one build from hard and rubber-like materials with no assembly labour, process not named, Umedachi & Kawahara 2018
- body and fingers molded in silicone rubber driven by remote motor-tendons on Bowden cables, Rozen-Levy et al. 2019

References:
- Caterpillar-inspired crawling robot on a stick using active-release and passive-grip elastic legs (2018), doi:10.1109/robosoft.2018.8405369
- The design and development of Branch Bot: a branch-crawling, caterpillar-inspired, soft robot (2019), doi:10.1177/0278364919846358
- Caterpillar-inspired soft crawling robot with distributed programmable thermal actuation (2023), doi:10.1126/sciadv.adf8014

Notes. Overlap: coupler (shared flexor drive, whiffletree differential) already covers one-input-to-many-outputs and return_strip covers a printed TPU hinge return; new content is storing the grip stroke in an elastic arch so grip costs nothing and only release is powered, driven by an axial SMA coil. The 2023 record is cited only as the opposite strategy (direction set by friction competition between front and rear contacts, LCE thermal bimorph with patterned AgNW heaters) - not a filament print, abstract only, so not carded. Only number in the 2018 abstract is cost (<30 USD); no force (N) or stroke (mm) in any retrieved text. Scales are my estimates; print 40-80 mm = a segment brick between two dxl_joint links.
