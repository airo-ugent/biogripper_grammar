---
id: blk_printed_ratchet_pawl_cyclic_grip
name: Printed ratchet pawl cyclic grip retention
organism: None reported (engineered knob-driven ratchet-pawl tensioner; the library's
  biological counterpart is the avian digital tendon lock)
structure: A turning knob that drives a ratchet wheel and pawl, taking up a tensioning
  cable one tooth at a time and blocking its reverse travel, housed in a body-powered
  transradial prosthesis that also holds an internal return spring for opening. Whole
  device mass 344 g; the source reports no tooth pitch, module or pawl dimensions.
function: It lets the user set a grasp incrementally, hold it with no continuing pull,
  and release it with one manual stroke, producing a measured grip force of 122.5
  N (sd 4.2 N). Reported safe loads before the object slipped were 5.3 kg for wood,
  3.4 kg for iron and 2.1 kg for glass.
mechanism: 'Asymmetric teeth let the cable pay in but not out: the knob turn (1.37
  N.m derived transmission torque) walks the pawl over successive teeth, and the pawl
  nose then carries the reaction that would release the pretension, so held tension
  is set by the operator rather than by a motor stall. Cyclic use is a wear story
  - after 1000 continuous cycles the pawl had worn 0.08 mm and 0.2 to 0.4 mm of back-slip
  appeared, leaving 90.9% of the original grip force. The slip load is governed by
  the friction of the compliant fingertip on the object rather than by the ratchet,
  which is why glass slipped first and wood last.'
bio_scale_mm:
- 10.0
- 90.0
print_scale_mm:
- 12.0
- 40.0
fdm_evidence:
- Manual ratchet-type tensioning prosthesis with the 1000-cycle pawl wear test, PETG
  and TPU, FDM (fused deposition modelling), Valdes-Cienfuegos 2026
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: ratchet_cycles_tested
  min: 1000
  max: 1000
  unit: cycles
  note: continuous cycling of the printed pawl and wheel
- name: pawl_wear_after_cycling
  min: 0.08
  max: 0.08
  unit: mm
  note: printed pawl tip wear over the 1000 cycles; set tooth clearance above this
- name: back_slip_after_cycling
  min: 0.2
  max: 0.4
  unit: mm
  note: cable pay-back per held grasp after wear
- name: retained_grip_force
  min: 90.9
  max: 100
  unit: '%'
  note: share of the original grip force left after the 1000 cycles
- name: measured_grip_force
  min: 122.5
  max: 122.5
  unit: N
  note: piezoresistive measurement, sd 4.2 N
- name: knob_transmission_torque
  min: 1.37
  max: 1.37
  unit: N.m
  note: analytically derived torque to reach the working pretension
- name: slip_load_by_object_material
  min: 2.1
  max: 5.3
  unit: kg
  note: glass 2.1, iron 3.4, wood 5.3 kg before slippage at the fingertip
- name: device_mass
  min: 344
  max: 344
  unit: g
  note: whole printed prosthesis, a mass budget reference for a lock brick in a finger
references:
- doi: 10.3390/biomechanics6040094
  arxiv: null
  title: Biomechanical Design, Additive Manufacturing, and Proof-of-Concept Evaluation
    of a 3D-Printed Transradial Prosthesis with a Manual Ratchet-Type Locking Mechanism
  year: 2026
  resolved: true
tags:
- lock
- grasp
- stiffen
confidence: 0.8
status: verified
restricted: false
notes: 'OVERLAP: heavy. This mechanism is already covered by the ratchet brick (blk_bird_tendon_lock)
  and by blk_ratchet_pawl_prosthetic_finger_lock, blk_offset_dual_ratchet_pawl_joint_lock,
  blk_double_ratchet_pawl_one_way_lock, blk_ratcheting_tendon_tensioning_spool, blk_ratcheting_tether_cleat_for_pretension
  and blk_spring_pawl_with_cable_release. VALUE AS AN EVIDENCE CARD ONLY: it is the
  one hit in this seed that reports a printed ratchet-pawl under cyclic load (1000
  cycles, 0.08 mm wear, 0.2-0.4 mm back-slip, 90.9% retained grip force) in FDM PETG/TPU,
  so I offer it as a merge/evidence reference giving the lock brick its printed fatigue
  numbers, not as a new brick; recommend the curator treat it as a merge. It also
  carries a print-and-slip datum for pad_plain and pad_microspine (the material-ordered
  slip thresholds 2.1/3.4/5.3 kg glass/iron/wood are a friction-conform result at
  the printed fingertip) and a negative datum for return_strip: the internal return
  spring, not the printed hinge, was the second element to fail. LIMITS: abstract
  only, no text_file; no tooth count, pitch, module, pawl geometry, filament-per-part
  assignment or print settings, so the geometry parameters here are wear and force
  data, not a tooth design. bio_scale_mm [10, 90] is the engineered scale span of
  the device and its ratchet module, not an organism measurement; print_scale_mm [12,
  40] is my proposal for a lock brick that fits in a finger base, and the tooth clearance
  must exceed the 0.08 mm wear figure.'
