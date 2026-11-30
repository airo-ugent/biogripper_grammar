---
id: blk_lockable_soft_epicyclic_finger_drive
name: Lockable soft epicyclic finger drive
organism: none (soft driving epicyclical mechanism of a robotic finger; the source
  only claims it mimics muscle behaviour)
structure: A planetary gear train used as the finger's drive stage, built as compliant
  links rather than a rigid housing, so the torque path into the joint runs through
  elements that deflect. The authors assess one prototype on grasping gestures and
  describe a further version with shape-memory alloy merged into the same epicyclic
  set.
function: Transmits motor torque into a finger joint while staying series-elastic,
  so the finger wraps and absorbs impact instead of fighting the object; the merged
  version adds an active stiffness switch, braking the drive itself so the joint stops
  being compliant.
mechanism: Stiffness is switched in the transmission rather than at the joint. With
  the ring or the carrier free, applied torque is taken up by deflection of the compliant
  spokes and the joint stays soft; grounding that element forces the torque through
  the tooth path and the same single motor now drives a stiff joint. Which element
  is grounded also changes the ratio, so one motor gives a small set of stiffness
  and torque steps.
bio_scale_mm:
- 20.0
- 60.0
print_scale_mm:
- 20.0
- 55.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- sma
parameters:
- name: planet_count
  min: 3
  max: 5
  unit: count
  note: proposed; the abstract gives no geometry
- name: sun_pitch_radius
  min: 4
  max: 14
  unit: mm
  note: proposed
- name: compliant_spoke_thickness
  min: 0.8
  max: 3
  unit: mm
  note: proposed; the element that stores the series elasticity, TPU 95A
- name: tooth_module
  min: 0.4
  max: 1.2
  unit: mm
  note: proposed; fine teeth printable in PETG at 0.4 nozzle
- name: printed_backlash
  min: 0.1
  max: 0.4
  unit: mm
  note: proposed; what remains of the soft gap once the element is grounded
- name: grounded_stage_ratio
  min: 1.5
  max: 4
  unit: :1
  note: proposed; ratio steps as different elements are clamped
- name: lock_engagement_travel
  min: 1
  max: 5
  unit: mm
  note: proposed; travel of the pawl or band that grounds ring or carrier
references:
- doi: 10.3390/act8030058
  arxiv: null
  title: Soft Driving Epicyclical Mechanism for Robotic Finger
  year: 2019
  resolved: true
- doi: 10.20944/preprints201904.0026.v1
  arxiv: null
  title: Soft Driving Epicyclical Mechanism for Robotic Finger
  year: 2019
  resolved: true
tags:
- stiffen
- lock
- grasp
- wrap
confidence: 0.45
status: verified
restricted: false
notes: 'Two hits are the same work (Preprints.org preprint plus Actuators), cited
  once as a single mechanism. The abstract states no materials, dimensions, print
  process or measured stiffness, so both evidence lists are empty and the card rests
  on a mechanical argument rather than printed proof. The stiffness actuator the authors
  propose is SMA and it is only introduced as a basis for future merger, not built
  or measured - promotion criterion 2 excludes SMA, so the FDM reading is a printed
  pawl, detent or tendon-drawn band that grounds a gear element, which is what the
  parameters describe. Overlap: blk_planetary_rolling_gear_polycentric_joint and blk_planetary_torque_split_to_two_joints
  already put planetary gears in a finger, and blk_gear_shifted_stepped_stiffness_spring
  already switches stiffness by engaging stages; this card is therefore a likely merge
  into those, not a new brick. Its distinct claim is that the brake sits in the transmission,
  so compliance and ratio switch together from one input.'
provenance:
  query: stiffness switching mechanism robotic finger
  seed: j032
  source: crossref
  worker: j032
  batch: 3
---

# Lockable soft epicyclic finger drive

Organism: none (soft driving epicyclical mechanism of a robotic finger; the source only claims it mimics muscle behaviour).

Structure. A planetary gear train used as the finger's drive stage, built as compliant links rather than a rigid housing, so the torque path into the joint runs through elements that deflect. The authors assess one prototype on grasping gestures and describe a further version with shape-memory alloy merged into the same epicyclic set.

Function. Transmits motor torque into a finger joint while staying series-elastic, so the finger wraps and absorbs impact instead of fighting the object; the merged version adds an active stiffness switch, braking the drive itself so the joint stops being compliant.

Mechanism. Stiffness is switched in the transmission rather than at the joint. With the ring or the carrier free, applied torque is taken up by deflection of the compliant spokes and the joint stays soft; grounding that element forces the torque through the tooth path and the same single motor now drives a stiff joint. Which element is grounded also changes the ratio, so one motor gives a small set of stiffness and torque steps.

Scale: organism 20 to 60 mm; proposed brick 20 to 55 mm.

References:
- Soft Driving Epicyclical Mechanism for Robotic Finger (2019), doi:10.3390/act8030058
- Soft Driving Epicyclical Mechanism for Robotic Finger (2019), doi:10.20944/preprints201904.0026.v1

Notes. Two hits are the same work (Preprints.org preprint plus Actuators), cited once as a single mechanism. The abstract states no materials, dimensions, print process or measured stiffness, so both evidence lists are empty and the card rests on a mechanical argument rather than printed proof. The stiffness actuator the authors propose is SMA and it is only introduced as a basis for future merger, not built or measured - promotion criterion 2 excludes SMA, so the FDM reading is a printed pawl, detent or tendon-drawn band that grounds a gear element, which is what the parameters describe. Overlap: blk_planetary_rolling_gear_polycentric_joint and blk_planetary_torque_split_to_two_joints already put planetary gears in a finger, and blk_gear_shifted_stepped_stiffness_spring already switches stiffness by engaging stages; this card is therefore a likely merge into those, not a new brick. Its distinct claim is that the brake sits in the transmission, so compliance and ratio switch together from one input.
