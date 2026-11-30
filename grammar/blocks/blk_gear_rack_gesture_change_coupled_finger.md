---
id: blk_gear_rack_gesture_change_coupled_finger
name: Gear-rack gesture-change coupled finger
organism: none surveyed (engineered under-actuated robotic finger; the venue is Robotics
  and Biomimetics but the record names no biological model)
structure: 'Title-level record only: one under-actuated finger whose phalanges are
  coupled by a linkage, with a gear-and-rack stage added in the same drive train,
  so rotary input also produces a linear shift that re-sets the finger''s starting
  posture.'
function: 'No organism. The machine''s job is to change gesture: to begin the same
  one-actuator curl from a different initial joint angle, which is how a hard-coupled
  finger escapes tracing a single fixed curve and can present either a pinch geometry
  or an enveloping one without a second tendon per joint.'
mechanism: Gesture changeable, in this literature, means changing the initial position
  of the joints during grasping rather than adding actuators. A pinion on the actuator
  shaft drives a rack that re-anchors or shifts one link of the coupled four-bar,
  so sliding the rack re-maps the input-to-output angle relation for the rest of the
  stroke, while underactuation lets contact redistribute force between phalanges.
  The exact rack-to-link attachment is UNVERIFIED - the title is all that was available.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 55.0
- 95.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: rack_travel
  min: null
  max: null
  unit: mm
  note: not in the record; a printed gesture selector only needs enough travel to
    shift a link pivot, so I propose a 5-15 mm template span and call it a proposal
- name: gesture_states
  min: null
  max: null
  unit: count
  note: gesture-changeable implies at least two selectable postures; the record gives
    no count
- name: coupled_phalanges
  min: null
  max: null
  unit: count
  note: not reported
- name: finger_length
  min: 55
  max: 95
  unit: mm
  note: my proposal for a cobot finger brick of this mechanism, plus 10-15 mm of rack
    travel behind the base joint; not a source value
references:
- doi: 10.1109/robio.2010.5723480
  arxiv: null
  title: A novel coupled gesture-changeable under-actuated robotic finger with linkage
    and gear-rack mechanism
  year: 2010
  resolved: true
- doi: 10.3390/app13095550
  arxiv: null
  title: Multi-Mode Compound Grasping Robot Finger Driven by Linkage
  year: 2023
  resolved: true
tags:
- grasp
- wrap
- lock
confidence: 0.3
status: verified
restricted: false
notes: 'TITLE-ONLY CARD - this hit has an empty abstract field and no text_file, so
  both evidence lists are empty, most parameters are null, and promotion criterion
  1 (a printed or built version, or a plain mechanical argument) is NOT met; do not
  promote without the full text. The second reference is used only for the mode vocabulary
  and to date the concept: the 2023 Multi-Mode Compound Grasping finger abstract (which
  I saw in a tool result) defines gesture-changeable modes as re-setting the initial
  joint position and lists parallel, coupling, middle- and distal-phalanx self-adaptive
  and proximal- and distal-gesture-changeable modes; Wenzeng Zhang is an author on
  both papers, so the 2010 gear-rack finger is the earlier form of that lineage. Dedupe
  warning: that 2023 paper is NOT in this seed''s hits - it belongs to sibling seeds
  k010 and k014, and k014 has its full text cached at experiments/scout/batch-02/hits/k014/02.txt,
  so its worker should be the one to card it. OVERLAP: no library brick changes posture
  by re-anchoring a linkage pivot with a second kinematic state; the nearest are the
  beetle over-centre self-locking joint (over-centre latch, not a shifted ground pivot)
  and the parked blk_single_servo_linkage_coupled_finger. Printed-in-PLA gear racks
  are the risk: a small-module printed rack is the weak tooth, so a brick would want
  a coarse rack (1-2 mm tooth) or a belt-and-carriage substitute, and the finger should
  be paired with a tip pad since the mechanism itself contributes no conformity.'
provenance:
  query: coupled linkage finger mechanism 3D printed
  seed: k011
  source: crossref
  worker: k011
  batch: 2
---

# Gear-rack gesture-change coupled finger

Organism: none surveyed (engineered under-actuated robotic finger; the venue is Robotics and Biomimetics but the record names no biological model).

Structure. Title-level record only: one under-actuated finger whose phalanges are coupled by a linkage, with a gear-and-rack stage added in the same drive train, so rotary input also produces a linear shift that re-sets the finger's starting posture.

Function. No organism. The machine's job is to change gesture: to begin the same one-actuator curl from a different initial joint angle, which is how a hard-coupled finger escapes tracing a single fixed curve and can present either a pinch geometry or an enveloping one without a second tendon per joint.

Mechanism. Gesture changeable, in this literature, means changing the initial position of the joints during grasping rather than adding actuators. A pinion on the actuator shaft drives a rack that re-anchors or shifts one link of the coupled four-bar, so sliding the rack re-maps the input-to-output angle relation for the rest of the stroke, while underactuation lets contact redistribute force between phalanges. The exact rack-to-link attachment is UNVERIFIED - the title is all that was available.

Scale: organism 0 to 0 mm; proposed brick 55 to 95 mm.

References:
- A novel coupled gesture-changeable under-actuated robotic finger with linkage and gear-rack mechanism (2010), doi:10.1109/robio.2010.5723480
- Multi-Mode Compound Grasping Robot Finger Driven by Linkage (2023), doi:10.3390/app13095550

Notes. TITLE-ONLY CARD - this hit has an empty abstract field and no text_file, so both evidence lists are empty, most parameters are null, and promotion criterion 1 (a printed or built version, or a plain mechanical argument) is NOT met; do not promote without the full text. The second reference is used only for the mode vocabulary and to date the concept: the 2023 Multi-Mode Compound Grasping finger abstract (which I saw in a tool result) defines gesture-changeable modes as re-setting the initial joint position and lists parallel, coupling, middle- and distal-phalanx self-adaptive and proximal- and distal-gesture-changeable modes; Wenzeng Zhang is an author on both papers, so the 2010 gear-rack finger is the earlier form of that lineage. Dedupe warning: that 2023 paper is NOT in this seed's hits - it belongs to sibling seeds k010 and k014, and k014 has its full text cached at experiments/scout/batch-02/hits/k014/02.txt, so its worker should be the one to card it. OVERLAP: no library brick changes posture by re-anchoring a linkage pivot with a second kinematic state; the nearest are the beetle over-centre self-locking joint (over-centre latch, not a shifted ground pivot) and the parked blk_single_servo_linkage_coupled_finger. Printed-in-PLA gear racks are the risk: a small-module printed rack is the weak tooth, so a brick would want a coarse rack (1-2 mm tooth) or a belt-and-carriage substitute, and the finger should be paired with a tip pad since the mechanism itself contributes no conformity.