provenance:
  query: thermoplastic polyurethane flexure hinge cyclic fatigue FDM
  seed: t016
  source: s2
  worker: t016
  batch: 2
---

# Printed ratchet pawl cyclic grip retention

Organism: None reported (engineered knob-driven ratchet-pawl tensioner; the library's biological counterpart is the avian digital tendon lock).

Structure. A turning knob that drives a ratchet wheel and pawl, taking up a tensioning cable one tooth at a time and blocking its reverse travel, housed in a body-powered transradial prosthesis that also holds an internal return spring for opening. Whole device mass 344 g; the source reports no tooth pitch, module or pawl dimensions.

Function. It lets the user set a grasp incrementally, hold it with no continuing pull, and release it with one manual stroke, producing a measured grip force of 122.5 N (sd 4.2 N). Reported safe loads before the object slipped were 5.3 kg for wood, 3.4 kg for iron and 2.1 kg for glass.

Mechanism. Asymmetric teeth let the cable pay in but not out: the knob turn (1.37 N.m derived transmission torque) walks the pawl over successive teeth, and the pawl nose then carries the reaction that would release the pretension, so held tension is set by the operator rather than by a motor stall. Cyclic use is a wear story - after 1000 continuous cycles the pawl had worn 0.08 mm and 0.2 to 0.4 mm of back-slip appeared, leaving 90.9% of the original grip force. The slip load is governed by the friction of the compliant fingertip on the object rather than by the ratchet, which is why glass slipped first and wood last.

Scale: organism 10 to 90 mm; proposed brick 12 to 40 mm.

FDM evidence:
- Manual ratchet-type tensioning prosthesis with the 1000-cycle pawl wear test, PETG and TPU, FDM (fused deposition modelling), Valdes-Cienfuegos 2026

References:
- Biomechanical Design, Additive Manufacturing, and Proof-of-Concept Evaluation of a 3D-Printed Transradial Prosthesis with a Manual Ratchet-Type Locking Mechanism (2026), doi:10.3390/biomechanics6040094

Notes. OVERLAP: heavy. This mechanism is already covered by the ratchet brick (blk_bird_tendon_lock) and by blk_ratchet_pawl_prosthetic_finger_lock, blk_offset_dual_ratchet_pawl_joint_lock, blk_double_ratchet_pawl_one_way_lock, blk_ratcheting_tendon_tensioning_spool, blk_ratcheting_tether_cleat_for_pretension and blk_spring_pawl_with_cable_release. VALUE AS AN EVIDENCE CARD ONLY: it is the one hit in this seed that reports a printed ratchet-pawl under cyclic load (1000 cycles, 0.08 mm wear, 0.2-0.4 mm back-slip, 90.9% retained grip force) in FDM PETG/TPU, so I offer it as a merge/evidence reference giving the lock brick its printed fatigue numbers, not as a new brick; recommend the curator treat it as a merge. It also carries a print-and-slip datum for pad_plain and pad_microspine (the material-ordered slip thresholds 2.1/3.4/5.3 kg glass/iron/wood are a friction-conform result at the printed fingertip) and a negative datum for return_strip: the internal return spring, not the printed hinge, was the second element to fail. LIMITS: abstract only, no text_file; no tooth count, pitch, module, pawl geometry, filament-per-part assignment or print settings, so the geometry parameters here are wear and force data, not a tooth design. bio_scale_mm [10, 90] is the engineered scale span of the device and its ratchet module, not an organism measurement; print_scale_mm [12, 40] is my proposal for a lock brick that fits in a finger base, and the tooth clearance must exceed the 0.08 mm wear figure.
