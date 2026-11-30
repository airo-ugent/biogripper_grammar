---
id: blk_human_finger_underactuated_tendon
name: Human finger underactuated tendon coupling
organism: Homo sapiens (human finger)
structure: A single flexor tendon runs through pulleys across two hinge joints in
  series (PIP then DIP), while the extensor aponeurosis and collateral ligaments form
  an elastic restraint over the same two joints.
function: One muscle pull flexes both interphalangeal joints in a repeatable order,
  and elastic stretch stored in the extensor mechanism returns the finger when the
  pull is released, so the nervous system gets two-joint curl from one command.
mechanism: 'Underactuation plus fixed routing geometry decides the joint ratio: the
  distal joint only loads once the proximal joint has rotated far enough to tighten
  the restraint, which is what makes the coupling tight and near-linear. Compliant
  elements store strain energy and act as a return spring, so bidirectional motion
  comes from a single tendon input. Printed as one elastic part, the same spring-and-pulley
  division becomes stiffness grading in the monolith body rather than separate springs
  and bearings.'
bio_scale_mm:
- 40.0
- 100.0
print_scale_mm:
- 60.0
- 130.0
fdm_evidence:
- Monolithic underactuated tendon-driven actuator for biomimetic finger motion, single
  low-cost flexible TPU filament on an accessible FDM printer, TPU elasticity used
  as the passive return mechanism, Yang & Park 2026
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: tendon_force
  min: 0
  max: 19.47
  unit: N
  note: 'Yang & Park 2026: average maximum tendon force, n = 3, for biomimetic finger
    flexion.'
- name: PIP_DIP_coupling_correlation
  min: 0.92
  max: 0.94
  unit: r
  note: 'Yang & Park 2026: 0.93 +/- 0.01; the routing geometry is what holds this
    ratio together.'
- name: articulated_joints_in_series
  min: 2
  max: 2
  unit: count
  note: Proximal and distal joint pair driven by one tendon input; extends to more
    segments if a gripper chain needs them.
- name: monolithic_elastic_hinge_thickness
  min: 1.5
  max: 3.0
  unit: mm
  note: Proposed sweep; the source reports no wall thickness, and this web is what
    supplies the passive return.
- name: finger_segment_length
  min: 25
  max: 70
  unit: mm
  note: Proposed range for one printed phalanx substitute; Yang & Park tested on a
    human finger and a finger mockup but give no dimensions in the abstract.
- name: tendon_input_count
  min: 1
  max: 1
  unit: count
  note: 'One tendon per direction pair is the point of the design: bidirectional motion
    from a single input thanks to the material''s elasticity.'
- name: return_displacement
  min: null
  max: null
  unit: mm
  note: Not reported; needs measuring on the first print — it sets how far the TPU
    hinge must strain to reset the finger.
references:
- doi: 10.1109/robosoft67810.2026.11522943
  arxiv: null
  title: Design of a 3D-Printed Monolithic Underactuated Tendon-Driven Actuator (MUTA)
    for Biomimetic Finger Motion
  year: 2026
  resolved: true
tags:
- grasp
- wrap
confidence: 0.8
status: verified
restricted: false
notes: 'Overlap: strongest candidate so far as a source card for `return_strip` (registry
  biology already reads ''extensor ligaments'') and for `route` (tendon routing) —
  both gap-listed in brief-01 as having no source card, and both get FDM TPU evidence
  here. Related to blk_bird_tendon_lock: same single-tendon-to-many-joints trick,
  but that brick locks a pose while this one couples motion and returns elastically,
  so a merge is for the curator to judge. Fits the class label ''compliant mechanisms,
  origami and prosthetics'' directly, since the source is a wearable hand-rehabilitation
  device; also a route to a tendon-driven distal chain behind a servo proximal joint
  (`dxl_joint`). Caveats: the finger anatomy in structure/function is my own general
  knowledge, not stated by the source; bio_scale_mm is an assumed adult two-joint
  finger span; print_scale_mm is a proposed gripper-finger band.'
provenance:
  query: 3D printed compliant mechanism TPU flexure fatigue
  seed: s197
  source: s2
  worker: s197
  batch: 1
---

# Human finger underactuated tendon coupling

Organism: Homo sapiens (human finger).

Structure. A single flexor tendon runs through pulleys across two hinge joints in series (PIP then DIP), while the extensor aponeurosis and collateral ligaments form an elastic restraint over the same two joints.

Function. One muscle pull flexes both interphalangeal joints in a repeatable order, and elastic stretch stored in the extensor mechanism returns the finger when the pull is released, so the nervous system gets two-joint curl from one command.

Mechanism. Underactuation plus fixed routing geometry decides the joint ratio: the distal joint only loads once the proximal joint has rotated far enough to tighten the restraint, which is what makes the coupling tight and near-linear. Compliant elements store strain energy and act as a return spring, so bidirectional motion comes from a single tendon input. Printed as one elastic part, the same spring-and-pulley division becomes stiffness grading in the monolith body rather than separate springs and bearings.

Scale: organism 40 to 100 mm; proposed brick 60 to 130 mm.

FDM evidence:
- Monolithic underactuated tendon-driven actuator for biomimetic finger motion, single low-cost flexible TPU filament on an accessible FDM printer, TPU elasticity used as the passive return mechanism, Yang & Park 2026

References:
- Design of a 3D-Printed Monolithic Underactuated Tendon-Driven Actuator (MUTA) for Biomimetic Finger Motion (2026), doi:10.1109/robosoft67810.2026.11522943

Notes. Overlap: strongest candidate so far as a source card for `return_strip` (registry biology already reads 'extensor ligaments') and for `route` (tendon routing) — both gap-listed in brief-01 as having no source card, and both get FDM TPU evidence here. Related to blk_bird_tendon_lock: same single-tendon-to-many-joints trick, but that brick locks a pose while this one couples motion and returns elastically, so a merge is for the curator to judge. Fits the class label 'compliant mechanisms, origami and prosthetics' directly, since the source is a wearable hand-rehabilitation device; also a route to a tendon-driven distal chain behind a servo proximal joint (`dxl_joint`). Caveats: the finger anatomy in structure/function is my own general knowledge, not stated by the source; bio_scale_mm is an assumed adult two-joint finger span; print_scale_mm is a proposed gripper-finger band.
