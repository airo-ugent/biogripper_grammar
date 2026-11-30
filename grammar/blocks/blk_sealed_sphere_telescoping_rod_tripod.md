---
id: blk_sealed_sphere_telescoping_rod_tripod
name: Sealed-sphere telescoping rod tripod
organism: None named by the source (a sealed spherical rover for lunar lava-tube caves;
  the paper makes no biological analogy, and per the brief I do not invent one)
structure: A closed outer shell that carries all sensors and actuators inside, with
  a set of telescopic linearly extending rods as the only members that cross the shell
  boundary; the same rods meet the ground, the underside of an obstacle, or an instrument
  at the apex.
function: 'The shell is the mechanism''s reason to exist: very fine abrasive dust
  damages exposed sensors and actuators, and the exterior separates them from the
  environment. The rods do three jobs with one set of hardware - push the body off
  the ground and shift its centre of mass to locomote, hoist the centre of gravity
  up and over an object, and stand as a tripod that holds an instrument at a standoff.'
mechanism: Each rod takes load essentially in axial compression against the surface
  it pushes on, so the drive can stay inside the sealed body behind a single sliding
  crossing. Locomotion combines that push with gravitational torque as the centre
  of mass passes the contact points, and obstacle crossing comes from hoisting the
  centre of gravity onto the top of the object rather than climbing. With three or
  more rods out the body sits on a statically determinate tripod, so pose is set by
  rod lengths alone; the sibling urchin design reports the same effect, extending
  four spines until all four touch on rough ground to set the body level, then using
  a fifth to lift and a sixth compressing to steer.
bio_scale_mm:
- 100.0
- 300.0
print_scale_mm:
- 40.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- other
parameters:
- name: rods crossing the shell
  min: 3
  max: 14
  unit: count
  note: 3 is the minimum statically determinate tripod in the rover source; 14 is
    the urchin robot's spine count, placed 8 at octave centres and 6 at octave joins
- name: rods in contact to stand
  min: 3
  max: 5
  unit: count
  note: the urchin robot stands with 3, 4 or 5 extended spines on a flat surface,
    so at least three are out at any time and one is free to act
- name: rod extension as a fraction of body diameter
  min: 0.3
  max: 0.5
  unit: fraction
  note: the reach needed to lift a spherical body clear of the ground in the urchin
    design
- name: tip-circle diameter when braced
  min: 63
  max: 150
  unit: mm
  note: 'proposed, not in either source: 63 mm is the convex-pipe target of the task
    set, so rod tips on that circle let the hub brace against a pipe or a bowl rim
    instead of pushing on the workpiece'
- name: sealed rod crossing
  min: null
  max: null
  unit: null
  note: the strategy lives or dies on a rod that slides through the shell without
    leaving a dust path; neither source describes a seal, so this is the open design
    item (a printed labyrinth, or a TPU lip over the sliding fit)
- name: rod stroke per level
  min: null
  max: null
  unit: mm
  note: not reported; if the rod is built as the linked-rack spine, reuse its 1:3.56
    extension ratio rather than a new number
references:
- doi: null
  arxiv: '2404.09230'
  title: Dynamics of spherical telescopic linear driven rotation robots
  year: 2024
  resolved: true
- doi: null
  arxiv: '2001.04250'
  title: Bionic Sea Urchin Robot with Foldable Telescopic Actuator
  year: 2020
  resolved: true
