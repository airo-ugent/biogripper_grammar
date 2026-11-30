---
id: blk_mode_switching_linkage_finger_with_limit
name: Mode-switching linkage finger with limit blocks
organism: Homo sapiens (three-phalanx finger, abstracted as rigid links, springs and
  stops)
structure: A finger of base, three phalanges, shafts, two driving wheels, four linkages,
  three springs and two limit blocks, driven by two motors. The stops and springs
  decide which links are locked together at any moment.
function: One linkage train gives several distinct grasp modes - parallel pinch, proximal/distal
  coupling, self-adaptive middle or distal phalanx, gesture-changeable segments -
  and combinations of them, so the same finger can pinch a film or envelop an irregular
  object.
mechanism: The driving wheels feed the linkage trains; when a joint reaches a limit
  block that segment is held and the remaining links keep moving, which re-routes
  motion to the next phalanx instead of stalling the motor. Springs provide the passive
  return and let an un-driven phalanx conform to the object, so coupling and adaptivity
  alternate without extra actuators. Multi-point enveloping contact follows automatically
  once the proximal segment is stopped.
bio_scale_mm:
- 70.0
- 100.0
print_scale_mm:
- 90.0
- 130.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: phalanges
  min: 3
  max: 3
  unit: count
  note: source lists three phalanges
- name: driving linkages
  min: 4
  max: 4
  unit: count
  note: four linkages in the train
- name: return springs
  min: 3
  max: 3
  unit: count
  note: one per joint region, gives the passive adaptive phase
- name: limit blocks
  min: 2
  max: 2
  unit: count
  note: the parts that convert continuous drive into discrete grasp modes
- name: motors
  min: 2
  max: 2
  unit: count
  note: two motors; a single-motor variant loses independent proximal/distal control
- name: driving wheels
  min: 2
  max: 2
  unit: count
  note: one per motor
- name: stop position of limit block
  min: null
  max: null
  unit: deg
  note: not reported; this angle is the template knob that selects which mode a printed
    finger enters
references:
- doi: 10.3390/app13095550
  arxiv: null
  title: Multi-Mode Compound Grasping Robot Finger Driven by Linkage
  year: 2023
  resolved: true
tags:
- grasp
- wrap
- conform
- lock
confidence: 0.7
status: verified
restricted: false
notes: 'Strongest new idea for the library: mode selection by hard stops rather than
  by control, which suits a printed brick (blk_single_servo_linkage_coupled_finger,
  parked, has coupling but no mode switching; ''Form-enclosing finger boundary profile''
  covers only the enveloping side). bio_scale_mm is assumed human-finger scale - the
  abstract reports no dimensions or joint angles. print_scale_mm 90-130 mm is my proposal
  for a two-motor cobot finger that can still seat off-the-shelf compression springs
  and printed stops. No print evidence: the abstract mentions low manufacturing cost
  but never says how it was built, so per the rule the process is excluded from both
  evidence lists.'
provenance:
  query: linkage-driven anthropomorphic finger single actuator
  seed: k010
  source: crossref
  worker: k010
  batch: 2
---

# Mode-switching linkage finger with limit blocks

Organism: Homo sapiens (three-phalanx finger, abstracted as rigid links, springs and stops).

Structure. A finger of base, three phalanges, shafts, two driving wheels, four linkages, three springs and two limit blocks, driven by two motors. The stops and springs decide which links are locked together at any moment.

Function. One linkage train gives several distinct grasp modes - parallel pinch, proximal/distal coupling, self-adaptive middle or distal phalanx, gesture-changeable segments - and combinations of them, so the same finger can pinch a film or envelop an irregular object.

Mechanism. The driving wheels feed the linkage trains; when a joint reaches a limit block that segment is held and the remaining links keep moving, which re-routes motion to the next phalanx instead of stalling the motor. Springs provide the passive return and let an un-driven phalanx conform to the object, so coupling and adaptivity alternate without extra actuators. Multi-point enveloping contact follows automatically once the proximal segment is stopped.

Scale: organism 70 to 100 mm; proposed brick 90 to 130 mm.

References:
- Multi-Mode Compound Grasping Robot Finger Driven by Linkage (2023), doi:10.3390/app13095550

Notes. Strongest new idea for the library: mode selection by hard stops rather than by control, which suits a printed brick (blk_single_servo_linkage_coupled_finger, parked, has coupling but no mode switching; 'Form-enclosing finger boundary profile' covers only the enveloping side). bio_scale_mm is assumed human-finger scale - the abstract reports no dimensions or joint angles. print_scale_mm 90-130 mm is my proposal for a two-motor cobot finger that can still seat off-the-shelf compression springs and printed stops. No print evidence: the abstract mentions low manufacturing cost but never says how it was built, so per the rule the process is excluded from both evidence lists.
