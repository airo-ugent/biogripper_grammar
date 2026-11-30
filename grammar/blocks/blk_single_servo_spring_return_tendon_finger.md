---
id: blk_single_servo_spring_return_tendon_finger
name: Single-servo spring-return tendon finger
organism: none surveyed (OpenHand Model O / i-HY underactuated hand; the source names
  no organism - the extrinsic-tendon digit analogy is mine)
structure: Two printed phalanges hinged in series with a braided polyethylene wire
  tendon running their length in a central channel and anchored at the base of the
  distal phalanx, one spring in each joint, and high-friction cast elastomer pads
  on the finger sides.
function: One motor closes the finger and the finger curls round whatever it touches
  without the controller knowing the object's shape, then opens by itself when the
  motor lets go.
mechanism: Tendon tension flexes the joints in sequence, and once the distal end is
  arrested by contact the remaining pull wraps the next segment, so the object's own
  surface shapes the grasp. The joint springs load during closure and drive passive
  release on unloading, which also makes the finger compliant and backdrivable. Because
  the tendon anchors at the distal base, the fingertip can be swapped for another
  tip - here a tactile sensor - without changing the actuation.
bio_scale_mm:
- 70.0
- 100.0
print_scale_mm:
- 70.0
- 110.0
fdm_evidence: []
other_print_evidence:
- hand and finger bodies mostly 3D-printed in ABS plastic, process not stated (open-source
  OpenHand Model O adapted by the authors), James et al. 2019 (arXiv 1907.07535)
- Vytaflex 30 finger pads on the two phalanges (cast elastomer, mould route not described),
  James et al. 2019 (arXiv 1907.07535)
actuation:
- tendon
- servo
- passive
parameters:
- name: joints per finger
  min: 2
  max: 2
  unit: count
  note: proximal and distal phalanx in series
- name: actuated DoF per finger
  min: 1
  max: 1
  unit: count
  note: two joints from one tendon, so one motor per finger
- name: return springs per finger
  min: 2
  max: 2
  unit: count
  note: one in each joint; stiffness not reported
- name: hand DoF
  min: 4
  max: 4
  unit: count
  note: three fingers on four degrees of freedom
- name: finger root rotation
  min: 0
  max: 90
  unit: deg
  note: two fingers swing from facing the thumb to facing each other; mechanically
    coupled, so it costs one DoF
- name: tendon diameter
  min: null
  max: null
  unit: mm
  note: braided polyethylene wire running the finger length; diameter, anchorage detail
    and pretension not reported
- name: base servos
  min: 4
  max: 4
  unit: count
  note: Dynamixel MX-28T in the base, which also houses the three camera processors
    with only a marginal size increase
references:
- doi: null
  arxiv: '1907.07535'
  title: 'Tactile Model O: Fabrication and testing of a 3d-printed, three-fingered
    tactile robot hand'
  year: 2019
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.85
status: merged
restricted: false
notes: 'Overlaps blk_human_finger_underactuated_tendon, blk_antagonistic_dual_tendon_underactuated
  and blk_bifurcated_tendon_wrap_cascade (all verified) on one input wrapping a multi-joint
  digit, and blk_spring_return_single_tendon_wrist (merged) on using a spring as the
  only antagonist - that one is a wrist, this is a finger. Two specifics worth keeping:
  joint springs in both joints as the sole return path, and the mechanically coupled
  90-degree swing of two finger roots on one DoF (oppose-to-parallel at mount level,
  relevant to the dxl_wrist and rq85_finger mounts rather than to a segment). No FDM
  evidence is recorded because the source says only ''mostly 3D-printed (using ABS
  plastic)'' without naming the process, and Vytaflex pads are cast. The source gives
  no linear dimensions, so bio_scale_mm is my estimate of a human finger (knuckle
  to tip) and print_scale_mm is my estimate for a finger in a hand whose base must
  hold four MX-28T servos; treat both as placeholders pending the Model O drawings.'
provenance:
  query: underactuated gripper printed
  seed: k005
  source: arxiv
  worker: k005
  batch: 2
---

# Single-servo spring-return tendon finger

Organism: none surveyed (OpenHand Model O / i-HY underactuated hand; the source names no organism - the extrinsic-tendon digit analogy is mine).

Structure. Two printed phalanges hinged in series with a braided polyethylene wire tendon running their length in a central channel and anchored at the base of the distal phalanx, one spring in each joint, and high-friction cast elastomer pads on the finger sides.

Function. One motor closes the finger and the finger curls round whatever it touches without the controller knowing the object's shape, then opens by itself when the motor lets go.

Mechanism. Tendon tension flexes the joints in sequence, and once the distal end is arrested by contact the remaining pull wraps the next segment, so the object's own surface shapes the grasp. The joint springs load during closure and drive passive release on unloading, which also makes the finger compliant and backdrivable. Because the tendon anchors at the distal base, the fingertip can be swapped for another tip - here a tactile sensor - without changing the actuation.

Scale: organism 70 to 100 mm; proposed brick 70 to 110 mm.

Other print evidence (not FDM):
- hand and finger bodies mostly 3D-printed in ABS plastic, process not stated (open-source OpenHand Model O adapted by the authors), James et al. 2019 (arXiv 1907.07535)
- Vytaflex 30 finger pads on the two phalanges (cast elastomer, mould route not described), James et al. 2019 (arXiv 1907.07535)

References:
- Tactile Model O: Fabrication and testing of a 3d-printed, three-fingered tactile robot hand (2019), arXiv:1907.07535

Notes. Overlaps blk_human_finger_underactuated_tendon, blk_antagonistic_dual_tendon_underactuated and blk_bifurcated_tendon_wrap_cascade (all verified) on one input wrapping a multi-joint digit, and blk_spring_return_single_tendon_wrist (merged) on using a spring as the only antagonist - that one is a wrist, this is a finger. Two specifics worth keeping: joint springs in both joints as the sole return path, and the mechanically coupled 90-degree swing of two finger roots on one DoF (oppose-to-parallel at mount level, relevant to the dxl_wrist and rq85_finger mounts rather than to a segment). No FDM evidence is recorded because the source says only 'mostly 3D-printed (using ABS plastic)' without naming the process, and Vytaflex pads are cast. The source gives no linear dimensions, so bio_scale_mm is my estimate of a human finger (knuckle to tip) and print_scale_mm is my estimate for a finger in a hand whose base must hold four MX-28T servos; treat both as placeholders pending the Model O drawings.
