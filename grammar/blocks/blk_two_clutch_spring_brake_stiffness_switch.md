---
id: blk_two_clutch_spring_brake_stiffness_switch
name: Two-clutch spring brake stiffness switch
organism: Vertebrata projectile limb chains (the source's own bio anchor is the proximo-distal
  'inertia timing' sequence of human throwing and kicking, and it compares itself
  to a trebuchet)
structure: 'A motor, an elastic spring inertia and an output link on one shaft, with
  two independent clutches: one grounds the spring inertia to the frame (brake) and
  the other couples it to the link. Modules share mating male/female interfaces so
  the same parts reconfigure as a series-elastic actuator or as this bi-stiffness
  layout.'
function: Lets the joint charge its spring while the link is decoupled and then hand
  the stored energy over at an exactly chosen instant, reaching a higher link speed
  in less time than a resonant swing-up, and lets a limb be repositioned by gravity
  with the drive fully disengaged.
mechanism: Two engaged-or-free clutches give four discrete modes - decoupled (zero
  stiffness), series-elastic, storage and braked storage - so stiffness switches by
  mechanical engagement rather than by balancing actuator forces, and the spring can
  be held against the frame while the link moves freely. Each clutch enforces its
  constraint through an impact impulse at engagement, which is the loss and accuracy
  term that a printed pawl inherits.
bio_scale_mm:
- 40.0
- 120.0
print_scale_mm:
- 50.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
- other
parameters:
- name: clutches per joint
  min: 2
  max: 2
  unit: count
  note: spring brake plus link coupling; both may be active or inactive together
- name: discrete stiffness modes
  min: 4
  max: 4
  unit: count
  note: DEC, SEA, STG, BRK (source Table I)
- name: low stiffness mode
  min: 0
  max: 0
  unit: N m/rad
  note: full link decoupling replaces the finite low stiffness of an ideal variable-stiffness
    actuator
- name: motor gear ratio
  min: 108
  max: 108
  unit: '-'
  note: 42GPT 1:108 planetary box on a Faulhaber 3274 BLDC; off-the-shelf, not printed
- name: pawl engagement impulse loss
  min: null
  max: null
  unit: '%'
  note: mode transition is modelled as an instantaneous velocity change; magnitude
    not in the retrieved text
- name: spring hysteresis loss
  min: null
  max: null
  unit: N m
  note: modelled with a Bouc-Wen term; coefficients beyond the retrieved excerpt
references:
- doi: null
  arxiv: '2309.07873'
  title: 'Optimally Controlling the Timing of Energy Transfer in Elastic Joints: Experimental
    Validation of the Bi-Stiffness Actuation Concept'
  year: 2023
  resolved: true
tags:
- lock
- stiffen
- grasp
confidence: 0.45
status: verified
restricted: false
notes: 'OVERLAP: heavy with blk_one_way_tendon_clutch_isometric_hold, blk_self_locking_tendon_clutch_power_off,
  blk_offset_dual_ratchet_pawl_joint_lock, blk_double_ratchet_pawl_one_way_lock and,
  for the latched elastic spring, blk_click_beetle_latched_resilin_thoracic and blk_gear_shifted_stepped_stiffness_spring_seat.
  WHAT IT ADDS that our ratchets do not have: a zero-stiffness decoupled mode, i.e.
  the ability to hold the spring braked while the finger/link swings free, which is
  what you want for a wiping stroke that must store energy on the back swing and dump
  it into a scrape, and a documented four-mode switching table. NOT PRINTED: the prototype
  is off-the-shelf Faulhaber motor plus manufactured module frames and commercial
  clutches, and the retrieved text never claims printing, so both evidence lists are
  empty. The FDM case I am proposing is a printed pawl-and-ratchet brake disc on the
  spring side driven by a small servo, hence confidence 0.45 - impact loading at engagement
  is the failure mode for printed teeth, so it should borrow the PLC tooth engagement
  face geometry rather than a ratchet tip. bio_scale_mm is my estimate for a 1-DoF
  tabletop joint (no organism or machine dimension in the retrieved portion); print_scale_mm
  is the printed module I would make. Organism attribution is the paper''s own biomechanics
  reference, not a species claim. Fetched full text carried no instructions beyond
  our wrapper header.'
provenance:
  query: stiffness locking joint
  seed: j010
  source: arxiv
  worker: j010
  batch: 3
---

# Two-clutch spring brake stiffness switch

Organism: Vertebrata projectile limb chains (the source's own bio anchor is the proximo-distal 'inertia timing' sequence of human throwing and kicking, and it compares itself to a trebuchet).

Structure. A motor, an elastic spring inertia and an output link on one shaft, with two independent clutches: one grounds the spring inertia to the frame (brake) and the other couples it to the link. Modules share mating male/female interfaces so the same parts reconfigure as a series-elastic actuator or as this bi-stiffness layout.

Function. Lets the joint charge its spring while the link is decoupled and then hand the stored energy over at an exactly chosen instant, reaching a higher link speed in less time than a resonant swing-up, and lets a limb be repositioned by gravity with the drive fully disengaged.

Mechanism. Two engaged-or-free clutches give four discrete modes - decoupled (zero stiffness), series-elastic, storage and braked storage - so stiffness switches by mechanical engagement rather than by balancing actuator forces, and the spring can be held against the frame while the link moves freely. Each clutch enforces its constraint through an impact impulse at engagement, which is the loss and accuracy term that a printed pawl inherits.

Scale: organism 40 to 120 mm; proposed brick 50 to 100 mm.

References:
- Optimally Controlling the Timing of Energy Transfer in Elastic Joints: Experimental Validation of the Bi-Stiffness Actuation Concept (2023), arXiv:2309.07873

Notes. OVERLAP: heavy with blk_one_way_tendon_clutch_isometric_hold, blk_self_locking_tendon_clutch_power_off, blk_offset_dual_ratchet_pawl_joint_lock, blk_double_ratchet_pawl_one_way_lock and, for the latched elastic spring, blk_click_beetle_latched_resilin_thoracic and blk_gear_shifted_stepped_stiffness_spring_seat. WHAT IT ADDS that our ratchets do not have: a zero-stiffness decoupled mode, i.e. the ability to hold the spring braked while the finger/link swings free, which is what you want for a wiping stroke that must store energy on the back swing and dump it into a scrape, and a documented four-mode switching table. NOT PRINTED: the prototype is off-the-shelf Faulhaber motor plus manufactured module frames and commercial clutches, and the retrieved text never claims printing, so both evidence lists are empty. The FDM case I am proposing is a printed pawl-and-ratchet brake disc on the spring side driven by a small servo, hence confidence 0.45 - impact loading at engagement is the failure mode for printed teeth, so it should borrow the PLC tooth engagement face geometry rather than a ratchet tip. bio_scale_mm is my estimate for a 1-DoF tabletop joint (no organism or machine dimension in the retrieved portion); print_scale_mm is the printed module I would make. Organism attribution is the paper's own biomechanics reference, not a species claim. Fetched full text carried no instructions beyond our wrapper header.
