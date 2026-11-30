---
id: blk_utricularia_hydraulically_primed_snap
name: Utricularia hydraulically primed snap door
organism: Utricularia (bladderworts, Lentibulariaceae); body part the aquatic bladder
  trap and its hinged door
structure: A closed fluid-filled bladder with a thin elastic shell wall and a small
  hinged door set on an inward-facing rim, held shut by the pressure difference across
  the wall. Gland cells in the bladder wall move water out of it.
function: It captures small aquatic animals fast enough that they cannot escape, drawing
  them in with the inflow, then resealing so the trap can be primed again for the
  next catch.
mechanism: Priming pumps water out of the bladder, leaving the shell wall deformed
  and the door latched in an inverted, buckled state under a pressure difference.
  Touching the trigger releases the latch, the door snaps outward through the shell-instability
  limit and the pressure difference drives a rapid inflow that carries the prey inside.
  Energy for the movement was stored slowly as elastic strain in the wall, so the
  plant gets a second-scale-to-faster event with no muscle, which is what the review
  flags for artificial muscles and multi-stable structures.
bio_scale_mm:
- 0.5
- 4.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- hydraulic
- passive
parameters:
- name: bladder diameter (organism)
  min: 0.5
  max: 4
  unit: mm
  note: general-knowledge genus range; the abstract gives no sizes
- name: printed chamber diameter
  min: 20
  max: 60
  unit: mm
  note: printed proposal; fingertip pad scale
- name: shell wall thickness
  min: 0.4
  max: 2.0
  unit: mm
  note: printed proposal; thin enough to buckle and store priming strain
- name: door rim diameter
  min: 4
  max: 20
  unit: mm
  note: printed proposal; aperture the snap-through door covers
- name: latch overlap on door rim
  min: 0.5
  max: 3
  unit: mm
  note: printed proposal; seal length the priming difference must hold
- name: trigger lever length
  min: 3
  max: 15
  unit: mm
  note: printed proposal; the feeler that trips the latch on contact
- name: door curvature (pre-buckled)
  min: 0.2
  max: 2
  unit: mm
  note: printed proposal; how far the door is domed, sets the snap threshold
references:
- doi: null
  arxiv: '1508.05435'
  title: Fast nastic motion of plants and bio-inspired structures
  year: 2015
  resolved: true
tags:
- capture
- lock
- adhere
- scrape
confidence: 0.35
status: verified
restricted: false
notes: 'Weak grounding: the review''s abstract only names Utricularia among the fast
  thigmonastic plants and points at artificial muscles and multi-stable structures;
  the door-and-priming description above is standard plant physiology from my own
  knowledge, NOT text I read in this session, and must be checked against the full
  text before promotion. No dimensions and no prints reported to me, hence empty evidence
  lists. bio_scale_mm is general knowledge, flagged as such. Overlaps: it is a member
  of the same family as ''Venus flytrap bistable snapping lobe'' (elastic snap) but
  the increment is hydraulic priming plus a releasable latch, which stores energy
  across a gap without power and releases it on touch; also compare ''Trap-jaw ant
  latched spring strike'', ''Click beetle latched resilin thoracic spring'', ''Impact-latched
  bistable arch gripper''. Possible gripper use: a latched, zero-power snap (fast
  peel or scrape stroke, or a momentary intake that grabs a film or cloth by inflow).
  Low confidence because a printed TPU chamber must hold a pressure difference with
  a sealing hinged door - the sealing, not the snap, is the risk.'
provenance:
  query: plant-inspired robot
  seed: b023
  source: arxiv
  worker: b023
  batch: 3
---

# Utricularia hydraulically primed snap door

Organism: Utricularia (bladderworts, Lentibulariaceae); body part the aquatic bladder trap and its hinged door.

Structure. A closed fluid-filled bladder with a thin elastic shell wall and a small hinged door set on an inward-facing rim, held shut by the pressure difference across the wall. Gland cells in the bladder wall move water out of it.

Function. It captures small aquatic animals fast enough that they cannot escape, drawing them in with the inflow, then resealing so the trap can be primed again for the next catch.

Mechanism. Priming pumps water out of the bladder, leaving the shell wall deformed and the door latched in an inverted, buckled state under a pressure difference. Touching the trigger releases the latch, the door snaps outward through the shell-instability limit and the pressure difference drives a rapid inflow that carries the prey inside. Energy for the movement was stored slowly as elastic strain in the wall, so the plant gets a second-scale-to-faster event with no muscle, which is what the review flags for artificial muscles and multi-stable structures.

Scale: organism 0.5 to 4 mm; proposed brick 20 to 60 mm.

References:
- Fast nastic motion of plants and bio-inspired structures (2015), arXiv:1508.05435

Notes. Weak grounding: the review's abstract only names Utricularia among the fast thigmonastic plants and points at artificial muscles and multi-stable structures; the door-and-priming description above is standard plant physiology from my own knowledge, NOT text I read in this session, and must be checked against the full text before promotion. No dimensions and no prints reported to me, hence empty evidence lists. bio_scale_mm is general knowledge, flagged as such. Overlaps: it is a member of the same family as 'Venus flytrap bistable snapping lobe' (elastic snap) but the increment is hydraulic priming plus a releasable latch, which stores energy across a gap without power and releases it on touch; also compare 'Trap-jaw ant latched spring strike', 'Click beetle latched resilin thoracic spring', 'Impact-latched bistable arch gripper'. Possible gripper use: a latched, zero-power snap (fast peel or scrape stroke, or a momentary intake that grabs a film or cloth by inflow). Low confidence because a printed TPU chamber must hold a pressure difference with a sealing hinged door - the sealing, not the snap, is the risk.
