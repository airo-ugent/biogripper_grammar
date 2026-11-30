---
id: blk_hyperextending_fingertip_on_contact
name: Hyperextending fingertip on contact
organism: Homo sapiens (human finger DIP joint and thumb pronation)
structure: The distal interphalangeal joint can bend backwards past straight, and
  the thumb has a pronation rotation about the axis of its own phalanx, so the last
  segment of a digit can reorient instead of holding its line.
function: It lets a fingertip that is pressed against something settle onto that surface;
  CATCH-919 argues the posture enlarges the contact area between fingertip and touched
  object, which helps both sensing and force transmission, and keeps a cable-driven
  finger from presenting an awkward posture when its tip is deflected. For a cleaning
  gripper it is a tip that seats itself into a curved or concave surface instead of
  pushing a flat pad at it.
mechanism: When an external load presses on the palmar side of the tip, the distal
  joint yields into hyperextension while the more proximal tendons hold the middle
  joint, so the tip rolls around the contact point rather than deflecting the whole
  finger. The roll is driven by the contact itself, so conformance costs no actuation,
  and the joint's travel limits plus the passive tension in the routing decide how
  far it goes and how it springs back. CATCH-919 implements it with joint travel limits
  and a four-bar linkage standing in for the human extensor mechanism, which is what
  lets DIP and PIP postures be set independently.
bio_scale_mm:
- 20.0
- 45.0
print_scale_mm:
- 15.0
- 35.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: over_travel_deg
  min: null
  max: null
  unit: deg
  note: no range-of-motion number in the text I read; this is the brick's key knob
    and needs a sweep, printed soft stops are the cheap way to set it
- name: segment_pitch_mm
  min: 5.0
  max: 20.0
  unit: mm
  note: library segment pitch range (grammar/bricks/fin_ray.yaml); the over-travelling
    element is a distal segment or a tip carrier, not a pad
- name: wall_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: library wall range for tpu95a segments; wall thickness is what turns the joint
    stop into a tunable soft stop
- name: contact_area_gain
  min: null
  max: null
  unit: fraction
  note: CATCH-919 states the compliant posture enlarges fingertip contact area but
    reports no number; measurable on the existing pad drag bench
- name: thumb_pronation_deg
  min: null
  max: null
  unit: deg
  note: the paper argues this degree of freedom is essential for a thumb to fit contact
    surfaces; no value given
references:
- doi: null
  arxiv: '1809.04290'
  title: 'CATCH-919 Hand: Design of a 9-actuator 19-DOF Anthropomorphic Robotic Hand'
  year: 2018
  resolved: true
tags:
- conform
- grasp
- wipe
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: this is a joint-travel feature rather than a pad, so it does not
  duplicate the other tip cards; nearest bricks are flexure (compliant hinge) and
  vertebra, and nothing in the library currently gives a tip passive over-travel,
  which is why it may belong to the segment family with a soft stop rather than to
  the tips. I read the full text supplied (first 20,000 characters, which stops inside
  Table I), so the anatomy argument is quoted as the authors give it: they themselves
  note that the mechanism of MCP extension is a controversial topic in anatomy, so
  treat the biomechanical framing as one design paper''s interpretation, not settled
  fact. No printing process appears in the portion I could read and the fabrication
  section was beyond the character cut, so both evidence lists are empty. bio_scale_mm
  20 to 45 mm is the human distal-plus-middle segment envelope, not a source figure;
  print_scale keeps it within the segment pitch and tip ranges of the grammar.'
provenance:
  query: compliant fingertip design
  seed: s052
  source: arxiv
  worker: s052
  batch: 1
---

# Hyperextending fingertip on contact

Organism: Homo sapiens (human finger DIP joint and thumb pronation).

Structure. The distal interphalangeal joint can bend backwards past straight, and the thumb has a pronation rotation about the axis of its own phalanx, so the last segment of a digit can reorient instead of holding its line.

Function. It lets a fingertip that is pressed against something settle onto that surface; CATCH-919 argues the posture enlarges the contact area between fingertip and touched object, which helps both sensing and force transmission, and keeps a cable-driven finger from presenting an awkward posture when its tip is deflected. For a cleaning gripper it is a tip that seats itself into a curved or concave surface instead of pushing a flat pad at it.

Mechanism. When an external load presses on the palmar side of the tip, the distal joint yields into hyperextension while the more proximal tendons hold the middle joint, so the tip rolls around the contact point rather than deflecting the whole finger. The roll is driven by the contact itself, so conformance costs no actuation, and the joint's travel limits plus the passive tension in the routing decide how far it goes and how it springs back. CATCH-919 implements it with joint travel limits and a four-bar linkage standing in for the human extensor mechanism, which is what lets DIP and PIP postures be set independently.

Scale: organism 20 to 45 mm; proposed brick 15 to 35 mm.

References:
- CATCH-919 Hand: Design of a 9-actuator 19-DOF Anthropomorphic Robotic Hand (2018), arXiv:1809.04290

Notes. Overlap: this is a joint-travel feature rather than a pad, so it does not duplicate the other tip cards; nearest bricks are flexure (compliant hinge) and vertebra, and nothing in the library currently gives a tip passive over-travel, which is why it may belong to the segment family with a soft stop rather than to the tips. I read the full text supplied (first 20,000 characters, which stops inside Table I), so the anatomy argument is quoted as the authors give it: they themselves note that the mechanism of MCP extension is a controversial topic in anatomy, so treat the biomechanical framing as one design paper's interpretation, not settled fact. No printing process appears in the portion I could read and the fabrication section was beyond the character cut, so both evidence lists are empty. bio_scale_mm 20 to 45 mm is the human distal-plus-middle segment envelope, not a source figure; print_scale keeps it within the segment pitch and tip ranges of the grammar.
