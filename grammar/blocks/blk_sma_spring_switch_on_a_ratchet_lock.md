---
id: blk_sma_spring_switch_on_a_ratchet_lock
name: SMA-spring switch on a ratchet lock
organism: None reported (engineered ratchet; the library's biological counterpart
  is the avian digital tendon lock, Aves)
structure: A soft finger with a ratchet at its joint and a shape-memory-alloy spring
  acting as the switch that lets the pawl engage the ratchet in one direction and
  clear it on command. The lock can engage at several deformation positions along
  the finger's travel, not at one fixed stop.
function: 'It keeps the soft finger dexterous while unlocked and lifts its holding
  capacity enormously while locked: each 26.8 g finger supports a 1 kg load, a load
  ratio of 37, with a 1.5 s response, so one hand can pinch a fragile or complex-shaped
  object and then hold something heavy.'
mechanism: Driving current changes the SMA spring's state so it unidirectionally arrests
  the ratchet, back-drive of the joint stops, and finger stiffness jumps at whatever
  posture the finger had already reached; cooling frees the ratchet. An adaptive,
  model-predictive current strategy handles the SMA's low output force, slow response
  and temperature coupling so engagement does not overshoot.
bio_scale_mm:
- 25.0
- 80.0
print_scale_mm:
- 25.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- sma
- passive
- other
parameters:
- name: finger mass
  min: 26.8
  max: 26.8
  unit: g
  note: 'source: each S3Hand finger'
- name: supported load
  min: 1.0
  max: 1.0
  unit: kg
  note: source-reported holding capacity of one finger
- name: load ratio
  min: 37
  max: 37
  unit: x
  note: 'source: supported load per finger mass'
- name: lock response time
  min: 1.5
  max: 1.5
  unit: s
  note: source, with the current-driven model-predictive strategy
- name: locked positions per finger
  min: 2
  max: 6
  unit: count
  note: source says stiffness is enhanced at multiple deformation positions; the discrete
    count is not reported
- name: ratchet tooth pitch angle
  min: 4
  max: 15
  unit: deg
  note: proposed from a roughly 90 deg flexion arc; the abstract gives no tooth form
- name: pawl engagement depth
  min: 1.2
  max: 3.0
  unit: mm
  note: proposed; needs at least two perimeter walls in PETG/PLA to avoid shearing
    the tooth off
- name: SMA switch spring wire diameter
  min: 0.2
  max: 0.8
  unit: mm
  note: not reported; stock spring, chosen so its blocking torque beats the pawl spring
references:
- doi: 10.1109/tmech.2025.3564670
  arxiv: null
  title: 'S3Hand: Design of a Variable Stiffness Soft Hand With Self-Locking Mechanism'
  year: 2025
  resolved: true
tags:
- lock
- stiffen
- grasp
- wrap
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: dense area of the library - blk_ratchet (brick, from blk_bird_tendon_lock),
  blk_ratchet_pawl_prosthetic_finger_lock, blk_offset_dual_ratchet_pawl_joint_lock,
  blk_double_ratchet_pawl_one_way_lock, blk_self_locking_tendon_clutch_power_off.
  What this adds is the release side: an electrically switched pawl (SMA as the lock/unlock
  switch) instead of the shared release cable and two servos of blk_spring_pawl_with_cable_release,
  plus quantified performance (load ratio 37, 1.5 s response) that no existing ratchet
  card carries. Also relates to blk_coiled_sma_tendon_in_soft_finger and blk_helically_coiled_sma_muscle_pair
  for the SMA format. QUERY NOTE: this is the closest any hit in this seed comes to
  the ''locking pin'' term, and it is a pawl/detent, not a pin - the printed brick
  should probably offer both a toothed arc and a poppable pin variant against blk_poppable_arc_groove_pin_joint.
  EVIDENCE: abstract only; the abstract does not say how the soft finger is bent,
  hence ''other'' in actuation, and it names no printing process, so both evidence
  lists are empty per the no-inference rule. Printability argument is mechanical:
  ratchet, pawl and carrier print in PETG or PLA, only the SMA spring is a stock part.
  SCALE SEMANTICS: [25,80] mm assigned at single-finger scale, not source-reported.'
provenance:
  query: variable stiffness joint locking pin soft robotic finger
  seed: j017
  source: s2
  worker: j017
  batch: 3
---

# SMA-spring switch on a ratchet lock

Organism: None reported (engineered ratchet; the library's biological counterpart is the avian digital tendon lock, Aves).

Structure. A soft finger with a ratchet at its joint and a shape-memory-alloy spring acting as the switch that lets the pawl engage the ratchet in one direction and clear it on command. The lock can engage at several deformation positions along the finger's travel, not at one fixed stop.

Function. It keeps the soft finger dexterous while unlocked and lifts its holding capacity enormously while locked: each 26.8 g finger supports a 1 kg load, a load ratio of 37, with a 1.5 s response, so one hand can pinch a fragile or complex-shaped object and then hold something heavy.

Mechanism. Driving current changes the SMA spring's state so it unidirectionally arrests the ratchet, back-drive of the joint stops, and finger stiffness jumps at whatever posture the finger had already reached; cooling frees the ratchet. An adaptive, model-predictive current strategy handles the SMA's low output force, slow response and temperature coupling so engagement does not overshoot.

Scale: organism 25 to 80 mm; proposed brick 25 to 80 mm.

References:
- S3Hand: Design of a Variable Stiffness Soft Hand With Self-Locking Mechanism (2025), doi:10.1109/tmech.2025.3564670

Notes. OVERLAP: dense area of the library - blk_ratchet (brick, from blk_bird_tendon_lock), blk_ratchet_pawl_prosthetic_finger_lock, blk_offset_dual_ratchet_pawl_joint_lock, blk_double_ratchet_pawl_one_way_lock, blk_self_locking_tendon_clutch_power_off. What this adds is the release side: an electrically switched pawl (SMA as the lock/unlock switch) instead of the shared release cable and two servos of blk_spring_pawl_with_cable_release, plus quantified performance (load ratio 37, 1.5 s response) that no existing ratchet card carries. Also relates to blk_coiled_sma_tendon_in_soft_finger and blk_helically_coiled_sma_muscle_pair for the SMA format. QUERY NOTE: this is the closest any hit in this seed comes to the 'locking pin' term, and it is a pawl/detent, not a pin - the printed brick should probably offer both a toothed arc and a poppable pin variant against blk_poppable_arc_groove_pin_joint. EVIDENCE: abstract only; the abstract does not say how the soft finger is bent, hence 'other' in actuation, and it names no printing process, so both evidence lists are empty per the no-inference rule. Printability argument is mechanical: ratchet, pawl and carrier print in PETG or PLA, only the SMA spring is a stock part. SCALE SEMANTICS: [25,80] mm assigned at single-finger scale, not source-reported.
