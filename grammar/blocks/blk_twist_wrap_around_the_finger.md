---
id: blk_twist_wrap_around_the_finger
name: Twist-wrap around the finger
organism: Homo sapiens (human finger pair plus a freely rotating wrist; the source
  states twist grasping is similar to the working of a human hand)
structure: Two short stiff finger chains carried by a wrist that can turn through
  unlimited angle. A thin flexible object pinched between the fingertips - a laminated
  pouch handle, a cloth edge - is wound around the fingers as the wrist turns, so
  the object ends up lying as a coil along the fingers with its free end clamped under
  the last turn.
function: Wrapping the handle around the fingers lets the hand carry a heavy, flow-filled
  or floppy object that an antipodal pinch would simply pull out of, and the carry
  effort rises with every extra turn taken.
mechanism: 'Each added turn loads the previous one through friction, so the object''s
  own tension tightens the wrap and the payload grows with the number of wraps; because
  the wrist turn is unlimited, the wrap count is not bounded. The robotic version
  gets this from one motor and a differential gear train (bevel gear off the motor
  into double gears, then to gears carrying a four-bar finger linkage, with the two
  gear sets mounted antipodally about a preloaded gearbox) plus a screw-driven preloader
  acting as a friction clutch on the wrist axis: below a set fingertip force the clutch
  holds and the motor closes the fingers, above it the clutch slips and the same motor
  turns the whole rotation unit, so the switch from grasping to wrapping is triggered
  passively by contact and the tip force stays constant while twisting. Monitoring
  motor torque (derived from current) reads out which of the three states the gripper
  is in - free finger motion, stalled tip contact, or twisting - so mode switching
  needs no sensor at the tip.'
bio_scale_mm:
- 70.0
- 110.0
print_scale_mm:
- 50.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: wrist twist range
  min: 0
  max: null
  unit: deg
  note: 'source: infinite twisting range; no upper bound to print'
- name: number of wraps
  min: 1
  max: null
  unit: turns
  note: payload due to twist grasping increases with the number of wraps; measured
    wrap counts are behind the 20k-char cut
- name: tip force to trigger twisting
  min: null
  max: null
  unit: N
  note: tuned by the screwing depth of the preloader indenter (a set screw then holds
    it); numeric value not in the accessible text
- name: preloader maximum static friction torque
  min: null
  max: null
  unit: N m
  note: the design variable that fixes the grasping-versus-twisting switch point
- name: moment arm from gear 4 axis to fingertip
  min: null
  max: null
  unit: mm
  note: l_tip in the statics; scales the switch threshold against finger size
- name: actuator count
  min: 1
  max: 1
  unit: motors
  note: one motor drives both finger closure and unlimited wrist twist
- name: gripper mass including motor
  min: null
  max: 500
  unit: g
  note: design goal of the source
- name: twist-grasp payload
  min: 10000
  max: null
  unit: g
  note: 'design goal: object with flexible thin parts heavier than 10 kg'
references:
- doi: 10.1109/lra.2022.3187823
  arxiv: '2211.05303'
  title: 1-degree-of-freedom Robotic Gripper With Infinite Self-Twist Function
  year: 2022
  resolved: true
tags:
- grasp
- wrap
- lock
confidence: 0.6
status: verified
restricted: false
notes: 'Cross-class value: the force-threshold clutch is really a wrists-and-compliant-mounts
  brick for dxl_wrist / wrist, as well as a grasp-and-wrap brick. Overlap: no promoted
  brick does load-triggered mode switching; blk_log_spiral wraps by contractile bending
  of the finger, this wraps the object around a turning rigid finger, and blk_bird_tendon_lock
  / ratchet lock by tendon geometry rather than by friction coils. Physics honesty:
  the friction-capstan reading (each turn loads the previous one) is my own framing
  - the source says only that payload increases with the number of wraps. Scale honesty:
  the source reports no anatomy, so bio_scale_mm is my estimate for a human finger
  carry-wrap and print_scale_mm proposes a 50-110 mm finger-plus-twist-coupling brick
  sized to fit between palm and finger_root and stay under the 150 mm window; the
  10 kg payload and 0.5 kg mass are the paper''s design goals, which argue for PETG
  or PLA gears rather than TPU at the load path. Evidence lists empty: the excerpt
  stops at the control methodology, so materials, printed parts and experimental wrap
  counts were never seen. No embedded instructions beyond the harness header.'
provenance:
  query: wrapping gripper
  seed: s012
  source: arxiv
  worker: s012
  batch: 1
---

# Twist-wrap around the finger

Organism: Homo sapiens (human finger pair plus a freely rotating wrist; the source states twist grasping is similar to the working of a human hand).

Structure. Two short stiff finger chains carried by a wrist that can turn through unlimited angle. A thin flexible object pinched between the fingertips - a laminated pouch handle, a cloth edge - is wound around the fingers as the wrist turns, so the object ends up lying as a coil along the fingers with its free end clamped under the last turn.

Function. Wrapping the handle around the fingers lets the hand carry a heavy, flow-filled or floppy object that an antipodal pinch would simply pull out of, and the carry effort rises with every extra turn taken.

Mechanism. Each added turn loads the previous one through friction, so the object's own tension tightens the wrap and the payload grows with the number of wraps; because the wrist turn is unlimited, the wrap count is not bounded. The robotic version gets this from one motor and a differential gear train (bevel gear off the motor into double gears, then to gears carrying a four-bar finger linkage, with the two gear sets mounted antipodally about a preloaded gearbox) plus a screw-driven preloader acting as a friction clutch on the wrist axis: below a set fingertip force the clutch holds and the motor closes the fingers, above it the clutch slips and the same motor turns the whole rotation unit, so the switch from grasping to wrapping is triggered passively by contact and the tip force stays constant while twisting. Monitoring motor torque (derived from current) reads out which of the three states the gripper is in - free finger motion, stalled tip contact, or twisting - so mode switching needs no sensor at the tip.

Scale: organism 70 to 110 mm; proposed brick 50 to 110 mm.

References:
- 1-degree-of-freedom Robotic Gripper With Infinite Self-Twist Function (2022), doi:10.1109/lra.2022.3187823

Notes. Cross-class value: the force-threshold clutch is really a wrists-and-compliant-mounts brick for dxl_wrist / wrist, as well as a grasp-and-wrap brick. Overlap: no promoted brick does load-triggered mode switching; blk_log_spiral wraps by contractile bending of the finger, this wraps the object around a turning rigid finger, and blk_bird_tendon_lock / ratchet lock by tendon geometry rather than by friction coils. Physics honesty: the friction-capstan reading (each turn loads the previous one) is my own framing - the source says only that payload increases with the number of wraps. Scale honesty: the source reports no anatomy, so bio_scale_mm is my estimate for a human finger carry-wrap and print_scale_mm proposes a 50-110 mm finger-plus-twist-coupling brick sized to fit between palm and finger_root and stay under the 150 mm window; the 10 kg payload and 0.5 kg mass are the paper's design goals, which argue for PETG or PLA gears rather than TPU at the load path. Evidence lists empty: the excerpt stops at the control methodology, so materials, printed parts and experimental wrap counts were never seen. No embedded instructions beyond the harness header.
