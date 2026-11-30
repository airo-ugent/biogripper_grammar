---
id: blk_resettable_perching_tendon_lock_ratchet
name: Resettable perching tendon-lock ratchet
organism: Aves (perching birds) - digital flexor tendons and their sheath in the foot
structure: A ratchet wheel keyed to a moving finger bar, an enclosed sliding pawl
  pushed onto it by a compressed spring, and a cable on the pawl that pulls it back
  against that spring. In the bird the tendon swells and jams inside its sheath instead
  of a wheel and tooth.
function: It holds a powerful grip on a branch, rod or edge with the motor at zero
  power, and - the part the earlier versions could not do - releases on command so
  the cycle can be repeated. The bird uses the same trick to stay on a branch while
  it sleeps.
mechanism: Closing the linkage advances the wheel under the pawl; the spring keeps
  the teeth seated, so nearly all of the actuator's work ends up stored in the lock
  rather than in the motor. The tooth flank is steep enough to resist reversal but
  shaped to tighten with almost no friction as the load pulls round. Pulling the pawl
  cable compresses the pawl spring and disengages the lock, and the same servo that
  closed the grip then opens it.
bio_scale_mm:
- 5.0
- 25.0
print_scale_mm:
- 40.0
- 70.0
fdm_evidence:
- Four-bar perching linkage bars 3D-printed in Tough PLA with TPU grippers, on a 39
  g perching system, Broers & Armanini 2024 (material named as PLA/TPU filament; the
  paper says only '3D printed')
other_print_evidence:
- Enclosed pawl housing printed by DLP in IGUS iglidur i3000-PR, a sliding-optimised
  polymer, Broers & Armanini 2024
- Ratchet wheel and curved pawl CNC-machined from aluminium (not printed), Broers
  & Armanini 2024
actuation:
- servo
- tendon
- passive
parameters:
- name: teeth_in_sector
  min: 29
  max: 29
  unit: count
  note: miniaturised teeth, one per engaged step of the grip
- name: sector_angle
  min: 37.9
  max: 37.9
  unit: deg
  note: the wheel is a sector, not a full disc
- name: wheel_root_diameter
  min: 64
  max: 64
  unit: mm
  note: scale it down for a gripper wrist; the tooth count then sets the resolution
- name: tooth_flank_angle
  min: 18.3
  max: 18.3
  unit: deg
  note: between the perpendicular flank and the hypotenuse of the near-right-triangle
    tooth
- name: tooth_fillet
  min: 0.15
  max: 0.15
  unit: mm
  note: at tip and root; the value the source used for manufacturability
- name: trigger_force
  min: 1.6
  max: 2.6
  unit: N
  note: switch force needed to fire the close-and-lock sequence; lowered from 2.6
    N for a lighter vehicle
- name: servo_torque
  min: 55
  max: 55
  unit: Ncm
  note: at 7.4 V, one servo for close, reset and open through a three-arm lever
- name: lock_holding
  min: null
  max: null
  unit: null
  note: 'energy state, not a number: held indefinitely at zero power once the pawl
    is seated'
references:
- doi: null
  arxiv: '2409.11921'
  title: Repeatable Energy-Efficient Perching for Flapping-Wing Robots Using Soft
    Grippers
  year: 2024
  resolved: true
tags:
- lock
- stiffen
- grasp
- wrap
confidence: 0.7
status: merged
restricted: false
notes: 'Overlap: blk_bird_tendon_lock (promoted), blk_ratchet_pawl_prosthetic_finger_lock,
  blk_offset_dual_ratchet_pawl_joint_lock, blk_double_ratchet_pawl_one_way_lock, blk_ratcheting_tendon_tensioning_spool,
  blk_load_tensioned_passive_perching_grasp. Its distinct content: a cable-released,
  spring-loaded pawl makes the passive lock releasable, so a stiffened grip can be
  let go on demand (the batch''s stiffness-switching class), and the paper gives a
  complete printable tooth geometry. Risk to flag: that geometry was CNC-machined
  in aluminium against a low-friction printed polymer housing, so in PLA/PETG the
  0.15 mm fillets and the pawl sliding pair are the wear points - print the housing,
  not the wheel, in TPU, or keep the metal wheel. The source cites Quinn & Baumel
  1990 for the biology but I did not read it, so it is not in references. bio_scale_mm
  is my estimate; no measurement for the bird tendon is given.'
provenance:
  query: insect gripper
  seed: b012
  source: arxiv
  worker: b012
  batch: 3
---

# Resettable perching tendon-lock ratchet

Organism: Aves (perching birds) - digital flexor tendons and their sheath in the foot.

Structure. A ratchet wheel keyed to a moving finger bar, an enclosed sliding pawl pushed onto it by a compressed spring, and a cable on the pawl that pulls it back against that spring. In the bird the tendon swells and jams inside its sheath instead of a wheel and tooth.

Function. It holds a powerful grip on a branch, rod or edge with the motor at zero power, and - the part the earlier versions could not do - releases on command so the cycle can be repeated. The bird uses the same trick to stay on a branch while it sleeps.

Mechanism. Closing the linkage advances the wheel under the pawl; the spring keeps the teeth seated, so nearly all of the actuator's work ends up stored in the lock rather than in the motor. The tooth flank is steep enough to resist reversal but shaped to tighten with almost no friction as the load pulls round. Pulling the pawl cable compresses the pawl spring and disengages the lock, and the same servo that closed the grip then opens it.

Scale: organism 5 to 25 mm; proposed brick 40 to 70 mm.

FDM evidence:
- Four-bar perching linkage bars 3D-printed in Tough PLA with TPU grippers, on a 39 g perching system, Broers & Armanini 2024 (material named as PLA/TPU filament; the paper says only '3D printed')

Other print evidence (not FDM):
- Enclosed pawl housing printed by DLP in IGUS iglidur i3000-PR, a sliding-optimised polymer, Broers & Armanini 2024
- Ratchet wheel and curved pawl CNC-machined from aluminium (not printed), Broers & Armanini 2024

References:
- Repeatable Energy-Efficient Perching for Flapping-Wing Robots Using Soft Grippers (2024), arXiv:2409.11921

Notes. Overlap: blk_bird_tendon_lock (promoted), blk_ratchet_pawl_prosthetic_finger_lock, blk_offset_dual_ratchet_pawl_joint_lock, blk_double_ratchet_pawl_one_way_lock, blk_ratcheting_tendon_tensioning_spool, blk_load_tensioned_passive_perching_grasp. Its distinct content: a cable-released, spring-loaded pawl makes the passive lock releasable, so a stiffened grip can be let go on demand (the batch's stiffness-switching class), and the paper gives a complete printable tooth geometry. Risk to flag: that geometry was CNC-machined in aluminium against a low-friction printed polymer housing, so in PLA/PETG the 0.15 mm fillets and the pawl sliding pair are the wear points - print the housing, not the wheel, in TPU, or keep the metal wheel. The source cites Quinn & Baumel 1990 for the biology but I did not read it, so it is not in references. bio_scale_mm is my estimate; no measurement for the bird tendon is given.
