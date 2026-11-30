---
id: blk_planetary_torque_split_to_two_joints
name: Planetary torque split to two joints
organism: Homo sapiens (upper limb, reduced to a three-pair six-muscle statics model)
structure: Oh et al. simplified a limb to three muscle pairs in six channels, one
  pair biarticular, then wrote the statics in muscle coordinates instead of joint
  coordinates. Their hardware is a two-link arm in which a planetary gear set hands
  one motor's torque to both joints at once.
function: Expressing endpoint force in the muscle coordinate made statics and force
  control simpler than joint-space torque control, because the biarticular channel
  maps directly onto a force direction at the tip. The two-link prototype demonstrated
  that the coupling is real enough to disturb position control, and the authors removed
  it with a disturbance observer rather than with extra actuators.
mechanism: The gear train sums the motion of two hinges into one motor axis, so the
  motor cannot tell which joint moved and the biarticular property lives in the hardware.
  Endpoint force then follows from the muscle-coordinate Jacobian, so one actuator
  can hold a chosen contact-force direction while the two joints redistribute between
  themselves. The price is cross-coupling in position control, which the paper cancels
  by disturbance-observer control, meaning the brick needs current or torque sensing,
  not a mechanical fix.
bio_scale_mm:
- 320.0
- 580.0
print_scale_mm:
- 35.0
- 65.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
parameters:
- name: joints driven per motor
  min: 2
  max: 2
  unit: count
  note: the planetary set transfers one motor's torque to two joints; this is the
    channel-saving number for a gripper with one servo per two finger hinges
- name: articulated links
  min: 2
  max: 2
  unit: count
  note: prototype was a two-link arm
- name: muscle channel count in the model
  min: 6
  max: 6
  unit: count
  note: three pairs, one pair biarticular; the routing table a tendon brick would
    mirror
- name: external gear ratio
  min: 1
  max: 5
  unit: ratio
  note: not reported for this paper; 1 to 5 bracketed from the same literature, the
    biarticular leg's planetary box at 1:5, kept low for backdrivability
- name: servo backlash to allow for
  min: 0.25
  max: 0.25
  unit: deg
  note: XM430-W350 datasheet value in hardware/servos.yaml; a summed two-joint output
    cannot resolve better than this
- name: servo stall torque available
  min: 0.52
  max: 4.1
  unit: Nm
  note: XC330-M288 at 5 V to XM430-W350 at 12 V in hardware/servos.yaml, versus 6.2
    Nm nominal hip torque in the biarticular leg, so our coupling has to be lossier-free
    and lighter
- name: printed differential or spool diameter
  min: 15
  max: 30
  unit: mm
  note: my proposal, bounded by the 20 to 28.5 mm servo body widths it must sit beside
references:
- doi: 10.1109/iros.2010.5654314
  arxiv: null
  title: Force control based on biarticular muscle system and its application to novel
    robot arm driven by planetary gear system
  year: 2010
  resolved: true
tags:
- grasp
- wrap
confidence: 0.5
status: verified
restricted: false
notes: 'The hardware-side card for the dynamixel-integrated-joints class: how one
  servo legitimately drives two hinges, with the software cost named. Overlaps spool
  (currently source-less) and dxl_joint and is a variant of the tendon route rather
  than a new family, so it may merge into spool. Only the abstract was available,
  so the gear ratio range is bracketed from other seed papers and marked as such,
  and no torque-split figure is given. Caveat for the curator: the servos already
  contain their own planetary stage (gear_ratio 288 to 353, hardware/servos.yaml),
  so a printed brick adds a second external coupling stage and inherits its backlash;
  a printed cable-and-lever coupling is likely the better brick and is the elastic
  and pantograph cards above. No print evidence of any kind, so criterion 1 rests
  on the mechanical argument. bio_scale_mm [320, 580] is my estimate of the adult
  humerus-plus-forearm two-link chain the model stands for, about 0.18 plus 0.15 of
  an average stature; the source reports no anatomical dimensions. No instruction
  appeared in the fetched texts.'
provenance:
  query: biarticular muscle robot joint coupling
  seed: s168
  source: openalex
  worker: s168
  batch: 1
---

# Planetary torque split to two joints

Organism: Homo sapiens (upper limb, reduced to a three-pair six-muscle statics model).

Structure. Oh et al. simplified a limb to three muscle pairs in six channels, one pair biarticular, then wrote the statics in muscle coordinates instead of joint coordinates. Their hardware is a two-link arm in which a planetary gear set hands one motor's torque to both joints at once.

Function. Expressing endpoint force in the muscle coordinate made statics and force control simpler than joint-space torque control, because the biarticular channel maps directly onto a force direction at the tip. The two-link prototype demonstrated that the coupling is real enough to disturb position control, and the authors removed it with a disturbance observer rather than with extra actuators.

Mechanism. The gear train sums the motion of two hinges into one motor axis, so the motor cannot tell which joint moved and the biarticular property lives in the hardware. Endpoint force then follows from the muscle-coordinate Jacobian, so one actuator can hold a chosen contact-force direction while the two joints redistribute between themselves. The price is cross-coupling in position control, which the paper cancels by disturbance-observer control, meaning the brick needs current or torque sensing, not a mechanical fix.

Scale: organism 320 to 580 mm; proposed brick 35 to 65 mm.

References:
- Force control based on biarticular muscle system and its application to novel robot arm driven by planetary gear system (2010), doi:10.1109/iros.2010.5654314

Notes. The hardware-side card for the dynamixel-integrated-joints class: how one servo legitimately drives two hinges, with the software cost named. Overlaps spool (currently source-less) and dxl_joint and is a variant of the tendon route rather than a new family, so it may merge into spool. Only the abstract was available, so the gear ratio range is bracketed from other seed papers and marked as such, and no torque-split figure is given. Caveat for the curator: the servos already contain their own planetary stage (gear_ratio 288 to 353, hardware/servos.yaml), so a printed brick adds a second external coupling stage and inherits its backlash; a printed cable-and-lever coupling is likely the better brick and is the elastic and pantograph cards above. No print evidence of any kind, so criterion 1 rests on the mechanical argument. bio_scale_mm [320, 580] is my estimate of the adult humerus-plus-forearm two-link chain the model stands for, about 0.18 plus 0.15 of an average stature; the source reports no anatomical dimensions. No instruction appeared in the fetched texts.
