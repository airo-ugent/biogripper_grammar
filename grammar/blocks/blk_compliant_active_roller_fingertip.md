---
id: blk_compliant_active_roller_fingertip
name: Compliant active roller fingertip
organism: none (engineered roller fingertip; the source names no organism - the handled
  object is Solanum lycopersicum, cultivated tomato)
structure: A three-finger gripper in which each finger ends in a flexible active roller
  carrying an integrated pressure sensor inside it, so the contact element is a turning
  sleeve rather than a fixed pad.
function: 'It tolerates a badly centred approach: when the gripper arrives off-centre
  the roller turns and lets the fruit translate into the grip on a gentle touch instead
  of crushing it, reaching a maximum graspable weight of 2077 g with an average failure
  rate of only 1.33% at a one-sided offset of 9 mm and 4% at a two-sided 6 mm / 6
  mm offset.'
mechanism: Rolling contact at the fingertip replaces sliding friction, so the tangential
  slip demand from a pose error is taken up by roller rotation rather than by deformation
  of the object. The roller is both driven and compliant, which keeps it in contact
  over a curved surface and lets it drag the object toward the centre of the grasp.
  Force feedback from the sensor inside the roller sets how hard the touch may be
  before the gripper stops loading the fruit.
bio_scale_mm:
- 30.0
- 60.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- other
- passive
parameters:
- name: fingers
  min: 3
  max: 3
  unit: count
  note: three-finger structure
- name: roller diameter
  min: null
  max: null
  unit: mm
  note: not in the abstract; 20-60 mm is my proposal for a fingertip roller on a 90
    mm petri dish or 250 mL bottle
- name: one-sided pose offset tolerated
  min: 9
  max: 9
  unit: mm
  note: 1.33% average failure rate at that unilateral offset
- name: two-sided pose offset tolerated
  min: 6
  max: 6
  unit: mm
  note: 6 mm on each side, 4% failure rate
- name: payload
  min: 2077
  max: 2077
  unit: g
  note: maximum graspable weight reported for tomato
- name: roller compliance
  min: null
  max: null
  unit: null
  note: flexible roller with integrated pressure sensor; stiffness and wall thickness
    not in the abstract
references:
- doi: 10.3390/agriculture15020220
  arxiv: null
  title: A Compliant Active Roller Gripper with High Positional Offset Tolerance for
    Delicate Spherical Fruit Handling
  year: 2025
  resolved: true
tags:
- grasp
- conform
- capture
confidence: 0.55
status: parked
restricted: false
notes: 'Abstract-only hit (no text_file), so no material, process or servo model is
  readable: the roller is called active but the abstract does not say what drives
  it, which is why actuation is ''other'' and not ''servo''. bio_scale_mm mirrors
  the proposed print envelope since the card has no organism; the printed brick is
  only the sleeve plus its wheel, so the sensor and drive stay outside it (a TPU sleeve
  over a PLA or PETG wheel is the printable part). Library overlap: the rolling idea
  is already the template brick ''rolling_contact'' (blk_rolling_contact_flexure_knee_hinge)
  and close to blk_load_switched_roller_and_pad_friction_fingertip, blk_compliant_rolling_contact_finger_joint
  and blk_spring_damped_tail_follow_roller_mount; the new content is the measured
  tolerance numbers (9 mm unilateral at 1.33% failure, 6+6 mm at 4%) and the 2077
  g payload, which none of those cards carries, plus the force-sensing sleeve as a
  single printed element.'
provenance:
  query: XM430 robotic gripper
  seed: v043
  source: openalex
  worker: v043
  batch: 2
---

# Compliant active roller fingertip

Organism: none (engineered roller fingertip; the source names no organism - the handled object is Solanum lycopersicum, cultivated tomato).

Structure. A three-finger gripper in which each finger ends in a flexible active roller carrying an integrated pressure sensor inside it, so the contact element is a turning sleeve rather than a fixed pad.

Function. It tolerates a badly centred approach: when the gripper arrives off-centre the roller turns and lets the fruit translate into the grip on a gentle touch instead of crushing it, reaching a maximum graspable weight of 2077 g with an average failure rate of only 1.33% at a one-sided offset of 9 mm and 4% at a two-sided 6 mm / 6 mm offset.

Mechanism. Rolling contact at the fingertip replaces sliding friction, so the tangential slip demand from a pose error is taken up by roller rotation rather than by deformation of the object. The roller is both driven and compliant, which keeps it in contact over a curved surface and lets it drag the object toward the centre of the grasp. Force feedback from the sensor inside the roller sets how hard the touch may be before the gripper stops loading the fruit.

Scale: organism 30 to 60 mm; proposed brick 20 to 60 mm.

References:
- A Compliant Active Roller Gripper with High Positional Offset Tolerance for Delicate Spherical Fruit Handling (2025), doi:10.3390/agriculture15020220

Notes. Abstract-only hit (no text_file), so no material, process or servo model is readable: the roller is called active but the abstract does not say what drives it, which is why actuation is 'other' and not 'servo'. bio_scale_mm mirrors the proposed print envelope since the card has no organism; the printed brick is only the sleeve plus its wheel, so the sensor and drive stay outside it (a TPU sleeve over a PLA or PETG wheel is the printable part). Library overlap: the rolling idea is already the template brick 'rolling_contact' (blk_rolling_contact_flexure_knee_hinge) and close to blk_load_switched_roller_and_pad_friction_fingertip, blk_compliant_rolling_contact_finger_joint and blk_spring_damped_tail_follow_roller_mount; the new content is the measured tolerance numbers (9 mm unilateral at 1.33% failure, 6+6 mm at 4%) and the 2077 g payload, which none of those cards carries, plus the force-sensing sleeve as a single printed element.
