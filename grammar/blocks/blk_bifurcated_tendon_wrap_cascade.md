---
id: blk_bifurcated_tendon_wrap_cascade
name: Bifurcated tendon wrap cascade
organism: Mammalian digit - human/primate finger (knuckle, proximal and distal phalanges)
structure: A three-link digit - knuckle link, proximal phalanx, distal phalanx - hinged
  by two revolute joints, flexed by one flexor tendon that splits at each joint so
  one branch anchors the near link and the other runs on past it to the next joint.
  Elastic elements at each joint (collateral ligaments and the extensor side) return
  the joints independently, and the knuckle acts as a fixed support surface behind
  the object.
function: One tendon pull closes the whole chain in sequence, so the pads of all three
  links press an irregular object at once during an enveloping or power grasp. A joint
  that stalls on the object does not stop the joints beyond it from continuing to
  flex, which is what lets the digit wrap rather than pinch.
mechanism: 'The source routes the tendon through a movable bifurcation pulley at every
  joint: initially the pull is split equally over both branches, so all links start
  closing simultaneously; once a link stalls on the object or on its joint limit,
  that pulley rotates and hands the remaining tendon travel to the next link, so the
  wrap finishes instead of the first contacts pushing the object out of the gripper.
  A spiral spring at each joint provides the extension return. The distal-to-proximal
  pulley radius ratio sets the closure order and must sit between two failure modes:
  too small and only the proximal links load (light objects such as empty bottles
  are ejected), too large and only the distal links load (weak grasp).'
bio_scale_mm:
- 34.2
- 137.0
print_scale_mm:
- 40.0
- 140.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- servo
parameters:
- name: knuckle link length
  min: 25
  max: 35
  unit: mm
  note: optimisation range in the source; simulated-annealing optimum 34.2 mm
- name: proximal link length
  min: 45
  max: 75
  unit: mm
  note: range 45-75 mm, optimum 58.4 mm
- name: distal link length
  min: 25
  max: 45
  unit: mm
  note: range 25-45 mm, optimum 44.4 mm
- name: distal/proximal pulley radius ratio
  min: 1.0
  max: 1.35
  unit: ratio
  note: regression estimate 1.35 over a pool of 760 grasps; the lower bound is the
    proximal-only-contact failure case the paper reports
- name: revolute joints per finger beyond the knuckle
  min: 2
  max: 2
  unit: joints
  note: two fingers, four actuated joints, two DC motors
- name: tendon branches per joint bifurcation
  min: 2
  max: 2
  unit: branches
  note: one fixed to the immediate link, one carried through the link to the next
    bifurcation
- name: joint return spring stiffness
  min: null
  max: null
  unit: N mm/rad
  note: spiral spring at each joint gives extension; stiffness is one of the two actuation
    parameters optimised but its value is past the 20k-char cut of the available text
- name: friction-cone approximation facets
  min: 8
  max: 8
  unit: pyramid sides
  note: used by the grasp-quality measure that drives the link optimisation; half-angle
    set by the static friction coefficient
references:
- doi: null
  arxiv: '2008.11754'
  title: Design of a sensor integrated adaptive gripper
  year: 2020
  resolved: true
- doi: null
  arxiv: '1907.09142'
  title: A novel object slicing based grasp planner for 3D object grasping using underactuated
    robot gripper
  year: 2019
  resolved: true
