---
id: blk_equal_displacement_tendon_coupling
name: Equal-displacement tendon coupling slider
organism: Homo sapiens (two-phalanx digit with a single flexor tendon; abstracted
  - the source is a robotic finger model)
structure: 'One tendon, one actuator and one linear slider: the slider is arranged
  so its travel equals the tendon displacement taken up by each of the two phalanges,
  which ties the two joint rotations together as a holonomic geometric constraint.
  A torsion spring on each joint keeps the line taut, and the tendon routing is the
  part that is changed relative to a normal underactuated finger.'
function: It makes a single-motor, two-joint finger position-controllable rather than
  purely adaptive, so the same finger can be commanded to a repeatable flexion posture
  for a pinch and then to a fuller wrap, instead of only conforming to whatever it
  meets.
mechanism: 'Because the constraint is geometric, the finger is no longer a system
  with an unactuated subsystem: equal slider and tendon displacements fix the joint-angle
  relationship, which removes the controllability obstruction that a plain one-tendon
  two-link finger has. The fixed displacement ratio sets how flexion is split between
  the proximal and distal joint, and with the actuator electrical and mechanical dynamics
  folded in, a backstepping law on motor voltage reaches a 60-degree step with no
  overshoot in about 1.5 s in simulation, error order 0.01 degrees on a cubic trajectory.
  Everything in the source is simulated; no hardware build is reported.'
bio_scale_mm:
- 40.0
- 100.0
print_scale_mm:
- 60.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: proximal phalanx length
  min: 50
  max: 65
  unit: mm
  note: l1 = 60 mm in the arXiv 1811.02301 simulation
- name: distal phalanx length
  min: 35
  max: 45
  unit: mm
  note: l2 = 40 mm in the same simulation
- name: phalanx mass
  min: 40
  max: 50
  unit: g
  note: m1 = 50 g, m2 = 40 g; slider mass 20 g
- name: 'coupling ratio (slider travel : tendon travel)'
  min: 1
  max: 1
  unit: ratio
  note: the constraint is stated as equal displacements; a template could vary this
    ratio to rebalance proximal versus distal flexion
- name: commanded joint step
  min: 30
  max: 90
  unit: deg
  note: 60 deg step in the reported simulation
- name: settling time
  min: 1.5
  max: 2
  unit: s
  note: reaches set point within 1.5 s, critically damped, no overshoot; simulation
    only
- name: joint torsion springs
  min: 1
  max: 2
  unit: count per joint
  note: present to keep the tendon taut; stiffness value not given in this paper
- name: actuator pulley radius
  min: null
  max: null
  unit: mm
  note: the extracted text renders this as ra = 0 mm, i.e. the digit was lost in conversion,
    so it is unusable and should be re-read from the PDF before drawing
references:
- doi: null
  arxiv: '1811.02301'
  title: A Backstepping control strategy for constrained tendon driven robotic finger
  year: 2018
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'Weakest card in the set and offered for the geometry only: it is a simulation
  paper, nothing was printed or built, so both evidence lists are empty and confidence
  is 0.5. It is a candidate partner brick for flexure/route (a printed slider block
  that forces equal tendon travel on two segments is a mechanical way to get a repeatable
  grasp posture from one motor, relevant to the whiffletree/differential gap in the
  compliant-mechanisms class). The slider and routing are credited to Rea 2011, which
  was not fetched, so the origin of the geometry is not evidenced here. The biological
  framing is mine; the source gives no anatomy measurement and bio_scale_mm is just
  the two modelled phalangeal lengths (60 + 40 mm). Formula glyphs and some table
  digits are corrupted in the HTML-to-text extraction, which is why the pulley radius
  is unusable.'
provenance:
  query: underactuated tendon finger
  seed: s006
  source: arxiv
  worker: s006
  batch: 1
---

# Equal-displacement tendon coupling slider

Organism: Homo sapiens (two-phalanx digit with a single flexor tendon; abstracted - the source is a robotic finger model).

Structure. One tendon, one actuator and one linear slider: the slider is arranged so its travel equals the tendon displacement taken up by each of the two phalanges, which ties the two joint rotations together as a holonomic geometric constraint. A torsion spring on each joint keeps the line taut, and the tendon routing is the part that is changed relative to a normal underactuated finger.

Function. It makes a single-motor, two-joint finger position-controllable rather than purely adaptive, so the same finger can be commanded to a repeatable flexion posture for a pinch and then to a fuller wrap, instead of only conforming to whatever it meets.

Mechanism. Because the constraint is geometric, the finger is no longer a system with an unactuated subsystem: equal slider and tendon displacements fix the joint-angle relationship, which removes the controllability obstruction that a plain one-tendon two-link finger has. The fixed displacement ratio sets how flexion is split between the proximal and distal joint, and with the actuator electrical and mechanical dynamics folded in, a backstepping law on motor voltage reaches a 60-degree step with no overshoot in about 1.5 s in simulation, error order 0.01 degrees on a cubic trajectory. Everything in the source is simulated; no hardware build is reported.

Scale: organism 40 to 100 mm; proposed brick 60 to 110 mm.

References:
- A Backstepping control strategy for constrained tendon driven robotic finger (2018), arXiv:1811.02301

Notes. Weakest card in the set and offered for the geometry only: it is a simulation paper, nothing was printed or built, so both evidence lists are empty and confidence is 0.5. It is a candidate partner brick for flexure/route (a printed slider block that forces equal tendon travel on two segments is a mechanical way to get a repeatable grasp posture from one motor, relevant to the whiffletree/differential gap in the compliant-mechanisms class). The slider and routing are credited to Rea 2011, which was not fetched, so the origin of the geometry is not evidenced here. The biological framing is mine; the source gives no anatomy measurement and bio_scale_mm is just the two modelled phalangeal lengths (60 + 40 mm). Formula glyphs and some table digits are corrupted in the HTML-to-text extraction, which is why the pulley radius is unusable.
