---
id: blk_lead_screw_crank_metacarpal_spread_row
name: Lead-screw crank metacarpal spread row
organism: Homo sapiens (metacarpal row; the source says its multi-link structure 'replicates
  human hand kinematics')
structure: A DC motor drives a lead screw that turns rotation into a linear slide,
  and that slide pushes a crank-link which rotates the base of the finger about its
  metacarpal spread axis. The four fingers share this underactuated metacarpal module
  in the palm, separate from the tendon units that curl them.
function: Splays each finger independently of its curl, widening the palm to envelope
  a bottle or dish and narrowing it to reach a gap, which is the spreading a flat
  tile or a concave bowl needs from the digit bases rather than the tips.
mechanism: The screw gives a large reduction and a self-holding slide, so a small
  motor can push a whole finger aside and the posture survives when power is off.
  The crank turns that linear stroke into a limited rotation, and because the module
  is shared and underactuated the metacarpals move as a coupled row rather than four
  isolated joints.
bio_scale_mm:
- 60.0
- 90.0
print_scale_mm:
- 35.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- tendon
- passive
parameters:
- name: fingers in shared spread module
  min: 4
  max: 4
  unit: count
  note: the underactuated MPR module of DexHand 021; the thumb has its own rotary
    root
- name: spread joints per hand
  min: 4
  max: 5
  unit: count
  note: four metacarpal spread axes plus the thumb rotation
- name: drive conversion
  min: null
  max: null
  unit: null
  note: rotary motor to lead screw to slider to crank link; thread pitch, stroke and
    crank lengths not reported
- name: self-holding
  min: null
  max: null
  unit: null
  note: screw and worm stages are chosen for static locking, so spread posture is
    held unpowered
- name: module envelope
  min: 56.5
  max: 296.2
  unit: mm
  note: hand envelope 296.2 x 113.2 x 56.5 mm; the per-module share is not reported
references:
- doi: null
  arxiv: '2511.03481'
  title: Development of the Bioinspired Tendon-Driven DexHand 021 with Proprioceptive
    Compliance Control
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- reach
confidence: 0.5
status: verified
restricted: false
notes: 'Thinnest card of the set and I flag it as such: the source describes it in
  one figure annotation and one sentence, so the screw pitch, slider stroke and crank
  length a template needs are absent. Kept because batch 2 gap 1 asks specifically
  how a rotary actuator couples to a printed link, and a screw-slide-crank is a different
  answer from the horn-to-link and tendon-spool answers already in the library; nearest
  neighbours are blk_human_mcp_joint_lateral_compliant_finger and blk_flexor_tenodesis_joint_coupling.
  A printed lead screw and nut in PETG is printable at this scale but is the wear
  item, which is why confidence is 0.5. Nothing printed by any source. bio_scale_mm
  is my estimate of a human palm width across the metacarpal row.'
provenance:
  query: DexHand
  seed: v014
  source: arxiv
  worker: v014
  batch: 2
---

# Lead-screw crank metacarpal spread row

Organism: Homo sapiens (metacarpal row; the source says its multi-link structure 'replicates human hand kinematics').

Structure. A DC motor drives a lead screw that turns rotation into a linear slide, and that slide pushes a crank-link which rotates the base of the finger about its metacarpal spread axis. The four fingers share this underactuated metacarpal module in the palm, separate from the tendon units that curl them.

Function. Splays each finger independently of its curl, widening the palm to envelope a bottle or dish and narrowing it to reach a gap, which is the spreading a flat tile or a concave bowl needs from the digit bases rather than the tips.

Mechanism. The screw gives a large reduction and a self-holding slide, so a small motor can push a whole finger aside and the posture survives when power is off. The crank turns that linear stroke into a limited rotation, and because the module is shared and underactuated the metacarpals move as a coupled row rather than four isolated joints.

Scale: organism 60 to 90 mm; proposed brick 35 to 70 mm.

References:
- Development of the Bioinspired Tendon-Driven DexHand 021 with Proprioceptive Compliance Control (2025), arXiv:2511.03481

Notes. Thinnest card of the set and I flag it as such: the source describes it in one figure annotation and one sentence, so the screw pitch, slider stroke and crank length a template needs are absent. Kept because batch 2 gap 1 asks specifically how a rotary actuator couples to a printed link, and a screw-slide-crank is a different answer from the horn-to-link and tendon-spool answers already in the library; nearest neighbours are blk_human_mcp_joint_lateral_compliant_finger and blk_flexor_tenodesis_joint_coupling. A printed lead screw and nut in PETG is printable at this scale but is the wear item, which is why confidence is 0.5. Nothing printed by any source. bio_scale_mm is my estimate of a human palm width across the metacarpal row.