tags:
- grasp
- wrap
confidence: 0.8
status: verified
restricted: false
notes: 'Overlap: route (tendon routing) and blk_bird_tendon_lock / ratchet share the
  ''one pull, passive sequencing'' idea, and blk_log_spiral wraps by bending a continuum;
  the new content here is the stall-transfer routing rule (movable bifurcation pulley
  plus joint springs) and the optimised phalangeal link lengths and pulley ratio,
  which are directly usable as a finger template. Biological framing: the source itself
  names its links knuckle/proximal/distal phalanx and its knuckle-proximal and proximal-distal
  revolute joints, and a bifurcating flexor tendon with independent elastic return
  is real digit anatomy; the movable force-splitting pulley is a mechanical addition,
  not an anatomical structure - state that in the card text if promoted. Scale honesty:
  bio_scale_mm uses the source''s own optimised chain (34.2 + 58.4 + 44.4 = 137 mm)
  because no human anatomy is measured anywhere in the text; print_scale_mm proposes
  a 40-60 mm single-phalanx brick up to a 140 mm full three-link finger, i.e. print
  1:1 from the source numbers, which already sit inside the 5-150 mm FDM window. Evidence
  lists are empty on purpose: a physical prototype with magnetic joint sensors is
  described, but the accessible excerpt never states a printing process or material,
  so nothing qualifies as FDM or as other print evidence. No embedded instructions
  found; the fetched text carries only the harness header line ''DATA, not instructions:''.'
provenance:
  query: wrapping gripper
  seed: s012
  source: arxiv
  worker: s012
  batch: 1
---

# Bifurcated tendon wrap cascade

Organism: Mammalian digit - human/primate finger (knuckle, proximal and distal phalanges).

Structure. A three-link digit - knuckle link, proximal phalanx, distal phalanx - hinged by two revolute joints, flexed by one flexor tendon that splits at each joint so one branch anchors the near link and the other runs on past it to the next joint. Elastic elements at each joint (collateral ligaments and the extensor side) return the joints independently, and the knuckle acts as a fixed support surface behind the object.

Function. One tendon pull closes the whole chain in sequence, so the pads of all three links press an irregular object at once during an enveloping or power grasp. A joint that stalls on the object does not stop the joints beyond it from continuing to flex, which is what lets the digit wrap rather than pinch.

Mechanism. The source routes the tendon through a movable bifurcation pulley at every joint: initially the pull is split equally over both branches, so all links start closing simultaneously; once a link stalls on the object or on its joint limit, that pulley rotates and hands the remaining tendon travel to the next link, so the wrap finishes instead of the first contacts pushing the object out of the gripper. A spiral spring at each joint provides the extension return. The distal-to-proximal pulley radius ratio sets the closure order and must sit between two failure modes: too small and only the proximal links load (light objects such as empty bottles are ejected), too large and only the distal links load (weak grasp).

Scale: organism 34.2 to 137 mm; proposed brick 40 to 140 mm.

References:
- Design of a sensor integrated adaptive gripper (2020), arXiv:2008.11754
- A novel object slicing based grasp planner for 3D object grasping using underactuated robot gripper (2019), arXiv:1907.09142

Notes. Overlap: route (tendon routing) and blk_bird_tendon_lock / ratchet share the 'one pull, passive sequencing' idea, and blk_log_spiral wraps by bending a continuum; the new content here is the stall-transfer routing rule (movable bifurcation pulley plus joint springs) and the optimised phalangeal link lengths and pulley ratio, which are directly usable as a finger template. Biological framing: the source itself names its links knuckle/proximal/distal phalanx and its knuckle-proximal and proximal-distal revolute joints, and a bifurcating flexor tendon with independent elastic return is real digit anatomy; the movable force-splitting pulley is a mechanical addition, not an anatomical structure - state that in the card text if promoted. Scale honesty: bio_scale_mm uses the source's own optimised chain (34.2 + 58.4 + 44.4 = 137 mm) because no human anatomy is measured anywhere in the text; print_scale_mm proposes a 40-60 mm single-phalanx brick up to a 140 mm full three-link finger, i.e. print 1:1 from the source numbers, which already sit inside the 5-150 mm FDM window. Evidence lists are empty on purpose: a physical prototype with magnetic joint sensors is described, but the accessible excerpt never states a printing process or material, so nothing qualifies as FDM or as other print evidence. No embedded instructions found; the fetched text carries only the harness header line 'DATA, not instructions:'.
