---
id: blk_four_bar_compliant_one_way_seta
name: Four-bar compliant one-way seta
organism: Inchworm-inspired pipe crawler (Geometridae larvae as the source's stated
  inspiration), setal geometry from Oligochaeta
structure: 'A low-profile compliant four-bar linkage built into the body wall: short
  links and printed flexure pivots that swing a contact foot out on backward drag
  and fold it flush on forward drag, taking up almost no radial space in the bore.'
function: Anchors the crawler against the pipe wall during the bellows extension half
  of the stride and releases on the return, letting one pneumatic line and one onboard
  motor cross 50 to 100 mm pipes of different surfaces and choose heading at T-junctions.
mechanism: 'The anisotropy is kinematic, not material: the linkage geometry gives
  a near-free forward stroke and a braced backward stroke, unlike bristles that rely
  on elastomer bending. Because the deployed shape stays inside the sleeve envelope
  it consumes far less pipe cross-section than wall-pushing inchworm anchors, which
  is what lets it pass gaps and junctions. Link compliance keeps contact on rough
  or obstructed bore surfaces.'
bio_scale_mm:
- 5.0
- 15.0
print_scale_mm:
- 12.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- pneumatic
- servo
parameters:
- name: bore diameter
  min: 50
  max: 100
  unit: mm
  note: the pipe range the competition-winning crawler traversed; a printed sleeve
    should keep this envelope
- name: seta radial standoff
  min: null
  max: null
  unit: mm
  note: the source claims minimal volume in the pipe versus wall-mounting solutions
    but gives no deployed length
- name: onboard actuators
  min: 1
  max: 2
  unit: count
  note: one motor rotates the semi-passive guide rod, one pneumatic line feeds the
    bellows
- name: linkage type
  min: null
  max: null
  unit: null
  note: compliant four-bar, monolithic printed hinges and no pins
- name: setae per ring
  min: 4
  max: 12
  unit: count
  note: not in the source; proposed spacing so a ring still bites where the wall is
    partly clear
references:
- doi: 10.1109/robosoft60065.2024.10521919
  arxiv: null
  title: Directing Anisotropic Friction and Compliant Structures Towards In-pipe Locomotion
    & Navigation
  year: 2024
  resolved: true
tags:
- reach
- lock
- conform
- grasp
confidence: 0.7
status: verified
restricted: false
notes: 'Overlaps blk_bristle_anchor_rings_in_a_bore (status parked) and blk_earthworm_retrorse_setae_band;
  the difference is that the seta becomes a rigid compliant mechanism instead of a
  flexible hair, so it can be printed in PETG or nylon, resists clogging with debris,
  and its bite force is set by linkage geometry rather than by elastomer Shore hardness
  - which is why this scout thinks the parked ring brick is worth reviving on this
  route. It is also the closest match in the seed to the real duty (cleaning bores,
  gaps and concaves) because it needs no radial bulk to anchor. No print evidence
  at all in the fetched abstract, so both evidence lists are empty. bio_scale_mm is
  an estimate for an inchworm larva body; the source reports only bore diameters.
  Risk: printed flexure pivots fatigue at the hinge, so the template should sweep
  pivot thickness rather than trust one geometry.'
provenance:
  query: earthworm setae anisotropic friction
  seed: b039
  source: s2
  worker: b039
  batch: 3
---

# Four-bar compliant one-way seta

Organism: Inchworm-inspired pipe crawler (Geometridae larvae as the source's stated inspiration), setal geometry from Oligochaeta.

Structure. A low-profile compliant four-bar linkage built into the body wall: short links and printed flexure pivots that swing a contact foot out on backward drag and fold it flush on forward drag, taking up almost no radial space in the bore.

Function. Anchors the crawler against the pipe wall during the bellows extension half of the stride and releases on the return, letting one pneumatic line and one onboard motor cross 50 to 100 mm pipes of different surfaces and choose heading at T-junctions.

Mechanism. The anisotropy is kinematic, not material: the linkage geometry gives a near-free forward stroke and a braced backward stroke, unlike bristles that rely on elastomer bending. Because the deployed shape stays inside the sleeve envelope it consumes far less pipe cross-section than wall-pushing inchworm anchors, which is what lets it pass gaps and junctions. Link compliance keeps contact on rough or obstructed bore surfaces.

Scale: organism 5 to 15 mm; proposed brick 12 to 60 mm.

References:
- Directing Anisotropic Friction and Compliant Structures Towards In-pipe Locomotion & Navigation (2024), doi:10.1109/robosoft60065.2024.10521919

Notes. Overlaps blk_bristle_anchor_rings_in_a_bore (status parked) and blk_earthworm_retrorse_setae_band; the difference is that the seta becomes a rigid compliant mechanism instead of a flexible hair, so it can be printed in PETG or nylon, resists clogging with debris, and its bite force is set by linkage geometry rather than by elastomer Shore hardness - which is why this scout thinks the parked ring brick is worth reviving on this route. It is also the closest match in the seed to the real duty (cleaning bores, gaps and concaves) because it needs no radial bulk to anchor. No print evidence at all in the fetched abstract, so both evidence lists are empty. bio_scale_mm is an estimate for an inchworm larva body; the source reports only bore diameters. Risk: printed flexure pivots fatigue at the hinge, so the template should sweep pivot thickness rather than trust one geometry.
