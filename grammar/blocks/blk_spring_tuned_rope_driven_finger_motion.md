---
id: blk_spring_tuned_rope_driven_finger_motion
name: Spring-tuned rope-driven finger motion law
organism: Homo sapiens (index finger, whose natural bending law was recorded with
  a data glove)
structure: A prosthetic finger pulled by one rope line and returned by a passive spring,
  with the spring chosen so that the joint angles it produces match a human index
  finger.
function: It lets a single cable input drive the three finger joints in the sequence
  a real finger uses, so a prosthesis grips with human-like timing instead of an arbitrary
  coupling.
mechanism: Kinematic analysis gives an explicit relationship between spring stiffness
  and the resulting joint angles; the rope tension works against that spring, so stiffness
  sets how the flexion splits between joints. The target angles come from CyberGlove
  II-22 recordings of natural index-finger bending, and the stiffness is optimised
  so the mechanism reproduces that motion law. The same mapping also works backwards,
  to plan a fingertip trajectory from a rope stroke.
bio_scale_mm:
- 70.0
- 100.0
print_scale_mm:
- 70.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
parameters:
- name: rope (tendon) lines per finger
  min: 1
  max: 1
  unit: count
  note: rope-driven, per the title
- name: joints coupled by one spring
  min: 2
  max: 3
  unit: count
  note: the spring stiffness distributes motion across the finger joints
- name: passive spring stiffness
  min: null
  max: null
  unit: N/mm
  note: the source derives the stiffness-to-joint-angle mapping but the abstract gives
    no numeric value; for a printed version this is swept with TPU wall thickness
    or lattice infill instead of steel springs
- name: joint-angle targets
  min: null
  max: null
  unit: deg
  note: measured from natural human index-finger bending; values not in the abstract
references:
- doi: 10.4028/www.scientific.net/amm.568-570.899
  arxiv: null
  title: Anthropomorphic Optimization of a Rope-Driven Prosthetic Finger
  year: 2014
  resolved: true
tags:
- grasp
- conform
confidence: 0.65
status: verified
restricted: false
notes: 'Overlaps blk_single_servo_linkage_coupled_finger, ''Human finger inter-joint
  coupling synergy'' and ''Human finger underactuated tendon coupling''. The brick-worthy
  transfer is the inverse-design step: fix the desired joint-angle law first, then
  size the passive return until the linkage follows it - here that return can be printed
  compliance (TPU wall or lattice) rather than a metal spring. bio_scale_mm assumed
  human index-finger scale (no dimensions in the abstract); print_scale_mm 70-110
  mm chosen as a printable single-segment-to-full-finger sweep. No print evidence
  (2014 modelling/optimisation paper, no fabrication stated).'
provenance:
  query: linkage-driven anthropomorphic finger single actuator
  seed: k010
  source: crossref
  worker: k010
  batch: 2
---

# Spring-tuned rope-driven finger motion law

Organism: Homo sapiens (index finger, whose natural bending law was recorded with a data glove).

Structure. A prosthetic finger pulled by one rope line and returned by a passive spring, with the spring chosen so that the joint angles it produces match a human index finger.

Function. It lets a single cable input drive the three finger joints in the sequence a real finger uses, so a prosthesis grips with human-like timing instead of an arbitrary coupling.

Mechanism. Kinematic analysis gives an explicit relationship between spring stiffness and the resulting joint angles; the rope tension works against that spring, so stiffness sets how the flexion splits between joints. The target angles come from CyberGlove II-22 recordings of natural index-finger bending, and the stiffness is optimised so the mechanism reproduces that motion law. The same mapping also works backwards, to plan a fingertip trajectory from a rope stroke.

Scale: organism 70 to 100 mm; proposed brick 70 to 110 mm.

References:
- Anthropomorphic Optimization of a Rope-Driven Prosthetic Finger (2014), doi:10.4028/www.scientific.net/amm.568-570.899

Notes. Overlaps blk_single_servo_linkage_coupled_finger, 'Human finger inter-joint coupling synergy' and 'Human finger underactuated tendon coupling'. The brick-worthy transfer is the inverse-design step: fix the desired joint-angle law first, then size the passive return until the linkage follows it - here that return can be printed compliance (TPU wall or lattice) rather than a metal spring. bio_scale_mm assumed human index-finger scale (no dimensions in the abstract); print_scale_mm 70-110 mm chosen as a printable single-segment-to-full-finger sweep. No print evidence (2014 modelling/optimisation paper, no fabrication stated).