tags:
- reach
- lock
- stiffen
confidence: 0.35
status: verified
restricted: false
notes: 'BASIS: 2404.09230 is abstract-only for me - the hits record carries no text_file
  for it - so the first two mechanism sentences are the abstract''s own claims (push
  away from the ground plus gravitational torque, hoisting the centre of gravity over
  objects, rods used as a tripod for a terrestrial laser scanner, shell separating
  sensors and actuators from fine dust) and the statically-determinate and axial-load
  reasoning is mine, labelled as such. The leveling behaviour is from 2001.04250,
  which I read in full. OVERLAP: shares its spine/rod element with ''Foldable linked-rack
  telescoping spine'' (card 1) - this card''s new content is the sealed boundary and
  the multi-purpose rod set, not the rod - and it belongs at the hub/wrist end, pairing
  with the palm family (''Sea urchin spine field'', ''Brittle-star central disc'').
  Different from ''Stemapod rear tripod prop'': there the struts are fixed length,
  passive and read the space behind the animal, while here leg length is the actuated
  variable so the standoff and the pose are set from inside, and the load path terminates
  in a sealed hub rather than a larval body. Different again from ''Peristaltic dual-anchor
  segment chain'', which anchors against its own bore by friction along a body rather
  than bracing on a discrete set of contacts. SCALE: no organism and no size in the
  abstract, so bio_scale_mm [100,300] is an unverified rover-body placeholder and
  print_scale_mm [40,150] is my proposal for a hub with rods out. EVIDENCE: nothing
  printed is reported by either source, both lists empty, so confidence 0.35 reflects
  a mechanical argument plus a printed sibling. RELEVANCE DOUBT: this braces off the
  environment rather than touching the target, so it fits carrying an instrument past
  an obstacle or holding a pose inside a pipe, and does not by itself wipe or brush
  anything; if the curator wants one reach card from this seed, card 1 is the stronger
  promotion candidate.'
provenance:
  query: telescoping robot
  seed: r141
  source: arxiv
  worker: r141
  batch: 2
---

# Sealed-sphere telescoping rod tripod

Organism: None named by the source (a sealed spherical rover for lunar lava-tube caves; the paper makes no biological analogy, and per the brief I do not invent one).

Structure. A closed outer shell that carries all sensors and actuators inside, with a set of telescopic linearly extending rods as the only members that cross the shell boundary; the same rods meet the ground, the underside of an obstacle, or an instrument at the apex.

Function. The shell is the mechanism's reason to exist: very fine abrasive dust damages exposed sensors and actuators, and the exterior separates them from the environment. The rods do three jobs with one set of hardware - push the body off the ground and shift its centre of mass to locomote, hoist the centre of gravity up and over an object, and stand as a tripod that holds an instrument at a standoff.

Mechanism. Each rod takes load essentially in axial compression against the surface it pushes on, so the drive can stay inside the sealed body behind a single sliding crossing. Locomotion combines that push with gravitational torque as the centre of mass passes the contact points, and obstacle crossing comes from hoisting the centre of gravity onto the top of the object rather than climbing. With three or more rods out the body sits on a statically determinate tripod, so pose is set by rod lengths alone; the sibling urchin design reports the same effect, extending four spines until all four touch on rough ground to set the body level, then using a fifth to lift and a sixth compressing to steer.

Scale: organism 100 to 300 mm; proposed brick 40 to 150 mm.

References:
- Dynamics of spherical telescopic linear driven rotation robots (2024), arXiv:2404.09230
- Bionic Sea Urchin Robot with Foldable Telescopic Actuator (2020), arXiv:2001.04250

Notes. BASIS: 2404.09230 is abstract-only for me - the hits record carries no text_file for it - so the first two mechanism sentences are the abstract's own claims (push away from the ground plus gravitational torque, hoisting the centre of gravity over objects, rods used as a tripod for a terrestrial laser scanner, shell separating sensors and actuators from fine dust) and the statically-determinate and axial-load reasoning is mine, labelled as such. The leveling behaviour is from 2001.04250, which I read in full. OVERLAP: shares its spine/rod element with 'Foldable linked-rack telescoping spine' (card 1) - this card's new content is the sealed boundary and the multi-purpose rod set, not the rod - and it belongs at the hub/wrist end, pairing with the palm family ('Sea urchin spine field', 'Brittle-star central disc'). Different from 'Stemapod rear tripod prop': there the struts are fixed length, passive and read the space behind the animal, while here leg length is the actuated variable so the standoff and the pose are set from inside, and the load path terminates in a sealed hub rather than a larval body. Different again from 'Peristaltic dual-anchor segment chain', which anchors against its own bore by friction along a body rather than bracing on a discrete set of contacts. SCALE: no organism and no size in the abstract, so bio_scale_mm [100,300] is an unverified rover-body placeholder and print_scale_mm [40,150] is my proposal for a hub with rods out. EVIDENCE: nothing printed is reported by either source, both lists empty, so confidence 0.35 reflects a mechanical argument plus a printed sibling. RELEVANCE DOUBT: this braces off the environment rather than touching the target, so it fits carrying an instrument past an obstacle or holding a pose inside a pipe, and does not by itself wipe or brush anything; if the curator wants one reach card from this seed, card 1 is the stronger promotion candidate.
